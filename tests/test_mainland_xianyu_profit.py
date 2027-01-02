import csv
import json
from pathlib import Path

import pytest

from src import xianyu_profit as module


def sample(**overrides):
    row = {
        "记录编号": "XY-001", "订单编号": "XY-ORDER-001", "成交日期": "2026-11-01",
        "商品/SKU": "二手蓝牙耳机", "买家备注": "买家A", "买家实付金额(元)": "100",
        "商品成本(元)": "40", "包装成本(元)": "2", "发货运费(元)": "5",
        "平台费率(%)": "1", "平台固定费用(元)": "0.5", "实际平台费用(元)": "",
        "推广费用(元)": "3", "售后退款(元)": "10", "售后补偿(元)": "2",
        "退货运费(元)": "1", "售后回收金额(元)": "5", "订单状态": "已完成", "备注": "",
    }
    row.update(overrides)
    return row


def test_profit_uses_refund_costs_and_estimated_platform_fee():
    result = module.calculate_order(sample())
    assert result["订单净收入(元)"] == "90.00"
    assert result["平台费用(元)"] == "1.50"
    assert result["平台费用口径"] == "按本单费率估算"
    assert result["成本支出(元)"] == "54.50"
    assert result["售后回收金额(元)"] == "5.00"
    assert result["净利润(元)"] == "40.50"
    assert result["净利率(%)"] == "45.00"


def test_actual_platform_fee_overrides_estimate():
    result = module.calculate_order(sample(**{"实际平台费用(元)": "0.8"}))
    assert result["平台费用(元)"] == "0.80"
    assert result["平台费用口径"] == "实际"
    assert result["净利润(元)"] == "41.20"


def test_break_even_price_rounds_up_and_rejects_full_fee_rate():
    assert module.break_even_price("50", "1", "0.5") == "51.02"
    with pytest.raises(ValueError, match="小于 100%"):
        module.break_even_price("50", "100", "0")


def test_monthly_and_sku_summaries_group_orders():
    rows = [
        sample(),
        sample(**{
            "记录编号": "XY-002", "订单编号": "XY-ORDER-002", "成交日期": "2026-12-02",
            "商品/SKU": "二手蓝牙耳机", "买家实付金额(元)": "80", "商品成本(元)": "30",
            "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0",
            "售后回收金额(元)": "0", "实际平台费用(元)": "0",
        }),
    ]
    monthly = module.monthly_summary(rows)
    assert monthly["2026-11"]["订单数"] == 1
    assert monthly["2026-12"]["净收入(元)"] == "80.00"
    sku = module.sku_summary(rows)
    assert sku["二手蓝牙耳机"]["订单数"] == 2
    assert sku["二手蓝牙耳机"]["净利润(元)"] == "80.50"
    assert sku["二手蓝牙耳机"]["单均净利润(元)"] == "40.25"
    assert sku["二手蓝牙耳机"]["售后退款占比(%)"] == "5.56"
    assert monthly["2026-11"]["售后退款占比(%)"] == "10.00"


@pytest.mark.parametrize(
    "overrides, message",
    [
        ({"售后退款(元)": "101"}, "不能超过"),
        ({"平台费率(%)": "100"}, "小于 100%"),
        ({"平台费率(%)": "0.001"}, "小于 0.01%"),
        ({"商品成本(元)": "-1"}, "不能为负数"),
        ({"成交日期": "2026-13-01"}, "YYYY-MM-DD"),
        ({"订单状态": "神秘状态"}, "内置列表"),
        ({"买家实付金额(元)": "1e1000"}, "超出支持范围"),
    ],
)
def test_invalid_order_values_are_rejected(overrides, message):
    with pytest.raises(ValueError, match=message):
        module.normalize_order_row(sample(**overrides))


def test_load_rejects_oversized_ledger_without_modifying_file(tmp_path):
    path = tmp_path / "orders.json"
    with path.open("wb") as handle:
        handle.truncate(module.MAX_LEDGER_BYTES + 1)
    original = path.read_bytes()
    with pytest.raises(ValueError, match="50 MiB"):
        module.OrderStore(path)
    assert path.read_bytes() == original


def test_load_rejects_too_many_rows_before_normalizing_or_replacing_file(tmp_path, monkeypatch):
    path = tmp_path / "orders.json"
    payload = {
        "format": module.FORMAT,
        "version": module.VERSION,
        "orders": [sample(), sample(**{"记录编号": "XY-002", "订单编号": "XY-ORDER-002"})],
    }
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    original = path.read_bytes()
    monkeypatch.setattr(module, "MAX_LEDGER_ROWS", 1)
    with pytest.raises(ValueError, match="100000 条"):
        module.OrderStore(path)
    assert path.read_bytes() == original


def test_store_persists_updates_deletes_and_rejects_duplicate_ids(tmp_path):
    path = tmp_path / "orders.json"
    store = module.OrderStore(path)
    store.add(sample())
    loaded = module.OrderStore(path)
    assert loaded.rows == store.rows
    changed = dict(loaded.rows[0], **{"商品成本(元)": "35"})
    loaded.update("XY-001", changed)
    assert module.calculate_order(loaded.rows[0])["净利润(元)"] == "45.50"
    with pytest.raises(ValueError, match="已存在"):
        loaded.add(sample(**{"记录编号": "XY-001", "订单编号": "XY-OTHER"}))
    loaded.delete("XY-001")
    assert loaded.rows == []


