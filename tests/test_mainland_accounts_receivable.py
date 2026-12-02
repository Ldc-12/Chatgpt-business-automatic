import csv
import importlib.util
import json
from pathlib import Path

import pytest

PATH = Path(__file__).resolve().parents[1] / "apps" / "小微企业应收账款与回款核销助手.py"
SPEC = importlib.util.spec_from_file_location("small_business_ar_app", PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def invoice(**overrides):
    row = {
        "单据编号": "AR-001", "客户编号": "CUST-01", "客户名称": "客户甲",
        "发票号": "INV-001", "开票日期": "2026-11-01", "到期日期": "2026-11-10",
        "金额": "1000", "业务编号": "ORDER-01", "备注": "测试应收",
    }
    row.update(overrides)
    return row


def receipt(**overrides):
    row = {
        "回款编号": "RCPT-001", "单据编号": "AR-001", "回款日期": "2026-11-05",
        "金额": "200", "收款方式": "银行转账", "银行流水号": "BANK-001", "备注": "",
    }
    row.update(overrides)
    return row


def write_csv(path, fields, rows, encoding="utf-8-sig"):
    with Path(path).open("w", encoding=encoding, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def test_decimal_rounding_and_rejects_zero_negative_or_non_finite():
    assert MODULE.decimal_value("1,200.555", "金额") == "1200.56"
    assert MODULE.decimal_value("￥2,000", "金额") == "2000.00"
    for value in ("0", "-1", "NaN", "Infinity", "1e99"):
        with pytest.raises(ValueError):
            MODULE.decimal_value(value, "金额")


def test_add_invoice_persists_and_reloads(tmp_path):
    path = tmp_path / "ar.json"
    store = MODULE.ReceivableStore(path)
    invoice_id = store.add_invoice(invoice())
    assert invoice_id == "AR-001"
    restored = MODULE.ReceivableStore(path)
    assert restored.invoices == store.invoices
    assert restored.invoice_rows("2026-11-05")[0]["未回款金额"] == "1000.00"


def test_partial_receipts_update_outstanding_and_history(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt())
    store.add_receipt(receipt(**{"回款编号": "RCPT-002", "回款日期": "2026-11-12", "金额": "300", "银行流水号": "BANK-002"}))
    row = store.invoice_rows("2026-11-15")[0]
    assert row["已回款金额"] == "500.00"
    assert row["未回款金额"] == "500.00"
    assert row["逾期天数"] == "5"
    assert row["账龄区间"] == "逾期1-30天"


def test_historical_aging_excludes_receipts_after_cutoff_date(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt())
    store.add_receipt(receipt(**{"回款编号": "RCPT-002", "回款日期": "2026-11-12", "金额": "300"}))
    row = store.invoice_rows("2026-11-08")[0]
    assert row["已回款金额"] == "200.00"
    assert row["未回款金额"] == "800.00"
    assert row["账龄区间"] == "未到期"


def test_overpayment_is_rejected_without_mutating_data(tmp_path):
    path = tmp_path / "ar.json"
    store = MODULE.ReceivableStore(path)
    store.add_invoice(invoice())
    store.add_receipt(receipt(**{"金额": "700"}))
    before = path.read_bytes()
    with pytest.raises(ValueError, match="超过应收金额"):
        store.add_receipt(receipt(**{"回款编号": "RCPT-002", "金额": "400"}))
    assert len(store.receipts) == 1
    assert path.read_bytes() == before


def test_duplicate_customer_invoice_number_is_rejected(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    with pytest.raises(ValueError, match="发票号/应收单号不能重复"):
        store.add_invoice(invoice(**{"单据编号": "AR-002"}))
    store.add_invoice(invoice(**{"单据编号": "AR-003", "客户编号": "CUST-02"}))
    assert len(store.invoices) == 2


def test_receipt_date_before_invoice_date_is_rejected(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    with pytest.raises(ValueError, match="不能早于开票日期"):
        store.add_receipt(receipt(**{"回款日期": "2026-10-31"}))
    assert store.receipts == []


def test_invoice_with_receipts_cannot_be_deleted_but_receipt_can_be_reversed(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt())
    with pytest.raises(ValueError, match="已有回款记录"):
        store.delete_invoice("AR-001")
    store.delete_receipt("RCPT-001")
    store.delete_invoice("AR-001")
    assert store.invoices == []


def test_invoice_csv_roundtrip_is_utf8_bom_and_formula_safe(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "one.json")
    store.add_invoice(invoice(**{"备注": '=HYPERLINK("x","x")'}))
    path = tmp_path / "invoices.csv"
    store.export_invoices_csv(path)
    raw = path.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    assert b"'=HYPERLINK" in raw
    restored = MODULE.ReceivableStore(tmp_path / "two.json")
    assert restored.import_invoices_csv(path) == 1
    assert restored.invoices[0]["备注"] == '=HYPERLINK("x","x")'


def test_receipt_csv_roundtrip_preserves_chinese_and_formula_text(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "one.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt(**{"备注": "+待核对"}))
    path = tmp_path / "receipts.csv"
    store.export_receipts_csv(path)
    restored = MODULE.ReceivableStore(tmp_path / "two.json")
    restored.add_invoice(invoice())
    assert restored.import_receipts_csv(path) == 1
    assert restored.receipts[0]["备注"] == "+待核对"


def test_gb18030_invoice_csv_import_is_supported(tmp_path):
    path = tmp_path / "invoices-gb.csv"
    write_csv(path, MODULE.INVOICE_FIELDS, [invoice(**{"客户名称": "广州客户"})], encoding="gb18030")
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    assert store.import_invoices_csv(path) == 1
    assert store.invoices[0]["客户名称"] == "广州客户"


def test_invalid_invoice_csv_is_atomic(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    before = (list(store.invoices), store.path.read_bytes())
    path = tmp_path / "bad.csv"
    write_csv(path, MODULE.INVOICE_FIELDS, [
        invoice(**{"单据编号": "AR-002", "发票号": "INV-002"}),
        invoice(**{"单据编号": "AR-003", "发票号": "INV-003", "金额": "-9"}),
    ])
    with pytest.raises(ValueError):
        store.import_invoices_csv(path)
    assert store.invoices == before[0]
    assert store.path.read_bytes() == before[1]


def test_receipt_csv_import_rejects_overpayment_atomically(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    path = tmp_path / "receipts.csv"
    write_csv(path, MODULE.RECEIPT_FIELDS, [
        receipt(**{"回款编号": "RCPT-001", "金额": "700"}),
        receipt(**{"回款编号": "RCPT-002", "金额": "400"}),
    ])
    with pytest.raises(ValueError, match="超过应收金额"):
        store.import_receipts_csv(path)
    assert store.receipts == []


def test_empty_csv_is_rejected(tmp_path):
    path = tmp_path / "empty.csv"
    write_csv(path, MODULE.INVOICE_FIELDS, [])
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    with pytest.raises(ValueError, match="没有数据"):
        store.import_invoices_csv(path)


def test_oversized_csv_is_rejected_before_reading_bytes(tmp_path, monkeypatch):
    path = tmp_path / "large.csv"
    path.write_bytes(b"x" * (MODULE.MAX_CSV_BYTES + 1))
    def forbidden_open(_self, *args, **kwargs):
        raise AssertionError("oversized CSV must be rejected before opening")
    monkeypatch.setattr(Path, "open", forbidden_open)
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    with pytest.raises(ValueError, match="20 MiB"):
        store.import_invoices_csv(path)


def test_backup_restore_preserves_invoice_and_receipt_history(tmp_path):
    one = MODULE.ReceivableStore(tmp_path / "one.json")
    one.add_invoice(invoice())
    one.add_receipt(receipt())
    backup = tmp_path / "backup.json"
    one.backup(backup)
    two = MODULE.ReceivableStore(tmp_path / "two.json")
    two.restore(backup)
    assert two.invoices == one.invoices
    assert two.receipts == one.receipts
    assert two.invoice_rows("2026-11-08")[0]["未回款金额"] == "800.00"


def test_corrupted_backup_is_rejected_without_overwriting_current_data(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "current.json")
    store.add_invoice(invoice())
    before = store.path.read_bytes()
    backup = tmp_path / "bad.json"
    payload = MODULE.ReceivableStore._payload([], [])
    payload["SHA256"] = "bad"
    backup.write_text(json.dumps(payload), encoding="utf-8")
    with pytest.raises(ValueError, match="SHA256"):
        store.restore(backup)
    assert store.path.read_bytes() == before
    assert len(store.invoices) == 1


def test_failed_atomic_write_rolls_back_memory_and_disk(tmp_path, monkeypatch):
    path = tmp_path / "ar.json"
    store = MODULE.ReceivableStore(path)
    store.add_invoice(invoice())
    before = path.read_bytes()
    def fail_write(_path, _data):
        raise OSError("simulated disk full")
    monkeypatch.setattr(MODULE, "atomic_write", fail_write)
    with pytest.raises(OSError, match="disk full"):
        store.add_invoice(invoice(**{"单据编号": "AR-002", "发票号": "INV-002"}))
    assert len(store.invoices) == 1
    assert path.read_bytes() == before


def test_aging_bucket_boundaries():
    assert MODULE.aging_bucket(0) == "未到期"
    assert MODULE.aging_bucket(1) == "逾期1-30天"
    assert MODULE.aging_bucket(30) == "逾期1-30天"
    assert MODULE.aging_bucket(31) == "逾期31-60天"
    assert MODULE.aging_bucket(60) == "逾期31-60天"
    assert MODULE.aging_bucket(61) == "逾期61-90天"
    assert MODULE.aging_bucket(90) == "逾期61-90天"
    assert MODULE.aging_bucket(91) == "逾期90天以上"


def test_fully_paid_invoice_is_hidden_from_open_aging_but_visible_in_all_rows(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt(**{"金额": "1000"}))
    assert store.invoice_rows("2026-11-15") == []
    rows = store.invoice_rows("2026-11-15", include_paid=True)
    assert rows[0]["账龄区间"] == "已结清"
    assert rows[0]["未回款金额"] == "0.00"


def test_summary_uses_receipts_available_on_the_cutoff_date(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt(**{"金额": "200"}))
    store.add_receipt(receipt(**{"回款编号": "RCPT-002", "回款日期": "2026-11-20", "金额": "300"}))
    summary = store.summary("2026-11-15")
    assert summary["应收金额"] == "1000.00"
    assert summary["已回款"] == "200.00"
    assert summary["未回款"] == "800.00"


def test_gui_exposes_invoice_receipt_aging_csv_and_backup_actions():
    source = PATH.read_text(encoding="utf-8")
    for label in ("新增应收单", "登记回款", "回款记录", "导入应收 CSV", "导入回款 CSV", "导出账龄报表", "导出客户汇总", "备份", "恢复"):
        assert label in source
    assert 'self._action("导入应收单据", self.store.import_invoices_csv)' in source
    assert 'self._action("导出账龄报表", self.store.export_aging_csv)' in source
    assert 'self._prompt("导出客户汇总", ["统计截止日期"],' in source
    assert 'self.store.export_customer_summary_csv(path, cutoff)' in source


def test_due_today_is_distinguished_from_future_due_and_overdue(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice(**{"到期日期": "2026-11-10"}))
    store.add_invoice(invoice(**{
        "单据编号": "AR-002",
        "发票号": "INV-002",
        "到期日期": "2026-11-11",
    }))
    store.add_invoice(invoice(**{
        "单据编号": "AR-003",
        "发票号": "INV-003",
        "到期日期": "2026-11-09",
    }))

    rows = {row["单据编号"]: row for row in store.invoice_rows("2026-11-10", include_paid=True)}
    assert rows["AR-001"]["逾期天数"] == "0"
    assert rows["AR-001"]["账龄区间"] == "今日到期"
    assert rows["AR-002"]["账龄区间"] == "未到期"
    assert rows["AR-003"]["逾期天数"] == "1"
    assert rows["AR-003"]["账龄区间"] == "逾期1-30天"


def test_fully_paid_invoice_due_today_remains_settled(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice(**{"到期日期": "2026-11-10"}))
    store.add_receipt(receipt(**{"金额": "1000", "回款日期": "2026-11-10"}))
    row = store.invoice_rows("2026-11-10", include_paid=True)[0]
    assert row["账龄区间"] == "已结清"


def test_gui_exposes_a_separate_due_today_filter():
    source = PATH.read_text(encoding="utf-8")
    assert "values=AGING_FILTERS" in source
    assert "if not matches_aging_filter(row, selected_filter):" in source


@pytest.mark.parametrize(
    "bucket, overdue_days",
    [
        ("未到期", 0),
        ("今日到期", 0),
        ("逾期1-30天", 1),
        ("逾期31-60天", 31),
        ("逾期61-90天", 61),
        ("逾期90天以上", 91),
        ("已结清", 0),
    ],
)
def test_aging_filter_supports_each_exact_bucket_and_aggregate_overdue(bucket, overdue_days):
    row = {"账龄区间": bucket, "逾期天数": str(overdue_days)}
    for candidate in MODULE.AGING_FILTERS:
        expected = candidate in ("全部", bucket) or (candidate == "逾期" and overdue_days > 0)
        assert MODULE.matches_aging_filter(row, candidate) is expected


def test_self_test_passes():
    assert MODULE.self_test() is True


def test_aging_export_contains_invoice_amount_and_outstanding_amount(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt(**{"金额": "250"}))
    output = tmp_path / "aging.csv"
    store.export_aging_csv(output, "2026-11-15")
    with output.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert rows[0]["应收金额"] == "1000.00"
    assert rows[0]["已回款金额"] == "250.00"
    assert rows[0]["未回款金额"] == "750.00"


@pytest.mark.parametrize(
    "value",
    ["'=1+1", "''=1+1", "'普通文本", "  =1+1", "\t@SUM(A1)", "+cmd", "-1"],
)
def test_csv_formula_guard_is_reversible_for_literal_apostrophes(value):
    encoded = MODULE.csv_safe(value)
    assert MODULE.csv_restore(encoded) == value


@pytest.mark.parametrize("value", ["20261101", "2026-W44-7", "2026-11-01T00:00:00"])
def test_parse_date_rejects_non_yyyy_mm_dd_forms(value):
    with pytest.raises(ValueError, match="YYYY-MM-DD"):
        MODULE.parse_date(value, "日期")


def test_invoice_csv_roundtrip_preserves_literal_leading_apostrophes(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "one.json")
    notes = ["'=1+1", "''=1+1", "'普通文本"]
    for index, note in enumerate(notes, start=1):
        store.add_invoice(invoice(**{
            "单据编号": f"AR-{index:03d}",
            "发票号": f"INV-{index:03d}",
            "备注": note,
        }))
    output = tmp_path / "invoices.csv"
    store.export_invoices_csv(output)
    restored = MODULE.ReceivableStore(tmp_path / "two.json")
    assert restored.import_invoices_csv(output) == len(notes)
    assert [row["备注"] for row in restored.invoices] == notes


def test_failed_csv_export_does_not_replace_existing_file(tmp_path, monkeypatch):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    output = tmp_path / "existing.csv"
    output.write_bytes(b"previous complete export")
    def fail_write(_path, _data):
        raise OSError("simulated disk full")
    monkeypatch.setattr(MODULE, "atomic_write", fail_write)
    with pytest.raises(OSError, match="disk full"):
        store.export_invoices_csv(output)
    assert output.read_bytes() == b"previous complete export"


def test_csv_import_size_guard_handles_file_growth_after_stat(tmp_path, monkeypatch):
    from types import SimpleNamespace

    path = tmp_path / "growing.csv"
    path.write_bytes(b"x" * (MODULE.MAX_CSV_BYTES + 1))
    real_stat = Path.stat

    def report_small_size(target, *args, **kwargs):
        result = real_stat(target, *args, **kwargs)
        if target == path:
            return SimpleNamespace(st_size=0)
        return result

    monkeypatch.setattr(Path, "stat", report_small_size)
    with pytest.raises(ValueError, match="20 MiB"):
        MODULE.read_csv_rows(path, MODULE.INVOICE_FIELDS, "应收单据")



def test_customer_summary_aggregates_by_customer_and_respects_historical_cutoff(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_invoice(invoice(**{
        "单据编号": "AR-002",
        "发票号": "INV-002",
        "客户名称": "客户甲旧名",
        "开票日期": "2026-11-03",
        "到期日期": "2026-11-15",
        "金额": "500",
    }))
    store.add_receipt(receipt(**{"金额": "200"}))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-002",
        "回款日期": "2026-11-12",
        "金额": "300",
        "银行流水号": "BANK-002",
    }))

    historical = store.customer_summary_rows("2026-11-08")
    assert len(historical) == 1
    row = historical[0]
    assert row["客户编号"] == "CUST-01"
    assert row["客户名称"] == "客户甲 / 客户甲旧名"
    assert row["名称核对"] == "存在多个名称，请核对"
    assert row["单据数"] == "2"
    assert row["未结清单据数"] == "2"
    assert row["应收金额"] == "1500.00"
    assert row["已回款金额"] == "200.00"
    assert row["未回款金额"] == "1300.00"
    assert row["逾期未回款金额"] == "0.00"
    assert row["最早未结清到期日"] == "2026-11-10"
    assert row["最近开票日"] == "2026-11-03"

    current = store.customer_summary_rows("2026-11-20")[0]
    assert current["已回款金额"] == "500.00"
    assert current["未回款金额"] == "1000.00"
    assert current["逾期未回款金额"] == "1000.00"



def test_customer_summary_breaks_outstanding_amounts_into_aging_buckets_at_cutoff(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    common = {"开票日期": "2026-07-01"}
    cases = [
        ("AR-001", "INV-001", "2026-12-02", "100"),
        ("AR-002", "INV-002", "2026-12-01", "200"),
        ("AR-003", "INV-003", "2026-11-20", "300"),
        ("AR-004", "INV-004", "2026-10-15", "400"),
        ("AR-005", "INV-005", "2026-09-15", "500"),
        ("AR-006", "INV-006", "2026-08-01", "600"),
        ("AR-007", "INV-007", "2026-08-01", "700"),
    ]
    for invoice_id, invoice_no, due_date, amount in cases:
        store.add_invoice(invoice(**{
            **common,
            "单据编号": invoice_id,
            "发票号": invoice_no,
            "到期日期": due_date,
            "金额": amount,
        }))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-003-A",
        "单据编号": "AR-003",
        "回款日期": "2026-11-30",
        "金额": "50",
    }))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-003-B",
        "单据编号": "AR-003",
        "回款日期": "2026-12-02",
        "金额": "25",
    }))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-007",
        "单据编号": "AR-007",
        "回款日期": "2026-11-30",
        "金额": "700",
    }))

    row = store.customer_summary_rows("2026-12-01")[0]
    expected = {
        "未到期未回款金额": "100.00",
        "今日到期未回款金额": "200.00",
        "逾期1-30天未回款金额": "250.00",
        "逾期31-60天未回款金额": "400.00",
        "逾期61-90天未回款金额": "500.00",
        "逾期90天以上未回款金额": "600.00",
    }
    for field, amount in expected.items():
        assert row[field] == amount
    assert row["未回款金额"] == "2050.00"
    assert row["逾期未回款金额"] == "1750.00"
    assert sum(MODULE.Decimal(row[field]) for field in expected) == MODULE.Decimal(row["未回款金额"])

    output = tmp_path / "customer-aging-buckets.csv"
    store.export_customer_summary_csv(output, "2026-12-01")
    with output.open("r", encoding="utf-8-sig", newline="") as handle:
        exported = list(csv.DictReader(handle))
    assert exported[0]["逾期90天以上未回款金额"] == "600.00"
    assert exported[0]["今日到期未回款金额"] == "200.00"


