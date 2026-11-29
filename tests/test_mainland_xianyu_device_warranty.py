import csv
import json
from datetime import date, timedelta

import pytest

from src import xianyu_device_warranty as module


def row(record_id="D001", **overrides):
    values = {
        "记录编号": record_id,
        "采购日期": date.today().isoformat(),
        "品牌": "Apple",
        "型号": "iPhone 15 Pro",
        "设备类别": "手机",
        "采购来源": "本地回收商",
        "采购成本": "3200",
        "序列号": "SN-DEVICE-2026-0001",
        "质保开始日": date.today().isoformat(),
        "质保结束日": (date.today() + timedelta(days=45)).isoformat(),
        "质保渠道": "官方",
        "凭证路径": "",
        "闲鱼商品编号": "XY-001",
        "销售日期": "",
        "订单编号": "",
        "设备状态": "在库",
        "备注": "",
    }
    values.update(overrides)
    return values


def write_csv(path, rows, fields=None, encoding="utf-8-sig"):
    with path.open("w", encoding=encoding, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields or module.EXPORT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def test_serial_is_hashed_and_never_persisted_as_plaintext(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    saved = store.add(row())
    assert len(saved["序列号指纹"]) == 64
    assert saved["序列号后四位"] == "0001"
    assert "序列号" not in saved
    assert "SN-DEVICE-2026-0001" not in store.path.read_text(encoding="utf-8")


def test_duplicate_serial_fingerprint_is_rejected_case_insensitively(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row())
    with pytest.raises(ValueError, match="序列号"):
        store.add(row("D002", 序列号=" sn-device-2026-0001 "))


def test_duplicate_record_id_is_rejected_case_insensitively(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row("Device-A"))
    with pytest.raises(ValueError, match="记录编号"):
        store.add(row("device-a", 序列号="SN-DEVICE-2026-0002"))


def test_update_keeps_existing_serial_fingerprint_when_input_is_blank(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    original = store.add(row())
    updated = store.update("D001", {"备注": "已核验外观", "序列号": ""})
    assert updated["序列号指纹"] == original["序列号指纹"]
    assert updated["序列号后四位"] == "0001"
    assert updated["备注"] == "已核验外观"


def test_update_rejects_serial_fingerprint_used_by_another_device(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row("D001", 序列号="SN-DEVICE-2026-0001"))
    store.add(row("D002", 序列号="SN-DEVICE-2026-0002"))
    with pytest.raises(ValueError, match="序列号"):
        store.update("D002", {"序列号": "SN-DEVICE-2026-0001"})


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"采购成本": "-1"}, "采购成本"),
        ({"采购成本": "NaN"}, "采购成本"),
        ({"设备类别": "未知设备"}, "设备类别"),
        ({"设备状态": "未知状态"}, "设备状态"),
        ({"序列号": "A"}, "序列号"),
        ({"序列号": "SN-含空格\n注入"}, "序列号"),
        ({"采购日期": (date.today() + timedelta(days=1)).isoformat()}, "不能晚于今天"),
        ({"质保开始日": date.today().isoformat(), "质保结束日": ""}, "必须同时填写"),
        ({"质保开始日": (date.today() + timedelta(days=10)).isoformat(), "质保结束日": date.today().isoformat()}, "不能早于开始日"),
        ({"销售日期": (date.today() - timedelta(days=1)).isoformat()}, "不能早于采购日期"),
        ({"设备状态": "已售出", "销售日期": ""}, "必须填写销售日期"),
    ],
)
def test_invalid_device_records_are_rejected(overrides, message):
    with pytest.raises(ValueError, match=message):
        module.normalize_record(row(**overrides))


def test_warranty_state_and_due_day_calculation():
    today = date(2026, 11, 29)
    record = module.normalize_record(row(
        质保开始日="2026-10-01", 质保结束日="2026-12-29"
    ))
    assert module.warranty_state(record, today=today) == "30天内到期"
    assert module.days_to_warranty_end(record, today=today) == 30
    assert module.warranty_state(record, today=date(2026, 12, 30)) == "已过保"
    assert module.warranty_state(record, today=date(2026, 9, 1)) == "未开始"
    assert module.warranty_state({**record, "质保开始日": "", "质保结束日": ""}, today=today) == "未登记"


