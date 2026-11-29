"""Offline Xianyu second-hand device warranty and serial fingerprint ledger.

Raw serial numbers are hashed on input and are never persisted or exported.
"""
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

FORMAT = "mainland-xianyu-device-warranty"
VERSION = 1
MAX_RECORDS = 100_000
MAX_CSV_BYTES = 20 * 1024 * 1024
MAX_CSV_ROWS = 30_000
MAX_BACKUP_BYTES = 100 * 1024 * 1024
MAX_MONEY = Decimal("999999999999.99")
CENT = Decimal("0.01")
DEVICE_TYPES = ("手机", "平板", "笔记本电脑", "相机", "游戏主机", "智能手表", "耳机/音频", "其他")
STATES = ("在库", "已上架", "已售出", "已退货", "已报废")
FIELDS = [
    "记录编号", "采购日期", "品牌", "型号", "设备类别", "采购来源", "采购成本",
    "序列号", "质保开始日", "质保结束日", "质保渠道", "凭证路径",
    "闲鱼商品编号", "销售日期", "订单编号", "设备状态", "备注",
]
EXPORT_FIELDS = FIELDS + ["序列号指纹", "序列号后四位"]
REPORT_FIELDS = EXPORT_FIELDS + ["质保状态", "剩余质保天数"]
TEXT_FIELDS = set(EXPORT_FIELDS) - {"采购成本"}


def canonical(value) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _text(value, field, maximum, *, required=False):
    result = str(value or "").strip()
    if required and not result:
        raise ValueError(f"{field}不能为空")
    if len(result) > maximum or any(ord(ch) < 32 for ch in result):
        raise ValueError(f"{field}长度或字符不符合要求")
    return result


def _identifier(value, field, *, required=False):
    result = str(value or "").strip()
    if not result and not required:
        return ""
    if not re.fullmatch(r"[A-Za-z0-9._-]{1,64}", result):
        raise ValueError(f"{field}只能包含 1–64 位字母、数字、点、下划线或连字符")
    return result


def _money(value, field):
    text = str(value or "0").strip().replace(",", "").replace("，", "").replace("￥", "").replace("¥", "").replace("元", "").strip()
    if len(text) > 40:
        raise ValueError(f"{field}超出可接受长度")
    try:
        number = Decimal(text or "0")
    except (InvalidOperation, ValueError):
        raise ValueError(f"{field}必须是有效数字") from None
    if not number.is_finite() or number < 0 or number > MAX_MONEY:
        raise ValueError(f"{field}必须在 0 至 {MAX_MONEY} 之间")
    try:
        return format(number.quantize(CENT, rounding=ROUND_HALF_UP), ".2f")
    except InvalidOperation:
        raise ValueError(f"{field}精度超出可接受范围") from None


def _date(value, field, *, allow_future=False, today=None):
    text = str(value or "").strip()
    if not text:
        return ""
    try:
        parsed = date.fromisoformat(text)
    except ValueError:
        raise ValueError(f"{field}必须使用 YYYY-MM-DD 格式") from None
    if not allow_future and parsed > (today or date.today()):
        raise ValueError(f"{field}不能晚于今天")
    return parsed.isoformat()


def serial_digest(value):
    raw = str(value or "")
    normalized = re.sub(r"\s+", "", raw).upper()
    if not normalized:
        return "", ""
    if len(normalized) < 4 or len(normalized) > 128 or not re.fullmatch(r"[A-Z0-9._/-]+", normalized):
        raise ValueError("序列号长度或字符不符合要求（4–128 位字母、数字及 . _ / -）")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest(), normalized[-4:]


