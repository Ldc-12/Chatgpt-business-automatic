"""Offline Xianyu order profit, fee estimate and after-sales cost ledger."""
from __future__ import annotations

import csv
import hashlib
import hmac
import io
import json
import os
import tempfile
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path

FORMAT = "mainland-xianyu-order-profit"
BACKUP_FORMAT = "mainland-xianyu-order-profit-backup"
VERSION = 1
MAX_NUMERIC_ABS = Decimal("1000000000")
MAX_NUMERIC_TEXT_LENGTH = 64
MAX_CSV_BYTES = 50 * 1024 * 1024
MAX_CSV_ROWS = 100000
MAX_BACKUP_BYTES = 50 * 1024 * 1024
MAX_BACKUP_ROWS = 100000
MAX_LEDGER_BYTES = 50 * 1024 * 1024
MAX_LEDGER_ROWS = 100000
STATUSES = ("交易中", "已完成", "售后中", "已退款", "已关闭")
FIELDS = (
    "记录编号", "订单编号", "成交日期", "商品/SKU", "买家备注",
    "买家实付金额(元)", "商品成本(元)", "包装成本(元)", "发货运费(元)",
    "平台费率(%)", "平台固定费用(元)", "实际平台费用(元)",
    "推广费用(元)", "售后退款(元)", "售后补偿(元)", "退货运费(元)",
    "售后回收金额(元)", "订单状态", "备注",
)
TEXT_FIELDS = {"记录编号", "订单编号", "成交日期", "商品/SKU", "买家备注", "订单状态", "备注"}
AMOUNT_FIELDS = (
    "买家实付金额(元)", "商品成本(元)", "包装成本(元)", "发货运费(元)",
    "平台固定费用(元)", "实际平台费用(元)", "推广费用(元)",
    "售后退款(元)", "售后补偿(元)", "退货运费(元)", "售后回收金额(元)",
)


def _decimal(value, label: str, allow_blank: bool = False) -> Decimal | None:
    raw = str(value if value is not None else "").strip().replace(",", "").replace("，", "").replace("￥", "").replace("¥", "")
    if not raw:
        if allow_blank:
            return None
        raise ValueError(f"{label}不能为空")
    if len(raw) > MAX_NUMERIC_TEXT_LENGTH:
        raise ValueError(f"{label}输入过长，最多 {MAX_NUMERIC_TEXT_LENGTH} 个字符")
    try:
        result = Decimal(raw)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{label}必须是有效数字") from exc
    if not result.is_finite():
        raise ValueError(f"{label}不能是 NaN 或无穷大")
    if abs(result) > MAX_NUMERIC_ABS:
        raise ValueError(f"{label}超出支持范围，绝对值不能超过 1,000,000,000")
    return result


def _money(value: Decimal, label: str) -> str:
    try:
        result = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation as exc:
        raise ValueError(f"{label}超出人民币分位精度范围") from exc
    if value > 0 and result <= 0:
        raise ValueError(f"{label}小于 0.01 元，无法准确核算")
    return format(result, "f")


