
import customtkinter as ctk
from tkinter import messagebox, ttk, filedialog
from datetime import datetime

class TransactionsPage:
    """صفحة المعاملات المالية"""
    
    def __init__(self, parent, db_manager, config):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        
        # إنشاء الإطار الرئيسي
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
        # متغيرات
        self.transaction_type = "revenues"  # revenues or expenses
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة صفحة المعاملات"""
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(2, weight=1)
        
        # العنوان
        self.create_header()
        
        # التبويبات (إيرادات / مصروفات)
        self.create_tabs()
        
        # المحتوى
        self.create_content_area()
    
    def create_header(self):
        """إنشاء العنوان"""
        header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        
        # العنوان
        title = ctk.CTkLabel(
            header_frame,
            text="💰 المعاملات المالية",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(side="right", padx=20)
        
        # إحصائيات سريعة
        stats = self.db_manager.get_statistics()
        currency = self.config.get("currency", "ر.س")
        
        net_profit = stats['total_revenues'] - stats['total_expenses']
        
        stats_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        stats_frame.pack(side="left", padx=20)
        
        revenue_label = ctk.CTkLabel(
            stats_frame,
            text=f"الإيرادات: {stats['total_revenues']:,.2f} {currency}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#2ECC71"
        )
        revenue_label.pack(pady=2)
        
        expense_label = ctk.CTkLabel(
            stats_frame,
            text=f"المصروفات: {stats['total_expenses']:,.2f} {currency}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#E74C3C"
        )
        expense_label.pack(pady=2)
        
        net_color = "#2ECC71" if net_profit >= 0 else "#E74C3C"
        net_label = ctk.CTkLabel(
            stats_frame,
            text=f"الصافي: {net_profit:,.2f} {currency}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=net_color
        )
        net_label.pack(pady=2)
    
    def create_tabs(self):
        """إنشاء التبويبات"""
        tabs_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        tabs_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)
        
        # زر الإيرادات
        self.revenue_btn = ctk.CTkButton(
            tabs_frame,
            text="📈 الإيرادات",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=45,
            width=200,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=lambda: self.switch_tab("revenues")
        )
        self.revenue_btn.pack(side="right", padx=5)
        
        # زر المصروفات
        self.expense_btn = ctk.CTkButton(
            tabs_frame,
            text="📉 المصروفات",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=45,
            width=200,
            fg_color="transparent",
            border_width=2,
            border_color="#E74C3C",
            text_color=("#E74C3C", "#E74C3C"),
            hover_color=("#E8E8E8", "#2B2B2B"),
            command=lambda: self.switch_tab("expenses")
        )
        self.expense_btn.pack(side="right", padx=5)
    
    def create_content_area(self):
        """إنشاء منطقة المحتوى"""
        self.content_frame = ctk.CTkFrame(self.frame, corner_radius=15)
        self.content_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(2, weight=1)
        
        # أزرار الإجراءات
        self.create_action_buttons()

        # فلاتر التاريخ
        self.create_date_filters()

        # قائمة المعاملات
        self.create_transactions_list()

        # زر التقرير
        self.create_report_button()
    
    def create_action_buttons(self):
        """إنشاء أزرار الإجراءات"""
        buttons_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        buttons_frame.grid(row=0, column=0, sticky="ew", pady=15, padx=20)
        
        # زر إضافة
        add_text = "➕ إضافة إيراد" if self.transaction_type == "revenues" else "➕ إضافة مصروف"
        add_color = "#2ECC71" if self.transaction_type == "revenues" else "#E74C3C"
        hover_color = "#27AE60" if self.transaction_type == "revenues" else "#C0392B"
        
        self.add_btn = ctk.CTkButton(
            buttons_frame,
            text=add_text,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            fg_color=add_color,
            hover_color=hover_color,
            command=self.add_transaction_dialog
        )
        self.add_btn.pack(side="right", padx=5)
        
        # زر تحديث
        refresh_btn = ctk.CTkButton(
            buttons_frame,
            text="🔄 تحديث",
            font=ctk.CTkFont(size=14),
            height=40,
            width=100,
            command=self.refresh_list
        )
        refresh_btn.pack(side="left", padx=5)

    def create_date_filters(self):
        """إنشاء فلاتر التاريخ"""
        filter_frame = ctk.CTkFrame(self.content_frame, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
        filter_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)

        # عنوان الفلاتر
        title = ctk.CTkLabel(
            filter_frame,
            text="🔍 فلترة حسب التاريخ",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        title.pack(pady=10)

        # صف الفلاتر
        filters_row = ctk.CTkFrame(filter_frame, fg_color="transparent")
        filters_row.pack(fill="x", padx=20, pady=10)

        # تاريخ البداية
        ctk.CTkLabel(
            filters_row,
            text="من تاريخ:",
            font=ctk.CTkFont(size=12, weight="bold")
        ).pack(side="right", padx=10, pady=5)

        self.start_date_entry = ctk.CTkEntry(
            filters_row,
            placeholder_text="YYYY-MM-DD",
            width=120,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.start_date_entry.pack(side="right", padx=10, pady=5)

        # تاريخ النهاية
        ctk.CTkLabel(
            filters_row,
            text="إلى تاريخ:",
            font=ctk.CTkFont(size=12, weight="bold")
        ).pack(side="right", padx=30, pady=5)

        self.end_date_entry = ctk.CTkEntry(
            filters_row,
            placeholder_text="YYYY-MM-DD",
            width=120,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.end_date_entry.pack(side="right", padx=10, pady=5)

        # زر تطبيق الفلتر
        apply_btn = ctk.CTkButton(
            filters_row,
            text="🔍 تطبيق",
            font=ctk.CTkFont(size=12, weight="bold"),
            height=35,
            width=80,
            fg_color="#2ECC71",
            command=self.apply_date_filter
        )
        apply_btn.pack(side="right", padx=10, pady=5)

        # زر مسح الفلتر
        clear_btn = ctk.CTkButton(
            filters_row,
            text="🗑️ مسح",
            font=ctk.CTkFont(size=12, weight="bold"),
            height=35,
            width=80,
            fg_color="#E74C3C",
            command=self.clear_date_filter
        )
        clear_btn.pack(side="right", padx=10, pady=5)

    def apply_date_filter(self):
        """تطبيق فلتر التاريخ"""
        start_date = self.start_date_entry.get().strip()
        end_date = self.end_date_entry.get().strip()

        if start_date:
            self.start_date = start_date
        else:
            self.start_date = None

        if end_date:
            self.end_date = end_date
        else:
            self.end_date = None

        self.load_transactions()

    def clear_date_filter(self):
        """مسح فلتر التاريخ"""
        self.start_date_entry.delete(0, "end")
        self.end_date_entry.delete(0, "end")
        self.start_date = None
        self.end_date = None
        self.load_transactions()

    def create_report_button(self):
        """إنشاء زر التقرير"""
        report_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        report_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=10)

        # زر التقرير
        report_btn = ctk.CTkButton(
            report_frame,
            text="📊 تقرير المعاملات المالية",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            fg_color="#9B59B6",
            hover_color="#8E44AD",
            command=self.show_transactions_report
        )
        report_btn.pack(fill="x", pady=10)

    def show_transactions_report(self):
        """عرض تقرير المعاملات المالية"""
        report_window = ctk.CTkToplevel(self.frame)
        report_window.title("تقرير المعاملات المالية")
        report_window.geometry("1000x700")

        # عنوان التقرير
        header_frame = ctk.CTkFrame(report_window, fg_color="#9B59B6", corner_radius=0)
        header_frame.pack(fill="x")

        title = ctk.CTkLabel(
            header_frame,
            text="📊 تقرير المعاملات المالية",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="white"
        )
        title.pack(pady=20)

        # معلومات التقرير
        info_frame = ctk.CTkFrame(report_window, fg_color=("#E8E8E8", "#2B2B2B"))
        info_frame.pack(fill="x", padx=20, pady=10)

        currency = self.config.get("currency", "ريال")
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        info_text = f"التاريخ: {current_time} | العملة: {currency}"
        if self.start_date or self.end_date:
            date_range = ""
            if self.start_date:
                date_range += f"من: {self.start_date} "
            if self.end_date:
                date_range += f"إلى: {self.end_date}"
            info_text += f" | {date_range}"

        info_label = ctk.CTkLabel(info_frame, text=info_text, font=ctk.CTkFont(size=12))
        info_label.pack(pady=10)

        # محتوى التقرير
        content_frame = ctk.CTkScrollableFrame(report_window)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # جدول المعاملات
        self.create_transactions_report_table(content_frame)

        # إحصائيات التقرير
        self.create_transactions_report_stats(content_frame)

        # أزرار الإجراءات
        actions_frame = ctk.CTkFrame(report_window, fg_color="transparent")
        actions_frame.pack(fill="x", padx=20, pady=20)

        # زر الطباعة
        print_btn = ctk.CTkButton(
            actions_frame,
            text="🖨️ طباعة التقرير",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#3498db",
            command=lambda: self.print_transactions_report(report_window)
        )
        print_btn.pack(side="right", padx=10)

        # زر التصدير
        export_btn = ctk.CTkButton(
            actions_frame,
            text="📄 تصدير PDF",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#E74C3C",
            command=lambda: self.export_transactions_pdf(report_window)
        )
        export_btn.pack(side="right", padx=10)

        # زر الإغلاق
        close_btn = ctk.CTkButton(
            actions_frame,
            text="إغلاق",
            font=ctk.CTkFont(size=14),
            height=45,
            fg_color="#95A5A6",
            command=report_window.destroy
        )
        close_btn.pack(side="left", padx=10)

    def create_transactions_report_table(self, parent):
        """إنشاء جدول تقرير المعاملات"""
        # عنوان الجدول
        title = ctk.CTkLabel(
            parent,
            text="📋 تفاصيل المعاملات",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.pack(pady=(0, 15))

        # إنشاء الجدول
        table_frame = ctk.CTkFrame(parent, fg_color="white", corner_radius=10)
        table_frame.pack(fill="both", expand=True, pady=10)

        # إعداد Treeview
        columns = ("النوع", "العنوان", "المبلغ", "التصنيف", "التاريخ")
        self.report_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        # تنسيق الأعمدة
        for col in columns:
            self.report_tree.heading(col, text=col, anchor="e")
            self.report_tree.column(col, anchor="e", width=150)

        # تمرير عمودي
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.report_tree.yview)
        self.report_tree.configure(yscrollcommand=scrollbar.set)

        # وضع الجدول
        self.report_tree.pack(side="right", fill="both", expand=True, padx=5, pady=5)
        scrollbar.pack(side="left", fill="y")

        # تحميل البيانات
        self.load_transactions_report_data()

    def load_transactions_report_data(self):
        """تحميل بيانات تقرير المعاملات"""
        # مسح البيانات القديمة
        for item in self.report_tree.get_children():
            self.report_tree.delete(item)

        currency = self.config.get("currency", "ريال")

        # جلب الإيرادات
        revenues = self.db_manager.get_revenues(self.start_date, self.end_date)
        for rev in revenues:
            self.report_tree.insert("", "end", values=(
                "إيراد",
                rev['title'],
                f"{rev['amount']:,.2f} {currency}",
                rev['category'] if 'category' in rev else "-",
                rev['revenue_date'].split()[0]
            ))

        # جلب المصروفات
        expenses = self.db_manager.get_expenses(self.start_date, self.end_date)
        for exp in expenses:
            self.report_tree.insert("", "end", values=(
                "مصروف",
                exp['title'],
                f"{exp['amount']:,.2f} {currency}",
                exp['category'] if 'category' in exp else "-",
                exp['expense_date'].split()[0]
            ))

    def create_transactions_report_stats(self, parent):
        """إنشاء إحصائيات تقرير المعاملات"""
        stats_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
        stats_frame.pack(fill="x", pady=20)

        title = ctk.CTkLabel(
            stats_frame,
            text="📊 ملخص التقرير",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.pack(pady=10)

        # حساب الإحصائيات
        revenues = self.db_manager.get_revenues(self.start_date, self.end_date)
        expenses = self.db_manager.get_expenses(self.start_date, self.end_date)

        total_revenues = sum(r['amount'] for r in revenues)
        total_expenses = sum(e['amount'] for e in expenses)
        net_profit = total_revenues - total_expenses

        currency = self.config.get("currency", "ريال")

        # عرض الإحصائيات
        stats_row = ctk.CTkFrame(stats_frame, fg_color="transparent")
        stats_row.pack(fill="x", padx=20, pady=10)

        stat_items = [
            ("💰 إجمالي الإيرادات", f"{total_revenues:,.2f} {currency}", "#2ECC71"),
            ("💸 إجمالي المصروفات", f"{total_expenses:,.2f} {currency}", "#E74C3C"),
            ("📈 الصافي", f"{net_profit:,.2f} {currency}", "#2ECC71" if net_profit >= 0 else "#E74C3C"),
            ("📊 عدد المعاملات", str(len(revenues) + len(expenses)), "#9B59B6"),
        ]

        for label_text, value_text, color in stat_items:
            stat_frame = ctk.CTkFrame(stats_row, fg_color="transparent")
            stat_frame.pack(side="right", padx=10, pady=5, fill="x", expand=True)

            ctk.CTkLabel(
                stat_frame,
                text=value_text,
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color=color
            ).pack()

            ctk.CTkLabel(
                stat_frame,
                text=label_text,
                font=ctk.CTkFont(size=12)
            ).pack()

    def print_transactions_report(self, parent_window):
        """طباعة تقرير المعاملات"""
        try:
            from docx import Document
            from docx.shared import Inches, Pt
            from docx.enum.text import WD_ALIGN_PARAGRAPH

            # تحديد مسار الحفظ
            filename = filedialog.asksaveasfilename(
                defaultextension=".docx",
                filetypes=[("Word files", "*.docx")],
                initialfile=f"تقرير_المعاملات_{datetime.now().strftime('%Y%m%d')}.docx"
            )

            if not filename:
                return

            # إنشاء مستند Word
            doc = Document()

            # إعداد المستند للعربية
            section = doc.sections[0]
            section.page_height = Inches(11.69)
            section.page_width = Inches(8.27)

            # إضافة عنوان المتجر
            store_name = self.config.get("store_name", "متجري")
            header_para = doc.add_paragraph()
            header_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            header_run = header_para.add_run(f"🏪 {store_name}")
            header_run.font.size = Pt(18)
            header_run.bold = True

            # إضافة عنوان التقرير
            title_para = doc.add_paragraph()
            title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            title_run = title_para.add_run("تقرير المعاملات المالية")
            title_run.font.size = Pt(20)
            title_run.bold = True

            # إضافة معلومات التقرير
            info_para = doc.add_paragraph()
            info_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            currency = self.config.get("currency", "ريال")
            info_text = f"التاريخ: {current_time} | العملة: {currency}"
            if self.start_date or self.end_date:
                date_range = ""
                if self.start_date:
                    date_range += f"من: {self.start_date} "
                if self.end_date:
                    date_range += f"إلى: {self.end_date}"
                info_text += f" | {date_range}"
            info_run = info_para.add_run(info_text)
            info_run.font.size = Pt(12)

            # إضافة فاصل
            doc.add_paragraph()

            # إضافة جدول البيانات
            data = []
            for item in self.report_tree.get_children():
                values = self.report_tree.item(item)['values']
                data.append(values)

            if data:
                # إنشاء الجدول
                table = doc.add_table(rows=1, cols=5)
                table.style = 'Table Grid'

                # تنسيق رؤوس الأعمدة
                hdr_cells = table.rows[0].cells
                headers = ["النوع", "العنوان", "المبلغ", "التصنيف", "التاريخ"]
                for i, header in enumerate(headers):
                    hdr_cells[i].text = header
                    for paragraph in hdr_cells[i].paragraphs:
                        for run in paragraph.runs:
                            run.font.size = Pt(12)
                            run.bold = True
                        paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT

                # إضافة بيانات الجدول
                for row_data in data:
                    row_cells = table.add_row().cells
                    for i, cell_data in enumerate(row_data):
                        row_cells[i].text = str(cell_data)
                        for paragraph in row_cells[i].paragraphs:
                            for run in paragraph.runs:
                                run.font.size = Pt(11)
                            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT

                # ضبط عرض الأعمدة
                for column in table.columns:
                    for cell in column.cells:
                        cell.width = Inches(1.5)
            else:
                # رسالة في حالة عدم وجود بيانات
                no_data_para = doc.add_paragraph()
                no_data_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                no_data_run = no_data_para.add_run("لا توجد معاملات لعرضها")
                no_data_run.font.size = Pt(14)
                no_data_run.italic = True

            # حفظ المستند
            doc.save(filename)

            messagebox.showinfo("نجح", f"تم طباعة التقرير بنجاح في:\n{filename}")

        except ImportError:
            messagebox.showwarning("تنبيه", "مكتبة python-docx غير مثبتة\nيمكنك تثبيتها عبر: pip install python-docx")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل طباعة التقرير: {str(e)}")

    def export_transactions_pdf(self, parent_window):
        """تصدير تقرير المعاملات إلى PDF"""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfgen import canvas
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            from arabic_reshaper import reshape
            from bidi.algorithm import get_display

            # تحديد مسار الحفظ
            filename = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")],
                initialfile=f"تقرير_المعاملات_{datetime.now().strftime('%Y%m%d')}.pdf"
            )

            if not filename:
                return

            # إنشاء PDF
            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4

            # إعداد الخط العربي
            font_path = self.find_arabic_font()
            if font_path:
                pdfmetrics.registerFont(TTFont('Arabic', font_path))
                c.setFont("Arabic", 16)
            else:
                c.setFont("Helvetica", 16)

            # معلومات المتجر
            store_name = self.config.get("store_name", "متجري")
            reshaped_store = reshape(f"🏪 {store_name}")
            bidi_store = get_display(reshaped_store)
            c.drawRightString(width - 50, height - 50, bidi_store)

            # عنوان التقرير
            title = "تقرير المعاملات المالية"
            reshaped_title = reshape(title)
            bidi_title = get_display(reshaped_title)
            c.setFont("Arabic" if font_path else "Helvetica", 18)
            c.drawRightString(width - 50, height - 80, bidi_title)

            # معلومات إضافية
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            currency = self.config.get("currency", "ريال")
            info_text = f"التاريخ: {current_time} | العملة: {currency}"
            if self.start_date or self.end_date:
                date_range = ""
                if self.start_date:
                    date_range += f"من: {self.start_date} "
                if self.end_date:
                    date_range += f"إلى: {self.end_date}"
                info_text += f" | {date_range}"

            reshaped_info = reshape(info_text)
            bidi_info = get_display(reshaped_info)
            c.setFont("Arabic" if font_path else "Helvetica", 12)
            c.drawRightString(width - 50, height - 105, bidi_info)

            # رأس الجدول
            headers = ["النوع", "العنوان", "المبلغ", "التصنيف", "التاريخ"]
            y_position = height - 140

            c.setFont("Arabic" if font_path else "Helvetica", 10)
            for i, header in enumerate(headers):
                x_position = width - 50 - (i * 100)
                reshaped_header = reshape(header)
                bidi_header = get_display(reshaped_header)
                c.drawRightString(x_position, y_position, bidi_header)

            # بيانات الجدول
            y_position -= 20
            for item in self.report_tree.get_children():
                values = self.report_tree.item(item)['values']
                for i, value in enumerate(values):
                    x_position = width - 50 - (i * 100)
                    reshaped_value = reshape(str(value))
                    bidi_value = get_display(reshaped_value)
                    c.drawRightString(x_position, y_position, bidi_value)
                y_position -= 15
                if y_position < 50:
                    c.showPage()
                    y_position = height - 50

            c.save()

            messagebox.showinfo("نجح", f"تم تصدير التقرير بنجاح إلى:\n{filename}")

        except ImportError:
            messagebox.showwarning("تنبيه", "مكتبات reportlab و arabic_reshaper و python-bidi غير مثبتة")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل تصدير PDF: {str(e)}")

    def find_arabic_font(self):
        """البحث عن خط عربي في النظام"""
        possible_fonts = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
            "C:\\Windows\\Fonts\\arial.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
        ]

        for font in possible_fonts:
            if os.path.exists(font):
                return font

        return None
    
    def create_transactions_list(self):
        """إنشاء قائمة المعاملات"""
        # متغيرات الفلترة
        self.start_date = None
        self.end_date = None

        self.scroll_frame = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        self.scroll_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        # تحميل البيانات
        self.load_transactions()
    
    def load_transactions(self):
        """تحميل المعاملات"""
        # مسح القائمة الحالية
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
        
        # رأس القائمة
        self.create_list_header()
        
        # الحصول على المعاملات
        if self.transaction_type == "revenues":
            transactions = self.db_manager.get_revenues(self.start_date, self.end_date)
            color = "#2ECC71"
        else:
            transactions = self.db_manager.get_expenses(self.start_date, self.end_date)
            color = "#E74C3C"
        
        currency = self.config.get("currency", "ر.س")
        
        if transactions:
            for trans in transactions:
                self.create_transaction_item(trans, currency, color)
        else:
            no_data = ctk.CTkLabel(
                self.scroll_frame,
                text="لا توجد معاملات مسجلة",
                font=ctk.CTkFont(size=16),
                text_color="gray"
            )
            no_data.pack(pady=50)
    
    def create_list_header(self):
        """إنشاء رأس القائمة"""
        color = "#2ECC71" if self.transaction_type == "revenues" else "#E74C3C"
        hover_color = "#27AE60" if self.transaction_type == "revenues" else "#C0392B"
        
        header_frame = ctk.CTkFrame(self.scroll_frame, fg_color=(color, hover_color), corner_radius=10)
        header_frame.pack(fill="x", pady=(0, 10))
        
        headers = ["المبلغ", "التصنيف", "التاريخ", "العنوان"]
        widths = [150, 150, 150, 250]
        
        for i, (header, width) in enumerate(zip(headers, widths)):
            label = ctk.CTkLabel(
                header_frame,
                text=header,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=width,
                text_color="white"
            )
            label.pack(side="right", padx=10, pady=12)
    
    def create_transaction_item(self, trans, currency, color):
        """إنشاء عنصر معاملة"""
        item_frame = ctk.CTkFrame(
            self.scroll_frame,
            fg_color=("#E8E8E8", "#2B2B2B"),
            corner_radius=8
        )
        item_frame.pack(fill="x", pady=3)
        
        # المبلغ
        amount_label = ctk.CTkLabel(
            item_frame,
            text=f"{trans['amount']:,.2f} {currency}",
            font=ctk.CTkFont(size=14, weight="bold"),
            width=150,
            text_color=color
        )
        amount_label.pack(side="right", padx=10, pady=10)
        
        # التصنيف
        category = trans['category'] if 'category' in trans else "-"
        category_label = ctk.CTkLabel(
            item_frame,
            text=category,
            font=ctk.CTkFont(size=13),
            width=150
        )
        category_label.pack(side="right", padx=10, pady=10)
        
        # التاريخ
        date_key = 'revenue_date' if self.transaction_type == "revenues" else 'expense_date'
        date_str = trans[date_key].split()[0]
        date_label = ctk.CTkLabel(
            item_frame,
            text=date_str,
            font=ctk.CTkFont(size=12),
            width=150
        )
        date_label.pack(side="right", padx=10, pady=10)
        
        # العنوان
        title_label = ctk.CTkLabel(
            item_frame,
            text=trans['title'],
            font=ctk.CTkFont(size=13, weight="bold"),
            width=250,
            anchor="e"
        )
        title_label.pack(side="right", padx=10, pady=10)
    
    def switch_tab(self, tab_type):
        """التبديل بين التبويبات"""
        self.transaction_type = tab_type
        
        # تحديث ألوان الأزرار
        if tab_type == "revenues":
            self.revenue_btn.configure(
                fg_color="#2ECC71",
                border_width=0
            )
            self.expense_btn.configure(
                fg_color="transparent",
                border_width=2,
                border_color="#E74C3C"
            )
        else:
            self.revenue_btn.configure(
                fg_color="transparent",
                border_width=2,
                border_color="#2ECC71"
            )
            self.expense_btn.configure(
                fg_color="#E74C3C",
                border_width=0
            )
        
        # تحديث زر الإضافة
        add_text = "➕ إضافة إيراد" if tab_type == "revenues" else "➕ إضافة مصروف"
        add_color = "#2ECC71" if tab_type == "revenues" else "#E74C3C"
        hover_color = "#27AE60" if tab_type == "revenues" else "#C0392B"
        
        self.add_btn.configure(
            text=add_text,
            fg_color=add_color,
            hover_color=hover_color
        )
        
        # إعادة تحميل القائمة
        self.load_transactions()
    
    def add_transaction_dialog(self):
        """نافذة إضافة معاملة"""
        dialog = TransactionDialog(
            self.frame,
            self.db_manager,
            self.config,
            self.transaction_type,
            self.refresh_list
        )
    
    def refresh_list(self):
        """تحديث القائمة"""
        self.load_transactions()
        # تحديث الإحصائيات في العنوان
        for widget in self.frame.grid_slaves(row=0):
            widget.destroy()
        self.create_header()
    
    def show(self):
        """عرض الصفحة"""
        self.refresh_list()
        self.frame.grid(row=0, column=0, sticky="nsew")
    
    def hide(self):
        """إخفاء الصفحة"""
        self.frame.grid_forget()


class TransactionDialog(ctk.CTkToplevel):
    """نافذة إضافة معاملة (إيراد أو مصروف)"""
    
    def __init__(self, parent, db_manager, config, transaction_type, callback):
        super().__init__(parent)
        
        self.db_manager = db_manager
        self.config = config
        self.transaction_type = transaction_type
        self.callback = callback
        
        # إعدادات النافذة
        title = "إضافة إيراد" if transaction_type == "revenues" else "إضافة مصروف"
        self.title(title)
        self.geometry("500x550")
        self.resizable(False, False)
        
        # جعل النافذة في المنتصف
        self.transient(parent)
        self.grab_set()
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة النافذة"""
        # العنوان
        icon = "📈" if self.transaction_type == "revenues" else "📉"
        title_text = f"{icon} إضافة إيراد جديد" if self.transaction_type == "revenues" else f"{icon} إضافة مصروف جديد"
        
        title = ctk.CTkLabel(
            self,
            text=title_text,
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.pack(pady=20)
        
        # نموذج الإدخال
        form_frame = ctk.CTkFrame(self, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
        # العنوان
        ctk.CTkLabel(
            form_frame,
            text="العنوان *",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(10, 5))
        
        self.title_entry = ctk.CTkEntry(
            form_frame,
            height=40,
            font=ctk.CTkFont(size=14),
            placeholder_text="أدخل العنوان"
        )
        self.title_entry.pack(fill="x", pady=(0, 15))
        
        # المبلغ
        ctk.CTkLabel(
            form_frame,
            text=f"المبلغ ({self.config.get('currency', 'ر.س')}) *",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(10, 5))
        
        self.amount_entry = ctk.CTkEntry(
            form_frame,
            height=40,
            font=ctk.CTkFont(size=14),
            placeholder_text="0.00"
        )
        self.amount_entry.pack(fill="x", pady=(0, 15))
        
        # التصنيف
        ctk.CTkLabel(
            form_frame,
            text="التصنيف",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(10, 5))
        
        if self.transaction_type == "revenues":
            categories = ["مبيعات", "خدمات", "عمولات", "أرباح", "أخرى"]
        else:
            categories = ["رواتب", "إيجار", "صيانة", "مشتريات", "مرافق", "أخرى"]
        
        self.category_combo = ctk.CTkComboBox(
            form_frame,
            values=categories,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.category_combo.pack(fill="x", pady=(0, 15))
        self.category_combo.set(categories[0])
        
        # التاريخ
        ctk.CTkLabel(
            form_frame,
            text="التاريخ *",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(10, 5))
        
        self.date_entry = ctk.CTkEntry(
            form_frame,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.date_entry.pack(fill="x", pady=(0, 15))
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # الوصف
        ctk.CTkLabel(
            form_frame,
            text="الوصف",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(10, 5))
        
        self.description_entry = ctk.CTkTextbox(
            form_frame,
            height=80,
            font=ctk.CTkFont(size=14)
        )
        self.description_entry.pack(fill="x", pady=(0, 15))
        
        # أزرار الحفظ والإلغاء
        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=30, pady=20)
        
        save_color = "#2ECC71" if self.transaction_type == "revenues" else "#E74C3C"
        save_hover = "#27AE60" if self.transaction_type == "revenues" else "#C0392B"
        
        save_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 حفظ",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=45,
            fg_color=save_color,
            hover_color=save_hover,
            command=self.save_transaction
        )
        save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
        cancel_btn = ctk.CTkButton(
            buttons_frame,
            text="إلغاء",
            font=ctk.CTkFont(size=16),
            height=45,
            fg_color="#95A5A6",
            hover_color="#7F8C8D",
            command=self.destroy
        )
        cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
    def save_transaction(self):
        """حفظ المعاملة"""
        title = self.title_entry.get().strip()
        amount_str = self.amount_entry.get().strip()
        category = self.category_combo.get().strip()
        date_str = self.date_entry.get().strip()
        description = self.description_entry.get("1.0", "end-1c").strip()
        
        # التحقق من البيانات
        if not title:
            messagebox.showwarning("تحذير", "الرجاء إدخال العنوان")
            return
        
        if not amount_str:
            messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
            return
        
        try:
            amount = float(amount_str)
            if amount <= 0:
                messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
                return
        except ValueError:
            messagebox.showwarning("تحذير", "المبلغ غير صحيح")
            return
        
        try:
            if self.transaction_type == "revenues":
                self.db_manager.add_revenue(
                    title, amount, category, description, date_str
                )
                messagebox.showinfo("نجح", "تم إضافة الإيراد بنجاح")
            else:
                self.db_manager.add_expense(
                    title, amount, category, description, date_str
                )
                messagebox.showinfo("نجح", "تم إضافة المصروف بنجاح")
            
            self.callback()
            self.destroy()
            
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")
