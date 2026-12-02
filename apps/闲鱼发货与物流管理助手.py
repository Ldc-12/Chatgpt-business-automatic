"""Tkinter desktop UI for the offline Xianyu shipping ledger."""
import os
import sys
import tkinter as tk
from datetime import date, timedelta
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.license import require_license
from src.xianyu_shipping import (
    CARRIERS, FIELDS, STATUSES, UNASSIGNED_CARRIER_FILTER, ShippingStore,
    default_data_path, filter_shipping_rows,
    carrier_performance, export_carrier_performance_csv,
    export_shipping_attention_csv, export_pickup_handover_csv,
    export_pickup_carrier_summary_csv, carrier_period_performance,
    export_carrier_period_performance_csv,
    self_test, shipping_risk, shipping_summary,
)

PRODUCT = "闲鱼发货与物流管理助手"
DISPLAY_COLUMNS = (
    "订单编号", "商品/SKU", "承运商", "运单号",
    "承诺发货日期", "预计送达日期", "物流状态", "提醒",
)


class App:
    def __init__(self, root):
        self.root = root
        root.title("闲鱼发货与物流管理助手｜大陆离线版")
        root.geometry("1380x760")
        self.store = ShippingStore(default_data_path())

        toolbar = ttk.Frame(root, padding=8)
        toolbar.pack(fill="x")
        actions = [
            ("新增发货", self.add), ("编辑记录", self.edit), ("删除记录", self.delete),
            ("导入 CSV", self.import_csv), ("导出 CSV", self.export_csv),
            ("物流汇总", self.summary), ("承运商分析", self.carrier_analysis),
            ("导出承运商分析", self.export_carrier_analysis),
            ("导出承运商区间对账", self.export_carrier_period_analysis),
            ("导出待处理清单", self.export_attention),
            ("导出揽收交接单", self.export_pickup_handover),
            ("导出承运商交接汇总", self.export_pickup_carrier_summary),
            ("备份", self.backup), ("恢复备份", self.restore),
        ]
        for label, action in actions:
            ttk.Button(toolbar, text=label, command=action).pack(side="left", padx=2)

        filters = ttk.Frame(root, padding=(8, 0, 8, 6))
        filters.pack(fill="x")
        self.search_var = tk.StringVar()
        self.status_filter_var = tk.StringVar(value="全部")
        self.carrier_filter_var = tk.StringVar(value="全部")
        self.visible_count = tk.StringVar(value="")
        ttk.Label(filters, text="关键词").pack(side="left")
        ttk.Entry(filters, textvariable=self.search_var, width=28).pack(
            side="left", padx=(4, 12)
        )
        ttk.Label(filters, text="状态").pack(side="left")
        self.status_filter = ttk.Combobox(
            filters,
            textvariable=self.status_filter_var,
            values=("全部", "待处理", *STATUSES),
            state="readonly",
            width=11,
        )
        self.status_filter.pack(side="left", padx=(4, 12))
        ttk.Label(filters, text="承运商").pack(side="left")
        self.carrier_filter = ttk.Combobox(
            filters,
            textvariable=self.carrier_filter_var,
            values=("全部", UNASSIGNED_CARRIER_FILTER),
            state="readonly",
            width=18,
        )
        self.carrier_filter.pack(side="left", padx=(4, 8))
        ttk.Button(filters, text="清除筛选", command=self.clear_filters).pack(
            side="left", padx=4
        )
        ttk.Label(filters, textvariable=self.visible_count, anchor="e").pack(
            side="right"
        )
        self.search_var.trace_add("write", lambda *_: self.refresh())
        self.status_filter.bind(
            "<<ComboboxSelected>>", lambda _event: self.refresh()
        )
        self.carrier_filter.bind(
            "<<ComboboxSelected>>", lambda _event: self.refresh()
        )

        area = ttk.Frame(root, padding=(8, 0, 8, 4))
        area.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(area, columns=DISPLAY_COLUMNS, show="headings")
        widths = (170, 190, 110, 170, 120, 120, 100, 180)
        for column, width in zip(DISPLAY_COLUMNS, widths):
            self.tree.heading(column, text=column)
            self.tree.column(column, width=width, minwidth=85, stretch=False)
        yscroll = ttk.Scrollbar(area, orient="vertical", command=self.tree.yview)
        xscroll = ttk.Scrollbar(area, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        xscroll.grid(row=1, column=0, sticky="ew")
        area.rowconfigure(0, weight=1)
        area.columnconfigure(0, weight=1)
        self.status = tk.StringVar()
        ttk.Label(root, textvariable=self.status, anchor="w", padding=8).pack(fill="x")
        self.refresh()

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        today = date.today()
        carrier_values = (
            "全部",
            UNASSIGNED_CARRIER_FILTER,
            *sorted({row["承运商"] for row in self.store.rows if row["承运商"]}),
        )
        self.carrier_filter.configure(values=carrier_values)
        if self.carrier_filter_var.get() not in carrier_values:
            self.carrier_filter_var.set("全部")

        filtered = filter_shipping_rows(
            self.store.rows,
            keyword=self.search_var.get(),
            status=self.status_filter_var.get(),
            carrier=self.carrier_filter_var.get(),
            as_of=today,
        )
        ordered = sorted(
            filtered,
            key=lambda row: (row["承诺发货日期"], row["物流状态"], row["订单编号"]),
        )
        for row in ordered:
            risk = shipping_risk(row, as_of=today)
            self.tree.insert(
                "", "end", iid=row["发货编号"],
                values=(
                    row["订单编号"], row["商品/SKU"], row["承运商"],
                    row["运单号"], row["承诺发货日期"], row["预计送达日期"],
                    row["物流状态"], risk["提醒"] or "—",
                ),
            )
        self.visible_count.set(f"显示 {len(ordered)} / {len(self.store.rows)} 单")
        report = shipping_summary(self.store.rows, as_of=today)
        self.status.set(
            f"发货：{report['发货总数']} 单｜发货逾期：{report['发货逾期数量']}｜"
            f"等待揽收：{report['等待揽收数量']}｜送达逾期：{report['送达逾期数量']}｜"
            f"物流异常：{report['异常件数量']}｜规则版本：XY-SHIPPING-2026.11｜"
            f"本地数据：{self.store.path}"
        )

    def clear_filters(self):
        self.search_var.set("")
        self.status_filter_var.set("全部")
        self.carrier_filter_var.set("全部")
        self.refresh()

    def selected_id(self):
        selected = self.tree.selection()
        return selected[0] if selected else None

    def form(self, existing=None):
        today = date.today()
        values = {field: (existing or {}).get(field, "") for field in FIELDS}
        if not existing:
            values.update({
                "发货编号": "XY-S-" + today.strftime("%Y%m%d") + "-" + os.urandom(3).hex().upper(),
                "下单日期": today.isoformat(),
                "承诺发货日期": (today + timedelta(days=2)).isoformat(),
                "物流状态": "待打包",
                "包裹重量(kg)": "0.5",
                "运费(元)": "0.00",
            })
        window = tk.Toplevel(self.root)
        window.title("编辑发货记录" if existing else "新增发货记录")
        window.geometry("900x760")
        window.transient(self.root)
        window.grab_set()
        body = ttk.Frame(window, padding=12)
        body.pack(fill="both", expand=True)
        canvas = tk.Canvas(body, highlightthickness=0)
        scrollbar = ttk.Scrollbar(body, orient="vertical", command=canvas.yview)
        form_frame = ttk.Frame(canvas)
        form_frame.bind("<Configure>", lambda _event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        variables = {}
        for index, field in enumerate(FIELDS):
            ttk.Label(form_frame, text=field).grid(
                row=index, column=0, sticky="e", padx=8, pady=4
            )
            variable = tk.StringVar(value=str(values[field]))
            variables[field] = variable
            if field == "物流状态":
                widget = ttk.Combobox(
                    form_frame, textvariable=variable, values=STATUSES,
                    state="readonly", width=54,
                )
            elif field == "承运商":
                widget = ttk.Combobox(
                    form_frame, textvariable=variable, values=CARRIERS,
                    state="normal", width=54,
                )
            else:
                state = "readonly" if existing and field == "发货编号" else "normal"
                widget = ttk.Entry(form_frame, textvariable=variable, width=57, state=state)
            widget.grid(row=index, column=1, sticky="w", padx=8, pady=4)

        ttk.Label(
            form_frame,
            text="物流状态由卖家根据实际物流信息手工更新；本工具不连接快递公司、不查询运单、不自动通知买家。异常状态必须填写异常说明。",
            wraplength=720, foreground="#555",
        ).grid(row=len(FIELDS), column=0, columnspan=2, sticky="w", padx=8, pady=10)

        def save():
            row = {field: variables[field].get() for field in FIELDS}
            try:
                if existing:
                    self.store.update(existing["发货编号"], row)
                else:
                    self.store.add(row)
                self.refresh()
                window.destroy()
            except (ValueError, OSError) as exc:
                messagebox.showerror("保存失败", str(exc), parent=window)

        ttk.Button(form_frame, text="保存记录", command=save).grid(
            row=len(FIELDS) + 1, column=0, columnspan=2, pady=12
        )

    def add(self):
        self.form()

    def edit(self):
        shipment_id = self.selected_id()
        if shipment_id:
            row = next(item for item in self.store.rows if item["发货编号"] == shipment_id)
            self.form(row)

    def delete(self):
        shipment_id = self.selected_id()
        if shipment_id and messagebox.askyesno("确认删除", "删除所选发货记录？"):
            try:
                self.store.delete(shipment_id)
                self.refresh()
            except (ValueError, OSError) as exc:
                messagebox.showerror("删除失败", str(exc))

    def import_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV 文件", "*.csv")])
        if path:
            try:
                count = self.store.import_csv(path)
                self.refresh()
                messagebox.showinfo("导入完成", f"整批导入 {count} 条发货记录")
            except (ValueError, OSError) as exc:
                messagebox.showerror("导入失败", str(exc))

    def export_csv(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")]
        )
        if path:
            try:
                self.store.export_csv(path)
                messagebox.showinfo("导出完成", "CSV 已保存为 UTF-8 BOM 格式")
            except OSError as exc:
                messagebox.showerror("导出失败", str(exc))

    def summary(self):
        report = shipping_summary(self.store.rows)
        counts = "｜".join(
            f"{name}：{count}" for name, count in report["状态数量"].items()
        )
        sections = []
        for title, key in (
            ("发货逾期", "发货逾期清单"),
            ("等待揽收", "等待揽收清单"),
            ("送达逾期", "送达逾期清单"),
            ("物流异常", "异常件清单"),
        ):
            rows = report[key][:8]
            sections.append(title + "：" + (
                "、".join(f"{row['订单编号']}（{row['商品/SKU']}）" for row in rows)
                if rows else "无"
            ))
        messagebox.showinfo(
            "物流汇总",
            f"发货总数：{report['发货总数']}\n累计运费：¥{report['累计运费(元)']}\n"
            f"{counts}\n\n" + "\n".join(sections),
        )

    def carrier_analysis(self):
        report = carrier_performance(self.store.rows)
        lines = [
            f"承运商：{report['承运商数量']} 家｜未填写承运商：{report['未填写承运商单数']} 单",
            "准时率只统计已签收且填写预计送达日期的记录；缺失预计日期单独列出。",
            "平均时长按揽收确认日至签收日计算，数据来自卖家手工录入。",
            "",
        ]
        for item in report["承运商明细"][:20]:
            rate = item["准时率(%)"] + "%" if item["准时率(%)"] else "暂无可评估记录"
            average = item["平均揽收到签收天数"] + " 天" if item["平均揽收到签收天数"] else "暂无签收记录"
            lines.append(
                f"{item['承运商']}｜发货 {item['发货单数']}｜签收 {item['已签收单数']}｜"
                f"准时率 {rate}｜逾期签收 {item['逾期签收单数']}｜"
                f"平均揽收到签收 {average}｜累计运费 ¥{item['累计运费(元)']}"
            )
        if not report["承运商明细"]:
            lines.append("暂无已填写承运商的记录。")
        messagebox.showinfo("承运商履约分析", "\n".join(lines))

    def export_carrier_analysis(self):
        path = filedialog.asksaveasfilename(
            initialfile="承运商履约分析.csv",
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")],
        )
        if path:
            try:
                count = export_carrier_performance_csv(self.store.rows, path)
                messagebox.showinfo(
                    "导出完成", f"已导出 {count} 家承运商的履约分析（UTF-8 BOM）。"
                )
            except (OSError, ValueError) as exc:
                messagebox.showerror("导出失败", str(exc))


    def export_carrier_period_analysis(self):
        today = date.today()
        start_default = today.replace(day=1).isoformat()
        start_date = simpledialog.askstring(
            "承运商区间对账", "统计开始日期（YYYY-MM-DD）",
            initialvalue=start_default, parent=self.root,
        )
        if start_date is None:
            return
        end_date = simpledialog.askstring(
            "承运商区间对账", "统计结束日期（YYYY-MM-DD）",
            initialvalue=today.isoformat(), parent=self.root,
        )
        if end_date is None:
            return
        try:
            report = carrier_period_performance(
                self.store.rows, start_date, end_date
            )
        except ValueError as exc:
            messagebox.showerror("日期范围无效", str(exc))
            return

        path = filedialog.asksaveasfilename(
            initialfile="承运商区间履约对账.csv",
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")],
        )
        if not path:
            return
        try:
            count = export_carrier_period_performance_csv(
                self.store.rows, path, start_date, end_date
            )
            shipment_count = sum(row["发货件数"] for row in report)
            messagebox.showinfo(
                "导出完成",
                f"已导出 {count} 家承运商、{shipment_count} 件发货记录的区间对账"
                "（按实际发货日期筛选；UTF-8 BOM；不含订单号和运单号）。",
            )
        except (OSError, ValueError) as exc:
            messagebox.showerror("导出失败", str(exc))

    def export_attention(self):
        path = filedialog.asksaveasfilename(
            initialfile="物流待处理清单.csv",
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")],
        )
        if path:
            try:
                count = export_shipping_attention_csv(self.store.rows, path)
                messagebox.showinfo(
                    "导出完成",
                    f"已导出 {count} 条待处理发货记录（UTF-8 BOM）；无待处理记录时仅导出表头。",
                )
            except (OSError, ValueError) as exc:
                messagebox.showerror("导出失败", str(exc))


    def export_pickup_handover(self):
        path = filedialog.asksaveasfilename(
            initialfile="快递揽收交接单.csv",
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")],
        )
        if path:
            try:
                count = export_pickup_handover_csv(self.store.rows, path)
                messagebox.showinfo(
                    "导出完成",
                    f"已导出 {count} 条待揽收记录（UTF-8 BOM）；不包含买家备注。",
                )
            except (OSError, ValueError) as exc:
                messagebox.showerror("导出失败", str(exc))


    def export_pickup_carrier_summary(self):
        path = filedialog.asksaveasfilename(
            initialfile="承运商揽收交接汇总.csv",
            defaultextension=".csv", filetypes=[("CSV 文件", "*.csv")],
        )
        if path:
            try:
                count = export_pickup_carrier_summary_csv(self.store.rows, path)
                messagebox.showinfo(
                    "导出完成",
                    f"已汇总 {count} 条待揽收包裹；按承运商和实际发货日期分组，"
                    "不包含订单号、商品、运单号或买家备注。",
                )
            except (OSError, ValueError) as exc:
                messagebox.showerror("导出失败", str(exc))


    def backup(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".json", filetypes=[("JSON 备份", "*.json")]
        )
        if path:
            try:
                self.store.backup(path)
                messagebox.showinfo("备份完成", "发货台账备份及 SHA256 校验值已保存")
            except (ValueError, OSError) as exc:
                messagebox.showerror("备份失败", str(exc))

    def restore(self):
        path = filedialog.askopenfilename(filetypes=[("JSON 备份", "*.json")])
        if path and messagebox.askyesno(
            "确认恢复", "恢复将整体替换当前发货台账，请先确认已有备份。继续？"
        ):
            try:
                self.store.restore(path)
                self.refresh()
                messagebox.showinfo("恢复完成", "发货台账已通过 SHA256 校验并恢复")
            except (ValueError, OSError) as exc:
                messagebox.showerror("恢复失败", str(exc))


if __name__ == "__main__":
    if "--self-test" in sys.argv or os.environ.get("MAINLAND_EXE_SELF_TEST") == "1":
        self_test()
        os._exit(0)
    require_license(PRODUCT)
    root = tk.Tk()
    App(root)
    root.mainloop()
