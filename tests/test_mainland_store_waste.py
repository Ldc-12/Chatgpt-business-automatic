import csv
import json
from datetime import date, timedelta

import pytest

from src import store_waste as module


def row(record_id="W001", **overrides):
    values = {
        "记录编号": record_id,
        "报损日期": date.today().isoformat(),
        "门店": "一号店",
        "SKU": "SKU001",
        "商品名称": "牛奶",
        "分类": "食品",
        "损耗类型": "过期报废",
        "数量": "2",
        "单位": "盒",
        "单位成本": "3.50",
        "可回收金额": "1.00",
        "责任人": "张三",
        "处理状态": "待复核",
        "备注": "",
    }
    values.update(overrides)
    return values


def write_csv(path, rows, fields=None, encoding="utf-8-sig"):
    with path.open("w", encoding=encoding, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields or module.FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def test_normalize_and_calculate_net_loss():
    record = module.normalize_record(row())
    report = module.calculate_record(record)
    assert report["损耗成本"] == "7.00"
    assert report["净损耗金额"] == "6.00"


def test_add_update_delete_and_reload_persistence(tmp_path):
    path = tmp_path / "waste.json"
    store = module.WasteStore(path)
    store.add(row())
    store.update("W001", row(商品名称="低温奶", 处理状态="已确认"))
    loaded = module.WasteStore(path)
    assert loaded.records[0]["商品名称"] == "低温奶"
    assert loaded.records[0]["处理状态"] == "已确认"
    loaded.delete("W001")
    assert module.WasteStore(path).records == []


def test_duplicate_record_id_is_case_insensitive(tmp_path):
    store = module.WasteStore(tmp_path / "waste.json")
    store.add(row("Waste-A"))
    with pytest.raises(ValueError, match="已存在"):
        store.add(row("waste-a"))


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"数量": "0"}, "数量"),
        ({"数量": "-1"}, "数量"),
        ({"数量": "NaN"}, "数量"),
        ({"单位成本": "Infinity"}, "单位成本"),
        ({"可回收金额": "8"}, "可回收金额"),
        ({"损耗类型": "未知"}, "损耗类型"),
        ({"报损日期": (date.today() + timedelta(days=1)).isoformat()}, "不能晚于今天"),
    ],
)
def test_invalid_records_are_rejected(overrides, message):
    with pytest.raises(ValueError, match=message):
        module.normalize_record(row(**overrides))


def test_csv_roundtrip_formula_protection_and_gb18030(tmp_path):
    store = module.WasteStore(tmp_path / "source.json")
    store.add(row(商品名称="=HYPERLINK('x')", 备注="  @SUM(A1:A2)"))
    store.add(row("W002", SKU="SKU002", 备注="'@SUM(B1:B2)"))
    exported = tmp_path / "export.csv"
    store.export_csv(exported)
    raw = exported.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    assert "'=HYPERLINK" in text
    assert "'@SUM" in text
    assert module.spreadsheet_safe("  @SUM(A1:A2)") == "'  @SUM(A1:A2)"
    assert module.spreadsheet_safe("'@SUM(B1:B2)") == "''@SUM(B1:B2)"
    assert module.restore_spreadsheet_text("''@SUM(B1:B2)") == "'@SUM(B1:B2)"

    restored = module.WasteStore(tmp_path / "restored.json")
    assert restored.import_csv(exported) == 2
    assert restored.records[0]["商品名称"] == store.records[0]["商品名称"]
    assert restored.records[0]["备注"] == store.records[0]["备注"]
    assert restored.records[1]["备注"] == "'@SUM(B1:B2)"

    gb = tmp_path / "gb.csv"
    write_csv(gb, [row("W002", 商品名称="牛奶报损")], encoding="gb18030")
    other = module.WasteStore(tmp_path / "gb.json")
    assert other.import_csv(gb) == 1
    assert other.records[0]["商品名称"] == "牛奶报损"


def test_csv_import_is_atomic_for_duplicate_and_bad_headers(tmp_path):
    store = module.WasteStore(tmp_path / "waste.json")
    store.add(row())
    original = list(store.records)
    duplicate = tmp_path / "duplicate.csv"
    write_csv(duplicate, [row("W002"), row("w002")])
    with pytest.raises(ValueError, match="重复"):
        store.import_csv(duplicate)
    bad = tmp_path / "bad.csv"
    bad.write_text("记录编号,商品名称\nW003,缺少字段", encoding="utf-8-sig")
    with pytest.raises(ValueError, match="表头"):
        store.import_csv(bad)
    assert store.records == original
    assert module.WasteStore(store.path).records == original