def test_customer_summary_csv_is_utf8_bom_formula_safe_and_atomic(tmp_path, monkeypatch):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice(**{"客户名称": '=HYPERLINK("x","x")'}))
    output = tmp_path / "customer-summary.csv"
    store.export_customer_summary_csv(output, "2026-11-15")
    raw = output.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    assert b"'=HYPERLINK" in raw

    existing = tmp_path / "existing-summary.csv"
    existing.write_bytes(b"previous complete export")

    def fail_write(_path, _data):
        raise OSError("simulated disk full")

    monkeypatch.setattr(MODULE, "atomic_write", fail_write)
    with pytest.raises(OSError, match="disk full"):
        store.export_customer_summary_csv(existing, "2026-11-15")
    assert existing.read_bytes() == b"previous complete export"


def test_customer_summary_is_empty_before_any_invoice_and_exports_headers(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    assert store.customer_summary_rows("2026-11-30") == []
    output = tmp_path / "empty-summary.csv"
    store.export_customer_summary_csv(output, "2026-11-30")
    with output.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == MODULE.CUSTOMER_SUMMARY_FIELDS
        assert list(reader) == []


def test_customer_summary_gui_export_uses_user_selected_historical_cutoff(tmp_path, monkeypatch):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_receipt(receipt(**{"金额": "200"}))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-002",
        "回款日期": "2026-11-12",
        "金额": "300",
    }))
    output = tmp_path / "customer-summary.csv"
    app = MODULE.App.__new__(MODULE.App)
    app.store = store
    prompts = []
    app._prompt = lambda title, fields, defaults: (
        prompts.append((title, fields, defaults))
        or {"统计截止日期": "2026-11-08"}
    )
    app._choose_path = lambda **kwargs: str(output)
    app.refresh = lambda: None
    messages = []
    monkeypatch.setattr(MODULE.messagebox, "showinfo", lambda *args, **kwargs: messages.append(args))

    app.export_customer_summary()

    assert prompts[0][0] == "导出客户汇总"
    assert prompts[0][1] == ["统计截止日期"]
    assert prompts[0][2]["统计截止日期"] == MODULE.dt.date.today().isoformat()
    with output.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert rows[0]["已回款金额"] == "200.00"
    assert rows[0]["未回款金额"] == "800.00"
    assert messages