def test_validate_rows_rejects_duplicate_record_ids():
    first = sample()
    duplicate = sample(**{"订单编号": "XY-ORDER-OTHER"})
    with pytest.raises(ValueError, match="记录编号重复"):
        module.OrderStore.validate_rows([first, duplicate])


def test_csv_roundtrip_has_bom_and_formula_safe_text(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    store.add(sample(**{"商品/SKU": "\ufeff=HYPERLINK(\"https://bad.example\",\"click\")"}))
    csv_path = tmp_path / "orders.csv"
    store.export_csv(csv_path)
    raw = csv_path.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    with csv_path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))["商品/SKU"]
    assert exported.startswith("'\ufeff=HYPERLINK")
    imported = module.OrderStore(tmp_path / "imported.json")
    assert imported.import_csv(csv_path) == 1
    assert imported.rows[0]["商品/SKU"].startswith("'\ufeff=")


def test_sku_summary_csv_formula_guard_handles_unicode_whitespace_and_bom(tmp_path):
    dangerous_values = [
        "=1+1",
        " +1+1",
        "\t-1+1",
        "\r@SUM(A1:A2)",
        "\ufeff=HYPERLINK(\"https://bad.example\",\"x\")",
        "\u2003+CMD()",
    ]
    rows = [
        sample(**{
            "记录编号": f"FORMULA-{index}",
            "订单编号": f"FORMULA-ORDER-{index}",
            "商品/SKU": value,
        })
        for index, value in enumerate(dangerous_values)
    ]
    path = tmp_path / "formula-prefixes.csv"
    module.export_sku_summary_csv(rows, path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = [row["商品/SKU"] for row in csv.DictReader(handle)]
    expected = [
        "'=1+1",
        "'+1+1",
        "'-1+1",
        "'@SUM(A1:A2)",
        "'\ufeff=HYPERLINK(\"https://bad.example\",\"x\")",
        "'+CMD()",
    ]
    # SKU summary export is sorted by SKU, not by the input row order.
    assert sorted(exported) == sorted(expected)


def test_csv_import_rejects_bad_rows_and_duplicate_records_atomically(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    store.add(sample())
    before = list(store.rows)
    bad = tmp_path / "bad.csv"
    with bad.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=module.FIELDS)
        writer.writeheader()
        writer.writerow(sample(**{"售后退款(元)": "200"}))
    with pytest.raises(ValueError, match="不能超过"):
        store.import_csv(bad)
    assert store.rows == before

    duplicate = tmp_path / "duplicate.csv"
    with duplicate.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=module.FIELDS)
        writer.writeheader()
        writer.writerow(sample())
    with pytest.raises(ValueError, match="已存在"):
        store.import_csv(duplicate)
    assert store.rows == before


def test_csv_import_summarizes_many_duplicate_ids_without_partial_write(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    existing = [
        sample(**{"记录编号": f"XY-{index:03d}", "订单编号": f"ORDER-{index:03d}"})
        for index in range(12)
    ]
    for row in existing:
        store.add(row)
    before = list(store.rows)
    duplicate = tmp_path / "many-duplicates.csv"
    with duplicate.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=module.FIELDS)
        writer.writeheader()
        writer.writerows(existing)

    with pytest.raises(ValueError) as exc:
        store.import_csv(duplicate)
    message = str(exc.value)
    assert "12 个" in message
    assert "XY-000" in message and "XY-009" in message
    assert "XY-010" not in message and "XY-011" not in message
    assert store.rows == before