def test_csv_import_rejects_existing_id_without_partial_append(tmp_path):
    store = module.WasteStore(tmp_path / "waste.json")
    store.add(row())
    source = tmp_path / "duplicate-existing.csv"
    write_csv(source, [row("W002"), row("W001")])
    with pytest.raises(ValueError, match="已存在"):
        store.import_csv(source)
    assert [item["记录编号"] for item in store.records] == ["W001"]


def test_csv_size_guard_rejects_before_reading(tmp_path):
    source = tmp_path / "oversized.csv"
    with source.open("wb") as handle:
        handle.truncate(module.MAX_CSV_BYTES + 1)
    store = module.WasteStore(tmp_path / "waste.json")
    with pytest.raises(ValueError, match="25 MiB"):
        store.import_csv(source)


def test_backup_restore_and_checksum_tamper_rejection(tmp_path):
    path = tmp_path / "waste.json"
    store = module.WasteStore(path)
    store.add(row())
    backup = tmp_path / "backup.json"
    store.backup(backup)
    store.add(row("W002", SKU="SKU002"))
    store.restore(backup)
    assert len(module.WasteStore(path).records) == 1

    payload = json.loads(backup.read_text(encoding="utf-8"))
    payload["records"][0]["商品名称"] = "被篡改"
    tampered = tmp_path / "tampered.json"
    tampered.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    before = path.read_bytes()
    with pytest.raises(ValueError, match="SHA256"):
        store.restore(tampered)
    assert path.read_bytes() == before
    assert len(store.records) == 1


def test_failed_atomic_write_preserves_disk_and_memory(tmp_path, monkeypatch):
    path = tmp_path / "waste.json"
    store = module.WasteStore(path)
    store.add(row())
    before_bytes = path.read_bytes()
    before_records = list(store.records)

    def fail_replace(*args, **kwargs):
        raise OSError("simulated replace failure")

    monkeypatch.setattr(module.os, "replace", fail_replace)
    with pytest.raises(OSError, match="simulated"):
        store.add(row("W002", SKU="SKU002"))
    assert path.read_bytes() == before_bytes
    assert store.records == before_records
    assert list(tmp_path.glob(".waste.json.*.tmp")) == []


def test_period_summary_and_category_loss_type_breakdown(tmp_path):
    store = module.WasteStore(tmp_path / "waste.json")
    store.add(row("W001", 报损日期="2026-11-02", 数量="2", 单位成本="3.50", 可回收金额="1"))
    store.add(row("W002", 报损日期="2026-11-15", 分类="日用品", 损耗类型="破损", 数量="3", 单位成本="2", 可回收金额="0", 处理状态="已确认"))
    store.add(row("W003", 报损日期="2026-10-20", SKU="SKU003", 数量="1", 单位成本="5", 可回收金额="0"))
    summary = store.summary("2026-11-01", "2026-11-30")
    assert summary["记录数"] == 2
    assert summary["损耗成本"] == "13.00"
    assert summary["净损耗金额"] == "12.00"
    grouped = store.summary_rows("2026-11-01", "2026-11-30")
    assert len(grouped) == 2
    assert {item["损耗类型"] for item in grouped} == {"过期报废", "破损"}


def test_invalid_period_rejected(tmp_path):
    store = module.WasteStore(tmp_path / "waste.json")
    with pytest.raises(ValueError, match="开始日期"):
        store.report_rows("2026-12-01", "2026-11-01")


def test_read_only_recovery_mode_preserves_corrupt_original_and_restores_valid_backup(tmp_path):
    path = tmp_path / "waste.json"
    path.write_text("{broken", encoding="utf-8")
    before = path.read_bytes()
    recovery = module.WasteStore.open_for_recovery(path)
    assert recovery.read_only is True
    with pytest.raises(ValueError, match="只读恢复模式"):
        recovery.add(row())
    assert path.read_bytes() == before

    source = module.WasteStore(tmp_path / "source.json")
    source.add(row())
    backup = tmp_path / "valid-backup.json"
    source.backup(backup)
    recovery.restore(backup)
    assert recovery.read_only is False
    assert recovery.records[0]["记录编号"] == "W001"
    assert module.WasteStore(path).records == recovery.records