def test_customer_summary_gui_rejects_invalid_cutoff_before_opening_save_dialog(monkeypatch):
    app = MODULE.App.__new__(MODULE.App)
    app.store = None
    app._prompt = lambda *_args: {"统计截止日期": "20261130"}
    app._choose_path = lambda **_kwargs: pytest.fail("invalid date must be rejected before choosing an output path")
    messages = []
    monkeypatch.setattr(MODULE.messagebox, "showerror", lambda *args, **kwargs: messages.append(args))

    app.export_customer_summary()

    assert messages
    assert "YYYY-MM-DD" in messages[0][1]


# Collection follow-up worklist regression coverage.
def test_collection_followup_worklist_uses_cutoff_and_excludes_settled_invoices(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    store.add_invoice(invoice(**{
        "单据编号": "AR-002", "发票号": "INV-002", "开票日期": "2026-09-01",
        "到期日期": "2026-10-01", "金额": "1200",
    }))
    store.add_invoice(invoice(**{
        "单据编号": "AR-003", "发票号": "INV-003", "开票日期": "2026-07-01",
        "到期日期": "2026-08-01", "金额": "900",
    }))
    store.add_invoice(invoice(**{
        "单据编号": "AR-004", "发票号": "INV-004", "到期日期": "2026-11-20",
    }))
    store.add_invoice(invoice(**{
        "单据编号": "AR-005", "发票号": "INV-005", "到期日期": "2026-11-21",
    }))
    store.add_invoice(invoice(**{
        "单据编号": "AR-006", "发票号": "INV-006", "开票日期": "2026-09-01",
        "到期日期": "2026-10-01",
    }))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-006", "单据编号": "AR-006", "回款日期": "2026-11-20", "金额": "1000",
    }))
    store.add_receipt(receipt(**{
        "回款编号": "RCPT-001-LATE", "单据编号": "AR-001", "回款日期": "2026-11-22", "金额": "500",
    }))

    rows = store.collection_followup_rows("2026-11-20")
    assert [row["单据编号"] for row in rows] == ["AR-003", "AR-002", "AR-001", "AR-004", "AR-005"]
    by_id = {row["单据编号"]: row for row in rows}
    assert by_id["AR-001"]["已回款金额"] == "0.00"  # later receipt is outside the cutoff
    assert by_id["AR-001"]["未回款金额"] == "1000.00"
    assert by_id["AR-003"]["跟进级别"] == "升级复核"
    assert by_id["AR-002"]["跟进级别"] == "重点"
    assert by_id["AR-004"]["跟进级别"] == "当日跟进"
    assert by_id["AR-005"]["跟进级别"] == "提醒"
    assert "AR-006" not in by_id  # fully settled at the cutoff