def test_csv_roundtrip_masks_serial_and_protects_spreadsheet_formulas(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "source.json")
    store.add(row(备注="=HYPERLINK('x')"))
    export_path = tmp_path / "export.csv"
    store.export_csv(export_path)
    raw = export_path.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    assert b"SN-DEVICE-2026-0001" not in raw
    text = raw.decode("utf-8-sig")
    assert "'=HYPERLINK" in text
    assert "序列号指纹" in text
    assert "0001" in text

    restored = module.DeviceWarrantyStore(tmp_path / "restored.json")
    assert restored.import_csv(export_path) == 1
    assert restored.records[0]["序列号指纹"] == store.records[0]["序列号指纹"]
    assert restored.records[0]["备注"] == "=HYPERLINK('x')"


def test_csv_import_accepts_gb18030_raw_serial_and_hashes_it(tmp_path):
    source = tmp_path / "devices-gb.csv"
    values = row("D002", 序列号="SN-DEVICE-2026-0088")
    write_csv(source, [values], encoding="gb18030")
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    assert store.import_csv(source) == 1
    assert store.records[0]["序列号后四位"] == "0088"
    assert "SN-DEVICE-2026-0088" not in store.path.read_text(encoding="utf-8")


def test_csv_import_rejects_duplicate_ids_fingerprints_and_bad_headers_atomically(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row("D001"))
    before = list(store.records)

    duplicate_id = tmp_path / "duplicate-id.csv"
    write_csv(duplicate_id, [row("D002", 序列号="SN-DEVICE-2026-0002"), row("d002", 序列号="SN-DEVICE-2026-0003")])
    with pytest.raises(ValueError, match="重复记录编号"):
        store.import_csv(duplicate_id)

    duplicate_serial = tmp_path / "duplicate-serial.csv"
    write_csv(duplicate_serial, [row("D003"), row("D004")])
    with pytest.raises(ValueError, match="重复序列号"):
        store.import_csv(duplicate_serial)

    bad_header = tmp_path / "bad.csv"
    bad_header.write_text("记录编号,品牌\nD005,Apple", encoding="utf-8-sig")
    with pytest.raises(ValueError, match="表头"):
        store.import_csv(bad_header)
    assert store.records == before
    assert module.DeviceWarrantyStore(store.path).records == before


def test_csv_import_rejects_existing_serial_without_partial_append(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row("D001"))
    source = tmp_path / "existing.csv"
    write_csv(source, [row("D002")])
    with pytest.raises(ValueError, match="已登记序列号"):
        store.import_csv(source)
    assert [item["记录编号"] for item in store.records] == ["D001"]


def test_csv_size_guard_rejects_before_reading(tmp_path, monkeypatch):
    source = tmp_path / "oversized.csv"
    with source.open("wb") as handle:
        handle.truncate(module.MAX_CSV_BYTES + 1)
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    with pytest.raises(ValueError, match="20 MiB"):
        store.import_csv(source)


def test_backup_restore_and_checksum_tamper_rejection(tmp_path):
    path = tmp_path / "devices.json"
    store = module.DeviceWarrantyStore(path)
    store.add(row())
    backup = tmp_path / "backup.json"
    store.backup(backup)
    store.add(row("D002", 序列号="SN-DEVICE-2026-0002"))
    store.restore(backup)
    assert len(module.DeviceWarrantyStore(path).records) == 1

    payload = json.loads(backup.read_text(encoding="utf-8"))
    payload["records"][0]["型号"] = "被篡改"
    tampered = tmp_path / "tampered.json"
    tampered.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    before = path.read_bytes()
    with pytest.raises(ValueError, match="SHA256"):
        store.restore(tampered)
    assert path.read_bytes() == before
    assert len(store.records) == 1