def test_csv_import_summarizes_internal_duplicate_ids_without_partial_write(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    store.add(sample(**{"记录编号": "KEEP-001", "订单编号": "KEEP-ORDER"}))
    before = list(store.rows)
    duplicate = tmp_path / "internal-duplicates.csv"
    rows = [
        sample(**{"记录编号": f"IN-{index:03d}", "订单编号": f"IN-ORDER-{index:03d}"})
        for index in range(12)
    ]
    rows.extend(rows[:1])
    with duplicate.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=module.FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    with pytest.raises(ValueError) as exc:
        store.import_csv(duplicate)
    message = str(exc.value)
    assert "CSV 文件内部存在重复记录编号（1 个）" in message
    assert "IN-000" in message
    assert store.rows == before
    assert json.loads(store.path.read_text(encoding="utf-8"))["orders"] == before


def test_backup_restore_checks_sha256_before_replacing_data(tmp_path):
    source = module.OrderStore(tmp_path / "source.json")
    source.add(sample())
    backup = tmp_path / "backup.json"
    source.backup(backup)
    target = module.OrderStore(tmp_path / "target.json")
    target.add(sample(**{"记录编号": "XY-OLD", "订单编号": "XY-OLD-ORDER"}))
    target.restore(backup)
    assert target.rows == source.rows

    payload = json.loads(backup.read_text(encoding="utf-8"))
    payload["orders"][0]["商品成本(元)"] = "999"
    tampered = tmp_path / "tampered.json"
    tampered.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    before = list(target.rows)
    with pytest.raises(ValueError, match="SHA256"):
        target.restore(tampered)
    assert target.rows == before


def test_restore_rejects_oversized_backup_without_changing_current_data(tmp_path):
    target = module.OrderStore(tmp_path / "target.json")
    target.add(sample())
    before = list(target.rows)
    oversized = tmp_path / "oversized-backup.json"
    with oversized.open("wb") as handle:
        handle.truncate(module.MAX_BACKUP_BYTES + 1)
    with pytest.raises(ValueError, match="50 MiB"):
        target.restore(oversized)
    assert target.rows == before


def test_restore_rejects_backup_with_too_many_rows_without_changing_current_data(tmp_path, monkeypatch):
    source = module.OrderStore(tmp_path / "source.json")
    source.add(sample())
    source.add(sample(**{"记录编号": "XY-002", "订单编号": "XY-ORDER-002"}))
    backup = tmp_path / "two-orders.json"
    source.backup(backup)
    target = module.OrderStore(tmp_path / "target.json")
    target.add(sample(**{"记录编号": "XY-OLD", "订单编号": "XY-OLD-ORDER"}))
    before = list(target.rows)
    monkeypatch.setattr(module, "MAX_BACKUP_ROWS", 1)
    with pytest.raises(ValueError, match="100000 条"):
        target.restore(backup)
    assert target.rows == before


def test_failed_atomic_replace_preserves_original_file(tmp_path, monkeypatch):
    path = tmp_path / "orders.json"
    store = module.OrderStore(path)
    store.add(sample())
    original = path.read_bytes()
    monkeypatch.setattr(module.os, "replace", lambda *_: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        store.add(sample(**{"记录编号": "XY-002", "订单编号": "XY-ORDER-002"}))
    assert path.read_bytes() == original
    assert len(store.rows) == 1
    assert not list(tmp_path.glob("*.tmp"))


def test_multi_sku_rows_count_one_xianyu_order_but_sum_all_amounts():
    rows = [
        sample(**{
            "记录编号": "XY-101", "订单编号": "XY-MULTI-001",
            "商品/SKU": "手机壳", "买家实付金额(元)": "100",
            "商品成本(元)": "40", "售后退款(元)": "0",
            "订单状态": "已完成",
        }),
        sample(**{
            "记录编号": "XY-102", "订单编号": "XY-MULTI-001",
            "商品/SKU": "数据线", "买家实付金额(元)": "20",
            "商品成本(元)": "5", "售后退款(元)": "5",
            "订单状态": "售后中",
        }),
        sample(**{
            "记录编号": "XY-103", "订单编号": "XY-ORDER-OTHER",
            "商品/SKU": "手机壳", "买家实付金额(元)": "50",
            "商品成本(元)": "20", "售后退款(元)": "0",
            "订单状态": "已完成",
        }),
    ]

    monthly = module.monthly_summary(rows)["2026-11"]
    assert monthly["订单数"] == 2
    assert monthly["售后订单数"] == 1
    assert monthly["买家实付(元)"] == "170.00"
    assert monthly["售后退款(元)"] == "5.00"
    assert monthly["净收入(元)"] == "165.00"

    sku = module.sku_summary(rows)
    assert sku["手机壳"]["订单数"] == 2
    assert sku["手机壳"]["净收入(元)"] == "150.00"
    assert sku["数据线"]["订单数"] == 1
    assert sku["数据线"]["净收入(元)"] == "15.00"


def test_repeated_same_sku_lines_in_one_order_count_once():
    rows = [
        sample(**{
            "记录编号": "XY-201", "订单编号": "XY-ORDER-201",
            "商品/SKU": "同款收纳盒", "买家实付金额(元)": "30",
            "商品成本(元)": "10", "售后退款(元)": "0",
        }),
        sample(**{
            "记录编号": "XY-202", "订单编号": "XY-ORDER-201",
            "商品/SKU": "同款收纳盒", "买家实付金额(元)": "30",
            "商品成本(元)": "10", "售后退款(元)": "0",
        }),
    ]
    assert module.monthly_summary(rows)["2026-11"]["订单数"] == 1
    assert module.sku_summary(rows)["同款收纳盒"]["订单数"] == 1
    assert module.sku_summary(rows)["同款收纳盒"]["净收入(元)"] == "60.00"


def test_self_test_runs_without_gui():    module.self_test()



def test_csv_import_rejects_file_over_50_mib_without_changing_ledger(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    store.add(sample())
    before = list(store.rows)
    oversized = tmp_path / "oversized.csv"
    with oversized.open("wb") as handle:
        handle.truncate(module.MAX_CSV_BYTES + 1)
    with pytest.raises(ValueError, match="50 MiB"):
        store.import_csv(oversized)
    assert store.rows == before


def test_csv_import_rejects_non_utf8_atomically(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    store.add(sample())
    before = list(store.rows)
    invalid = tmp_path / "invalid-encoding.csv"
    invalid.write_bytes(bytes([0xFF, 0xFE, 0xFA]))
    with pytest.raises(ValueError, match="UTF-8"):
        store.import_csv(invalid)
    assert store.rows == before


def test_quarterly_summary_groups_calendar_quarters_and_counts_orders_once():
    rows = [
        sample(**{"记录编号": "Q1-A", "订单编号": "ORDER-Q1", "成交日期": "2026-01-05"}),
        sample(**{"记录编号": "Q1-B", "订单编号": "ORDER-Q1", "成交日期": "2026-03-31", "商品/SKU": "同订单另一明细", "买家实付金额(元)": "20", "商品成本(元)": "5"}),
        sample(**{"记录编号": "Q2-A", "订单编号": "ORDER-Q2", "成交日期": "2026-04-01", "售后退款(元)": "0", "订单状态": "已完成"}),
        sample(**{"记录编号": "Q4-A", "订单编号": "ORDER-Q4", "成交日期": "2026-12-31", "售后退款(元)": "0", "订单状态": "已完成"}),
    ]
    result = module.quarterly_summary(rows)
    assert list(result) == ["2026-Q1", "2026-Q2", "2026-Q4"]
    assert result["2026-Q1"]["订单数"] == 1
    assert result["2026-Q1"]["买家实付(元)"] == "120.00"
    assert result["2026-Q2"]["订单数"] == 1
    assert result["2026-Q4"]["订单数"] == 1


def test_quarterly_summary_handles_empty_rows():
    assert module.quarterly_summary([]) == {}


def test_quarterly_loss_rate_counts_combined_order_profit_not_detail_rows(tmp_path):
    zero_costs = {
        "包装成本(元)": "0", "发货运费(元)": "0", "平台费率(%)": "0",
        "平台固定费用(元)": "0", "实际平台费用(元)": "0", "推广费用(元)": "0",
        "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0",
        "售后回收金额(元)": "0", "订单状态": "已完成",
    }
    rows = [
        sample(**{**zero_costs, "记录编号": "LOSS-A1", "订单编号": "LOSS-ORDER-A", "成交日期": "2027-01-02", "买家实付金额(元)": "20", "商品成本(元)": "0"}),
        sample(**{**zero_costs, "记录编号": "LOSS-A2", "订单编号": "LOSS-ORDER-A", "成交日期": "2027-01-02", "商品/SKU": "第二明细", "买家实付金额(元)": "10", "商品成本(元)": "40"}),
        sample(**{**zero_costs, "记录编号": "LOSS-B1", "订单编号": "LOSS-ORDER-B", "成交日期": "2027-01-03", "买家实付金额(元)": "30", "商品成本(元)": "10"}),
        sample(**{**zero_costs, "记录编号": "LOSS-C1", "订单编号": "LOSS-ORDER-C", "成交日期": "2027-01-04", "买家实付金额(元)": "15", "商品成本(元)": "15"}),
    ]
    report = module.quarterly_summary(rows)["2027-Q1"]
    assert report["订单数"] == 3
    assert report["净利润(元)"] == "10.00"
    assert report["亏损订单数"] == 1
    assert report["亏损订单率(%)"] == "33.33"

    path = tmp_path / "quarterly-loss.csv"
    module.export_quarterly_summary_csv(rows, path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["亏损订单数"] == "1"
    assert exported["亏损订单率(%)"] == "50.00"
    assert "LOSS-ORDER" not in path.read_text(encoding="utf-8-sig")



def test_monthly_summary_exposes_after_sales_rate_and_profit_margin_with_zero_revenue_guard():
    rows = [
        sample(**{
            "记录编号": "MONTH-RATE-1", "订单编号": "MONTH-RATE-ORDER",
            "成交日期": "2026-11-05", "商品/SKU": "月报商品A",
            "买家实付金额(元)": "100", "商品成本(元)": "20",
            "包装成本(元)": "0", "发货运费(元)": "0", "平台费率(%)": "0",
            "平台固定费用(元)": "0", "实际平台费用(元)": "0", "推广费用(元)": "0",
            "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0",
            "售后回收金额(元)": "0", "订单状态": "已完成",
        }),
        sample(**{
            "记录编号": "MONTH-RATE-2", "订单编号": "MONTH-RATE-ORDER",
            "成交日期": "2026-11-05", "商品/SKU": "月报商品B",
            "买家实付金额(元)": "20", "商品成本(元)": "5",
            "包装成本(元)": "0", "发货运费(元)": "0", "平台费率(%)": "0",
            "平台固定费用(元)": "0", "实际平台费用(元)": "0", "推广费用(元)": "0",
            "售后退款(元)": "20", "售后补偿(元)": "0", "退货运费(元)": "0",
            "售后回收金额(元)": "0", "订单状态": "已退款",
        }),
        sample(**{
            "记录编号": "MONTH-ZERO-1", "订单编号": "MONTH-ZERO-ORDER",
            "成交日期": "2026-12-01", "商品/SKU": "零净收入商品",
            "买家实付金额(元)": "10", "商品成本(元)": "0",
            "实际平台费用(元)": "0", "售后退款(元)": "10", "订单状态": "已退款",
        }),
    ]
    monthly = module.monthly_summary(rows)
    november = monthly["2026-11"]
    assert november["订单数"] == 1
    assert november["售后订单数"] == 1
    assert november["售后订单率(%)"] == "100.00"
    assert november["净收入(元)"] == "100.00"
    assert november["净利润(元)"] == "75.00"
    assert november["净利润率(%)"] == "75.00"
    december = monthly["2026-12"]
    assert december["净收入(元)"] == "0.00"
    assert december["净利润率(%)"] == ""


def test_monthly_summary_csv_exports_aggregate_only_with_bom(tmp_path):
    store = module.OrderStore(tmp_path / "orders.json")
    store.add(sample(**{
        "记录编号": "MONTHLY-REFUND-CSV",
        "订单编号": "PRIVATE-ORDER-001",
        "买家备注": "PRIVATE-BUYER",
        "买家实付金额(元)": "100",
        "售后退款(元)": "12.5",
        "商品成本(元)": "20",
        "包装成本(元)": "0",
        "发货运费(元)": "0",
        "平台费率(%)": "0",
        "平台固定费用(元)": "0",
        "实际平台费用(元)": "0",
        "推广费用(元)": "0",
        "售后补偿(元)": "0",
        "退货运费(元)": "0",
        "售后回收金额(元)": "0",
    }))
    path = tmp_path / "monthly.csv"
    module.export_monthly_summary_csv(store.rows, path)
    raw = path.read_bytes()
    assert raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    text = raw.decode("utf-8-sig")
    assert "2026-11" in text
    assert "订单数" in text and "净利润(元)" in text
    assert "售后订单率(%)" in text and "净利润率(%)" in text
    assert "售后退款占比(%)" in text
    with path.open(encoding="utf-8-sig", newline="") as handle:
        monthly_row = next(csv.DictReader(handle))
    assert monthly_row["售后退款占比(%)"] == "12.50"
    assert "PRIVATE-ORDER-001" not in text
    assert "PRIVATE-BUYER" not in text


def test_monthly_summary_csv_empty_and_atomic_failure(tmp_path, monkeypatch):
    path = tmp_path / "monthly.csv"
    path.write_bytes(b"previous-report")
    module.export_monthly_summary_csv([], path)
    content = path.read_bytes()
    assert content.startswith(bytes([0xEF, 0xBB, 0xBF]))
    assert "月份" in content.decode("utf-8-sig")
    assert "2026-" not in content.decode("utf-8-sig")
    monkeypatch.setattr(module.os, "replace", lambda *_: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        module.export_monthly_summary_csv([], path)
    assert path.read_bytes() == content


def test_quarterly_summary_csv_exports_aggregate_only_with_bom(tmp_path):
    rows = [
        sample(**{"记录编号": "PRIVATE-LINE-1", "订单编号": "PRIVATE-ORDER-Q1", "买家备注": "PRIVATE-BUYER-Q1", "成交日期": "2026-01-05", "买家实付金额(元)": "100", "售后退款(元)": "0"}),
        sample(**{"记录编号": "PRIVATE-LINE-2", "订单编号": "PRIVATE-ORDER-Q1", "买家备注": "PRIVATE-BUYER-Q1", "成交日期": "2026-03-31", "商品/SKU": "第二明细", "买家实付金额(元)": "20", "售后退款(元)": "20", "商品成本(元)": "5"}),
        sample(**{"记录编号": "PRIVATE-LINE-3", "订单编号": "PRIVATE-ORDER-Q2", "买家备注": "PRIVATE-BUYER-Q2", "成交日期": "2026-04-01"}),
    ]
    quarterly = module.quarterly_summary(rows)
    assert quarterly["2026-Q1"]["售后退款占比(%)"] == "16.67"
    path = tmp_path / "quarterly.csv"
    module.export_quarterly_summary_csv(rows, path)
    raw = path.read_bytes()
    assert raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    text = raw.decode("utf-8-sig")
    assert "2026-Q1" in text and "2026-Q2" in text
    assert "订单数" in text and "净利润(元)" in text
    assert "售后退款占比(%)" in text
    assert "亏损订单数" in text and "亏损订单率(%)" in text
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = list(csv.DictReader(handle))
    assert exported[0]["售后退款占比(%)"] == "16.67"
    assert "PRIVATE-ORDER" not in text
    assert "PRIVATE-BUYER" not in text
    assert "PRIVATE-LINE" not in text
    assert "120.00" in text


def test_quarterly_summary_csv_empty_and_atomic_failure(tmp_path, monkeypatch):
    path = tmp_path / "quarterly.csv"
    path.write_bytes(b"previous-quarter-report")
    module.export_quarterly_summary_csv([], path)
    content = path.read_bytes()
    decoded = content.decode("utf-8-sig")
    assert content.startswith(bytes([0xEF, 0xBB, 0xBF]))
    assert "季度" in decoded and "2026-Q" not in decoded
    monkeypatch.setattr(module.os, "replace", lambda *_: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        module.export_quarterly_summary_csv([], path)
    assert path.read_bytes() == content


def test_month_over_month_compares_calendar_months_and_handles_zero_baseline():
    rows = [
        sample(**{"成交日期": "2026-12-02", "买家实付金额(元)": "120", "商品成本(元)": "20", "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0", "实际平台费用(元)": "0"}),
        sample(**{"记录编号": "XY-002", "订单编号": "XY-ORDER-002", "成交日期": "2027-01-03", "买家实付金额(元)": "80", "商品成本(元)": "20", "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0", "实际平台费用(元)": "0"}),
    ]
    report = module.month_over_month_summary(rows)
    assert report["2027-01"]["对比月份"] == "2026-12"
    assert report["2027-01"]["净收入(元)变化"] == "-40.00"
    assert report["2027-01"]["净收入(元)变化率(%)"] == "-33.33"
    assert report["2026-12"]["净利润(元)变化率(%)"] == ""


def test_month_over_month_missing_month_uses_immediately_previous_calendar_month():
    rows = [sample(**{"成交日期": "2026-03-10"}), sample(**{"记录编号": "XY-002", "订单编号": "XY-ORDER-002", "成交日期": "2026-05-10"})]
    report = module.month_over_month_summary(rows)
    assert report["2026-05"]["对比月份"] == "2026-04"
    assert report["2026-05"]["上月净收入(元)"] == "0.00"
    assert report["2026-05"]["净收入(元)变化率(%)"] == ""


def test_month_over_month_csv_exports_aggregate_only_with_bom_and_zero_baseline(tmp_path):
    rows = [
        sample(**{"记录编号": "PRIVATE-LINE-1", "订单编号": "PRIVATE-ORDER-1", "买家备注": "PRIVATE-BUYER-1",
                  "成交日期": "2026-12-02", "买家实付金额(元)": "120", "商品成本(元)": "20",
                  "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0",
                  "售后回收金额(元)": "0", "实际平台费用(元)": "0"}),
        sample(**{"记录编号": "PRIVATE-LINE-2", "订单编号": "PRIVATE-ORDER-2", "买家备注": "PRIVATE-BUYER-2",
                  "成交日期": "2027-01-03", "买家实付金额(元)": "80", "商品成本(元)": "20",
                  "售后退款(元)": "0", "售后补偿(元)": "0", "退货运费(元)": "0",
                  "售后回收金额(元)": "0", "实际平台费用(元)": "0"}),
    ]
    path = tmp_path / "month-over-month.csv"
    module.export_month_over_month_summary_csv(rows, path)
    raw = path.read_bytes()
    assert raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    text = raw.decode("utf-8-sig")
    assert "2027-01" in text and "2026-12" in text
    assert "-40.00" in text and "-33.33" in text
    assert "PRIVATE-ORDER" not in text
    assert "PRIVATE-BUYER" not in text
    assert "PRIVATE-LINE" not in text


def test_month_over_month_csv_empty_and_atomic_failure(tmp_path, monkeypatch):
    path = tmp_path / "month-over-month.csv"
    path.write_bytes(b"previous-report")
    module.export_month_over_month_summary_csv([], path)
    content = path.read_bytes()
    decoded = content.decode("utf-8-sig")
    assert content.startswith(bytes([0xEF, 0xBB, 0xBF]))
    assert "月份" in decoded and "变化率(%)" in decoded
    assert "2026-" not in decoded
    monkeypatch.setattr(module.os, "replace", lambda *_: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        module.export_month_over_month_summary_csv([], path)
    assert path.read_bytes() == content



def test_sku_summary_csv_is_bom_encoded_formula_safe_and_private(tmp_path):
    dangerous = '=HYPERLINK("https://bad.example","x")'
    rows = [
        sample(**{"记录编号": "PRIVATE-LINE-1", "订单编号": "PRIVATE-ORDER-1", "买家备注": "PRIVATE-BUYER-1", "商品/SKU": dangerous}),
        sample(**{"记录编号": "PRIVATE-LINE-2", "订单编号": "PRIVATE-ORDER-1", "买家备注": "PRIVATE-BUYER-2", "商品/SKU": dangerous, "买家实付金额(元)": "20", "商品成本(元)": "5"}),
    ]
    path = tmp_path / "sku-summary.csv"
    module.export_sku_summary_csv(rows, path)
    raw = path.read_bytes()
    assert raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    text = raw.decode("utf-8-sig")
    assert "'=HYPERLINK" in text
    assert "订单数" in text and "净利润(元)" in text
    assert "PRIVATE-ORDER" not in text and "PRIVATE-BUYER" not in text and "PRIVATE-LINE" not in text
    assert ",1," in text


def test_sku_summary_csv_empty_and_atomic_failure(tmp_path, monkeypatch):
    path = tmp_path / "sku-summary.csv"
    path.write_bytes(b"previous-report")
    module.export_sku_summary_csv([], path)
    content = path.read_bytes()
    assert content.startswith(bytes([0xEF, 0xBB, 0xBF]))
    assert "商品/SKU" in content.decode("utf-8-sig")
    monkeypatch.setattr(module.os, "replace", lambda *_: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        module.export_sku_summary_csv([], path)
    assert path.read_bytes() == content


def test_sku_summary_csv_ranks_highest_profit_first_with_stable_ties(tmp_path):
    rows = [
        sample(**{"记录编号": "XY-LOW", "订单编号": "ORDER-LOW", "商品/SKU": "低利润", "买家实付金额(元)": "30", "商品成本(元)": "20", "实际平台费用(元)": "0"}),
        sample(**{"记录编号": "XY-HIGH-B", "订单编号": "ORDER-HIGH-B", "商品/SKU": "乙高利润", "买家实付金额(元)": "100", "商品成本(元)": "10", "实际平台费用(元)": "0"}),
        sample(**{"记录编号": "XY-HIGH-A", "订单编号": "ORDER-HIGH-A", "商品/SKU": "甲高利润", "买家实付金额(元)": "100", "商品成本(元)": "10", "实际平台费用(元)": "0"}),
    ]
    path = tmp_path / "ranked-skus.csv"
    module.export_sku_summary_csv(rows, path)
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    # Python Unicode code-point ordering is deterministic across Windows locales.
    expected = sorted(["甲高利润", "乙高利润", "低利润"], key=lambda value: (-90 if "高利润" in value else -10, value))
    assert [line.split(",", 1)[0] for line in lines[1:]] == expected


def test_sku_summary_csv_includes_profit_margin_and_leaves_zero_revenue_blank(tmp_path):
    rows = [
        sample(**{
            "记录编号": "MARGIN-POS", "订单编号": "ORDER-MARGIN-POS",
            "商品/SKU": "正收入商品", "买家实付金额(元)": "100",
            "商品成本(元)": "25", "包装成本(元)": "0", "发货运费(元)": "0",
            "实际平台费用(元)": "0", "推广费用(元)": "0",
            "售后退款(元)": "0", "售后补偿(元)": "0",
            "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
        sample(**{
            "记录编号": "MARGIN-ZERO", "订单编号": "ORDER-MARGIN-ZERO",
            "商品/SKU": "零净收入商品", "买家实付金额(元)": "10",
            "商品成本(元)": "0", "实际平台费用(元)": "0",
            "售后退款(元)": "10", "售后补偿(元)": "0",
            "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
    ]
    path = tmp_path / "sku-margin.csv"
    module.export_sku_summary_csv(rows, path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        records = {row["商品/SKU"]: row for row in csv.DictReader(handle)}
    assert records["正收入商品"]["净收入(元)"] == "100.00"
    assert records["正收入商品"]["净利润(元)"] == "75.00"
    assert records["正收入商品"]["净利润率(%)"] == "75.00"
    assert records["正收入商品"]["单均净利润(元)"] == "75.00"
    assert records["零净收入商品"]["净收入(元)"] == "0.00"
    assert records["零净收入商品"]["净利润率(%)"] == ""

def test_sku_summary_tracks_unique_after_sales_orders_and_rate(tmp_path):
    rows = [
        sample(**{"记录编号": "AS-1", "订单编号": "ORDER-AS-1", "商品/SKU": "问题商品", "订单状态": "售后中"}),
        sample(**{"记录编号": "AS-2", "订单编号": "ORDER-AS-1", "商品/SKU": "问题商品", "订单状态": "已完成"}),
        sample(**{"记录编号": "AS-3", "订单编号": "ORDER-AS-2", "商品/SKU": "问题商品", "售后退款(元)": "5"}),
        sample(**{"记录编号": "AS-4", "订单编号": "ORDER-AS-3", "商品/SKU": "正常商品", "售后退款(元)": "0", "订单状态": "已完成"}),
    ]
    summary = module.sku_summary(rows)
    assert summary["问题商品"]["订单数"] == 2
    assert summary["问题商品"]["售后订单数"] == 2
    assert summary["正常商品"]["售后订单数"] == 0
    path = tmp_path / "sku-after-sales.csv"
    module.export_sku_summary_csv(rows, path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        records = {row["商品/SKU"]: row for row in csv.DictReader(handle)}
    assert records["问题商品"]["售后订单率(%)"] == "100.00"
    assert records["问题商品"]["售后订单数"] == "2"
    assert records["正常商品"]["售后订单率(%)"] == "0.00"
    text = path.read_text(encoding="utf-8-sig")
    assert "ORDER-AS-" not in text
    assert "AS-1" not in text


def test_sku_summary_ui_includes_after_sales_rate_and_profit_margin():
    rows = [
        sample(**{
            "记录编号": "UI-1", "订单编号": "UI-ORDER-1", "商品/SKU": "售后商品",
            "买家实付金额(元)": "100", "商品成本(元)": "25",
            "售后退款(元)": "20", "订单状态": "售后中", "实际平台费用(元)": "0",
        }),
        sample(**{
            "记录编号": "UI-2", "订单编号": "UI-ORDER-2", "商品/SKU": "零净收入商品",
            "买家实付金额(元)": "10", "商品成本(元)": "0",
            "售后退款(元)": "10", "订单状态": "已退款", "实际平台费用(元)": "0",
        }),
    ]
    lines = module.format_sku_summary_lines(rows)
    assert any("售后商品" in line and "售后 1 笔（100.00%）" in line for line in lines)
    assert any("售后商品" in line and "净利率" in line for line in lines)
    assert any("售后商品" in line and "单均净利润 ¥" in line for line in lines)
    assert any("零净收入商品" in line and "未计算（净收入为零）" in line for line in lines)
    assert all("UI-ORDER-" not in line and "UI-1" not in line for line in lines)


def test_refund_amount_ratio_zero_gross_guard_and_csv_export(tmp_path):
    row = sample(**{
        "记录编号": "ZERO-GROSS", "订单编号": "ZERO-GROSS-ORDER",
        "买家实付金额(元)": "0", "商品成本(元)": "0",
        "售后退款(元)": "0", "实际平台费用(元)": "0",
    })
    assert module.monthly_summary([row])["2026-11"]["售后退款占比(%)"] == ""
    assert module.sku_summary([row])["二手蓝牙耳机"]["售后退款占比(%)"] == ""
    path = tmp_path / "sku.csv"
    module.export_sku_summary_csv([row], path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["售后退款占比(%)"] == ""

def test_quarterly_refund_ratio_zero_gross_is_blank_in_summary_and_csv(tmp_path):
    row = sample(**{
        "记录编号": "QZERO-GROSS", "订单编号": "QZERO-ORDER",
        "成交日期": "2026-02-15", "买家实付金额(元)": "0",
        "商品成本(元)": "0", "售后退款(元)": "0",
        "实际平台费用(元)": "0",
    })
    summary = module.quarterly_summary([row])
    assert summary["2026-Q1"]["售后退款占比(%)"] == ""
    path = tmp_path / "quarterly-zero.csv"
    module.export_quarterly_summary_csv([row], path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["季度"] == "2026-Q1"
    assert exported["售后退款占比(%)"] == ""


def test_quarterly_refund_ratio_uses_weighted_totals_and_unique_order_count(tmp_path):
    rows = [
        sample(**{
            "记录编号": "QWEIGHT-1A", "订单编号": "QWEIGHT-ORDER-1",
            "成交日期": "2026-01-10", "买家实付金额(元)": "100",
            "商品成本(元)": "0", "售后退款(元)": "10",
            "实际平台费用(元)": "0",
        }),
        sample(**{
            "记录编号": "QWEIGHT-1B", "订单编号": "QWEIGHT-ORDER-1",
            "成交日期": "2026-03-20", "买家实付金额(元)": "300",
            "商品成本(元)": "0", "售后退款(元)": "0",
            "实际平台费用(元)": "0",
        }),
        sample(**{
            "记录编号": "QWEIGHT-2", "订单编号": "QWEIGHT-ORDER-2",
            "成交日期": "2026-02-12", "买家实付金额(元)": "100",
            "商品成本(元)": "0", "售后退款(元)": "20",
            "实际平台费用(元)": "0",
        }),
    ]
    summary = module.quarterly_summary(rows)["2026-Q1"]
    assert summary["订单数"] == 2
    assert summary["买家实付(元)"] == "500.00"
    assert summary["售后退款(元)"] == "30.00"
    # Ratio is total refunds / total gross, not the unweighted mean of row ratios.
    assert summary["售后退款占比(%)"] == "6.00"

    path = tmp_path / "weighted-quarter.csv"
    module.export_quarterly_summary_csv(rows, path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["订单数"] == "2"
    assert exported["售后退款占比(%)"] == "6.00"
    text = path.read_text(encoding="utf-8-sig")
    assert "QWEIGHT-ORDER" not in text and "QWEIGHT-1A" not in text


def test_monthly_summary_includes_average_net_profit_per_unique_order_and_csv(tmp_path):
    rows = [
        sample(**{
            "记录编号": "MONTH-AVG-1A", "订单编号": "MONTH-AVG-ORDER-1",
            "成交日期": "2026-11-10", "商品/SKU": "甲商品",
            "买家实付金额(元)": "100", "商品成本(元)": "20",
            "实际平台费用(元)": "0", "售后退款(元)": "0",
            "包装成本(元)": "0", "发货运费(元)": "0", "推广费用(元)": "0",
            "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
        sample(**{
            "记录编号": "MONTH-AVG-1B", "订单编号": "MONTH-AVG-ORDER-1",
            "成交日期": "2026-11-10", "商品/SKU": "乙商品",
            "买家实付金额(元)": "50", "商品成本(元)": "10",
            "实际平台费用(元)": "0", "售后退款(元)": "0",
            "包装成本(元)": "0", "发货运费(元)": "0", "推广费用(元)": "0",
            "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
        sample(**{
            "记录编号": "MONTH-AVG-2", "订单编号": "MONTH-AVG-ORDER-2",
            "成交日期": "2026-11-11", "商品/SKU": "丙商品",
            "买家实付金额(元)": "100", "商品成本(元)": "40",
            "实际平台费用(元)": "0", "售后退款(元)": "0",
            "包装成本(元)": "0", "发货运费(元)": "0", "推广费用(元)": "0",
            "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
    ]
    summary = module.monthly_summary(rows)["2026-11"]
    assert summary["订单数"] == 2
    assert summary["净利润(元)"] == "180.00"
    assert summary["单均净利润(元)"] == "90.00"

    path = tmp_path / "monthly-average-profit.csv"
    module.export_monthly_summary_csv(rows, path)
    raw = path.read_bytes()
    assert raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["订单数"] == "2"
    assert exported["单均净利润(元)"] == "90.00"
    text = raw.decode("utf-8-sig")
    assert "MONTH-AVG-ORDER" not in text and "MONTH-AVG-1A" not in text


def test_quarterly_summary_includes_average_net_profit_per_unique_order_and_csv(tmp_path):
    rows = [
        sample(**{
            "记录编号": "QAVG-1A", "订单编号": "QAVG-ORDER-1",
            "成交日期": "2026-01-10", "商品/SKU": "甲商品",
            "买家实付金额(元)": "100", "商品成本(元)": "20",
            "实际平台费用(元)": "0", "售后退款(元)": "0",
            "包装成本(元)": "0", "发货运费(元)": "0", "推广费用(元)": "0",
            "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
        sample(**{
            "记录编号": "QAVG-1B", "订单编号": "QAVG-ORDER-1",
            "成交日期": "2026-03-20", "商品/SKU": "乙商品",
            "买家实付金额(元)": "50", "商品成本(元)": "10",
            "实际平台费用(元)": "0", "售后退款(元)": "0",
            "包装成本(元)": "0", "发货运费(元)": "0", "推广费用(元)": "0",
            "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
        sample(**{
            "记录编号": "QAVG-2", "订单编号": "QAVG-ORDER-2",
            "成交日期": "2026-02-11", "商品/SKU": "丙商品",
            "买家实付金额(元)": "100", "商品成本(元)": "40",
            "实际平台费用(元)": "0", "售后退款(元)": "0",
            "包装成本(元)": "0", "发货运费(元)": "0", "推广费用(元)": "0",
            "售后补偿(元)": "0", "退货运费(元)": "0", "售后回收金额(元)": "0",
        }),
    ]
    summary = module.quarterly_summary(rows)["2026-Q1"]
    assert summary["订单数"] == 2
    assert summary["净利润(元)"] == "180.00"
    assert summary["单均净利润(元)"] == "90.00"

    path = tmp_path / "quarterly-average-profit.csv"
    module.export_quarterly_summary_csv(rows, path)
    raw = path.read_bytes()
    assert raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    with path.open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["订单数"] == "2"
    assert exported["单均净利润(元)"] == "90.00"
    text = raw.decode("utf-8-sig")
    assert "QAVG-ORDER" not in text and "QAVG-1A" not in text
