"""闲鱼数码质保与序列号指纹台账：本地追踪二手设备来源、质保和上架状态。"""
import os
import sys
import tkinter as tk
from datetime import date
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.license import require_license
from src.xianyu_device_warranty import (
    DEVICE_TYPES, FIELDS, STATES, DeviceWarrantyStore, self_test as core_self_test,
)

PRODUCT = "闲鱼数码质保与序列号指纹台账"


def default_data_path():
    base = Path(os.getenv("LOCALAPPDATA", str(Path.home())))
    return base / "MainlandBusinessTools" / "xianyu-device-warranty.json"


class App(tk.Tk):
    def __init__(self):
        require_license(PRODUCT)
        super().__init__()
        self.store = DeviceWarrantyStore.open_for_recovery(default_data_path())
        self.title(PRODUCT)
        self.geometry("1420x780")
        self.minsize(1120, 650)
        self.keyword_var = tk.StringVar(value="")
        self.state_var = tk.StringVar(value="全部")
        self.warranty_var = tk.StringVar(value="全部")
        self.summary_var = tk.StringVar(value="")
        ttk.Label(self, text=PRODUCT, font=("Microsoft YaHei UI", 18, "bold")).pack(
            anchor="w", padx=18, pady=(16, 4)
        )
        ttk.Label(
            self,
            text="登记二手数码设备采购来源、序列号指纹和质保期限；原始序列号只用于本次计算，不会写入台账。",
            foreground="#666",
        ).pack(anchor="w", padx=18, pady=(0, 8))
        ttk.Label(self, textvariable=self.summary_var).pack(anchor="w", padx=18, pady=(0, 10))

        filters = ttk.Frame(self, padding=(18, 0))
        filters.pack(fill="x", pady=(0, 8))
        ttk.Label(filters, text="关键词").pack(side="left")
        ttk.Entry(filters, textvariable=self.keyword_var, width=24).pack(side="left", padx=5)
        ttk.Label(filters, text="设备状态").pack(side="left", padx=(10, 0))
        ttk.Combobox(
            filters, textvariable=self.state_var,
            values=("全部", *STATES), state="readonly", width=10,
        ).pack(side="left", padx=5)
        ttk.Label(filters, text="质保状态").pack(side="left", padx=(10, 0))
        ttk.Combobox(
            filters, textvariable=self.warranty_var,
            values=("全部", "有效", "30天内到期", "已过保", "未开始", "未登记"),
            state="readonly", width=12,
        ).pack(side="left", padx=5)
        ttk.Button(filters, text="筛选 / 刷新", command=self.refresh).pack(side="left", padx=5)

        actions = ttk.Frame(self, padding=(18, 0))
        actions.pack(fill="x", pady=(0, 8))
        for label, command in (
            ("新增设备", self.add_record),
            ("修改选中", self.edit_record),
            ("删除选中", self.delete_record),
            ("导入 CSV", self.import_csv),
            ("导出 CSV", self.export_csv),
            ("导出筛选报表", self.export_report_csv),
            ("备份", self.backup),
            ("恢复", self.restore),
        ):
            ttk.Button(actions, text=label, command=command).pack(side="left", padx=(0, 6), pady=4)

        columns = (
            "记录编号", "采购日期", "品牌", "型号", "设备类别", "采购成本",
            "序列号后四位", "质保开始日", "质保结束日", "质保状态",
            "设备状态", "闲鱼商品编号", "销售日期",
        )
        frame = ttk.Frame(self, padding=(18, 0))
        frame.pack(fill="both", expand=True, pady=(0, 12))
        self.table = ttk.Treeview(frame, columns=columns, show="headings", height=23)
        widths = {
            "记录编号": 115, "采购日期": 95, "品牌": 90, "型号": 130, "设备类别": 90,
            "采购成本": 90, "序列号后四位": 95, "质保开始日": 95, "质保结束日": 95,
            "质保状态": 100, "设备状态": 80, "闲鱼商品编号": 120, "销售日期": 95,
        }
        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=widths[column], anchor="center", stretch=False)
        ybar = ttk.Scrollbar(frame, orient="vertical", command=self.table.yview)
        xbar = ttk.Scrollbar(frame, orient="horizontal", command=self.table.xview)
        self.table.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self.table.grid(row=0, column=0, sticky="nsew")
        ybar.grid(row=0, column=1, sticky="ns")
        xbar.grid(row=1, column=0, sticky="ew")
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        self.refresh()

    def selected_id(self):
        selected = self.table.selection()
        if not selected:
            raise ValueError("请先选择一条设备记录")
        return self.table.item(selected[0], "values")[0]

    def refresh(self):
        if self.store.read_only:
            self.summary_var.set(
                f"只读恢复模式：{self.store.load_error or '设备台账无法读取'}。请使用有效备份恢复；原始文件不会被覆盖。"
            )
            rows = []
        else:
            try:
                state = None if self.state_var.get() == "全部" else self.state_var.get()
                warranty = None if self.warranty_var.get() == "全部" else self.warranty_var.get()
                rows = self.store.report_rows(self.keyword_var.get(), state, warranty)
                summary = self.store.summary()
            except Exception as exc:
                messagebox.showerror("筛选失败", str(exc))
                return
            self.summary_var.set(
                f"设备：{summary['记录数']}    采购成本合计：¥{summary['采购总成本']}    "
                f"30天内到期：{summary['30天内到期']}    已过保：{summary['已过保']}    "
                f"有效质保：{summary['有效质保']}"
            )
        for child in self.table.get_children():
            self.table.delete(child)
        for row in rows:
            self.table.insert("", "end", values=tuple(row.get(column, "") for column in self.table["columns"]))

    def record_dialog(self, existing=None):
        values = dict(existing or {
            "记录编号": "",
            "采购日期": date.today().isoformat(),
            "品牌": "",
            "型号": "",
            "设备类别": "手机",
            "采购来源": "",
            "采购成本": "0",
            "序列号": "",
            "质保开始日": "",
            "质保结束日": "",
            "质保渠道": "",
            "凭证路径": "",
            "闲鱼商品编号": "",
            "销售日期": "",
            "订单编号": "",
            "设备状态": "在库",
            "备注": "",
        })
        values["序列号"] = ""
        window = tk.Toplevel(self)
        window.title("修改设备记录" if existing else "新增设备记录")
        window.geometry("620x760")
        window.transient(self)
        window.grab_set()
        variables = {}
        for index, field in enumerate(FIELDS):
            label = "序列号（只计算指纹，不保存原文）" if field == "序列号" else field
            ttk.Label(window, text=label).grid(row=index, column=0, sticky="e", padx=10, pady=4)
            variable = tk.StringVar(value=str(values.get(field, "")))
            if field == "设备类别":
                widget = ttk.Combobox(window, textvariable=variable, values=DEVICE_TYPES, state="readonly", width=42)
            elif field == "设备状态":
                widget = ttk.Combobox(window, textvariable=variable, values=STATES, state="readonly", width=42)
            else:
                widget = ttk.Entry(window, textvariable=variable, width=45)
            if existing and field == "记录编号":
                widget.configure(state="readonly")
            widget.grid(row=index, column=1, sticky="ew", padx=10, pady=4)
            variables[field] = variable

        ttk.Label(
            window,
            text="修改时序列号留空会保留原指纹；如需更换，请输入新序列号。原始号码不会保存。",
            foreground="#666",
            wraplength=560,
        ).grid(row=len(FIELDS), column=0, columnspan=2, sticky="w", padx=14, pady=8)

        def save():
            row = {field: variable.get() for field, variable in variables.items()}
            try:
                if existing:
                    self.store.update(existing["记录编号"], row)
                else:
                    self.store.add(row)
                window.destroy()
                self.refresh()
            except Exception as exc:
                messagebox.showerror("保存失败", str(exc), parent=window)

        ttk.Button(window, text="保存", command=save).grid(row=len(FIELDS) + 1, column=1, sticky="e", padx=10, pady=12)
        window.columnconfigure(1, weight=1)

    def add_record(self):
        self.record_dialog()

    def edit_record(self):
        try:
            record_id = self.selected_id()
            existing = next(row for row in self.store.records if row["记录编号"] == record_id)
            self.record_dialog(existing)
        except Exception as exc:
            messagebox.showwarning("无法修改", str(exc))

    def delete_record(self):
        try:
            record_id = self.selected_id()
            if not messagebox.askyesno("确认删除", f"确定删除设备记录 {record_id}？", parent=self):
                return
            self.store.delete(record_id)
            self.refresh()
        except Exception as exc:
            messagebox.showwarning("无法删除", str(exc))

    def import_csv(self):
        path = filedialog.askopenfilename(
            title="选择设备 CSV", filetypes=[("CSV 文件", "*.csv"), ("所有文件", "*.*")]
        )
        if not path:
            return
        try:
            count = self.store.import_csv(path)
            self.refresh()
            messagebox.showinfo("导入完成", f"成功导入 {count} 条设备记录。", parent=self)
        except Exception as exc:
            messagebox.showerror("导入失败", str(exc), parent=self)

    def export_csv(self):
        path = filedialog.asksaveasfilename(
            title="导出设备台账", defaultextension=".csv",
            filetypes=[("CSV 文件", "*.csv")],
        )
        if not path:
            return
        try:
            self.store.export_csv(path)
            messagebox.showinfo("导出完成", f"已导出脱敏台账：{path}", parent=self)
        except Exception as exc:
            messagebox.showerror("导出失败", str(exc), parent=self)

    def export_report_csv(self):
        path = filedialog.asksaveasfilename(
            title="导出筛选质保报表", initialfile="数码设备质保筛选报表.csv",
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")],
        )
        if not path:
            return
        try:
            state = None if self.state_var.get() == "全部" else self.state_var.get()
            warranty = None if self.warranty_var.get() == "全部" else self.warranty_var.get()
            count = self.store.export_report_csv(path, self.keyword_var.get(), state, warranty)
            messagebox.showinfo(
                "报表导出完成",
                f"已导出 {count} 条筛选结果。报表包含质保状态和剩余天数，不是重新导入模板。",
                parent=self,
            )
        except Exception as exc:
            messagebox.showerror("报表导出失败", str(exc), parent=self)

    def backup(self):
        path = filedialog.asksaveasfilename(
            title="备份设备台账", defaultextension=".json",
            filetypes=[("JSON 备份", "*.json")],
        )
        if not path:
            return
        try:
            self.store.backup(path)
            messagebox.showinfo("备份完成", "备份已生成并写入 SHA256 校验值。", parent=self)
        except Exception as exc:
            messagebox.showerror("备份失败", str(exc), parent=self)

    def restore(self):
        path = filedialog.askopenfilename(
            title="选择设备备份", filetypes=[("JSON 备份", "*.json"), ("所有文件", "*.*")]
        )
        if not path:
            return
        if not messagebox.askyesno("确认恢复", "恢复将替换当前设备台账。建议先备份当前数据，是否继续？", parent=self):
            return
        try:
            self.store.restore(path)
            self.refresh()
            messagebox.showinfo("恢复完成", "备份校验通过，设备台账已恢复。", parent=self)
        except Exception as exc:
            messagebox.showerror("恢复失败", str(exc), parent=self)


def self_test():
    core_self_test()


if __name__ == "__main__":
    if "--self-test" in sys.argv or os.getenv("MAINLAND_EXE_SELF_TEST") == "1":
        self_test()
        os._exit(0)
    App().mainloop()