def test_corrupt_ledger_enters_read_only_recovery_and_restores_valid_backup(tmp_path):
    path = tmp_path / "devices.json"
    path.write_text("{broken", encoding="utf-8")
    before = path.read_bytes()
    recovery = module.DeviceWarrantyStore.open_for_recovery(path)
    assert recovery.read_only is True
    with pytest.raises(ValueError, match="只读恢复模式"):
        recovery.add(row())
    assert path.read_bytes() == before

    source = module.DeviceWarrantyStore(tmp_path / "source.json")
    source.add(row())
    backup = tmp_path / "valid.json"
    source.backup(backup)
    recovery.restore(backup)
    assert recovery.read_only is False
    assert recovery.records[0]["序列号后四位"] == "0001"


def test_failed_atomic_write_preserves_disk_and_memory(tmp_path, monkeypatch):
    path = tmp_path / "devices.json"
    store = module.DeviceWarrantyStore(path)
    store.add(row())
    before_bytes = path.read_bytes()
    before_records = list(store.records)

    def fail_replace(*args, **kwargs):
        raise OSError("simulated replace failure")

    monkeypatch.setattr(module.os, "replace", fail_replace)
    with pytest.raises(OSError, match="simulated"):
        store.add(row("D002", 序列号="SN-DEVICE-2026-0002"))
    assert path.read_bytes() == before_bytes
    assert store.records == before_records
    assert list(tmp_path.glob(".devices.json.*.tmp")) == []


def test_summary_search_and_status_filter(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row("D001", 质保结束日=(date.today() + timedelta(days=10)).isoformat()))
    store.add(row("D002", 序列号="SN-DEVICE-2026-0002", 设备状态="已售出", 销售日期=date.today().isoformat()))
    summary = store.summary()
    assert summary["记录数"] == 2
    assert summary["30天内到期"] == 1
    assert summary["设备状态"]["已售出"] == 1
    assert len(store.report_rows(keyword="Apple", state="在库")) == 1
    assert len(store.search("0002")) == 1


def test_self_test_entrypoint_creates_local_backup_and_redacted_export():
    module.self_test()



def test_update_replaces_serial_fingerprint_when_new_serial_is_entered(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    original = store.add(row())
    updated = store.update("D001", {"序列号": "SN-DEVICE-2026-9999"})
    assert updated["序列号指纹"] != original["序列号指纹"]
    assert updated["序列号后四位"] == "9999"



def test_filtered_report_csv_exports_only_matching_rows_and_redacts_serial(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    due = (date.today() + timedelta(days=10)).isoformat()
    store.add(row(
        "D001",
        型号='=HYPERLINK("https://example.invalid","open")',
        质保结束日=due,
    ))
    store.add(row(
        "D002",
        序列号="SN-DEVICE-2026-0002",
        设备状态="已售出",
        销售日期=date.today().isoformat(),
        质保结束日=(date.today() + timedelta(days=60)).isoformat(),
    ))

    report = tmp_path / "filtered-report.csv"
    count = store.export_report_csv(
        report, keyword="Apple", state="在库", warranty="30天内到期"
    )

    with report.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert count == 1
    assert len(rows) == 1
    assert rows[0]["记录编号"] == "D001"
    assert rows[0]["质保状态"] == "30天内到期"
    assert rows[0]["剩余质保天数"] == "10"
    assert rows[0]["序列号"] == ""
    assert rows[0]["型号"].startswith("'=HYPERLINK(")
    assert b"SN-DEVICE-2026-0001" not in report.read_bytes()


def test_filtered_report_csv_writes_header_when_no_rows_match(tmp_path):
    store = module.DeviceWarrantyStore(tmp_path / "devices.json")
    store.add(row("D001"))
    report = tmp_path / "empty-report.csv"

    assert store.export_report_csv(report, warranty="已过保") == 0
    with report.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == module.REPORT_FIELDS
        assert list(reader) == []