def normalize_order_row(row: dict) -> dict:
    if not isinstance(row, dict):
        raise ValueError("订单记录必须是对象")
    result = {field: str("" if row.get(field) is None else row.get(field, "")).strip() for field in FIELDS}
    required = ("记录编号", "订单编号", "成交日期", "商品/SKU", "订单状态")
    for field in required:
        if not result[field]:
            raise ValueError(f"{field}不能为空")
        if len(result[field]) > 120:
            raise ValueError(f"{field}长度不能超过 120 个字符")
    if len(result["买家备注"]) > 200:
        raise ValueError("买家备注不能超过 200 个字符")
    if len(result["备注"]) > 2000:
        raise ValueError("备注不能超过 2000 个字符")
    try:
        parsed_date = date.fromisoformat(result["成交日期"])
    except ValueError as exc:
        raise ValueError("成交日期必须使用 YYYY-MM-DD 格式") from exc
    if parsed_date.isoformat() != result["成交日期"]:
        raise ValueError("成交日期必须使用 YYYY-MM-DD 格式")
    if result["订单状态"] not in STATUSES:
        raise ValueError("订单状态不在内置列表中")
    if not result["买家实付金额(元)"]:
        raise ValueError("买家实付金额(元)不能为空")
    if not result["商品成本(元)"]:
        raise ValueError("商品成本(元)不能为空")

    for field in AMOUNT_FIELDS:
        raw = result[field]
        if field == "实际平台费用(元)" and not raw:
            result[field] = ""
            continue
        value = _decimal(raw, field, allow_blank=True)
        if value is None:
            value = Decimal("0")
        if value < 0:
            raise ValueError(f"{field}不能为负数")
        result[field] = _money(value, field)

    rate = _decimal(result["平台费率(%)"], "平台费率", allow_blank=True)
    rate = Decimal("0") if rate is None else rate
    if rate < 0 or rate >= 100:
        raise ValueError("平台费率必须在 0–100% 之间，且小于 100%")
    try:
        rounded_rate = rate.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation as exc:
        raise ValueError("平台费率超出支持精度范围") from exc
    if rate > 0 and rounded_rate <= 0:
        raise ValueError("平台费率小于 0.01%，无法准确核算")
    result["平台费率(%)"] = format(rounded_rate, "f")

    if Decimal(result["售后退款(元)"]) > Decimal(result["买家实付金额(元)"]):
        raise ValueError("售后退款不能超过买家实付金额")
    return result


