"""
صفحة التقارير - Reports Page
النسخة المحسنة مع دعم كامل للطباعة والتصدير والمشاركة
"""

import customtkinter as ctk
from tkinter import messagebox, filedialog
from datetime import datetime, timedelta
import os
import tempfile
import platform
import subprocess

class ReportsPage:
    """صفحة التقارير المحسنة"""

    def __init__(self, parent, db_manager, config):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        self.selected_customer_id = None
        self.start_date = None
        self.end_date = None

        # أبعاد الأعمدة للجدول
        self.column_widths = [120, 200, 100, 100, 120]

        # إنشاء الإطار الرئيسي
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")

        # بناء الواجهة
        self.build_ui()

    def build_ui(self):
        """بناء واجهة صفحة التقارير المحسنة"""
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(2, weight=1)

        # العنوان
        self.create_header()

        # الفلاتر المحسنة
        self.create_enhanced_filters()

        # محتوى التقارير
        self.create_reports_content()

    def create_header(self):
        """إنشاء العنوان مع دعم RTL"""
        header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 15))
        header_frame.grid_columnconfigure(0, weight=1)

        # زر تحديث (يسار)
        refresh_btn = ctk.CTkButton(
            header_frame,
            text="🔄 تحديث",
            font=ctk.CTkFont(size=14),
            height=45,
            width=120,
            command=self.refresh_data
        )
        refresh_btn.grid(row=0, column=0, padx=20, sticky="w")

        # العنوان (وسط مع دعم RTL)
        title = ctk.CTkLabel(
            header_frame,
            text="📈 إدارة التقارير المالية",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.grid(row=0, column=1, padx=20, sticky="ew")

    def create_enhanced_filters(self):
        """إنشاء فلاتر محسنة مع دعم التاريخ والعميل"""
        filters_frame = ctk.CTkFrame(
            self.frame,
            fg_color=("#F0F0F0", "#2B2B2B"),
            corner_radius=15,
            height=120
        )
        filters_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 15))
        filters_frame.grid_propagate(False)

        # عنوان الفلاتر
        filters_title = ctk.CTkLabel(
            filters_frame,
            text="🔍 فلاتر البحث والتخصيص",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e",
            justify="right"
        )
        filters_title.pack(fill="x", padx=20, pady=(15, 10))

        # صف الفلاتر - ثلاثة أعمدة
        filters_row = ctk.CTkFrame(filters_frame, fg_color="transparent")
        filters_row.pack(fill="x", padx=20, pady=10)

        # عمود التاريخ
        date_frame = ctk.CTkFrame(filters_row, fg_color="transparent", width=200)
        date_frame.pack(side="right", padx=15, fill="x", expand=True)

        ctk.CTkLabel(
            date_frame,
            text="📅 الفترة الزمنية:",
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="e",
            justify="right"
        ).pack(fill="x")

        # حقول التاريخ
        date_input_frame = ctk.CTkFrame(date_frame, fg_color="transparent")
        date_input_frame.pack(fill="x", pady=5)

        # تاريخ البداية
        start_label = ctk.CTkLabel(
            date_input_frame,
            text="من:",
            font=ctk.CTkFont(size=11),
            width=30
        )
        start_label.pack(side="right", padx=(5, 0))

        self.start_date_entry = ctk.CTkEntry(
            date_input_frame,
            placeholder_text="YYYY-MM-DD",
            width=100,
            height=35
        )
        self.start_date_entry.pack(side="right", padx=(0, 5))

        # تاريخ النهاية
        end_label = ctk.CTkLabel(
            date_input_frame,
            text="إلى:",
            font=ctk.CTkFont(size=11),
            width=30
        )
        end_label.pack(side="right", padx=(10, 0))

        self.end_date_entry = ctk.CTkEntry(
            date_input_frame,
            placeholder_text="YYYY-MM-DD",
            width=100,
            height=35
        )
        self.end_date_entry.pack(side="right", padx=(0, 10))

        # عمود العميل
        customer_frame = ctk.CTkFrame(filters_row, fg_color="transparent", width=200)
        customer_frame.pack(side="right", padx=15, fill="x", expand=True)

        ctk.CTkLabel(
            customer_frame,
            text="👤 اختيار العميل:",
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="e",
            justify="right"
        ).pack(fill="x")

        # قائمة العملاء المحسنة
        customers = self.db_manager.get_all_customers()
        customer_names = ["جميع العملاء"] + [c['name'] for c in customers]

        self.customer_filter = ctk.CTkComboBox(
            customer_frame,
            values=customer_names,
            width=180,
            height=35,
            font=ctk.CTkFont(size=12),
            command=self.apply_filters,
            dropdown_font=ctk.CTkFont(size=11),
            justify="right"
        )
        self.customer_filter.set("جميع العملاء")
        self.customer_filter.pack(fill="x", pady=5)

        # عمود الأزرار
        buttons_frame = ctk.CTkFrame(filters_row, fg_color="transparent", width=200)
        buttons_frame.pack(side="right", padx=15, fill="x", expand=True)

        ctk.CTkLabel(
            buttons_frame,
            text="⚡ إجراءات سريعة:",
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="e",
            justify="right"
        ).pack(fill="x", pady=(0, 5))

        # أزرار سريعة - صف واحد
        quick_buttons_frame = ctk.CTkFrame(buttons_frame, fg_color="transparent")
        quick_buttons_frame.pack(fill="x")

        # اليوم
        today_btn = ctk.CTkButton(
            quick_buttons_frame,
            text="اليوم",
            width=50,
            height=30,
            font=ctk.CTkFont(size=10),
            command=lambda: self.set_date_range("today")
        )
        today_btn.pack(side="right", padx=2)

        # هذا الأسبوع
        week_btn = ctk.CTkButton(
            quick_buttons_frame,
            text="أسبوع",
            width=50,
            height=30,
            font=ctk.CTkFont(size=10),
            command=lambda: self.set_date_range("week")
        )
        week_btn.pack(side="right", padx=2)

        # هذا الشهر
        month_btn = ctk.CTkButton(
            quick_buttons_frame,
            text="شهر",
            width=50,
            height=30,
            font=ctk.CTkFont(size=10),
            command=lambda: self.set_date_range("month")
        )
        month_btn.pack(side="right", padx=2)

        # تطبيق الفلاتر
        apply_btn = ctk.CTkButton(
            quick_buttons_frame,
            text="تطبيق",
            width=60,
            height=30,
            font=ctk.CTkFont(size=10),
            command=self.apply_filters
        )
        apply_btn.pack(side="right", padx=2)

        # مسح الفلاتر
        clear_btn = ctk.CTkButton(
            quick_buttons_frame,
            text="مسح",
            width=50,
            height=30,
            font=ctk.CTkFont(size=10),
            command=self.clear_filters
        )
        clear_btn.pack(side="right", padx=2)

    def create_reports_content(self):
        """إنشاء محتوى التقارير مع الجدول المحسن"""
        content_frame = ctk.CTkScrollableFrame(self.frame, corner_radius=15)
        content_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))

        # التقارير والبيانات
        self.create_data_section(content_frame)

        # الإحصائيات
        self.create_stats_section(content_frame)

        # أزرار التقارير - محسنة
        self.create_action_buttons(content_frame)

    def create_data_section(self, parent):
        """إنشاء قسم البيانات مع الجدول المحسن"""
        data_frame = ctk.CTkFrame(parent, fg_color=("#F8F8F8", "#1E1E1E"), corner_radius=15)
        data_frame.pack(fill="both", expand=True, padx=10, pady=15)

        # عنوان القسم
        title_frame = ctk.CTkFrame(data_frame, fg_color="transparent")
        title_frame.pack(fill="x", padx=20, pady=(15, 10))

        title = ctk.CTkLabel(
            title_frame,
            text="📊 بيانات المعاملات المالية",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e",
            justify="right"
        )
        title.pack(side="right")

        # زر عرض التقرير
        show_report_btn = ctk.CTkButton(
            title_frame,
            text="📋 عرض التقرير المفصل",
            font=ctk.CTkFont(size=12, weight="bold"),
            height=35,
            command=self.show_detailed_report
        )
        show_report_btn.pack(side="left")

        # إطار الجدول
        table_frame = ctk.CTkFrame(data_frame, fg_color=("#FFFFFF", "#2D2D2D"), corner_radius=10)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        # إنشاء الجدول مع أعمدة محسنة
        self.create_enhanced_table(table_frame)

    def create_enhanced_table(self, parent):
        """إنشاء جدول محسن بالأعمدة المطلوبة"""
        # عنوان الجدول
        table_title = ctk.CTkLabel(
            parent,
            text="💰 ملخص الحسابات والتسويات",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e",
            justify="right"
        )
        table_title.pack(fill="x", padx=15, pady=(15, 5))

        # إطار الجدول مع شريط تمرير
        table_container = ctk.CTkFrame(parent, fg_color=("#F0F0F0", "#2B2B2B"), corner_radius=8)
        table_container.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # إنشاء الجدول
        columns = ['التاريخ', 'اسم العميل', 'مدين', 'دائن', 'الرصيد']
        self.transactions_table = ctk.CTkScrollableFrame(table_container, orientation="vertical")
        self.transactions_table.pack(fill="both", expand=True, padx=10, pady=10)

        # عنوان الأعمدة
        header_frame = ctk.CTkFrame(self.transactions_table, fg_color=("#3B8ED0", "#2563EB"), corner_radius=5)
        header_frame.pack(fill="x", pady=(0, 5))

        for i, column in enumerate(columns):
            header_label = ctk.CTkLabel(
                header_frame,
                text=column,
                font=ctk.CTkFont(size=12, weight="bold"),
                width=self.column_widths[i],
                text_color="white"
            )
            header_label.pack(side="right", padx=2, pady=5)

        # تحديث البيانات
        self.refresh_transactions_data()

    def refresh_transactions_data(self):
        """تحديث بيانات المعاملات في الجدول"""
        # مسح البيانات القديمة
        # for widget in self.transactions_table.winfo_children():
        #     if widget.winfo_class() != '!ctkframe':  # لا نحذف الإطار الرئيسي
        #         widget.destroy()

        # الحصول على البيانات
        transactions = self.get_filtered_transactions()

        # عرض البيانات في الجدول
        running_balance = 0
        for transaction in transactions:
            running_balance += transaction['debit'] - transaction['credit']

            row_frame = ctk.CTkFrame(
                self.transactions_table,
                fg_color=("#FFFFFF", "#2D2D2D") if len(self.transactions_table.winfo_children()) % 2 == 0 else ("#F9F9F9", "#1A1A1A"),
                corner_radius=3
            )
            row_frame.pack(fill="x", pady=1)

            # البيانات
            data = [
                transaction['date'],
                transaction['customer_name'],
                f"{transaction['debit']:,.2f}" if transaction['debit'] > 0 else "-",
                f"{transaction['credit']:,.2f}" if transaction['credit'] > 0 else "-",
                f"{running_balance:,.2f}"
            ]

            for i, value in enumerate(data):
                cell_label = ctk.CTkLabel(
                    row_frame,
                    text=value,
                    font=ctk.CTkFont(size=11),
                    width=self.column_widths[i]
                )
                cell_label.pack(side="right", padx=2, pady=5)

    def create_stats_section(self, parent):
        """إنشاء قسم الإحصائيات المحسن"""
        stats_frame = ctk.CTkFrame(parent, fg_color=("#F8F8F8", "#1E1E1E"), corner_radius=15)
        stats_frame.pack(fill="x", padx=10, pady=15)

        # عنوان القسم
        title = ctk.CTkLabel(
            stats_frame,
            text="📈 الإحصائيات المالية",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e",
            justify="right"
        )
        title.pack(fill="x", padx=20, pady=(15, 10))

        # شبكة الإحصائيات - ثلاثة أعمدة
        stats_container = ctk.CTkFrame(stats_frame, fg_color="transparent")
        stats_container.pack(fill="x", padx=20, pady=(0, 15))

        # إنشاء الإحصائيات
        stats_data = self.get_current_statistics()

        # عرض الإحصائيات في شبكة
        for i, (label, value, color) in enumerate(stats_data):
            bg_color = self.get_background_color(color)

            stat_card = ctk.CTkFrame(
                stats_container,
                fg_color=bg_color,
                corner_radius=10,
                width=200,
                height=80
            )
            stat_card.pack(side="right", padx=8, pady=5, fill="both", expand=True)

            # قيمة الإحصائية
            value_label = ctk.CTkLabel(
                stat_card,
                text=str(value),
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=color
            )
            value_label.pack(pady=(15, 5))

            # تسمية الإحصائية
            label_label = ctk.CTkLabel(
                stat_card,
                text=label,
                font=ctk.CTkFont(size=12, weight="bold")
            )
            label_label.pack(pady=(0, 15))

    def create_action_buttons(self, parent):
        """إنشاء أزرار الإجراءات محسنة"""
        actions_frame = ctk.CTkFrame(parent, fg_color="transparent")
        actions_frame.pack(fill="x", padx=10, pady=20)

        # عنوان القسم
        title = ctk.CTkLabel(
            actions_frame,
            text="🛠️ إجراءات ومشاركة",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e",
            justify="right"
        )
        title.pack(fill="x", pady=(0, 15))

        # صف الأزرار الأول
        buttons_row1 = ctk.CTkFrame(actions_frame, fg_color="transparent")
        buttons_row1.pack(fill="x", pady=5)

        # أزرار الطباعة والتصدير
        export_buttons = [
            ("📄 PDF", self.export_pdf, "#E74C3C", 120),
            ("📊 Excel", self.export_excel, "#2ECC71", 120),
            ("🖨️ طباعة", self.print_report, "#3498DB", 120),
            ("📱 مشاركة", self.share_report, "#9B59B6", 120),
        ]

        for text, command, color, width in export_buttons:
            btn = ctk.CTkButton(
                buttons_row1,
                text=text,
                font=ctk.CTkFont(size=12, weight="bold"),
                height=45,
                width=width,
                fg_color=color,
                command=command
            )
            btn.pack(side="right", padx=5, pady=5)

        # صف الأزرار الثاني
        buttons_row2 = ctk.CTkFrame(actions_frame, fg_color="transparent")
        buttons_row2.pack(fill="x", pady=5)

        # أزرار إضافية
        additional_buttons = [
            ("💾 نسخة احتياطية", self.create_backup, "#3B8ED0", 150),
            ("📅 تقرير اليوم", self.today_report, "#F39C12", 150),
            ("📈 تقرير مخصص", self.custom_report, "#E67E22", 150),
            ("🔄 تحديث البيانات", self.refresh_data, "#95A5A6", 150),
        ]

        for text, command, color, width in additional_buttons:
            btn = ctk.CTkButton(
                buttons_row2,
                text=text,
                font=ctk.CTkFont(size=12, weight="bold"),
                height=45,
                width=width,
                fg_color=color,
                command=command
            )
            btn.pack(side="right", padx=5, pady=5)

    def get_background_color(self, color):
        """الحصول على لون خلفية مناسب للألوان المحددة"""
        if color == "#E74C3C":  # أحمر
            return ("#FDF2F2", "#331111")
        elif color == "#2ECC71":  # أخضر
            return ("#F2FDF7", "#113311")
        elif color == "#F39C12":  # برتقالي
            return ("#FFF8E7", "#332211")
        elif color == "#3B8ED0":  # أزرق
            return ("#F2F8FF", "#113333")
        elif color == "#9B59B6":  # بنفسجي
            return ("#F8F2FF", "#331133")
        elif color == "#3498DB":  # أزرق فاتح
            return ("#F2F8FD", "#113333")
        elif color == "#E67E22":  # برتقالي أحمر
            return ("#FFF5EF", "#332211")
        elif color == "#95A5A6":  # رمادي
            return ("#F5F5F5", "#333333")
        else:
            return (color, color)

    def get_filtered_transactions(self):
        """الحصول على المعاملات المفلترة مجمعة حسب العميل والتاريخ"""
        transactions = []

        # تحديد التواريخ
        start_date = self.start_date_entry.get().strip()
        end_date = self.end_date_entry.get().strip()

        # تحديد العميل
        selected_customer = self.customer_filter.get()

        try:
            conn = self.db_manager.get_connection()
            cursor = conn.cursor()

            # استعلام مجمع للمعاملات حسب العميل والتاريخ
            query = """
                SELECT
                    DATE(t.transaction_date) as date,
                    t.customer_name,
                    SUM(t.debit) as total_debit,
                    SUM(t.credit) as total_credit
                FROM (
                    SELECT
                        d.created_at as transaction_date,
                        c.name as customer_name,
                        d.amount as debit,
                        0 as credit,
                        c.id as customer_id
                    FROM debts d
                    JOIN customers c ON d.customer_id = c.id
                    WHERE 1=1
            """

            params = []

            if start_date:
                query += " AND DATE(d.created_at) >= ?"
                params.append(start_date)

            if end_date:
                query += " AND DATE(d.created_at) <= ?"
                params.append(end_date)

            if selected_customer != "جميع العملاء":
                query += " AND c.name = ?"
                params.append(selected_customer)

            query += """
                    UNION ALL
                    SELECT
                        p.payment_date as transaction_date,
                        c.name as customer_name,
                        0 as debit,
                        p.amount as credit,
                        c.id as customer_id
                    FROM payments p
                    JOIN customers c ON p.customer_id = c.id
                    WHERE 1=1
            """

            # إعادة تطبيق الفلاتر للمدفوعات
            if start_date:
                query += " AND DATE(p.payment_date) >= ?"
                params.append(start_date)

            if end_date:
                query += " AND DATE(p.payment_date) <= ?"
                params.append(end_date)

            if selected_customer != "جميع العملاء":
                query += " AND c.name = ?"
                params.append(selected_customer)

            query += """
                ) t
                GROUP BY DATE(t.transaction_date), t.customer_name, t.customer_id
                ORDER BY DATE(t.transaction_date), t.customer_name
            """

            cursor.execute(query, params)

            for row in cursor.fetchall():
                transactions.append({
                    'date': row['date'],
                    'customer_name': row['customer_name'],
                    'debit': row['total_debit'] or 0,
                    'credit': row['total_credit'] or 0
                })

            conn.close()

        except Exception as e:
            messagebox.showerror("خطأ", f"خطأ في جلب البيانات: {str(e)}")

        return transactions

    def get_current_statistics(self):
        """الحصول على الإحصائيات الحالية"""
        try:
            currency = self.config.get("currency", "ريال")

            if self.start_date_entry.get() and self.end_date_entry.get():
                start_date = self.start_date_entry.get()
                end_date = self.end_date_entry.get()

                # إحصائيات للفترة المحددة
                transactions = self.get_filtered_transactions()
                total_debit = sum(t['debit'] for t in transactions)
                total_credit = sum(t['credit'] for t in transactions)
                balance = total_debit - total_credit

                return [
                    ("إجمالي المدين", f"{total_debit:,.2f} {currency}", "#E74C3C"),
                    ("إجمالي الدائن", f"{total_credit:,.2f} {currency}", "#2ECC71"),
                    ("الرصيد الصافي", f"{balance:,.2f} {currency}", "#F39C12" if balance >= 0 else "#E74C3C"),
                ]
            else:
                # إحصائيات شاملة
                stats = self.db_manager.get_statistics()

                return [
                    ("إجمالي العملاء", str(stats['customers_count']), "#3B8ED0"),
                    ("إجمالي الديون", f"{stats['total_debts']:,.2f} {currency}", "#E74C3C"),
                    ("الرصيد المتبقي", f"{stats['remaining_balance']:,.2f} {currency}", "#F39C12"),
                ]
        except:
            return [("لا توجد بيانات", "0", "#95A5A6")]

    def set_date_range(self, period):
        """تحديد الفترة الزمنية بسرعة"""
        today = datetime.now()

        # مسح الحقول أولاً
        self.start_date_entry.delete(0, "end")
        self.end_date_entry.delete(0, "end")

        if period == "today":
            self.start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
            self.end_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        elif period == "week":
            week_ago = today - timedelta(days=7)
            self.start_date_entry.insert(0, week_ago.strftime("%Y-%m-%d"))
            self.end_date_entry.insert(0, today.strftime("%Y-%m-%d"))
        elif period == "month":
            month_ago = today - timedelta(days=30)
            self.start_date_entry.insert(0, month_ago.strftime("%Y-%m-%d"))
            self.end_date_entry.insert(0, today.strftime("%Y-%m-%d"))

        self.apply_filters()

    def apply_filters(self, choice=None):
        """تطبيق الفلاتر"""
        # تحديث الجدول
        self.refresh_transactions_data()

        # تحديث الإحصائيات
        self.refresh_stats()

        messagebox.showinfo("نجح", "تم تطبيق الفلاتر بنجاح")

    def clear_filters(self):
        """مسح جميع الفلاتر"""
        self.start_date_entry.delete(0, "end")
        self.end_date_entry.delete(0, "end")
        self.customer_filter.set("جميع العملاء")

        self.apply_filters()

    def show_detailed_report(self):
        """عرض التقرير المفصل في نافذة منفصلة"""
        # إنشاء نافذة التقرير
        report_window = ctk.CTkToplevel(self.frame)
        report_window.title("التقرير المالي المفصل")
        report_window.geometry("1000x700")

        # إطار العنوان
        header_frame = ctk.CTkFrame(report_window, fg_color=("#3B8ED0", "#2563EB"))
        header_frame.pack(fill="x", padx=0, pady=0)

        title = ctk.CTkLabel(
            header_frame,
            text="📊 التقرير المالي المفصل",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="white"
        )
        title.pack(pady=20)

        # إطار المحتوى مع التمرير
        content_frame = ctk.CTkScrollableFrame(report_window)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # معلومات التقرير
        info_frame = ctk.CTkFrame(content_frame, fg_color=("#F8F8F8", "#1E1E1E"))
        info_frame.pack(fill="x", pady=(0, 20))

        info_text = f"التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        if self.start_date_entry.get() and self.end_date_entry.get():
            info_text += f"الفترة: من {self.start_date_entry.get()} إلى {self.end_date_entry.get()}\n"
        if self.customer_filter.get() != "جميع العملاء":
            info_text += f"العميل: {self.customer_filter.get()}"

        info_label = ctk.CTkLabel(
            info_frame,
            text=info_text,
            font=ctk.CTkFont(size=12),
            anchor="e",
            justify="right"
        )
        info_label.pack(padx=20, pady=15)

        # إحصائيات موجزة
        stats_data = self.get_current_statistics()
        for label, value, color in stats_data:
            bg_color = self.get_background_color(color)
            stat_frame = ctk.CTkFrame(content_frame, fg_color=bg_color)
            stat_frame.pack(fill="x", pady=5)

            value_label = ctk.CTkLabel(
                stat_frame,
                text=value,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=color
            )
            value_label.pack(side="right", padx=20, pady=15)

            label_label = ctk.CTkLabel(
                stat_frame,
                text=label,
                font=ctk.CTkFont(size=14, weight="bold"),
                anchor="e",
                justify="right"
            )
            label_label.pack(side="left", padx=20, pady=15)

    def refresh_data(self):
        """تحديث جميع البيانات"""
        self.refresh_transactions_data()
        self.refresh_stats()
        messagebox.showinfo("تحديث", "تم تحديث البيانات بنجاح")

    def refresh_stats(self):
        """تحديث الإحصائيات"""
        # إعادة بناء قسم الإحصائيات
        for widget in self.frame.winfo_children():
            if hasattr(widget, 'winfo_children'):
                for child in widget.winfo_children():
                    if hasattr(child, 'winfo_children'):
                        for grandchild in child.winfo_children():
                            if 'الإحصائيات المالية' in str(grandchild):
                                # تحديث الإحصائيات
                                self.refresh_transactions_data()
                                return

    def export_pdf(self):
        """تصدير PDF"""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfgen import canvas
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            from arabic_reshaper import reshape
            from bidi.algorithm import get_display

            filename = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")],
                initialfile=f"تقرير_{datetime.now().strftime('%Y%m%d')}.pdf"
            )

            if not filename:
                return

            # إنشاء PDF محسن
            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4

            # تسجيل خط عربي
            font_path = self.find_arabic_font()
            if font_path:
                pdfmetrics.registerFont(TTFont('Arabic', font_path))

            # عنوان التقرير
            title = "التقرير المالي المفصل"
            reshaped_title = reshape(title)
            bidi_title = get_display(reshaped_title)

            c.setFont("Arabic", 20)
            c.drawRightString(width - 50, height - 50, bidi_title)

            # البيانات
            transactions = self.get_filtered_transactions()

            y = height - 100
            c.setFont("Arabic", 12)

            # إحصائيات
            stats_data = self.get_current_statistics()
            for label, value, color in stats_data:
                text = f"{label}: {value}"
                reshaped_text = reshape(text)
                bidi_text = get_display(reshaped_text)
                c.drawRightString(width - 50, y, bidi_text)
                y -= 25

            # المعاملات
            y -= 20
            c.setFont("Arabic", 10)

            for transaction in transactions:
                text = f"{transaction['date']} - {transaction['customer_name']} - مدين: {transaction['debit']} - دائن: {transaction['credit']}"
                reshaped_text = reshape(text)
                bidi_text = get_display(reshaped_text)
                c.drawRightString(width - 50, y, bidi_text)
                y -= 15
                if y < 50:
                    c.showPage()
                    y = height - 50

            c.save()
            messagebox.showinfo("نجح", f"تم تصدير التقرير بنجاح إلى:\n{filename}")

        except ImportError:
            messagebox.showwarning(
                "تنبيه",
                "مكتبات reportlab و arabic_reshaper و python-bidi غير مثبتة"
            )
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل تصدير PDF: {str(e)}")

    def export_excel(self):
        """تصدير Excel"""
        try:
            import pandas as pd

            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                initialfile=f"تقرير_{datetime.now().strftime('%Y%m%d')}.xlsx"
            )

            if not filename:
                return

            # إنشاء البيانات
            transactions = self.get_filtered_transactions()
            if transactions:
                df = pd.DataFrame(transactions)
                df['الرصيد'] = df.apply(lambda row: row['debit'] - row['credit'], axis=1)

                # حفظ في Excel
                with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                    df.to_excel(writer, sheet_name='المعاملات', index=False)

            messagebox.showinfo("نجح", f"تم تصدير البيانات بنجاح إلى:\n{filename}")

        except ImportError:
            messagebox.showwarning("تنبيه", "مكتبة pandas غير مثبتة")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل تصدير Excel: {str(e)}")

    def print_report(self):
        """طباعة التقرير مع رأس الشركة والشعار"""
        try:
            # إنشاء ملف PDF مؤقت مع تصميم محسن
            temp_file = os.path.join(tempfile.gettempdir(), f"temp_report_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf")
            self.export_pdf_with_header(temp_file)

            # فتح ملف PDF للطباعة
            if platform.system() == 'Windows':
                # استخدام shell=True لتجنب مشاكل الطباعة
                subprocess.run(['cmd', '/c', 'start', '/p', temp_file], shell=True)
            elif platform.system() == 'Darwin':
                subprocess.run(['open', temp_file])
            else:
                subprocess.run(['xdg-open', temp_file])

            messagebox.showinfo("طباعة", "تم فتح التقرير للطباعة")

        except Exception as e:
            messagebox.showerror("خطأ", f"فشل طباعة التقرير: {str(e)}")

    def share_report(self):
        """مشاركة التقرير"""
        temp_file = os.path.join(tempfile.gettempdir(), f"report_{datetime.now().strftime('%Y%m%d')}.pdf")
        self.export_pdf_to_file(temp_file)

        messagebox.showinfo(
            "مشاركة",
            f"تم حفظ التقرير في:\n{temp_file}\n\nيمكنك مشاركته الآن"
        )

    def create_backup(self):
        """إنشاء نسخة احتياطية"""
        try:
            backup_file = self.db_manager.create_backup()
            messagebox.showinfo("نجح", f"تم إنشاء النسخة الاحتياطية بنجاح:\n{backup_file}")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل إنشاء النسخة الاحتياطية: {str(e)}")

    def today_report(self):
        """تقرير اليوم"""
        self.set_date_range("today")
        self.show_detailed_report()

    def custom_report(self):
        """تقرير مخصص"""
        messagebox.showinfo(
            "تقرير مخصص",
            "يمكنك تحديد التواريخ في الفلاتر أعلاه ثم الضغط على 'تطبيق'\n"
            "ثم اضغط على 'عرض التقرير المفصل'"
        )

    def export_pdf_to_file(self, filename):
        """تصدير PDF إلى ملف محدد"""
        self.export_pdf_with_header(filename)

    def export_pdf_with_header(self, filename):
        """تصدير PDF مع رأس الشركة والشعار"""
        try:
            from reportlab.lib.pagesizes import A4, letter
            from reportlab.pdfgen import canvas
            from reportlab.lib import colors
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
            from reportlab.lib.units import inch
            from arabic_reshaper import reshape
            from bidi.algorithm import get_display

            # إنشاء مستند PDF
            doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=50)
            width, height = A4
            elements = []

            # أنماط النص
            styles = getSampleStyleSheet()
            arabic_style = ParagraphStyle(
                'Arabic',
                parent=styles['Normal'],
                fontSize=12,
                alignment=2,  # محاذاة لليمين
                fontName='Helvetica'
            )

            title_style = ParagraphStyle(
                'Title',
                parent=styles['Title'],
                fontSize=20,
                alignment=1,  # وسط
                fontName='Helvetica-Bold'
            )

            # رأس الشركة
            company_name = "نظام إدارة الديون"
            reshaped_company = reshape(company_name)
            bidi_company = get_display(reshaped_company)

            elements.append(Paragraph(bidi_company, title_style))
            elements.append(Spacer(1, 0.5*inch))

            # معلومات التقرير
            customer_name = self.customer_filter.get()
            if customer_name == "جميع العملاء":
                customer_info = "جميع العملاء"
            else:
                customer_info = customer_name

            reshaped_customer = reshape(f"العميل: {customer_info}")
            bidi_customer = get_display(reshaped_customer)

            date_info = f"التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            reshaped_date = reshape(date_info)
            bidi_date = get_display(reshaped_date)

            elements.append(Paragraph(bidi_customer, arabic_style))
            elements.append(Paragraph(bidi_date, arabic_style))
            elements.append(Spacer(1, 0.3*inch))

            # البيانات
            transactions = self.get_filtered_transactions()

            if transactions:
                # رأس الجدول
                headers = ['التاريخ', 'اسم العميل', 'مدين', 'دائن', 'الرصيد']
                reshaped_headers = [reshape(h) for h in headers]
                bidi_headers = [get_display(h) for h in reshaped_headers]

                data = [bidi_headers]

                running_balance = 0
                currency = self.config.get("currency", "ريال")

                for transaction in transactions:
                    running_balance += transaction['debit'] - transaction['credit']

                    row = [
                        transaction['date'],
                        reshape(transaction['customer_name']),
                        f"{transaction['debit']:,.2f}" if transaction['debit'] > 0 else "-",
                        f"{transaction['credit']:,.2f}" if transaction['credit'] > 0 else "-",
                        f"{running_balance:,.2f}"
                    ]

                    # تشكيل النصوص العربية
                    row[1] = get_display(row[1])  # اسم العميل

                    data.append(row)

                # إنشاء الجدول
                table = Table(data, colWidths=[80, 120, 80, 80, 80])

                # تنسيق الجدول
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.blue),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                ]))

                elements.append(table)

                # إحصائيات إجمالية
                elements.append(Spacer(1, 0.5*inch))

                total_debit = sum(t['debit'] for t in transactions)
                total_credit = sum(t['credit'] for t in transactions)
                net_balance = total_debit - total_credit

                summary_data = [
                    [get_display(reshape("إجمالي المدين")), f"{total_debit:,.2f} {currency}"],
                    [get_display(reshape("إجمالي الدائن")), f"{total_credit:,.2f} {currency}"],
                    [get_display(reshape("صافي الرصيد")), f"{net_balance:,.2f} {currency}"]
                ]

                summary_table = Table(summary_data, colWidths=[150, 150])
                summary_table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 12),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('BACKGROUND', (0, 0), (-1, -1), colors.lightgrey),
                ]))

                elements.append(summary_table)

            # بناء المستند
            doc.build(elements)

        except ImportError:
            # في حالة عدم توفر المكتبات، استخدم الطريقة البسيطة
            try:
                from reportlab.lib.pagesizes import A4
                from reportlab.pdfgen import canvas
                c = canvas.Canvas(filename, pagesize=A4)
                width, height = A4

                c.setFont("Helvetica", 16)
                c.drawString(200, height - 50, "نظام إدارة الديون")

                c.setFont("Helvetica", 12)
                c.drawString(50, height - 80, f"العميل: {self.customer_filter.get()}")
                c.drawString(50, height - 100, f"التاريخ: {datetime.now().strftime('%Y-%m-%d')}")

                transactions = self.get_filtered_transactions()
                y = height - 130
                c.setFont("Helvetica", 10)

                for transaction in transactions:
                    text = f"{transaction['date']} - {transaction['customer_name']} - مدين: {transaction['debit']} - دائن: {transaction['credit']}"
                    c.drawString(50, y, text)
                    y -= 15

                c.save()
            except:
                pass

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

    def show(self):
        """عرض الصفحة"""
        self.frame.grid(row=0, column=0, sticky="nsew")

    def hide(self):
        """إخفاء الصفحة"""
        self.frame.grid_forget()