def test_collection_followup_sort_uses_outstanding_amount_within_same_level(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice(**{"金额": "1000"}))
    store.add_invoice(invoice(**{
        "单据编号": "AR-002", "发票号": "INV-002", "金额": "1500",
    }))
    rows = store.collection_followup_rows("2026-11-20")
    assert [row["单据编号"] for row in rows] == ["AR-002", "AR-001"]


def test_collection_followup_csv_is_formula_safe_and_exports_headers_when_empty(tmp_path):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    empty = tmp_path / "empty-followup.csv"
    store.export_collection_followup_csv(empty, "2026-11-20")
    with empty.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == MODULE.FOLLOWUP_FIELDS
        assert list(reader) == []

    store.add_invoice(invoice(**{"客户名称": '=HYPERLINK("x","x")'}))
    output = tmp_path / "followup.csv"
    store.export_collection_followup_csv(output, "2026-11-20")
    raw = output.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    assert b"'=HYPERLINK" in raw


def test_collection_followup_export_failure_keeps_previous_file(tmp_path, monkeypatch):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    output = tmp_path / "followup.csv"
    output.write_bytes(b"previous complete export")

    def fail_write(_path, _data):
        raise OSError("simulated disk full")

    monkeypatch.setattr(MODULE, "atomic_write", fail_write)
    with pytest.raises(OSError, match="disk full"):
        store.export_collection_followup_csv(output, "2026-11-20")
    assert output.read_bytes() == b"previous complete export"


