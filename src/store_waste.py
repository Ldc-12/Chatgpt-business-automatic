"""Offline store waste-loss ledger with cost and gross-profit impact analysis."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import re
import tempfile
import uuid
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

FORMAT = "mainland-store-waste"
VERSION = 1
MAX_RECORDS = 100_000
MAX_CSV_BYTES = 25 * 1024 * 1024
MAX_CSV_ROWS = 50_000
MAX_BACKUP_BYTES = 100 * 1024 * 1024
MAX_QUANTITY = Decimal("999999999.999")
MAX_MONEY = Decimal("999999999999.99")
QUANTITY_UNIT = Decimal("0.001")
CENT = Decimal("0.01")

FIELDS = [
    "记录编号", "报损日期", "门店", "SKU", "商品名称", "分类", "损耗类型",
    "数量", "单位", "单位成本", "可回收金额", "责任人", "处理状态", "备注",
]
REPORT_FIELDS = [
    "记录编号", "报损日期", "门店", "SKU", "商品名称", "分类", "损耗类型",
    "数量", "单位", "单位成本", "损耗成本", "可回收金额", "净损耗金额",
    "责任人", "处理状态", "备注",
]
SUMMARY_FIELDS = [
    "分类", "损耗类型", "记录数", "损耗数量", "损耗成本", "可回收金额",
    "净损耗金额", "待复核记录数",
]
LOSS_TYPES = ("过期报废", "破损", "丢失", "盘亏", "制作损耗", "其他")
STATES = ("待复核", "已确认", "已冲销")
TEXT_FIELDS = set(FIELDS) - {"数量", "单位成本", "可回收金额"}


def canonical(value) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _bounded_text(value, field, maximum, *, required=False):
    text = str(value or "").strip()
    if required and not text:
        raise ValueError(f"{field}不能为空")
    if len(text) > maximum or any(ord(ch) < 32 for ch in text):
        raise ValueError(f"{field}长度或字符不符合要求")
    return text


def _identifier(value, field):
    text = str(value or "").strip()
    if not re.fullmatch(r"[A-Za-z0-9._-]{1,64}", text):
        raise ValueError(f"{field}只能包含 1–64 位字母、数字、点、下划线或连字符")
    return text


def parse_decimal(value, field, *, minimum=Decimal("0"), maximum=MAX_MONEY, places=2):
    text = "" if value is None else str(value).strip()
    text = text.replace(",", "").replace("，", "").replace("￥", "").replace("¥", "").replace("元", "").strip()
    if len(text) > 40:
        raise ValueError(f"{field}超出可接受长度")
    try:
        number = Decimal(text or "0")
    except (InvalidOperation, ValueError):
        raise ValueError(f"{field}必须是有效数字") from None
    if not number.is_finite() or number < minimum or number > maximum:
        raise ValueError(f"{field}必须在 {minimum} 至 {maximum} 之间")
    quantum = QUANTITY_UNIT if places == 3 else CENT
    try:
        return format(number.quantize(quantum, rounding=ROUND_HALF_UP), "f")
    except InvalidOperation:
        raise ValueError(f"{field}精度超出可接受范围") from None


def parse_date(value, field="报损日期", *, today=None):
    try:
        parsed = date.fromisoformat(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError(f"{field}必须使用 YYYY-MM-DD 格式") from None
    if parsed > (today or date.today()):
        raise ValueError(f"{field}不能晚于今天")
    return parsed.isoformat()


def normalize_record(row, *, today=None):
    if not isinstance(row, dict):
        raise ValueError("报损记录必须是对象")
    record_id = str(row.get("记录编号") or ("W" + uuid.uuid4().hex[:20].upper())).strip()
    record_id = _identifier(record_id, "记录编号")
    record_date = parse_date(row.get("报损日期", ""), today=today)
    store = _bounded_text(row.get("门店"), "门店", 80, required=True)
    sku = _identifier(row.get("SKU"), "SKU")
    name = _bounded_text(row.get("商品名称"), "商品名称", 100, required=True)
    category = _bounded_text(row.get("分类"), "分类", 60)
    loss_type = str(row.get("损耗类型") or "").strip()
    if loss_type not in LOSS_TYPES:
        raise ValueError("损耗类型无效")
    quantity = parse_decimal(
        row.get("数量"), "数量", minimum=QUANTITY_UNIT, maximum=MAX_QUANTITY, places=3
    )
    unit = _bounded_text(row.get("单位"), "单位", 20, required=True)
    unit_cost = parse_decimal(row.get("单位成本"), "单位成本", maximum=MAX_MONEY, places=2)
    recoverable = parse_decimal(row.get("可回收金额"), "可回收金额", maximum=MAX_MONEY, places=2)
    gross_cost = (Decimal(quantity) * Decimal(unit_cost)).quantize(CENT, rounding=ROUND_HALF_UP)
    if gross_cost > MAX_MONEY:
        raise ValueError("损耗成本超过金额上限")
    if Decimal(recoverable) > gross_cost:
        raise ValueError("可回收金额不能超过本次损耗成本")
    operator = _bounded_text(row.get("责任人"), "责任人", 40)
    state = str(row.get("处理状态") or "待复核").strip()
    if state not in STATES:
        raise ValueError("处理状态无效")
    note = _bounded_text(row.get("备注"), "备注", 500)
    return {
        "记录编号": record_id,
        "报损日期": record_date,
        "门店": store,
        "SKU": sku,
        "商品名称": name,
        "分类": category,
        "损耗类型": loss_type,
        "数量": quantity,
        "单位": unit,
        "单位成本": unit_cost,
        "可回收金额": recoverable,
        "责任人": operator,
        "处理状态": state,
        "备注": note,
    }


def calculate_record(record):
    row = normalize_record(record)
    gross = (Decimal(row["数量"]) * Decimal(row["单位成本"])).quantize(CENT, rounding=ROUND_HALF_UP)
    recoverable = Decimal(row["可回收金额"])
    net = max(gross - recoverable, Decimal("0.00"))
    return {
        **row,
        "损耗成本": format(gross, ".2f"),
        "净损耗金额": format(net, ".2f"),
    }


def spreadsheet_safe(value):
    text = "" if value is None else str(value)
    if text.startswith("'"):
        return "'" + text
    stripped = text.lstrip(" \t\r\n")
    if text[:1] in ("\t", "\r", "\n") or stripped[:1] in ("=", "+", "-", "@"):
        return "'" + text
    return text


def restore_spreadsheet_text(value):
    if not isinstance(value, str) or not value.startswith("'"):
        return value
    if value.startswith("''"):
        return value[1:]
    original = value[1:]
    stripped = original.lstrip(" \t\r\n")
    if original[:1] in ("\t", "\r", "\n") or stripped[:1] in ("=", "+", "-", "@"):
        return original
    return value


def atomic_write(path, data: bytes):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{target.name}.", suffix=".tmp", dir=str(target.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, target)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def _filter_dates(start_date=None, end_date=None):
    start = date.fromisoformat(str(start_date).strip()) if str(start_date or "").strip() else None
    end = date.fromisoformat(str(end_date).strip()) if str(end_date or "").strip() else None
    if start and end and start > end:
        raise ValueError("统计开始日期不能晚于结束日期")
    return start, end


class WasteStore:
    def __init__(self, path):
        self.path = Path(path)
        self.records = []
        self.read_only = False
        self.load_error = None
        self.load()

    @classmethod
    def open_for_recovery(cls, path):
        try:
            return cls(path)
        except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as exc:
            store = cls.__new__(cls)
            store.path = Path(path)
            store.records = []
            store.read_only = True
            store.load_error = str(exc)
            return store

    def _ensure_writable(self):
        if self.read_only:
            raise ValueError("报损台账无法读取，软件已进入只读恢复模式。请先恢复有效备份；恢复前不会覆盖原始数据。")

    @staticmethod
    def _validate_records(raw_records):
        if not isinstance(raw_records, list) or len(raw_records) > MAX_RECORDS:
            raise ValueError(f"报损记录缺失或超过 {MAX_RECORDS} 条安全上限")
        records = [normalize_record(row) for row in raw_records]
        ids = [row["记录编号"].casefold() for row in records]
        if len(ids) != len(set(ids)):
            raise ValueError("报损记录编号重复（不区分大小写）")
        return records

    @staticmethod
    def _payload(records):
        body = {
            "format": FORMAT,
            "version": VERSION,
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "records": records,
        }
        return {**body, "sha256": hashlib.sha256(canonical(body)).hexdigest()}

    @staticmethod
    def decode(payload):
        required = {"format", "version", "created_at", "records", "sha256"}
        if not isinstance(payload, dict) or set(payload) != required:
            raise ValueError("报损台账文件结构无效")
        if payload.get("format") != FORMAT or type(payload.get("version")) is not int or payload.get("version") != VERSION:
            raise ValueError("报损台账格式或版本不受支持")
        if not isinstance(payload.get("created_at"), str):
            raise ValueError("报损台账创建时间无效")
        body = {key: payload[key] for key in ("format", "version", "created_at", "records")}
        if payload.get("sha256") != hashlib.sha256(canonical(body)).hexdigest():
            raise ValueError("报损台账 SHA256 校验失败")
        return WasteStore._validate_records(body["records"])

    def load(self):
        if not self.path.exists():
            self.records = []
            return
        if self.path.stat().st_size > MAX_BACKUP_BYTES:
            raise ValueError("报损台账超过 100 MiB 安全上限")
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        self.records = self.decode(payload)

    def _commit(self, records, *, allow_recovery=False):
        if self.read_only and not allow_recovery:
            self._ensure_writable()
        snapshot = self._validate_records(records)
        data = canonical(self._payload(snapshot)) + b"\n"
        if len(data) > MAX_BACKUP_BYTES:
            raise ValueError("报损台账超过 100 MiB 安全上限")
        atomic_write(self.path, data)
        self.records = snapshot
        self.read_only = False
        self.load_error = None

    def add(self, row):
        self._ensure_writable()
        record = normalize_record(row)
        if any(item["记录编号"].casefold() == record["记录编号"].casefold() for item in self.records):
            raise ValueError("报损记录编号已存在")
        if len(self.records) >= MAX_RECORDS:
            raise ValueError(f"报损记录不能超过 {MAX_RECORDS} 条")
        self._commit([*self.records, record])
        return record["记录编号"]

    def update(self, record_id, row):
        self._ensure_writable()
        current = next((item for item in self.records if item["记录编号"].casefold() == str(record_id).casefold()), None)
        if current is None:
            raise ValueError("未找到要修改的报损记录")
        record = normalize_record(row)
        if record["记录编号"].casefold() != current["记录编号"].casefold():
            raise ValueError("已有报损记录不能直接修改记录编号")
        updated = [record if item["记录编号"].casefold() == current["记录编号"].casefold() else item for item in self.records]
        self._commit(updated)
        return record["记录编号"]

    def delete(self, record_id):
        self._ensure_writable()
        target = str(record_id or "").strip()
        if not target:
            raise ValueError("记录编号不能为空")
        remaining = [item for item in self.records if item["记录编号"].casefold() != target.casefold()]
        if len(remaining) == len(self.records):
            raise ValueError("未找到要删除的报损记录")
        self._commit(remaining)

    def search(self, keyword=""):
        needle = str(keyword or "").strip().casefold()
        if not needle:
            return list(self.records)
        return [
            row for row in self.records
            if any(needle in str(row[field]).casefold() for field in ("记录编号", "门店", "SKU", "商品名称", "分类", "损耗类型", "责任人", "备注"))
        ]

    def report_rows(self, start_date=None, end_date=None, keyword=""):
        start, end = _filter_dates(start_date, end_date)
        needle = str(keyword or "").strip().casefold()
        rows = []
        for record in self.records:
            day = date.fromisoformat(record["报损日期"])
            if start and day < start or end and day > end:
                continue
            if needle and not any(
                needle in str(record[field]).casefold()
                for field in ("记录编号", "门店", "SKU", "商品名称", "分类", "损耗类型", "责任人", "备注")
            ):
                continue
            rows.append(calculate_record(record))
        return sorted(rows, key=lambda item: (item["报损日期"], item["记录编号"]), reverse=True)

    def summary(self, start_date=None, end_date=None):
        rows = self.report_rows(start_date, end_date)
        totals = {
            "记录数": len(rows),
            "待复核记录数": sum(row["处理状态"] == "待复核" for row in rows),
            "已确认记录数": sum(row["处理状态"] == "已确认" for row in rows),
            "已冲销记录数": sum(row["处理状态"] == "已冲销" for row in rows),
            "损耗数量": "0.000",
            "损耗成本": "0.00",
            "可回收金额": "0.00",
            "净损耗金额": "0.00",
        }
        quantity = sum((Decimal(row["数量"]) for row in rows), Decimal("0"))
        gross = sum((Decimal(row["损耗成本"]) for row in rows), Decimal("0.00"))
        recoverable = sum((Decimal(row["可回收金额"]) for row in rows), Decimal("0.00"))
        net = sum((Decimal(row["净损耗金额"]) for row in rows), Decimal("0.00"))
        totals.update({
            "损耗数量": format(quantity.quantize(QUANTITY_UNIT, rounding=ROUND_HALF_UP), ".3f"),
            "损耗成本": format(gross, ".2f"),
            "可回收金额": format(recoverable, ".2f"),
            "净损耗金额": format(net, ".2f"),
        })
        return totals

    def summary_rows(self, start_date=None, end_date=None):
        groups = {}
        for row in self.report_rows(start_date, end_date):
            key = (row["分类"] or "未分类", row["损耗类型"])
            item = groups.setdefault(key, {
                "分类": key[0],
                "损耗类型": key[1],
                "记录数": 0,
                "损耗数量": Decimal("0"),
                "损耗成本": Decimal("0.00"),
                "可回收金额": Decimal("0.00"),
                "净损耗金额": Decimal("0.00"),
                "待复核记录数": 0,
            })
            item["记录数"] += 1
            item["损耗数量"] += Decimal(row["数量"])
            item["损耗成本"] += Decimal(row["损耗成本"])
            item["可回收金额"] += Decimal(row["可回收金额"])
            item["净损耗金额"] += Decimal(row["净损耗金额"])
            item["待复核记录数"] += row["处理状态"] == "待复核"
        output = []
        for item in groups.values():
            output.append({
                **item,
                "损耗数量": format(item["损耗数量"].quantize(QUANTITY_UNIT, rounding=ROUND_HALF_UP), ".3f"),
                "损耗成本": format(item["损耗成本"], ".2f"),
                "可回收金额": format(item["可回收金额"], ".2f"),
                "净损耗金额": format(item["净损耗金额"], ".2f"),
            })
        return sorted(output, key=lambda item: (Decimal(item["净损耗金额"]), item["分类"], item["损耗类型"]), reverse=True)

    def _read_csv(self, path):
        source = Path(path)
        if not source.is_file():
            raise FileNotFoundError(source)
        if source.stat().st_size > MAX_CSV_BYTES:
            raise ValueError("CSV 文件超过 25 MiB 安全上限")
        with source.open("rb") as handle:
            raw = handle.read(MAX_CSV_BYTES + 1)
        if len(raw) > MAX_CSV_BYTES:
            raise ValueError("CSV 文件超过 25 MiB 安全上限")
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            try:
                text = raw.decode("gb18030")
            except UnicodeDecodeError:
                raise ValueError("CSV 编码不受支持，请另存为 UTF-8 或 GB18030") from None
        reader = csv.DictReader(io.StringIO(text, newline=""))
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)):
            raise ValueError("CSV 表头存在重复列")
        if headers != FIELDS:
            raise ValueError("CSV 表头不匹配，请使用本软件导出的模板")
        incoming = []
        for line, raw_row in enumerate(reader, start=2):
            if raw_row is None or all(value is None or str(value).strip() == "" for value in raw_row.values()):
                continue
            if None in raw_row or any(raw_row.get(field) is None for field in FIELDS):
                raise ValueError(f"第 {line} 行：列数与表头不一致")
            row = dict(raw_row)
            for field in TEXT_FIELDS:
                row[field] = restore_spreadsheet_text(row[field])
            try:
                incoming.append(normalize_record(row))
            except ValueError as exc:
                raise ValueError(f"第 {line} 行：{exc}") from exc
            if len(incoming) > MAX_CSV_ROWS:
                raise ValueError(f"CSV 超过 {MAX_CSV_ROWS} 条记录限制")
        return incoming

    def import_csv(self, path):
        self._ensure_writable()
        incoming = self._read_csv(path)
        incoming_ids = [row["记录编号"].casefold() for row in incoming]
        if len(incoming_ids) != len(set(incoming_ids)):
            raise ValueError("CSV 内含重复记录编号，未导入任何数据")
        existing = {row["记录编号"].casefold() for row in self.records}
        duplicates = existing.intersection(incoming_ids)
        if duplicates:
            raise ValueError("导入包含已存在记录编号，未导入任何数据：" + "、".join(sorted(duplicates)))
        if len(self.records) + len(incoming) > MAX_RECORDS:
            raise ValueError(f"导入后记录将超过 {MAX_RECORDS} 条限制")
        self._commit([*self.records, *incoming])
        return len(incoming)

    @staticmethod
    def _csv_bytes(fields, rows, *, text_fields):
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({
                field: spreadsheet_safe(row.get(field, "")) if field in text_fields else row.get(field, "")
                for field in fields
            })
        return output.getvalue().encode("utf-8-sig")

    def export_csv(self, path):
        self._ensure_writable()
        data = self._csv_bytes(FIELDS, self.records, text_fields=TEXT_FIELDS)
        atomic_write(path, data)

    def export_report_csv(self, path, start_date=None, end_date=None):
        self._ensure_writable()
        rows = self.report_rows(start_date, end_date)
        data = self._csv_bytes(REPORT_FIELDS, rows, text_fields=TEXT_FIELDS)
        atomic_write(path, data)
        return len(rows)

    def export_summary_csv(self, path, start_date=None, end_date=None):
        self._ensure_writable()
        rows = self.summary_rows(start_date, end_date)
        data = self._csv_bytes(SUMMARY_FIELDS, rows, text_fields={"分类", "损耗类型"})
        atomic_write(path, data)
        return len(rows)

    def backup(self, path):
        self._ensure_writable()
        data = canonical(self._payload(self.records)) + b"\n"
        if len(data) > MAX_BACKUP_BYTES:
            raise ValueError("备份文件超过 100 MiB 安全上限")
        atomic_write(path, data)

    def restore(self, path):
        source = Path(path)
        if source.stat().st_size > MAX_BACKUP_BYTES:
            raise ValueError("备份文件超过 100 MiB 安全上限")
        try:
            payload = json.loads(source.read_text(encoding="utf-8"))
            records = self.decode(payload)
        except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
            raise ValueError(f"备份文件无效，当前数据未修改：{exc}") from exc
        self._commit(records, allow_recovery=True)


def self_test():
    import tempfile
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        store = WasteStore(root / "waste.json")
        store.add({
            "记录编号": "W-SELFTEST",
            "报损日期": date.today().isoformat(),
            "门店": "测试门店",
            "SKU": "SKU-001",
            "商品名称": "测试商品",
            "分类": "食品",
            "损耗类型": "过期报废",
            "数量": "2",
            "单位": "件",
            "单位成本": "3.50",
            "可回收金额": "1.00",
            "责任人": "测试",
            "处理状态": "待复核",
            "备注": "",
        })
        assert store.summary()["净损耗金额"] == "6.00"
        store.export_csv(root / "records.csv")
        store.backup(root / "backup.json")
        restored = WasteStore(root / "restored.json")
        assert restored.import_csv(root / "records.csv") == 1
        restored.restore(root / "backup.json")
        assert len(restored.records) == 1
        assert restored.summary()["损耗成本"] == "7.00"
    return True
