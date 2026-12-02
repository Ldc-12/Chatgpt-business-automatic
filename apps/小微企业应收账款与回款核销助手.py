"""Offline accounts-receivable ledger with partial-payment allocation and aging reports."""
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import uuid
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.license import require_license

PRODUCT = "小微企业应收账款与回款核销助手"
FORMAT = "mainland-small-business-ar"
VERSION = 1
MAX_ROWS = 50000
MAX_CSV_BYTES = 20 * 1024 * 1024
MAX_BACKUP_BYTES = 100 * 1024 * 1024
CENT = Decimal("0.01")
MAX_AMOUNT = Decimal("999999999999.99")
INVOICE_FIELDS = ["单据编号", "客户编号", "客户名称", "发票号", "开票日期", "到期日期", "金额", "业务编号", "备注"]
RECEIPT_FIELDS = ["回款编号", "单据编号", "回款日期", "金额", "收款方式", "银行流水号", "备注"]
AGING_FIELDS = ["单据编号", "客户编号", "客户名称", "发票号", "开票日期", "到期日期", "应收金额", "已回款金额", "未回款金额", "逾期天数", "账龄区间"]
CUSTOMER_SUMMARY_FIELDS = ["客户编号", "客户名称", "名称核对", "单据数", "未结清单据数", "应收金额", "已回款金额", "未回款金额", "逾期未回款金额", "最早未结清到期日", "最近开票日", "未到期未回款金额", "今日到期未回款金额", "逾期1-30天未回款金额", "逾期31-60天未回款金额", "逾期61-90天未回款金额", "逾期90天以上未回款金额"]
FOLLOWUP_FIELDS = ["跟进级别", "建议跟进动作", "客户编号", "客户名称", "单据编号", "发票号", "业务编号", "开票日期", "到期日期", "逾期天数", "账龄区间", "应收金额", "已回款金额", "未回款金额"]
AGING_FILTERS = ["全部", "未到期", "今日到期", "逾期", "逾期1-30天", "逾期31-60天", "逾期61-90天", "逾期90天以上", "已结清"]


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def decimal_value(value, field):
    text = "" if value is None else str(value).strip().replace(",", "").replace("，", "").replace("￥", "").replace("¥", "").replace(" ", "")
    if len(text) > 32:
        raise ValueError(f"{field}超出可接受长度")
    try:
        number = Decimal(text or "0")
    except (InvalidOperation, ValueError):
        raise ValueError(f"{field}必须是有效数字") from None
    if not number.is_finite() or number <= 0 or number > MAX_AMOUNT:
        raise ValueError(f"{field}必须大于 0 且不超过 999999999999.99")
    try:
        rounded = number.quantize(CENT, rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ValueError(f"{field}精度超出可接受范围") from None
    if rounded <= 0:
        raise ValueError(f"{field}四舍五入到分后必须大于 0")
    return format(rounded, "f")


def csv_safe(value):
    text = "" if value is None else str(value)
    # Escape every original leading apostrophe first, so the formula guard
    # remains reversible even when user data itself begins with an apostrophe.
    if text.startswith("'"):
        return "'" + text
    if text.lstrip(" \t\r\n").startswith(("=", "+", "-", "@")):
        return "'" + text
    return text


def csv_restore(value):
    text = "" if value is None else str(value)
    # Doubled apostrophes encode literal leading apostrophes; a single
    # apostrophe before a formula marker is the legacy safety prefix.
    if text.startswith("''"):
        return text[1:]
    if text.startswith("'") and text[1:].lstrip(" \t\r\n").startswith(("=", "+", "-", "@")):
        return text[1:]
    return text


def parse_date(value, field):
    text = str(value or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        raise ValueError(f"{field}必须使用 YYYY-MM-DD 格式")
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        raise ValueError(f"{field}必须使用有效的 YYYY-MM-DD 日期") from None


def read_csv_rows(path, fields, label):
    target = Path(path)
    try:
        size = target.stat().st_size
    except OSError as exc:
        raise ValueError(f"无法读取{label}：{exc}") from None
    if size > MAX_CSV_BYTES:
        raise ValueError(f"{label} CSV 超过 20 MiB 安全上限")
    # Re-check the actual read length as well as stat size to close a
    # file-growth race between the initial size check and the read.
    with target.open("rb") as handle:
        raw = handle.read(MAX_CSV_BYTES + 1)
    if len(raw) > MAX_CSV_BYTES:
        raise ValueError(f"{label} CSV 超过 20 MiB 安全上限")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = raw.decode("gb18030")
        except UnicodeDecodeError:
            raise ValueError(f"{label} CSV 编码无法识别，请另存为 UTF-8 或 GB18030") from None
    reader = csv.DictReader(io.StringIO(text, newline=""))
    headers = reader.fieldnames or []
    if len(headers) != len(set(headers)):
        raise ValueError(f"{label} CSV 存在重复列名")
    missing = [field for field in fields if field not in headers]
    if missing:
        raise ValueError(f"{label} CSV 缺少字段：" + "、".join(missing))
    rows = []
    for row in reader:
        if None in row:
            raise ValueError(f"{label} CSV 存在多余列")
        if not any(str(value or "").strip() for value in row.values()):
            continue
        if len(rows) >= MAX_ROWS:
            raise ValueError(f"{label} CSV 超过 {MAX_ROWS} 行安全上限")
        rows.append({field: csv_restore(row.get(field, "")) for field in fields})
    if not rows:
        raise ValueError(f"{label} CSV 没有数据")
    return rows


def write_csv(path, fields, rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        writer.writerow({field: csv_safe(row.get(field, "")) for field in fields})
    # Build the complete UTF-8-BOM CSV before replacing the destination. A
    # failed export therefore leaves an existing report intact.
    atomic_write(path, ("\ufeff" + buffer.getvalue()).encode("utf-8"))


def atomic_write(path, data):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=str(target.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, target)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def _identifier(value, field, generate=False):
    text = str(value or "").strip()
    if not text and generate:
        text = uuid.uuid4().hex.upper()
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", text):
        raise ValueError(f"{field}只能包含 1–64 位字母、数字、下划线或连字符")
    return text


def normalize_invoice(row, *, generate_id=False):
    if not isinstance(row, dict):
        raise ValueError("应收单据必须是对象")
    invoice_id = _identifier(row.get("单据编号"), "单据编号", generate=generate_id)
    customer_code = str(row.get("客户编号", "") or "").strip()
    customer_name = str(row.get("客户名称", "") or "").strip()
    invoice_no = str(row.get("发票号", "") or "").strip()
    invoice_date = parse_date(row.get("开票日期"), "开票日期")
    due_date = parse_date(row.get("到期日期"), "到期日期")
    if due_date < invoice_date:
        raise ValueError("到期日期不能早于开票日期")
    if not customer_code or len(customer_code) > 40:
        raise ValueError("客户编号不能为空且不能超过 40 个字符")
    if not customer_name or len(customer_name) > 100:
        raise ValueError("客户名称不能为空且不能超过 100 个字符")
    if not invoice_no or len(invoice_no) > 100:
        raise ValueError("发票号/应收单号不能为空且不能超过 100 个字符")
    business_no = str(row.get("业务编号", "") or "").strip()
    note = str(row.get("备注", "") or "").strip()
    if len(business_no) > 100 or len(note) > 2000:
        raise ValueError("业务编号最多 100 个字符，备注最多 2000 个字符")
    return {
        "单据编号": invoice_id,
        "客户编号": customer_code,
        "客户名称": customer_name,
        "发票号": invoice_no,
        "开票日期": invoice_date.isoformat(),
        "到期日期": due_date.isoformat(),
        "金额": decimal_value(row.get("金额", ""), "应收金额"),
        "业务编号": business_no,
        "备注": note,
    }


def normalize_receipt(row, invoices_by_id, *, generate_id=False):
    if not isinstance(row, dict):
        raise ValueError("回款记录必须是对象")
    receipt_id = _identifier(row.get("回款编号"), "回款编号", generate=generate_id)
    invoice_id = str(row.get("单据编号", "") or "").strip()
    invoice = invoices_by_id.get(invoice_id)
    if invoice is None:
        raise ValueError("回款记录关联的应收单据不存在")
    receipt_date = parse_date(row.get("回款日期"), "回款日期")
    if receipt_date < dt.date.fromisoformat(invoice["开票日期"]):
        raise ValueError("回款日期不能早于开票日期")
    method = str(row.get("收款方式", "") or "其他").strip()
    reference = str(row.get("银行流水号", "") or "").strip()
    note = str(row.get("备注", "") or "").strip()
    if len(method) > 50 or len(reference) > 100 or len(note) > 1000:
        raise ValueError("收款方式最多 50 个字符，流水号最多 100 个字符，备注最多 1000 个字符")
    return {
        "回款编号": receipt_id,
        "单据编号": invoice_id,
        "回款日期": receipt_date.isoformat(),
        "金额": decimal_value(row.get("金额", ""), "回款金额"),
        "收款方式": method,
        "银行流水号": reference,
        "备注": note,
    }


def invoice_key(row):
    return row["客户编号"], row["发票号"]


def aging_bucket(days_overdue, *, due_today=False):
    if days_overdue <= 0:
        return "今日到期" if due_today else "未到期"
    if days_overdue <= 30:
        return "逾期1-30天"
    if days_overdue <= 60:
        return "逾期31-60天"
    if days_overdue <= 90:
        return "逾期61-90天"
    return "逾期90天以上"

def matches_aging_filter(row, selected_filter):
    """Match one exact aging bucket or the aggregate overdue view."""
    if selected_filter == "全部":
        return True
    if selected_filter == "逾期":
        return int(row["逾期天数"]) > 0
    return row["账龄区间"] == selected_filter


def follow_up_guidance(row):
    """Return a transparent, non-legal collection reminder for one open invoice."""
    bucket = str(row.get("账龄区间", ""))
    plans = {
        "未到期": ("提醒", "到期前核对付款安排"),
        "今日到期": ("当日跟进", "核对是否到账并提醒客户"),
        "逾期1-30天": ("常规", "首次跟进，确认预计付款日期"),
        "逾期31-60天": ("重点", "再次跟进，记录付款计划与未付原因"),
        "逾期61-90天": ("高优先级", "重点跟进，复核合同、交付与争议凭证"),
        "逾期90天以上": ("升级复核", "升级负责人复核，评估后续处理路径"),
        "已结清": ("无需跟进", "已结清，无需催收"),
    }
    return plans.get(bucket, ("待核对", "先核对账龄数据与应收单据"))


class ReceivableStore:
    def __init__(self, path):
        self.path = Path(path)
        self.invoices = []
        self.receipts = []
        self.load()

    @staticmethod
    def _payload(invoices, receipts):
        body = {"格式": FORMAT, "版本": VERSION, "应收单据": invoices, "回款记录": receipts}
        return {**body, "SHA256": hashlib.sha256(canonical(body)).hexdigest()}

    @staticmethod
    def _validate(invoices, receipts):
        if not isinstance(invoices, list) or not isinstance(receipts, list):
            raise ValueError("应收单据和回款记录必须是数组")
        if len(invoices) > MAX_ROWS:
            raise ValueError(f"应收单据超过 {MAX_ROWS} 条安全上限")
        normalized_invoices = [normalize_invoice(row) for row in invoices]
        invoice_ids = [row["单据编号"] for row in normalized_invoices]
        keys = [invoice_key(row) for row in normalized_invoices]
        if len(invoice_ids) != len(set(invoice_ids)):
            raise ValueError("单据编号重复")
        if len(keys) != len(set(keys)):
            raise ValueError("同一客户的发票号/应收单号不能重复")
        invoices_by_id = {row["单据编号"]: row for row in normalized_invoices}
        if len(receipts) > MAX_ROWS * 5:
            raise ValueError(f"回款记录超过 {MAX_ROWS * 5} 条安全上限")
        normalized_receipts = [normalize_receipt(row, invoices_by_id) for row in receipts]
        receipt_ids = [row["回款编号"] for row in normalized_receipts]
        if len(receipt_ids) != len(set(receipt_ids)):
            raise ValueError("回款编号重复")
        paid = {}
        for receipt in normalized_receipts:
            paid[receipt["单据编号"]] = paid.get(receipt["单据编号"], Decimal("0")) + Decimal(receipt["金额"])
        for invoice in normalized_invoices:
            if paid.get(invoice["单据编号"], Decimal("0")) > Decimal(invoice["金额"]):
                raise ValueError(f"单据 {invoice['发票号']} 的累计回款超过应收金额")
        return normalized_invoices, normalized_receipts

    @classmethod
    def decode(cls, payload):
        if not isinstance(payload, dict):
            raise ValueError("备份文件顶层必须是 JSON 对象")
        expected = {"格式", "版本", "应收单据", "回款记录", "SHA256"}
        if set(payload) != expected:
            raise ValueError("备份文件字段不完整或包含未知字段")
        body = {key: payload[key] for key in ("格式", "版本", "应收单据", "回款记录")}
        if body["格式"] != FORMAT or body["版本"] != VERSION:
            raise ValueError("备份格式或版本不受支持")
        digest = hashlib.sha256(canonical(body)).hexdigest()
        if payload.get("SHA256") != digest:
            raise ValueError("备份 SHA256 校验失败")
        return cls._validate(body["应收单据"], body["回款记录"])

    def load(self):
        if not self.path.exists():
            return
        if self.path.stat().st_size > MAX_BACKUP_BYTES:
            raise ValueError("本地数据文件超过 100 MiB 安全上限")
        try:
            payload = json.loads(self.path.read_text(encoding="utf-8"))
            self.invoices, self.receipts = self.decode(payload)
        except Exception as exc:
            raise ValueError(f"本地应收台账无法读取：{exc}") from None

    def _commit(self, invoices, receipts):
        normalized_invoices, normalized_receipts = self._validate(invoices, receipts)
        data = json.dumps(self._payload(normalized_invoices, normalized_receipts), ensure_ascii=False, indent=2).encode("utf-8")
        atomic_write(self.path, data)
        self.invoices = normalized_invoices
        self.receipts = normalized_receipts

    def add_invoice(self, row):
        invoice = normalize_invoice(row, generate_id=True)
        self._commit(self.invoices + [invoice], self.receipts)
        return invoice["单据编号"]

    def add_receipt(self, row):
        invoices_by_id = {item["单据编号"]: item for item in self.invoices}
        receipt = normalize_receipt(row, invoices_by_id, generate_id=True)
        self._commit(self.invoices, self.receipts + [receipt])
        return receipt["回款编号"]

    def delete_invoice(self, invoice_id):
        if any(item["单据编号"] == invoice_id for item in self.receipts):
            raise ValueError("该单据已有回款记录，请先在回款记录窗口撤销相关回款")
        invoices = [item for item in self.invoices if item["单据编号"] != invoice_id]
        if len(invoices) == len(self.invoices):
            raise ValueError("未找到应收单据")
        self._commit(invoices, self.receipts)

    def delete_receipt(self, receipt_id):
        receipts = [item for item in self.receipts if item["回款编号"] != receipt_id]
        if len(receipts) == len(self.receipts):
            raise ValueError("未找到回款记录")
        self._commit(self.invoices, receipts)

    def invoice_rows(self, as_of=None, *, include_paid=False):
        cutoff = parse_date(as_of or dt.date.today().isoformat(), "统计日期")
        paid_by_invoice = {}
        for receipt in self.receipts:
            if dt.date.fromisoformat(receipt["回款日期"]) <= cutoff:
                key = receipt["单据编号"]
                paid_by_invoice[key] = paid_by_invoice.get(key, Decimal("0")) + Decimal(receipt["金额"])
        rows = []
        for invoice in self.invoices:
            invoice_date = dt.date.fromisoformat(invoice["开票日期"])
            if invoice_date > cutoff:
                continue
            amount = Decimal(invoice["金额"])
            paid = paid_by_invoice.get(invoice["单据编号"], Decimal("0"))
            outstanding = amount - paid
            if outstanding <= 0 and not include_paid:
                continue
            due = dt.date.fromisoformat(invoice["到期日期"])
            overdue_days = max(0, (cutoff - due).days) if outstanding > 0 else 0
            rows.append({
                **invoice,
                "应收金额": format(amount.quantize(CENT), "f"),
                "已回款金额": format(paid.quantize(CENT), "f"),
                "未回款金额": format(max(Decimal("0"), outstanding).quantize(CENT), "f"),
                "逾期天数": str(overdue_days),
                "账龄区间": "已结清" if outstanding <= 0 else aging_bucket(overdue_days, due_today=(due == cutoff)),
            })
        rows.sort(key=lambda row: (row["到期日期"], row["客户编号"], row["发票号"]))
        return rows

    def summary(self, as_of=None):
        cutoff = parse_date(as_of or dt.date.today().isoformat(), "统计日期")
        invoices = [row for row in self.invoices if dt.date.fromisoformat(row["开票日期"]) <= cutoff]
        receipts = [row for row in self.receipts if dt.date.fromisoformat(row["回款日期"]) <= cutoff]
        total = sum((Decimal(row["金额"]) for row in invoices), Decimal("0"))
        received = sum((Decimal(row["金额"]) for row in receipts), Decimal("0"))
        open_rows = self.invoice_rows(cutoff.isoformat())
        outstanding = sum((Decimal(row["未回款金额"]) for row in open_rows), Decimal("0"))
        overdue = sum((Decimal(row["未回款金额"]) for row in open_rows if int(row["逾期天数"]) > 0), Decimal("0"))
        return {
            "应收金额": format(total.quantize(CENT), "f"),
            "已回款": format(received.quantize(CENT), "f"),
            "未回款": format(outstanding.quantize(CENT), "f"),
            "逾期未回款": format(overdue.quantize(CENT), "f"),
            "未结清单据": len(open_rows),
        }

    def customer_summary_rows(self, as_of=None):
        """Aggregate invoice balances by stable customer code at a historical cutoff."""
        cutoff = parse_date(as_of or dt.date.today().isoformat(), "统计日期")
        groups = {}
        for row in self.invoice_rows(cutoff.isoformat(), include_paid=True):
            code = row["客户编号"]
            item = groups.setdefault(code, {
                "names": set(),
                "单据数": 0,
                "未结清单据数": 0,
                "应收金额": Decimal("0"),
                "已回款金额": Decimal("0"),
                "未回款金额": Decimal("0"),
                "逾期未回款金额": Decimal("0"),
                "最早未结清到期日": "",
                "最近开票日": "",
                "未到期未回款金额": Decimal("0"),
                "今日到期未回款金额": Decimal("0"),
                "逾期1-30天未回款金额": Decimal("0"),
                "逾期31-60天未回款金额": Decimal("0"),
                "逾期61-90天未回款金额": Decimal("0"),
                "逾期90天以上未回款金额": Decimal("0"),
            })
            item["names"].add(row["客户名称"])
            item["单据数"] += 1
            amount = Decimal(row["应收金额"])
            paid = Decimal(row["已回款金额"])
            outstanding = Decimal(row["未回款金额"])
            item["应收金额"] += amount
            item["已回款金额"] += paid
            item["未回款金额"] += outstanding
            if outstanding > 0:
                item["未结清单据数"] += 1
                due_date = row["到期日期"]
                if not item["最早未结清到期日"] or due_date < item["最早未结清到期日"]:
                    item["最早未结清到期日"] = due_date
                if int(row["逾期天数"]) > 0:
                    item["逾期未回款金额"] += outstanding
                bucket_field = {
                    "未到期": "未到期未回款金额",
                    "今日到期": "今日到期未回款金额",
                    "逾期1-30天": "逾期1-30天未回款金额",
                    "逾期31-60天": "逾期31-60天未回款金额",
                    "逾期61-90天": "逾期61-90天未回款金额",
                    "逾期90天以上": "逾期90天以上未回款金额",
                }.get(row["账龄区间"])
                if bucket_field:
                    item[bucket_field] += outstanding
            if row["开票日期"] > item["最近开票日"]:
                item["最近开票日"] = row["开票日期"]

        rows = []
        for code, item in groups.items():
            names = sorted(item["names"])
            rows.append({
                "客户编号": code,
                "客户名称": " / ".join(names),
                "名称核对": "存在多个名称，请核对" if len(names) > 1 else "一致",
                "单据数": str(item["单据数"]),
                "未结清单据数": str(item["未结清单据数"]),
                "应收金额": format(item["应收金额"].quantize(CENT), "f"),
                "已回款金额": format(item["已回款金额"].quantize(CENT), "f"),
                "未回款金额": format(item["未回款金额"].quantize(CENT), "f"),
                "逾期未回款金额": format(item["逾期未回款金额"].quantize(CENT), "f"),
                "最早未结清到期日": item["最早未结清到期日"],
                "最近开票日": item["最近开票日"],
                "未到期未回款金额": format(item["未到期未回款金额"].quantize(CENT), "f"),
                "今日到期未回款金额": format(item["今日到期未回款金额"].quantize(CENT), "f"),
                "逾期1-30天未回款金额": format(item["逾期1-30天未回款金额"].quantize(CENT), "f"),
                "逾期31-60天未回款金额": format(item["逾期31-60天未回款金额"].quantize(CENT), "f"),
                "逾期61-90天未回款金额": format(item["逾期61-90天未回款金额"].quantize(CENT), "f"),
                "逾期90天以上未回款金额": format(item["逾期90天以上未回款金额"].quantize(CENT), "f"),
            })
        rows.sort(key=lambda row: (
            -Decimal(row["逾期未回款金额"]),
            -Decimal(row["未回款金额"]),
            row["客户编号"],
        ))
        return rows

    def collection_followup_rows(self, as_of=None):
        """Build a cutoff-aware, deterministic worklist of invoices still outstanding."""
        rows = []
        for invoice in self.invoice_rows(as_of):
            level, action = follow_up_guidance(invoice)
            rows.append({
                "跟进级别": level,
                "建议跟进动作": action,
                **{field: invoice.get(field, "") for field in FOLLOWUP_FIELDS[2:]},
            })
        priority = {"升级复核": 0, "高优先级": 1, "重点": 2, "常规": 3, "当日跟进": 4, "提醒": 5}
        rows.sort(key=lambda row: (
            priority.get(row["跟进级别"], 6),
            -Decimal(row["未回款金额"]),
            -int(row["逾期天数"]),
            row["到期日期"],
            row["客户编号"],
            row["发票号"],
        ))
        return rows

    def export_invoices_csv(self, path):
        write_csv(path, INVOICE_FIELDS, self.invoices)

    def export_receipts_csv(self, path):
        write_csv(path, RECEIPT_FIELDS, self.receipts)

    def export_aging_csv(self, path, as_of=None):
        write_csv(path, AGING_FIELDS, self.invoice_rows(as_of))

    def export_customer_summary_csv(self, path, as_of=None):
        write_csv(path, CUSTOMER_SUMMARY_FIELDS, self.customer_summary_rows(as_of))

    def export_collection_followup_csv(self, path, as_of=None):
        write_csv(path, FOLLOWUP_FIELDS, self.collection_followup_rows(as_of))

    def import_invoices_csv(self, path):
        rows = read_csv_rows(path, INVOICE_FIELDS, "应收单据")
        imported = [normalize_invoice(row) for row in rows]
        self._commit(self.invoices + imported, self.receipts)
        return len(imported)

    def import_receipts_csv(self, path):
        rows = read_csv_rows(path, RECEIPT_FIELDS, "回款记录")
        invoices_by_id = {item["单据编号"]: item for item in self.invoices}
        imported = [normalize_receipt(row, invoices_by_id) for row in rows]
        self._commit(self.invoices, self.receipts + imported)
        return len(imported)

    def backup(self, path):
        data = json.dumps(self._payload(self.invoices, self.receipts), ensure_ascii=False, indent=2).encode("utf-8")
        atomic_write(path, data)

    def restore(self, path):
        target = Path(path)
        if target.stat().st_size > MAX_BACKUP_BYTES:
            raise ValueError("备份文件超过 100 MiB 安全上限")
        try:
            payload = json.loads(target.read_text(encoding="utf-8"))
        except Exception as exc:
            raise ValueError(f"备份 JSON 无法读取：{exc}") from None
        invoices, receipts = self.decode(payload)
        self._commit(invoices, receipts)


def default_data_path():
    root = Path(os.getenv("LOCALAPPDATA", str(Path.home())))
    return root / "MainlandBusinessTools" / "small-business-ar.json"


def self_test():
    assert decimal_value("1,200.555", "金额") == "1200.56"
    assert decimal_value("￥2,000", "金额") == "2000.00"
    assert aging_bucket(0) == "未到期"
    assert aging_bucket(0, due_today=True) == "今日到期"
    assert aging_bucket(30) == "逾期1-30天"
    assert aging_bucket(31) == "逾期31-60天"
    assert aging_bucket(91) == "逾期90天以上"
    assert csv_restore(csv_safe("=1+1")) == "=1+1"
    assert csv_restore(csv_safe("'=1+1")) == "'=1+1"
    assert csv_restore(csv_safe("''=1+1")) == "''=1+1"
    assert INVOICE_FIELDS[0] == "单据编号" and RECEIPT_FIELDS[0] == "回款编号"
    assert CUSTOMER_SUMMARY_FIELDS[0] == "客户编号"
    assert FOLLOWUP_FIELDS[0] == "跟进级别"
    assert follow_up_guidance({"账龄区间": "逾期90天以上"})[0] == "升级复核"
    return True


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.store = ReceivableStore(default_data_path())
        self.title("小微企业应收账款与回款核销助手｜大陆版")
        self.geometry("1420x760")
        self.minsize(1120, 620)
        self._build()
        self.refresh()

    def _build(self):
        bar = ttk.Frame(self)
        bar.pack(fill="x", padx=10, pady=8)
        actions = [
            ("新增应收单", self.add_invoice), ("登记回款", self.add_receipt),
            ("回款记录", self.manage_receipts), ("删除未回款单", self.delete_invoice),
            ("导入应收 CSV", self.import_invoices), ("导出应收 CSV", self.export_invoices),
            ("导入回款 CSV", self.import_receipts), ("导出回款 CSV", self.export_receipts),
            ("导出账龄报表", self.export_aging), ("导出客户汇总", self.export_customer_summary),
            ("导出催收跟进清单", self.export_collection_followup), ("备份", self.backup),
            ("恢复", self.restore), ("汇总", self.show_summary),
        ]
        for label, command in actions:
            ttk.Button(bar, text=label, command=command).pack(side="left", padx=2)

        filters = ttk.Frame(self)
        filters.pack(fill="x", padx=12, pady=(0, 5))
        ttk.Label(filters, text="搜索").pack(side="left")
        self.search_var = tk.StringVar()
        search = ttk.Entry(filters, textvariable=self.search_var, width=28)
        search.pack(side="left", padx=5)
        search.bind("<KeyRelease>", lambda _event: self.refresh())
        ttk.Label(filters, text="状态").pack(side="left", padx=(12, 3))
        self.filter_var = tk.StringVar(value="全部")
        ttk.Combobox(filters, textvariable=self.filter_var, values=AGING_FILTERS, state="readonly", width=15).pack(side="left")
        self.filter_var.trace_add("write", lambda *_args: self.refresh())

        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=12, pady=5)
        self.tree = ttk.Treeview(frame, columns=AGING_FIELDS, show="headings", selectmode="browse")
        widths = [110, 100, 130, 120, 100, 100, 100, 100, 100, 80, 110]
        for field, width in zip(AGING_FIELDS, widths):
            self.tree.heading(field, text=field)
            self.tree.column(field, width=width, anchor="w")
        self.tree.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        scroll.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scroll.set)
        self.status_var = tk.StringVar(value="0 条记录")
        ttk.Label(self, textvariable=self.status_var, anchor="w").pack(fill="x", padx=12, pady=6)
        ttk.Label(self, text="数据仅保存在本机；CSV 导入会先完整校验，备份含 SHA256。回款核销以手工录入的银行流水/凭证为准。", anchor="w").pack(fill="x", padx=12, pady=(0, 8))

    def refresh(self):
        query = self.search_var.get().strip().lower()
        selected_filter = self.filter_var.get()
        for item in self.tree.get_children():
            self.tree.delete(item)
        rows = self.store.invoice_rows(include_paid=True)
        shown = 0
        for row in rows:
            if query and query not in " ".join(str(value) for value in row.values()).lower():
                continue
            if not matches_aging_filter(row, selected_filter):
                continue
            self.tree.insert("", "end", iid=row["单据编号"], values=[row.get(field, "") for field in AGING_FIELDS])
            shown += 1
        summary = self.store.summary()
        self.status_var.set(f"{shown} 条记录｜未回款 ￥{summary['未回款']}｜逾期未回款 ￥{summary['逾期未回款']}")

    def _prompt(self, title, fields, defaults):
        win = tk.Toplevel(self)
        win.title(title)
        win.transient(self)
        win.grab_set()
        variables = {}
        for index, field in enumerate(fields):
            ttk.Label(win, text=field).grid(row=index, column=0, padx=10, pady=5, sticky="w")
            variable = tk.StringVar(value=defaults.get(field, ""))
            variables[field] = variable
            ttk.Entry(win, textvariable=variable, width=38).grid(row=index, column=1, padx=10, pady=5)
        result = {}
        def save():
            result.update({field: variable.get().strip() for field, variable in variables.items()})
            win.destroy()
        buttons = ttk.Frame(win)
        buttons.grid(row=len(fields), column=0, columnspan=2, sticky="e", padx=10, pady=10)
        ttk.Button(buttons, text="保存", command=save).pack(side="left", padx=4)
        ttk.Button(buttons, text="取消", command=win.destroy).pack(side="left", padx=4)
        self.wait_window(win)
        return result or None

    def add_invoice(self):
        today = dt.date.today().isoformat()
        values = self._prompt("新增应收单据", ["客户编号", "客户名称", "发票号", "开票日期", "到期日期", "金额", "业务编号", "备注"], {
            "开票日期": today, "到期日期": today, "金额": "0"
        })
        if not values:
            return
        try:
            self.store.add_invoice(values)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("新增失败", str(exc), parent=self)

    def add_receipt(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("提示", "请先选择一张应收单据。", parent=self)
            return
        today = dt.date.today().isoformat()
        values = self._prompt("登记分笔回款", ["回款日期", "金额", "收款方式", "银行流水号", "备注"], {
            "回款日期": today, "收款方式": "银行转账"
        })
        if not values:
            return
        values["单据编号"] = selection[0]
        try:
            self.store.add_receipt(values)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("登记回款失败", str(exc), parent=self)

    def manage_receipts(self):
        win = tk.Toplevel(self)
        win.title("回款记录")
        win.geometry("980x420")
        tree = ttk.Treeview(win, columns=RECEIPT_FIELDS, show="headings", selectmode="browse")
        for field in RECEIPT_FIELDS:
            tree.heading(field, text=field)
            tree.column(field, width=130, anchor="w")
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        for row in self.store.receipts:
            tree.insert("", "end", iid=row["回款编号"], values=[row.get(field, "") for field in RECEIPT_FIELDS])
        def delete_selected():
            selected = tree.selection()
            if not selected:
                return
            if not messagebox.askyesno("确认撤销", "撤销所选回款记录？该操作会重新计算未回款余额。", parent=win):
                return
            try:
                self.store.delete_receipt(selected[0])
                tree.delete(selected[0])
                self.refresh()
            except Exception as exc:
                messagebox.showerror("撤销失败", str(exc), parent=win)
        ttk.Button(win, text="撤销选中回款", command=delete_selected).pack(anchor="e", padx=12, pady=(0, 10))

    def delete_invoice(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("提示", "请先选择一张应收单据。", parent=self)
            return
        if not messagebox.askyesno("确认删除", "仅可删除没有回款记录的应收单据，是否继续？", parent=self):
            return
        try:
            self.store.delete_invoice(selection[0])
            self.refresh()
        except Exception as exc:
            messagebox.showerror("删除失败", str(exc), parent=self)

    def _choose_path(self, save=False, title="选择文件", extension=".csv"):
        options = {"title": title, "defaultextension": extension}
        return filedialog.asksaveasfilename(filetypes=[("文件", f"*{extension}")], **options) if save else filedialog.askopenfilename(filetypes=[("文件", f"*{extension}")], **options)

    def _action(self, title, callback):
        extension = ".json" if title in ("备份", "恢复") else ".csv"
        path = self._choose_path(save=title.startswith("导出") or title == "备份", title=title, extension=extension)
        if not path:
            return
        try:
            result = callback(path)
            messagebox.showinfo("完成", f"{title}成功" + (f"：{result} 条" if isinstance(result, int) else ""), parent=self)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("操作失败", str(exc), parent=self)

    def import_invoices(self):
        self._action("导入应收单据", self.store.import_invoices_csv)

    def export_invoices(self):
        self._action("导出应收单据", self.store.export_invoices_csv)

    def import_receipts(self):
        self._action("导入回款记录", self.store.import_receipts_csv)

    def export_receipts(self):
        self._action("导出回款记录", self.store.export_receipts_csv)

    def export_aging(self):
        self._action("导出账龄报表", self.store.export_aging_csv)

    def export_customer_summary(self):
        values = self._prompt("导出客户汇总", ["统计截止日期"], {
            "统计截止日期": dt.date.today().isoformat()
        })
        if not values:
            return
        try:
            cutoff = parse_date(values.get("统计截止日期"), "统计截止日期").isoformat()
        except Exception as exc:
            messagebox.showerror("导出失败", str(exc), parent=self)
            return
        path = self._choose_path(save=True, title="导出客户汇总", extension=".csv")
        if not path:
            return
        try:
            self.store.export_customer_summary_csv(path, cutoff)
            messagebox.showinfo("完成", "导出客户汇总成功", parent=self)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("操作失败", str(exc), parent=self)

    def export_collection_followup(self):
        values = self._prompt("导出催收跟进清单", ["统计截止日期"], {
            "统计截止日期": dt.date.today().isoformat()
        })
        if not values:
            return
        try:
            cutoff = parse_date(values.get("统计截止日期"), "统计截止日期").isoformat()
        except Exception as exc:
            messagebox.showerror("导出失败", str(exc), parent=self)
            return
        path = self._choose_path(save=True, title="导出催收跟进清单", extension=".csv")
        if not path:
            return
        try:
            self.store.export_collection_followup_csv(path, cutoff)
            messagebox.showinfo("完成", "导出催收跟进清单成功", parent=self)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("操作失败", str(exc), parent=self)

    def backup(self):
        self._action("备份", self.store.backup)

    def restore(self):
        self._action("恢复", self.store.restore)

    def show_summary(self):
        summary = self.store.summary()
        messagebox.showinfo("应收账款汇总", f"应收金额：￥{summary['应收金额']}\n已回款：￥{summary['已回款']}\n未回款：￥{summary['未回款']}\n逾期未回款：￥{summary['逾期未回款']}\n未结清单据：{summary['未结清单据']}", parent=self)


if __name__ == "__main__":
    if "--self-test" in sys.argv or os.environ.get("MAINLAND_EXE_SELF_TEST") == "1":
        self_test()
        os._exit(0)
    require_license(PRODUCT)
    App().mainloop()