def normalize_record(row, *, today=None):
    if not isinstance(row, dict):
        raise ValueError("设备记录必须是对象")
    record_id = _identifier(row.get("记录编号") or ("D" + uuid.uuid4().hex[:20].upper()), "记录编号", required=True)
    purchase_date = _date(row.get("采购日期"), "采购日期", today=today)
    if not purchase_date:
        raise ValueError("采购日期不能为空")
    brand = _text(row.get("品牌"), "品牌", 60, required=True)
    model = _text(row.get("型号"), "型号", 100, required=True)
    device_type = str(row.get("设备类别") or "").strip()
    if device_type not in DEVICE_TYPES:
        raise ValueError("设备类别无效")
    source = _text(row.get("采购来源"), "采购来源", 100, required=True)
    cost = _money(row.get("采购成本"), "采购成本")
    serial = str(row.get("序列号") or "").strip()
    computed_fingerprint, computed_suffix = serial_digest(serial)
    fingerprint = str(row.get("序列号指纹") or "").strip().lower()
    suffix = str(row.get("序列号后四位") or "").strip().upper()
    if computed_fingerprint:
        if fingerprint and fingerprint != computed_fingerprint:
            raise ValueError("序列号与提供的指纹不匹配")
        if suffix and suffix != computed_suffix:
            raise ValueError("序列号与后四位不匹配")
        fingerprint, suffix = computed_fingerprint, computed_suffix
    elif fingerprint:
        if not re.fullmatch(r"[0-9a-f]{64}", fingerprint):
            raise ValueError("序列号指纹必须是 64 位 SHA256 十六进制值")
        if not re.fullmatch(r"[A-Z0-9._/-]{4}", suffix):
            raise ValueError("已脱敏序列号必须提供 4 位后缀")
    elif suffix:
        raise ValueError("缺少序列号指纹，不能单独填写后四位")

    warranty_start = _date(row.get("质保开始日"), "质保开始日", allow_future=True, today=today)
    warranty_end = _date(row.get("质保结束日"), "质保结束日", allow_future=True, today=today)
    if bool(warranty_start) != bool(warranty_end):
        raise ValueError("质保开始日和结束日必须同时填写或同时留空")
    if warranty_start and date.fromisoformat(warranty_end) < date.fromisoformat(warranty_start):
        raise ValueError("质保结束日不能早于开始日")
    warranty_channel = _text(row.get("质保渠道"), "质保渠道", 100)
    receipt_path = _text(row.get("凭证路径"), "凭证路径", 240)
    listing_id = _identifier(row.get("闲鱼商品编号"), "闲鱼商品编号")
    sale_date = _date(row.get("销售日期"), "销售日期", today=today)
    if sale_date and date.fromisoformat(sale_date) < date.fromisoformat(purchase_date):
        raise ValueError("销售日期不能早于采购日期")
    order_id = _identifier(row.get("订单编号"), "订单编号")
    state = str(row.get("设备状态") or "在库").strip()
    if state not in STATES:
        raise ValueError("设备状态无效")
    if state == "已售出" and not sale_date:
        raise ValueError("已售出设备必须填写销售日期")
    note = _text(row.get("备注"), "备注", 500)
    return {
        "记录编号": record_id,
        "采购日期": purchase_date,
        "品牌": brand,
        "型号": model,
        "设备类别": device_type,
        "采购来源": source,
        "采购成本": cost,
        "序列号指纹": fingerprint,
        "序列号后四位": suffix,
        "质保开始日": warranty_start,
        "质保结束日": warranty_end,
        "质保渠道": warranty_channel,
        "凭证路径": receipt_path,
        "闲鱼商品编号": listing_id,
        "销售日期": sale_date,
        "订单编号": order_id,
        "设备状态": state,
        "备注": note,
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


def warranty_state(record, *, today=None):
    current = today or date.today()
    start_text, end_text = record.get("质保开始日", ""), record.get("质保结束日", "")
    if not start_text or not end_text:
        return "未登记"
    start, end = date.fromisoformat(start_text), date.fromisoformat(end_text)
    if current < start:
        return "未开始"
    if current > end:
        return "已过保"
    if (end - current).days <= 30:
        return "30天内到期"
    return "有效"


def days_to_warranty_end(record, *, today=None):
    if not record.get("质保结束日"):
        return None
    return (date.fromisoformat(record["质保结束日"]) - (today or date.today())).days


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


class DeviceWarrantyStore:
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
            raise ValueError("设备台账无法读取，软件已进入只读恢复模式。请先恢复有效备份；恢复前不会覆盖原始数据。")

    @staticmethod
    def _validate_records(raw_records):
        if not isinstance(raw_records, list) or len(raw_records) > MAX_RECORDS:
            raise ValueError(f"设备记录缺失或超过 {MAX_RECORDS} 条安全上限")
        records = [normalize_record(row) for row in raw_records]
        ids = [row["记录编号"].casefold() for row in records]
        if len(ids) != len(set(ids)):
            raise ValueError("设备记录编号重复（不区分大小写）")
        fingerprints = [row["序列号指纹"] for row in records if row["序列号指纹"]]
        if len(fingerprints) != len(set(fingerprints)):
            raise ValueError("同一序列号指纹已登记，疑似重复设备")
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
        if not isinstance(payload, dict) or payload.get("format") != FORMAT or payload.get("version") != VERSION:
            raise ValueError("备份格式或版本不受支持")
        digest = payload.get("sha256")
        body = {key: payload[key] for key in ("format", "version", "created_at", "records") if key in payload}
        if not isinstance(digest, str) or hashlib.sha256(canonical(body)).hexdigest() != digest:
            raise ValueError("备份 SHA256 校验失败")
        return DeviceWarrantyStore._validate_records(payload.get("records"))

    def load(self):
        if not self.path.exists():
            self._commit([], allow_recovery=True)
            return
        if self.path.stat().st_size > MAX_BACKUP_BYTES:
            raise ValueError("设备台账超过 100 MiB 安全上限")
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        self.records = self.decode(payload)

    def _commit(self, records, *, allow_recovery=False):
        if self.read_only and not allow_recovery:
            self._ensure_writable()
        validated = self._validate_records(records)
        data = canonical(self._payload(validated)) + b"\n"
        if len(data) > MAX_BACKUP_BYTES:
            raise ValueError("设备台账超过 100 MiB 安全上限")
        atomic_write(self.path, data)
        self.records = validated
        self.read_only = False
        self.load_error = None

    def add(self, values):
        self._ensure_writable()
        row = normalize_record(values)
        if any(item["记录编号"].casefold() == row["记录编号"].casefold() for item in self.records):
            raise ValueError("记录编号已存在")
        fingerprint = row["序列号指纹"]
        if fingerprint and any(item["序列号指纹"] == fingerprint for item in self.records):
            raise ValueError("同一序列号已登记，疑似重复设备")
        self._commit([*self.records, row])
        return row

    def update(self, record_id, values):
        self._ensure_writable()
        target = str(record_id).casefold()
        current = next((item for item in self.records if item["记录编号"].casefold() == target), None)
        if current is None:
            raise ValueError("未找到设备记录")
        merged = dict(current)
        merged.update(values)
        if str(values.get("序列号") or "").strip():
            if "序列号指纹" not in values:
                merged.pop("序列号指纹", None)
                merged.pop("序列号后四位", None)
        elif not values.get("序列号指纹"):
            merged["序列号指纹"] = current["序列号指纹"]
            merged["序列号后四位"] = current["序列号后四位"]
        row = normalize_record(merged)
        for item in self.records:
            if item["记录编号"].casefold() != target and row["序列号指纹"] and item["序列号指纹"] == row["序列号指纹"]:
                raise ValueError("同一序列号已登记，疑似重复设备")
        self._commit([row if item["记录编号"].casefold() == target else item for item in self.records])
        return row

    def delete(self, record_id):
        self._ensure_writable()
        target = str(record_id).casefold()
        if not any(item["记录编号"].casefold() == target for item in self.records):
            raise ValueError("未找到设备记录")
        self._commit([item for item in self.records if item["记录编号"].casefold() != target])

    def search(self, keyword=""):
        needle = str(keyword or "").strip().casefold()
        if not needle:
            return list(self.records)
        fields = ("记录编号", "品牌", "型号", "设备类别", "采购来源", "序列号指纹", "序列号后四位", "质保渠道", "闲鱼商品编号", "订单编号", "设备状态", "备注")
        return [row for row in self.records if any(needle in str(row[field]).casefold() for field in fields)]

    def report_rows(self, keyword="", state=None, warranty=None, *, today=None):
        rows = []
        for record in self.search(keyword):
            if state and record["设备状态"] != state:
                continue
            warranty_label = warranty_state(record, today=today)
            if warranty and warranty_label != warranty:
                continue
            rows.append({
                **record,
                "质保状态": warranty_label,
                "剩余质保天数": days_to_warranty_end(record, today=today),
            })
        return sorted(rows, key=lambda row: (row["质保结束日"] or "9999-12-31", row["采购日期"], row["记录编号"]))

    def summary(self, *, today=None):
        rows = self.report_rows(today=today)
        by_warranty = {key: 0 for key in ("有效", "30天内到期", "已过保", "未开始", "未登记")}
        by_state = {key: 0 for key in STATES}
        for row in rows:
            by_warranty[row["质保状态"]] += 1
            by_state[row["设备状态"]] += 1
        return {
            "记录数": len(rows),
            "采购总成本": format(sum((Decimal(row["采购成本"]) for row in rows), Decimal("0.00")), ".2f"),
            "30天内到期": by_warranty["30天内到期"],
            "已过保": by_warranty["已过保"],
            "有效质保": by_warranty["有效"],
            "设备状态": by_state,
            "质保状态": by_warranty,
        }

    def _read_csv(self, path):
        source = Path(path)
        if not source.is_file():
            raise FileNotFoundError(source)
        if source.stat().st_size > MAX_CSV_BYTES:
            raise ValueError("CSV 文件超过 20 MiB 安全上限")
        with source.open("rb") as handle:
            raw = handle.read(MAX_CSV_BYTES + 1)
        if len(raw) > MAX_CSV_BYTES:
            raise ValueError("CSV 文件超过 20 MiB 安全上限")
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
        if headers != EXPORT_FIELDS:
            raise ValueError("CSV 表头不匹配，请使用本软件导出的模板")
        incoming = []
        for line, raw_row in enumerate(reader, start=2):
            if raw_row is None or all(value is None or str(value).strip() == "" for value in raw_row.values()):
                continue
            if None in raw_row or any(raw_row.get(field) is None for field in EXPORT_FIELDS):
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
        ids = [row["记录编号"].casefold() for row in incoming]
        if len(ids) != len(set(ids)):
            raise ValueError("CSV 内含重复记录编号，未导入任何数据")
        fingerprints = [row["序列号指纹"] for row in incoming if row["序列号指纹"]]
        if len(fingerprints) != len(set(fingerprints)):
            raise ValueError("CSV 内含重复序列号指纹，未导入任何数据")
        existing_ids = {row["记录编号"].casefold() for row in self.records}
        existing_fingerprints = {row["序列号指纹"] for row in self.records if row["序列号指纹"]}
        if existing_ids.intersection(ids):
            raise ValueError("导入包含已存在记录编号，未导入任何数据")
        if existing_fingerprints.intersection(fingerprints):
            raise ValueError("导入包含已登记序列号，未导入任何数据")
        if len(self.records) + len(incoming) > MAX_RECORDS:
            raise ValueError(f"导入后设备记录将超过 {MAX_RECORDS} 条限制")
        self._commit([*self.records, *incoming])
        return len(incoming)

    def export_csv(self, path):
        self._ensure_writable()
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=EXPORT_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for record in self.records:
            row = {**record, "序列号": ""}
            writer.writerow({
                field: spreadsheet_safe(row.get(field, "")) if field in TEXT_FIELDS else row.get(field, "")
                for field in EXPORT_FIELDS
            })
        atomic_write(path, output.getvalue().encode("utf-8-sig"))

    def export_report_csv(self, path, keyword="", state=None, warranty=None, *, today=None):
        """Export only the current filtered report, including derived warranty fields."""
        self._ensure_writable()
        rows = self.report_rows(keyword, state, warranty, today=today)
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=REPORT_FIELDS, extrasaction="ignore")
        writer.writeheader()
        text_fields = TEXT_FIELDS | {"质保状态"}
        for report in rows:
            row = {**report, "序列号": ""}
            writer.writerow({
                field: spreadsheet_safe(row.get(field, "")) if field in text_fields else row.get(field, "")
                for field in REPORT_FIELDS
            })
        atomic_write(path, output.getvalue().encode("utf-8-sig"))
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
        store = DeviceWarrantyStore(root / "devices.json")
        store.add({
            "记录编号": "D-SELFTEST",
            "采购日期": date.today().isoformat(),
            "品牌": "测试品牌",
            "型号": "测试型号",
            "设备类别": "手机",
            "采购来源": "测试供应商",
            "采购成本": "1200",
            "序列号": "SN-SELF-2026-0001",
            "质保开始日": date.today().isoformat(),
            "质保结束日": date.today().isoformat(),
            "设备状态": "在库",
        })
        assert store.summary()["记录数"] == 1
        csv_path = root / "devices.csv"
        store.export_csv(csv_path)
        assert b"SN-SELF-2026-0001" not in csv_path.read_bytes()
        backup = root / "backup.json"
        store.backup(backup)
        restored = DeviceWarrantyStore(root / "restored.json")
        assert restored.import_csv(csv_path) == 1
        restored.restore(backup)
        assert restored.records[0]["序列号后四位"] == "0001"
        if __import__("sys").stdout is not None:
            print("SELF_TEST_OK", flush=True)
