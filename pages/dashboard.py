"""
صفحة الرئيسية - Dashboard
"""

import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime, timedelta

class DashboardPage:
    """صفحة الرئيسية"""
    
    def __init__(self, parent, db_manager, config):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        
        # إنشاء الإطار الرئيسي
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة الصفحة الرئيسية"""
        # الإطار الرئيسي قابل للتمدد
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_rowconfigure(1, weight=1)
        
        # العنوان
        title_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        title_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 20))
        
        title = ctk.CTkLabel(
            title_frame,
            text="📊 لوحة التحكم",
            font=ctk.CTkFont(size=28, weight="bold", family="Arial")
        )
        title.pack(side="right", padx=20)
        
        date_label = ctk.CTkLabel(
            title_frame,
            text=datetime.now().strftime("%Y/%m/%d"),
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        date_label.pack(side="left", padx=20)
        
        # بطاقات الإحصائيات
        self.create_stats_cards()
        
        # الجداول السفلية
        self.create_bottom_section()
    
    def create_stats_cards(self):
        """إنشاء بطاقات الإحصائيات"""
        stats_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        stats_frame.grid(row=1, column=0, columnspan=2, sticky="new", padx=10)
        
        # تكوين الأعمدة
        for i in range(4):
            stats_frame.grid_columnconfigure(i, weight=1)
        
        # الحصول على الإحصائيات
        stats = self.db_manager.get_statistics()
        currency = self.config.get("currency", "ر.س")
        
        # البطاقات
        cards_data = [
            {
                "title": "👥 عدد العملاء",
                "value": str(stats['customers_count']),
                "color": "#3B8ED0",
                "icon": "👥"
            },
            {
                "title": "💳 إجمالي الديون",
                "value": f"{stats['total_debts']:,.2f} {currency}",
                "color": "#E74C3C",
                "icon": "💳"
            },
            {
                "title": "✅ المدفوعات",
                "value": f"{stats['total_payments']:,.2f} {currency}",
                "color": "#2ECC71",
                "icon": "✅"
            },
            {
                "title": "⏳ الرصيد المتبقي",
                "value": f"{stats['remaining_balance']:,.2f} {currency}",
                "color": "#F39C12",
                "icon": "⏳"
            }
        ]
        
        for i, card_data in enumerate(cards_data):
            self.create_stat_card(stats_frame, i, card_data)
    
    def create_stat_card(self, parent, column, data):
        """إنشاء بطاقة إحصائية واحدة"""
        card = ctk.CTkFrame(parent, corner_radius=15, fg_color=data["color"])
        card.grid(row=0, column=column, padx=10, pady=10, sticky="ew")
        
        # الأيقونة
        icon_label = ctk.CTkLabel(
            card,
            text=data["icon"],
            font=ctk.CTkFont(size=40)
        )
        icon_label.pack(pady=(20, 10))
        
        # العنوان
        title_label = ctk.CTkLabel(
            card,
            text=data["title"],
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="white"
        )
        title_label.pack()
        
        # القيمة
        value_label = ctk.CTkLabel(
            card,
            text=data["value"],
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="white"
        )
        value_label.pack(pady=(5, 20))
    
    def create_bottom_section(self):
        """إنشاء القسم السفلي"""
        bottom_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        bottom_frame.grid(row=2, column=0, columnspan=2, sticky="nsew", pady=20, padx=10)
        
        bottom_frame.grid_columnconfigure(0, weight=1)
        bottom_frame.grid_columnconfigure(1, weight=1)
        bottom_frame.grid_rowconfigure(0, weight=1)
        
        # قائمة أحدث الديون
        self.create_recent_debts(bottom_frame)
        
        # قائمة أحدث المدفوعات
        self.create_recent_payments(bottom_frame)
    
    def create_recent_debts(self, parent):
        """قائمة أحدث الديون"""
        frame = ctk.CTkFrame(parent, corner_radius=15)
        frame.grid(row=0, column=0, sticky="nsew", padx=5)
        
        # العنوان
        title = ctk.CTkLabel(
            frame,
            text="💳 أحدث الديون",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.pack(pady=15, padx=20, anchor="e")
        
        # إطار قابل للتمرير
        scroll_frame = ctk.CTkScrollableFrame(frame, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # الحصول على أحدث الديون
        debts = self.db_manager.get_all_debts()[:10]
        currency = self.config.get("currency", "ر.س")
        
        if debts:
            for debt in debts:
                self.create_debt_item(scroll_frame, debt, currency)
        else:
            no_data = ctk.CTkLabel(
                scroll_frame,
                text="لا توجد ديون مسجلة",
                font=ctk.CTkFont(size=14),
                text_color="gray"
            )
            no_data.pack(pady=20)
    
    def create_debt_item(self, parent, debt, currency):
        """إنشاء عنصر دين"""
        item_frame = ctk.CTkFrame(parent, corner_radius=10, fg_color=("#E8E8E8", "#2B2B2B"))
        item_frame.pack(fill="x", pady=5, padx=5)
        
        # معلومات الدين
        info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
        info_frame.pack(fill="x", padx=10, pady=8)
        
        # اسم العميل
        name_label = ctk.CTkLabel(
            info_frame,
            text=debt['customer_name'],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        )
        name_label.pack(side="right", padx=5)
        
        # المبلغ
        amount_label = ctk.CTkLabel(
            info_frame,
            text=f"{debt['amount']:,.2f} {currency}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#E74C3C"
        )
        amount_label.pack(side="left", padx=5)
        
        # التاريخ
        date_str = debt['debt_date'].split()[0]
        date_label = ctk.CTkLabel(
            info_frame,
            text=date_str,
            font=ctk.CTkFont(size=11),
            text_color="gray"
        )
        date_label.pack(side="left", padx=10)
    
    def create_recent_payments(self, parent):
        """قائمة أحدث المدفوعات"""
        frame = ctk.CTkFrame(parent, corner_radius=15)
        frame.grid(row=0, column=1, sticky="nsew", padx=5)
        
        # العنوان
        title = ctk.CTkLabel(
            frame,
            text="✅ أحدث المدفوعات",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.pack(pady=15, padx=20, anchor="e")
        
        # إطار قابل للتمرير
        scroll_frame = ctk.CTkScrollableFrame(frame, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # الحصول على أحدث المدفوعات
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT p.*, c.name as customer_name
            FROM payments p
            JOIN customers c ON p.customer_id = c.id
            ORDER BY p.payment_date DESC
            LIMIT 10
        """)
        payments = cursor.fetchall()
        conn.close()
        
        currency = self.config.get("currency", "ر.س")
        
        if payments:
            for payment in payments:
                self.create_payment_item(scroll_frame, payment, currency)
        else:
            no_data = ctk.CTkLabel(
                scroll_frame,
                text="لا توجد مدفوعات مسجلة",
                font=ctk.CTkFont(size=14),
                text_color="gray"
            )
            no_data.pack(pady=20)
    
    def create_payment_item(self, parent, payment, currency):
        """إنشاء عنصر دفعة"""
        item_frame = ctk.CTkFrame(parent, corner_radius=10, fg_color=("#E8E8E8", "#2B2B2B"))
        item_frame.pack(fill="x", pady=5, padx=5)
        
        # معلومات الدفعة
        info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
        info_frame.pack(fill="x", padx=10, pady=8)
        
        # اسم العميل
        name_label = ctk.CTkLabel(
            info_frame,
            text=payment['customer_name'],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        )
        name_label.pack(side="right", padx=5)
        
        # المبلغ
        amount_label = ctk.CTkLabel(
            info_frame,
            text=f"{payment['amount']:,.2f} {currency}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#2ECC71"
        )
        amount_label.pack(side="left", padx=5)
        
        # التاريخ
        date_str = payment['payment_date'].split()[0]
        date_label = ctk.CTkLabel(
            info_frame,
            text=date_str,
            font=ctk.CTkFont(size=11),
            text_color="gray"
        )
        date_label.pack(side="left", padx=10)
    
    def refresh(self):
        """تحديث البيانات"""
        # إعادة بناء البطاقات
        for widget in self.frame.winfo_children():
            if widget.winfo_y() > 0:  # تجاهل العنوان
                widget.destroy()
        
        self.create_stats_cards()
        self.create_bottom_section()
    
    def show(self):
        """عرض الصفحة"""
        self.refresh()
        self.frame.grid(row=0, column=0, sticky="nsew")
    
    def hide(self):
        """إخفاء الصفحة"""
        self.frame.grid_forget()
