"""门店损耗报损与毛利影响分析助手：本地登记损耗并量化净损耗成本。"""
import os
import sys
import tkinter as tk
from datetime import date
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.license import require_license
from src.store_waste import FIELDS, LOSS_TYPES, STATES, WasteStore, self_test as core_self_test

PRODUCT = "门店损耗报损与毛利影响分析助手"


def default_data_path():
    base = Path(os.getenv("LOCALAPPDATA", str(Path.home())))
    return base / "MainlandBusinessTools" / "store-waste.json"


class App(tk.Tk):
    def __init__(self):
        require_license(PRODUCT)
        super().__init__()
        self.store = WasteStore.open_for_recovery(default_data_path())
        self.title(PRODUCT)
        self.geometry("1380x760")
        self.minsize(1100, 620)
        self.search_var = tk.StringVar(value="")
        self.start_var = tk.StringVar(value=date.today().replace(day=1).isoformat())
        self.end_var = tk.StringVar(value=date.today().isoformat())
        self.summary_var = tk.StringVar(value="")

        ttk.Label(self, text=PRODUCT, font=("Microsoft YaHei UI", 18, "bold")).pack(
            anchor="w", padx=18, pady=(16, 4)
        )
        ttk.Label(
            self,
            text="记录过期、破损、丢失、盘亏和制作损耗；按成本减可回收金额估算净损耗。",
            foreground="#666",
        ).pack(anchor="w", padx=18, pady=(0, 8))
        ttk.Label(self, textvariable=self.summary_var).pack(anchor="w", padx=18, pady=(0, 10))

        filters = ttk.Frame(self, padding=(18, 0))
        filters.pack(fill="x", pady=(0, 8))
        ttk.Label(filters, text="关键词").pack(side="left")
        ttk.Entry(filters, textvariable=self.search_var, width=22).pack(side="left", padx=5)
        ttk.Label(filters, text="开始日期").pack(side="left", padx=(10, 0))
        ttk.Entry(filters, textvariable=self.start_var, width=12).pack(side="left", padx=5)
        ttk.Label(filters, text="结束日期").pack(side="left")
        ttk.Entry(filters, textvariable=self.end_var, width=12).pack(side="left", padx=5)
        ttk.Button(filters, text="筛选 / 刷新", command=self.refresh).pack(side="left", padx=5)

        actions = ttk.Frame(self, padding=(18, 0))
        actions.pack(fill="x", pady=(0, 8))
        buttons = [
            ("新增报损", self.add_record),
            ("修改选中", self.edit_record),
            ("删除选中", self.delete_record),
            ("导入 CSV", self.import_csv),
            ("导出原始 CSV", self.export_csv),
            ("导出分析明细", self.export_report_csv),
            ("导出分类汇总", self.export_summary_csv),
            ("备份", self.backup),
            ("恢复", self.restore),
        ]
        for label, command in buttons:
            ttk.Button(actions, text=label, command=command).pack(side="left", padx=(0, 6), pady=4)

        columns = (
            "记录编号", "报损日期", "门店", "SKU", "商品名称", "分类", "损耗类型",
            "数量", "单位", "损耗成本", "可回收金额", "净损耗金额", "责任人", "处理状态",
        )
        table_frame = ttk.Frame(self, padding=(18, 0))
        table_frame.pack(fill="both", expand=True, pady=(0, 12))
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=22)
        widths = {
            "记录编号": 120, "报损日期": 95, "门店": 110, "SKU": 90, "商品名称": 130,
            "分类": 85, "损耗类型": 90, "数量": 75, "单位": 55, "损耗成本": 90,
            "可回收金额": 95, "净损耗金额": 95, "责任人": 80, "处理状态": 80,
        }
        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=widths[column], anchor="center", stretch=False)
        ybar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        xbar = ttk.Scrollbar(table_frame, orient="horizontal", command=self.table.xview)
        self.table.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self.table.grid(row=0, column=0, sticky="nsew")
        ybar.grid(row=0, column=1, sticky="ns")
        xbar.grid(row=1, column=0, sticky="ew")
        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)
        self.refresh()

    def selected_id(self):
        selected = self.table.selection()
        if not selected:
            raise ValueError("请先选择一条报损记录")
        return self.table.item(selected[0], "values")[0]

    def refresh(self):
        if self.store.read_only:
            self.summary_var.set(
                f"只读恢复模式：{self.store.load_error or '台账无法读取'}。请使用有效 JSON 备份恢复；原始文件不会被覆盖。"
            )
            rows = []
        else:
            try:
                summary = self.store.summary(self.start_var.get(), self.end_var.get())
                rows = self.store.report_rows(self.start_var.get(), self.end_var.get(), self.search_var.get())
            except Exception as exc:
                messagebox.showerror("筛选失败", str(exc))
                return
            self.summary_var.set(
                f"记录：{summary['记录数']}    待复核：{summary['待复核记录数']}    "
                f"损耗成本：¥{summary['损耗成本']}    可回收：¥{summary['可回收金额']}    "
                f"净损耗：¥{summary['净损耗金额']}"
            )
        for child in self.table.get_children():
            self.table.delete(child)
        for row in rows:
            self.table.insert("", "end", values=tuple(row.get(column, "") for column in self.table["columns"]))

    def record_dialog(self, existing=None):
        values = dict(existing or {
            "记录编号": "",
            "报损日期": date.today().isoformat(),
            "门店": "",
            "SKU": "",
            "商品名称": "",
            "分类": "",
            "损耗类型": "过期报废",
            "数量": "1",
            "单位": "件",
            "单位成本": "0",
            "可回收金额": "0",
            "责任人": "",
            "处理状态": "待复核",
            "备注": "",
        })
        window = tk.Toplevel(self)
        window.title("修改报损记录" if existing else "新增报损记录")
        window.geometry("560x610")
        window.transient(self)
        window.grab_set()
        variables = {}
        for index, field in enumerate(FIELDS):
            ttk.Label(window, text=field).grid(row=index, column=0, sticky="e", padx=10, pady=4)
            variable = tk.StringVar(value=str(values.get(field, "")))
            if field == "损耗类型":
                widget = ttk.Combobox(window, textvariable=variable, values=LOSS_TYPES, state="readonly", width=38)
            elif field == "处理状态":
                widget = ttk.Combobox(window, textvariable=variable, values=STATES, state="readonly", width=38)
            else:
                widget = ttk.Entry(window, textvariable=variable, width=41)
            if existing and field == "记录编号":
                widget.configure(state="readonly")
            widget.grid(row=index, column=1, sticky="ew", padx=10, pady=4)
            variables[field] = variable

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

        ttk.Button(window, text="保存", command=save).grid(row=len(FIELDS), column=1, sticky="e", padx=10, pady=12)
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
            if not messagebox.askyesno("确认删除", f"确定删除记录 {record_id}？", parent=self):
                return
            self.store.delete(record_id)
            self.refresh()
        except Exception as exc:
            messagebox.showerror("删除失败", str(exc))

    def import_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV 文件", "*.csv")])
        if not path:
            return
        try:
            count = self.store.import_csv(path)
            self.refresh()
            messagebox.showinfo("导入完成", f"成功导入 {count} 条报损记录")
        except Exception as exc:
            messagebox.showerror("导入失败", str(exc))

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")])
        if not path:
            return
        try:
            self.store.export_csv(path)
            messagebox.showinfo("导出完成", f"已导出 {len(self.store.records)} 条原始记录")
        except Exception as exc:
            messagebox.showerror("导出失败", str(exc))

    def export_report_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")])
        if not path:
            return
        try:
            count = self.store.export_report_csv(path, self.start_var.get(), self.end_var.get())
            messagebox.showinfo("导出完成", f"已导出 {count} 条分析明细")
        except Exception as exc:
            messagebox.showerror("导出失败", str(exc))

    def export_summary_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")])
        if not path:
            return
        try:
            count = self.store.export_summary_csv(path, self.start_var.get(), self.end_var.get())
            messagebox.showinfo("导出完成", f"已导出 {count} 条分类/损耗类型汇总")
        except Exception as exc:
            messagebox.showerror("导出失败", str(exc))

    def backup(self):
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON 备份", "*.json")])
        if not path:
            return
        try:
            self.store.backup(path)
            messagebox.showinfo("备份完成", f"已备份 {len(self.store.records)} 条记录")
        except Exception as exc:
            messagebox.showerror("备份失败", str(exc))

    def restore(self):
        path = filedialog.askopenfilename(filetypes=[("JSON 备份", "*.json")])
        if not path:
            return
        if not messagebox.askyesno("确认恢复", "恢复会替换当前报损台账，建议先备份当前数据。是否继续？", parent=self):
            return
        try:
            self.store.restore(path)
            self.refresh()
            messagebox.showinfo("恢复完成", f"已恢复 {len(self.store.records)} 条记录")
        except Exception as exc:
            messagebox.showerror("恢复失败", str(exc))


def self_test():
    core_self_test()
    if sys.stdout is not None:
        print("SELF_TEST_OK", flush=True)


if __name__ == "__main__":
    if "--self-test" in sys.argv or os.environ.get("MAINLAND_EXE_SELF_TEST") == "1":
        self_test()
        os._exit(0)
    App().mainloop()