def calculate_order(row: dict) -> dict:
    item = normalize_order_row(row)
    gross = Decimal(item["买家实付金额(元)"])
    refund = Decimal(item["售后退款(元)"])
    net_revenue = gross - refund
    rate = Decimal(item["平台费率(%)"])
    fixed_fee = Decimal(item["平台固定费用(元)"])
    estimated_fee = (gross * rate / Decimal("100") + fixed_fee).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    if item["实际平台费用(元)"]:
        platform_fee = Decimal(item["实际平台费用(元)"])
        fee_source = "实际"
    else:
        platform_fee = estimated_fee
        fee_source = "按本单费率估算"

    expenses = sum(
        (
            Decimal(item["商品成本(元)"]),
            Decimal(item["包装成本(元)"]),
            Decimal(item["发货运费(元)"]),
            platform_fee,
            Decimal(item["推广费用(元)"]),
            Decimal(item["售后补偿(元)"]),
            Decimal(item["退货运费(元)"]),
        ),
        Decimal("0"),
    )
    recovery = Decimal(item["售后回收金额(元)"])
    profit = net_revenue - expenses + recovery
    margin = None if net_revenue <= 0 else (
        profit / net_revenue * Decimal("100")
    ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return {
        "买家实付金额(元)": _money(gross, "买家实付金额"),
        "售后退款(元)": _money(refund, "售后退款"),
        "订单净收入(元)": _money(net_revenue, "订单净收入"),
        "平台费用(元)": _money(platform_fee, "平台费用"),
        "平台费用口径": fee_source,
        "成本支出(元)": _money(expenses, "成本支出"),
        "售后回收金额(元)": _money(recovery, "售后回收金额"),
        "净利润(元)": _money(abs(profit), "净利润") if profit >= 0 else "-" + _money(abs(profit), "净利润"),
        "净利率(%)": "" if margin is None else format(margin, "f"),
    }


def break_even_price(non_platform_costs, fee_rate_pct, fixed_fee=0) -> str:
    costs = _decimal(non_platform_costs, "平台费前成本")
    rate = _decimal(fee_rate_pct, "平台费率")
    fixed = _decimal(fixed_fee, "平台固定费用")
    if costs < 0 or fixed < 0:
        raise ValueError("成本和固定费用不能为负数")
    if rate < 0 or rate >= 100:
        raise ValueError("平台费率必须在 0–100% 之间，且小于 100%")
    denominator = Decimal("1") - rate / Decimal("100")
    price = (costs + fixed) / denominator
    try:
        rounded = price.quantize(Decimal("0.01"), rounding=ROUND_CEILING)
    except InvalidOperation as exc:
        raise ValueError("保本售价超出支持精度范围") from exc
    return format(rounded, "f")


def _safe_csv_text(value) -> str:
    """Prefix spreadsheet formula-like text without altering the stored value.

    Excel-compatible CSV readers may ignore leading whitespace and a UTF-8 BOM
    when deciding whether a cell begins with a formula. Inspect past both, but
    keep the original SKU text intact after the protective apostrophe.
    """
    text = str(value if value is not None else "")
    probe = text.lstrip()
    while probe.startswith("\ufeff"):
        probe = probe[1:].lstrip()
    if probe[:1] in ("=", "+", "-", "@"):
        return "'" + text
    return text


def _atomic_write(path: Path, data: bytes) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=str(target.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, target)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


class OrderStore:
    def __init__(self, path):
        self.path = Path(path)
        self.rows = []
        self.load()

    @staticmethod
    def validate_rows(rows):
        ids = [row["记录编号"] for row in rows]
        if len(ids) != len(set(ids)):
            raise ValueError("记录编号重复")

    def load(self):
        if not self.path.exists():
            self.rows = []
            return
        try:
            if self.path.stat().st_size > MAX_LEDGER_BYTES:
                raise ValueError("订单台账超过 50 MiB 安全上限")
            # Bound the actual read too: the file may grow after stat().
            with self.path.open("rb") as handle:
                raw = handle.read(MAX_LEDGER_BYTES + 1)
            if len(raw) > MAX_LEDGER_BYTES:
                raise ValueError("订单台账超过 50 MiB 安全上限")
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ValueError("订单台账必须使用 UTF-8 编码") from exc
            payload = json.loads(text)
            if (
                not isinstance(payload, dict)
                or payload.get("format") != FORMAT
                or payload.get("version") != VERSION
                or not isinstance(payload.get("orders"), list)
            ):
                raise ValueError("订单台账数据格式或版本不受支持")
            if len(payload["orders"]) > MAX_LEDGER_ROWS:
                raise ValueError("订单台账超过 100000 条记录安全上限")
            rows = [normalize_order_row(item) for item in payload["orders"]]
            self.validate_rows(rows)
            self.rows = rows
        except (OSError, json.JSONDecodeError, AttributeError, TypeError, ValueError) as exc:
            raise ValueError(f"订单台账无法读取，原文件未修改：{exc}") from exc

    def save(self, rows=None):
        items = self.rows if rows is None else rows
        normalized = [normalize_order_row(row) for row in items]
        self.validate_rows(normalized)
        payload = {
            "format": FORMAT,
            "version": VERSION,
            "updated_at": datetime.now().isoformat(timespec="seconds"),
            "orders": normalized,
        }
        _atomic_write(self.path, json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8"))

    def add(self, row):
        item = normalize_order_row(row)
        if any(old["记录编号"] == item["记录编号"] for old in self.rows):
            raise ValueError("记录编号已存在")
        updated = self.rows + [item]
        self.validate_rows(updated)
        self.save(updated)
        self.rows = updated

    def update(self, record_id, row):
        item = normalize_order_row(row)
        if item["记录编号"] != record_id:
            raise ValueError("记录编号不能修改")
        index = next((i for i, old in enumerate(self.rows) if old["记录编号"] == record_id), None)
        if index is None:
            raise ValueError("找不到要编辑的订单记录")
        updated = list(self.rows)
        updated[index] = item
        self.validate_rows(updated)
        self.save(updated)
        self.rows = updated

    def delete(self, record_id):
        updated = [row for row in self.rows if row["记录编号"] != record_id]
        if len(updated) == len(self.rows):
            raise ValueError("找不到要删除的订单记录")
        self.save(updated)
        self.rows = updated

    def import_csv(self, path):
        source = Path(path)
        if source.stat().st_size > MAX_CSV_BYTES:
            raise ValueError("CSV 文件超过 50 MiB 安全上限")
        # Bound the actual read too: the file could grow after stat() and before
        # open(), so never decode an unbounded CSV payload.
        with source.open("rb") as handle:
            raw = handle.read(MAX_CSV_BYTES + 1)
        if len(raw) > MAX_CSV_BYTES:
            raise ValueError("CSV 文件超过 50 MiB 安全上限")
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise ValueError("CSV 文件必须使用 UTF-8 或 UTF-8 BOM 编码") from exc
        incoming = []
        reader = csv.DictReader(io.StringIO(text, newline=""))
        if reader.fieldnames != list(FIELDS):
            raise ValueError("CSV 表头必须与软件导出的字段和顺序完全一致")
        for line, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"第 {line} 行包含多余字段")
            if not any(str(value or "").strip() for value in row.values()):
                continue
            try:
                incoming.append(normalize_order_row(row))
            except ValueError as exc:
                raise ValueError(f"第 {line} 行：{exc}") from exc
            if len(incoming) > MAX_CSV_ROWS:
                raise ValueError("单次最多导入 100000 条订单记录")
        seen_ids = set()
        duplicate_ids = set()
        for row in incoming:
            record_id = row["记录编号"]
            if record_id in seen_ids:
                duplicate_ids.add(record_id)
            else:
                seen_ids.add(record_id)
        if duplicate_ids:
            duplicate_ids = sorted(duplicate_ids)
            sample_ids = "、".join(duplicate_ids[:10])
            remainder = f" 等共 {len(duplicate_ids)} 个" if len(duplicate_ids) > 10 else ""
            raise ValueError(
                f"CSV 文件内部存在重复记录编号（{len(duplicate_ids)} 个），整批未导入。"
                f"重复编号示例：{sample_ids}{remainder}"
            )

        existing = {row["记录编号"] for row in self.rows}
        duplicates = existing.intersection(seen_ids)
        if duplicates:
            duplicate_ids = sorted(duplicates)
            sample_ids = "、".join(duplicate_ids[:10])
            remainder = f" 等共 {len(duplicate_ids)} 个" if len(duplicate_ids) > 10 else ""
            raise ValueError(
                f"导入包含已存在记录编号（{len(duplicate_ids)} 个），整批未导入。"
                f"重复编号示例：{sample_ids}{remainder}"
            )
        updated = self.rows + incoming
        self.validate_rows(updated)
        self.save(updated)
        self.rows = updated
        return len(incoming)

    def export_csv(self, path):
        buffer = io.StringIO(newline="")
        writer = csv.DictWriter(buffer, fieldnames=FIELDS, extrasaction="raise")
        writer.writeheader()
        for row in self.rows:
            writer.writerow({
                field: _safe_csv_text(row[field]) if field in TEXT_FIELDS else row[field]
                for field in FIELDS
            })
        _atomic_write(Path(path), buffer.getvalue().encode("utf-8-sig"))

    def backup(self, path):
        orders = [dict(row) for row in self.rows]
        canonical = json.dumps(orders, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        payload = {
            "format": BACKUP_FORMAT,
            "version": VERSION,
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "orders": orders,
            "sha256": hashlib.sha256(canonical).hexdigest(),
        }
        _atomic_write(Path(path), json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8"))

    def restore(self, path):
        try:
            source = Path(path)
            if source.stat().st_size > MAX_BACKUP_BYTES:
                raise ValueError("备份文件超过 50 MiB 安全上限")
            # Bound the actual read too: the file may grow after stat().
            with source.open("rb") as handle:
                raw = handle.read(MAX_BACKUP_BYTES + 1)
            if len(raw) > MAX_BACKUP_BYTES:
                raise ValueError("备份文件超过 50 MiB 安全上限")
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ValueError("备份文件必须使用 UTF-8 编码") from exc
            payload = json.loads(text)
            if (
                not isinstance(payload, dict)
                or payload.get("format") != BACKUP_FORMAT
                or payload.get("version") != VERSION
                or not isinstance(payload.get("orders"), list)
                or not isinstance(payload.get("sha256"), str)
            ):
                raise ValueError("备份文件格式或版本不受支持")
            if len(payload["orders"]) > MAX_BACKUP_ROWS:
                raise ValueError("备份记录超过 100000 条安全上限")
            canonical = json.dumps(payload["orders"], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
            actual = hashlib.sha256(canonical).hexdigest()
            if not hmac.compare_digest(actual, payload["sha256"]):
                raise ValueError("备份 SHA256 校验失败，当前数据未修改")
            rows = [normalize_order_row(item) for item in payload["orders"]]
            self.validate_rows(rows)
        except (OSError, json.JSONDecodeError, AttributeError, TypeError, ValueError) as exc:
            raise ValueError(f"恢复失败，当前数据未修改：{exc}") from exc
        self.save(rows)
        self.rows = rows


def monthly_summary(rows: list[dict]) -> dict:
    grouped = {}
    for row in rows:
        item = normalize_order_row(row)
        calc = calculate_order(item)
        key = item["成交日期"][:7]
        bucket = grouped.setdefault(key, {
            "月份": key,
            "_order_ids": set(),
            "_after_sales_order_ids": set(),
            "买家实付(元)": Decimal("0"),
            "售后退款(元)": Decimal("0"),
            "买家实付基数(元)": Decimal("0"),
            "净收入(元)": Decimal("0"),
            "成本支出(元)": Decimal("0"),
            "售后回收(元)": Decimal("0"),
            "净利润(元)": Decimal("0"),
        })
        # A single Xianyu order may contain several SKU/detail rows.
        # Count the order once while still summing every detail's money.
        bucket["_order_ids"].add(item["订单编号"])
        bucket["买家实付(元)"] += Decimal(calc["买家实付金额(元)"])
        bucket["买家实付基数(元)"] += Decimal(calc["买家实付金额(元)"])
        bucket["售后退款(元)"] += Decimal(calc["售后退款(元)"])
        bucket["净收入(元)"] += Decimal(calc["订单净收入(元)"])
        bucket["成本支出(元)"] += Decimal(calc["成本支出(元)"])
        bucket["售后回收(元)"] += Decimal(calc["售后回收金额(元)"])
        bucket["净利润(元)"] += Decimal(calc["净利润(元)"])
        if item["订单状态"] in ("售后中", "已退款") or Decimal(item["售后退款(元)"]) > 0:
            bucket["_after_sales_order_ids"].add(item["订单编号"])
    money_fields = ("买家实付(元)", "售后退款(元)", "净收入(元)", "成本支出(元)", "售后回收(元)", "净利润(元)")
    result = {}
    for key, value in grouped.items():
        order_count = len(value["_order_ids"])
        after_sales_count = len(value["_after_sales_order_ids"])
        net_revenue = value["净收入(元)"]
        net_profit = value["净利润(元)"]
        after_sales_rate = (
            (Decimal(after_sales_count) / Decimal(order_count) * Decimal("100")).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            ) if order_count else None
        )
        profit_margin = (
            (net_profit / net_revenue * Decimal("100")).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            ) if net_revenue > 0 else None
        )
        result[key] = {
            "月份": value["月份"],
            "订单数": order_count,
            "售后订单数": after_sales_count,
            "售后订单率(%)": "" if after_sales_rate is None else format(after_sales_rate, "f"),
            "售后退款占比(%)": (
                format((value["售后退款(元)"] / value["买家实付基数(元)"] * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")
                if value["买家实付基数(元)"] > 0 else ""
            ),
            "净利润率(%)": "" if profit_margin is None else format(profit_margin, "f"),
            "单均净利润(元)": _money(net_profit / Decimal(order_count), "月度单均净利润"),
            **{field: _money(value[field], field) for field in money_fields},
        }
    return result




def month_over_month_summary(rows: list[dict]) -> dict:
    """Compare each populated month with the immediately preceding calendar month."""
    monthly = monthly_summary(rows)
    result = {}
    for month in sorted(monthly):
        year, number = (int(part) for part in month.split("-"))
        previous_number = number - 1
        previous_year = year
        if previous_number == 0:
            previous_year -= 1
            previous_number = 12
        previous_key = f"{previous_year:04d}-{previous_number:02d}"
        current = monthly[month]
        previous = monthly.get(previous_key, {})
        row = {"月份": month, "对比月份": previous_key}
        for field in ("订单数", "售后订单数"):
            now = int(current[field])
            before = int(previous.get(field, 0))
            row[field] = now
            row[f"上月{field}"] = before
            row[f"{field}变化"] = now - before
        for field in ("净收入(元)", "净利润(元)"):
            now = Decimal(current[field])
            before = Decimal(previous.get(field, "0.00"))
            change = now - before
            row[field] = _money(now, field)
            row[f"上月{field}"] = _money(before, field)
            row[f"{field}变化"] = _money(change, f"{field}变化")
            row[f"{field}变化率(%)"] = "" if before == 0 else format(
                (change / abs(before) * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f"
            )
        result[month] = row
    return result



def export_month_over_month_summary_csv(rows: list[dict], path) -> None:
    """Write aggregate-only month-over-month comparisons as UTF-8 BOM CSV."""
    fields = (
        "月份", "对比月份", "订单数", "上月订单数", "订单数变化",
        "售后订单数", "上月售后订单数", "售后订单数变化",
        "净收入(元)", "上月净收入(元)", "净收入(元)变化", "净收入(元)变化率(%)",
        "净利润(元)", "上月净利润(元)", "净利润(元)变化", "净利润(元)变化率(%)",
    )
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="raise")
    writer.writeheader()
    for month, item in sorted(month_over_month_summary(rows).items()):
        writer.writerow({field: item.get(field, "") for field in fields})
    _atomic_write(Path(path), buffer.getvalue().encode("utf-8-sig"))



def quarterly_summary(rows: list[dict]) -> dict:
    """Aggregate order-detail rows by calendar quarter, counting each order once."""
    grouped = {}
    for row in rows:
        item = normalize_order_row(row)
        calc = calculate_order(item)
        year, month, _day = item["成交日期"].split("-")
        quarter = (int(month) - 1) // 3 + 1
        key = f"{year}-Q{quarter}"
        bucket = grouped.setdefault(key, {
            "季度": key, "_order_ids": set(), "_after_sales_order_ids": set(),
            "买家实付(元)": Decimal("0"), "售后退款(元)": Decimal("0"),
            "买家实付基数(元)": Decimal("0"),
            "净收入(元)": Decimal("0"), "成本支出(元)": Decimal("0"),
            "售后回收(元)": Decimal("0"), "净利润(元)": Decimal("0"),
            "_order_profit": {},
        })
        bucket["_order_ids"].add(item["订单编号"])
        order_id = item["订单编号"]
        bucket["_order_profit"][order_id] = bucket["_order_profit"].get(order_id, Decimal("0")) + Decimal(calc["净利润(元)"])
        for field, source in (("买家实付(元)", "买家实付金额(元)"),
                              ("售后退款(元)", "售后退款(元)"),
                              ("净收入(元)", "订单净收入(元)"),
                              ("成本支出(元)", "成本支出(元)"),
                              ("售后回收(元)", "售后回收金额(元)"),
                              ("净利润(元)", "净利润(元)")):
            bucket[field] += Decimal(calc[source])
        bucket["买家实付基数(元)"] += Decimal(calc["买家实付金额(元)"])
        if item["订单状态"] in ("售后中", "已退款") or Decimal(item["售后退款(元)"]) > 0:
            bucket["_after_sales_order_ids"].add(item["订单编号"])
    money_fields = ("买家实付(元)", "售后退款(元)", "净收入(元)", "成本支出(元)", "售后回收(元)", "净利润(元)")
    return {
        key: {
            "季度": value["季度"], "订单数": len(value["_order_ids"]),
            "单均净利润(元)": _money(value["净利润(元)"] / Decimal(len(value["_order_ids"])), "季度单均净利润"),
            "亏损订单数": sum(1 for profit in value["_order_profit"].values() if profit < 0),
            "亏损订单率(%)": format((Decimal(sum(1 for profit in value["_order_profit"].values() if profit < 0)) / Decimal(len(value["_order_ids"])) * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f"),
            "售后订单数": len(value["_after_sales_order_ids"]),
            "售后退款占比(%)": (
                format((value["售后退款(元)"] / value["买家实付基数(元)"] * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")
                if value["买家实付基数(元)"] > 0 else ""
            ),
            **{field: _money(value[field], field) for field in money_fields},
        }
        for key, value in sorted(grouped.items())
    }


def export_monthly_summary_csv(rows: list[dict], path) -> None:
    """Write an aggregate-only monthly report as UTF-8 BOM CSV."""
    fields = (
        "月份", "订单数", "售后订单数", "售后订单率(%)", "买家实付(元)", "售后退款(元)", "售后退款占比(%)",
        "净收入(元)", "成本支出(元)", "售后回收(元)", "净利润(元)", "单均净利润(元)", "净利润率(%)",
    )
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="raise")
    writer.writeheader()
    for month, item in sorted(monthly_summary(rows).items()):
        writer.writerow({field: item[field] if field != "月份" else month for field in fields})
    _atomic_write(Path(path), buffer.getvalue().encode("utf-8-sig"))


def export_quarterly_summary_csv(rows: list[dict], path) -> None:
    """Write an aggregate-only quarterly report as UTF-8 BOM CSV."""
    fields = (
        "季度", "订单数", "售后订单数", "亏损订单数", "亏损订单率(%)", "买家实付(元)", "售后退款(元)", "售后退款占比(%)",
        "净收入(元)", "成本支出(元)", "售后回收(元)", "净利润(元)", "单均净利润(元)",
    )
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="raise")
    writer.writeheader()
    for quarter, item in sorted(quarterly_summary(rows).items()):
        writer.writerow({field: item[field] if field != "季度" else quarter for field in fields})
    _atomic_write(Path(path), buffer.getvalue().encode("utf-8-sig"))

def sku_summary(rows: list[dict]) -> dict:
    grouped = {}
    for row in rows:
        item = normalize_order_row(row)
        calc = calculate_order(item)
        key = item["商品/SKU"]
        bucket = grouped.setdefault(key, {
            "商品/SKU": key,
            "_order_ids": set(),
            "_gross_paid": Decimal("0"),
            "_refund": Decimal("0"),
            "_net_revenue": Decimal("0"),
            "_net_profit": Decimal("0"),
            "_after_sales_order_ids": set(),
        })
        # Multiple detail rows for the same SKU in one order are still one
        # SKU-order relationship, not multiple orders.
        bucket["_order_ids"].add(item["订单编号"])
        bucket["_gross_paid"] += Decimal(calc["买家实付金额(元)"])
        bucket["_refund"] += Decimal(calc["售后退款(元)"])
        bucket["_net_revenue"] += Decimal(calc["订单净收入(元)"])
        bucket["_net_profit"] += Decimal(calc["净利润(元)"])
        if item["订单状态"] in ("售后中", "已退款") or Decimal(item["售后退款(元)"]) > 0:
            bucket["_after_sales_order_ids"].add(item["订单编号"])
    return {
        key: {
            "商品/SKU": value["商品/SKU"],
            "订单数": len(value["_order_ids"]),
            "售后订单数": len(value["_after_sales_order_ids"]),
            "售后退款占比(%)": (
                format((value["_refund"] / value["_gross_paid"] * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")
                if value["_gross_paid"] > 0 else ""
            ),
            "净收入(元)": _money(value["_net_revenue"], "SKU净收入"),
            "净利润(元)": _money(value["_net_profit"], "SKU净利润"),
            "单均净利润(元)": _money(
                value["_net_profit"] / Decimal(len(value["_order_ids"])),
                "SKU单均净利润",
            ),
        }
        for key, value in grouped.items()
    }

def format_sku_summary_lines(rows: list[dict]) -> list[str]:
    """Format a readable, privacy-safe SKU performance summary for the desktop UI."""
    lines = []
    for sku, item in sorted(sku_summary(rows).items()):
        orders = int(item["订单数"])
        after_sales = int(item["售后订单数"])
        after_rate = (
            (Decimal(after_sales) / Decimal(orders) * Decimal("100")).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            if orders else Decimal("0.00")
        )
        revenue = Decimal(item["净收入(元)"])
        profit = Decimal(item["净利润(元)"])
        margin = (
            (profit / revenue * Decimal("100")).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            if revenue != 0 else None
        )
        margin_text = "未计算（净收入为零）" if margin is None else f"{margin}%"
        lines.append(
            f"{sku}｜订单 {orders} 笔｜售后 {after_sales} 笔（{after_rate}%）｜"
            f"退款占实收 {item['售后退款占比(%)'] + '%' if item['售后退款占比(%)'] else '未计算（实收为零）'}｜"
            f"净收入 ¥{item['净收入(元)']}｜净利润 ¥{item['净利润(元)']}｜"
            f"单均净利润 ¥{item['单均净利润(元)']}｜净利率 {margin_text}"
        )
    return lines


def default_data_path():
    base = os.getenv("LOCALAPPDATA") or str(Path.home())
    return Path(base) / "MainlandBusinessTools" / "xianyu_order_profit.json"


def self_test():
    import tempfile

    sample = {
        "记录编号": "XY-TEST-001", "订单编号": "XY-ORDER-001", "成交日期": "2026-11-01",
        "商品/SKU": "测试蓝牙耳机", "买家备注": "", "买家实付金额(元)": "100",
        "商品成本(元)": "40", "包装成本(元)": "2", "发货运费(元)": "5",
        "平台费率(%)": "1", "平台固定费用(元)": "0.5", "实际平台费用(元)": "",
        "推广费用(元)": "3", "售后退款(元)": "10", "售后补偿(元)": "2",
        "退货运费(元)": "1", "售后回收金额(元)": "5", "订单状态": "已完成", "备注": "",
    }
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        store = OrderStore(root / "orders.json")
        store.add(sample)
        assert calculate_order(sample)["净利润(元)"] == "40.50"
        assert break_even_price("50", "1", "0.5") == "51.02"
        assert monthly_summary(store.rows)["2026-11"]["订单数"] == 1
        monthly_csv = root / "monthly-summary.csv"
        export_monthly_summary_csv(store.rows, monthly_csv)
        assert monthly_csv.read_bytes().startswith(bytes([0xEF, 0xBB, 0xBF]))
        assert "2026-11" in monthly_csv.read_text(encoding="utf-8-sig")
        csv_path = root / "orders.csv"
        store.export_csv(csv_path)
        imported = OrderStore(root / "imported.json")
        assert imported.import_csv(csv_path) == 1
        backup = root / "orders-backup.json"
        store.backup(backup)
        restored = OrderStore(root / "restored.json")
        restored.restore(backup)
        assert restored.rows == store.rows
    if __import__("sys").stdout is not None:
        print("SELF_TEST_OK", flush=True)


if __name__ == "__main__":
    self_test()


def export_sku_summary_csv(rows: list[dict], path) -> None:
    """Write a privacy-safe per-SKU aggregate report as UTF-8 BOM CSV."""
    fields = ("商品/SKU", "订单数", "售后订单数", "售后订单率(%)", "售后退款占比(%)", "净收入(元)", "净利润(元)", "单均净利润(元)", "净利润率(%)")
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="raise")
    writer.writeheader()
    # Rank highest-profit SKUs first; use the SKU text as a stable tie-breaker.
    ranked = sorted(
        sku_summary(rows).items(),
        key=lambda pair: (-Decimal(pair[1]["净利润(元)"]), pair[0]),
    )
    for sku, item in ranked:
        writer.writerow({
            "商品/SKU": _safe_csv_text(sku),
            "订单数": item["订单数"],
            "售后订单数": item["售后订单数"],
            "售后订单率(%)": format((Decimal(item["售后订单数"]) / Decimal(item["订单数"]) * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f") if item["订单数"] else "",
            "售后退款占比(%)": item["售后退款占比(%)"],
            "净收入(元)": item["净收入(元)"],
            "净利润(元)": item["净利润(元)"],
            "单均净利润(元)": item["单均净利润(元)"],
            "净利润率(%)": (
                format(
                    (Decimal(item["净利润(元)"]) / Decimal(item["净收入(元)"]) * Decimal("100")).quantize(
                        Decimal("0.01"), rounding=ROUND_HALF_UP
                    ),
                    "f",
                )
                if Decimal(item["净收入(元)"]) != 0 else ""
            ),
        })
    _atomic_write(Path(path), buffer.getvalue().encode("utf-8-sig"))