def test_collection_followup_gui_uses_selected_cutoff(tmp_path, monkeypatch):
    store = MODULE.ReceivableStore(tmp_path / "ar.json")
    store.add_invoice(invoice())
    output = tmp_path / "followup.csv"
    app = MODULE.App.__new__(MODULE.App)
    app.store = store
    prompts = []
    app._prompt = lambda title, fields, defaults: (
        prompts.append((title, fields, defaults)) or {"统计截止日期": "2026-11-08"}
    )
    app._choose_path = lambda **kwargs: str(output)
    app.refresh = lambda: None
    messages = []
    monkeypatch.setattr(MODULE.messagebox, "showinfo", lambda *args, **kwargs: messages.append(args))

    app.export_collection_followup()

    assert prompts[0][0] == "导出催收跟进清单"
    assert prompts[0][1] == ["统计截止日期"]
    assert prompts[0][2]["统计截止日期"] == MODULE.dt.date.today().isoformat()
    with output.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert rows[0]["跟进级别"] == "提醒"
    assert messages


def test_collection_followup_gui_rejects_invalid_cutoff_before_save_dialog(monkeypatch):
    app = MODULE.App.__new__(MODULE.App)
    app.store = None
    app._prompt = lambda *_args: {"统计截止日期": "20261201"}
    app._choose_path = lambda **_kwargs: pytest.fail("invalid date must be rejected before choosing an output path")
    messages = []
    monkeypatch.setattr(MODULE.messagebox, "showerror", lambda *args, **kwargs: messages.append(args))

    app.export_collection_followup()

    assert messages
    assert "YYYY-MM-DD" in messages[0][1]
