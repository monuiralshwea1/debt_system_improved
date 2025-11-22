# """
# صفحة إدارة العملاء - Customers Page
# النسخة المحسنة مع checkbox و RTL
# """

# import customtkinter as ctk
# from tkinter import messagebox

# class CustomersPage:
#     """صفحة إدارة العملاء"""
    
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
        
#         # إنشاء الإطار الرئيسي
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         # متغيرات البحث والتحديد
#         self.selected_customer = None
#         self.checkbox_vars = {}
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة صفحة العملاء"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(2, weight=1)
        
#         # العنوان وشريط البحث
#         self.create_header()
        
#         # أزرار الإجراءات
#         self.create_action_buttons()
        
#         # جدول العملاء
#         self.create_customers_table()
    
#     def create_header(self):
#         """إنشاء العنوان وشريط البحث - RTL"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(0, weight=1)
        
#         # شريط البحث (يسار)
#         search_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
#         search_frame.grid(row=0, column=0, sticky="w", padx=20)
        
#         self.search_entry = ctk.CTkEntry(
#             search_frame,
#             width=300,
#             height=40,
#             placeholder_text="🔍 البحث عن عميل...",
#             font=ctk.CTkFont(size=14)
#         )
#         self.search_entry.pack(side="left", padx=5)
#         self.search_entry.bind("<KeyRelease>", self.search_customers)
        
#         search_btn = ctk.CTkButton(
#             search_frame,
#             text="بحث",
#             width=100,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             command=self.search_customers
#         )
#         search_btn.pack(side="left")
        
#         # العنوان (يمين)
#         title = ctk.CTkLabel(
#             header_frame,
#             text="👥 إدارة العملاء",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=1, padx=20, sticky="e")
    
#     def create_action_buttons(self):
#         """إنشاء أزرار الإجراءات - أحجام محسنة"""
#         buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         buttons_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)
        
#         # زر تحديث (يسار)
#         refresh_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             command=self.refresh_table
#         )
#         refresh_btn.pack(side="left", padx=5)
        
#         # زر إضافة عميل (يمين)
#         add_btn = ctk.CTkButton(
#             buttons_frame,
#             text="➕ إضافة عميل جديد",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=45,
#             width=180,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.add_customer_dialog
#         )
#         add_btn.pack(side="right", padx=5)
        
#         # زر تعديل
#         edit_btn = ctk.CTkButton(
#             buttons_frame,
#             text="✏️ تعديل",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             fg_color="#3B8ED0",
#             hover_color="#2874A6",
#             command=self.edit_customer_dialog
#         )
#         edit_btn.pack(side="right", padx=5)
        
#         # زر حذف
#         delete_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🗑️ حذف",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.delete_customer
#         )
#         delete_btn.pack(side="right", padx=5)
    
#     def create_customers_table(self):
#         """إنشاء جدول العملاء"""
#         table_frame = ctk.CTkFrame(self.frame, corner_radius=15)
#         table_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
#         # إطار قابل للتمرير
#         self.scroll_frame = ctk.CTkScrollableFrame(table_frame, fg_color="transparent")
#         self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
#         # تحميل البيانات
#         self.load_customers()
    
#     def load_customers(self):
#         """تحميل قائمة العملاء"""
#         # مسح الجدول الحالي
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
        
#         self.checkbox_vars.clear()
        
#         # رأس الجدول
#         self.create_table_header()
        
#         # الحصول على العملاء
#         customers = self.db_manager.get_all_customers()
#         currency = self.config.get("currency", "ريال")
        
#         if customers:
#             for customer in customers:
#                 balance = self.db_manager.get_customer_balance(customer['id'])
#                 self.create_customer_row(customer, balance, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لا يوجد عملاء مسجلين",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)
    
#     def create_table_header(self):
#         """إنشاء رأس الجدول - RTL"""
#         header_frame = ctk.CTkFrame(self.scroll_frame, fg_color=("#3B8ED0", "#1F6AA5"), corner_radius=10)
#         header_frame.pack(fill="x", pady=(0, 10))
        
#         headers = ["✓", "#", "رقم", "الرصيد","العميل"]
#         widths = [50, 80, 200, 150, 150]
        
#         for i, (header, width) in enumerate(zip(headers, widths)):
#             label = ctk.CTkLabel(
#                 header_frame,
#                 text=header,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 width=width,
#                 text_color="white"
#             )
#             if i == 0:
#                 label.pack(side="left", padx=10, pady=12)
#             else:
#                 label.pack(side="right", padx=10, pady=12)
    
#     def create_customer_row(self, customer, balance, currency):
#         """إنشاء صف عميل مع checkbox"""
#         row_frame = ctk.CTkFrame(
#             self.scroll_frame,
#             fg_color=("#E8E8E8", "#2B2B2B"),
#             corner_radius=8
#         )
#         row_frame.pack(fill="x", pady=3)
        
#         # Checkbox للتحديد (يسار)
#         var = ctk.BooleanVar()
#         self.checkbox_vars[customer['id']] = var
        
#         checkbox = ctk.CTkCheckBox(
#             row_frame,
#             text="",
#             variable=var,
#             width=30,
#             command=lambda c=customer: self.select_customer(c)
#         )
#         checkbox.pack(side="left", padx=15, pady=10)
        
#         # الرصيد (يمين)
#         balance_color = "#E74C3C" if balance > 0 else "#2ECC71"
#         balance_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{balance:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=150,
#             text_color=balance_color
#         )
#         balance_label.pack(side="left", padx=10, pady=10)
        
#         # الجوال
#         phone_label = ctk.CTkLabel(
#             row_frame,
#             text=customer['phone'] or "-",
#             font=ctk.CTkFont(size=13),
#             width=150
#         )
#         phone_label.pack(side="right", padx=10, pady=10)
        
#         # الاسم
#         name_label = ctk.CTkLabel(
#             row_frame,
#             text=customer['name'],
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=200
#         )
#         name_label.pack(side="right", padx=10, pady=10)
        
#         # الرقم
#         id_label = ctk.CTkLabel(
#             row_frame,
#             text=str(customer['id']),
#             font=ctk.CTkFont(size=13),
#             width=80
#         )
#         id_label.pack(side="left", padx=10, pady=10)
    
#     def select_customer(self, customer):
#         """تحديد عميل"""
#         self.selected_customer = customer
        
#         # إلغاء تحديد باقي العملاء
#         for cust_id, var in self.checkbox_vars.items():
#             if cust_id != customer['id']:
#                 var.set(False)
    
#     def add_customer_dialog(self):
#         """نافذة إضافة عميل"""
#         dialog = CustomerDialog(self.frame, self.db_manager, None, self.refresh_table)
    
#     def edit_customer_dialog(self):
#         """نافذة تعديل عميل"""
#         if not self.selected_customer:
#             messagebox.showwarning("تحذير", "الرجاء تحديد عميل للتعديل")
#             return
        
#         dialog = CustomerDialog(self.frame, self.db_manager, self.selected_customer, self.refresh_table)
    
#     def delete_customer(self):
#         """حذف عميل"""
#         if not self.selected_customer:
#             messagebox.showwarning("تحذير", "الرجاء تحديد عميل للحذف")
#             return
        
#         confirm = messagebox.askyesno(
#             "تأكيد الحذف",
#             f"هل أنت متأكد من حذف العميل: {self.selected_customer['name']}؟\n"
#             "سيتم حذف جميع الديون والمدفوعات المرتبطة به!"
#         )
        
#         if confirm:
#             try:
#                 self.db_manager.delete_customer(self.selected_customer['id'])
#                 messagebox.showinfo("نجح", "تم حذف العميل بنجاح")
#                 self.selected_customer = None
#                 self.refresh_table()
#             except Exception as e:
#                 messagebox.showerror("خطأ", f"فشل حذف العميل: {str(e)}")
    
#     def search_customers(self, event=None):
#         """البحث عن عملاء"""
#         search_term = self.search_entry.get().strip()
        
#         # مسح الجدول
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
        
#         self.checkbox_vars.clear()
        
#         # رأس الجدول
#         self.create_table_header()
        
#         # البحث
#         if search_term:
#             customers = self.db_manager.search_customers(search_term)
#         else:
#             customers = self.db_manager.get_all_customers()
        
#         currency = self.config.get("currency", "ريال")
        
#         if customers:
#             for customer in customers:
#                 balance = self.db_manager.get_customer_balance(customer['id'])
#                 self.create_customer_row(customer, balance, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لم يتم العثور على نتائج",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)
    
#     def refresh_table(self):
#         """تحديث الجدول"""
#         self.search_entry.delete(0, 'end')
#         self.selected_customer = None
#         self.load_customers()
    
#     def show(self):
#         """عرض الصفحة"""
#         self.refresh_table()
#         self.frame.grid(row=0, column=0, sticky="nsew")
    
#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()

# class CustomerDialog(ctk.CTkToplevel):
#     """نافذة إضافة/تعديل عميل - الحقول في صفين"""
    
#     def __init__(self, parent, db_manager, customer, callback):
#         super().__init__(parent)
        
#         self.db_manager = db_manager
#         self.customer = customer
#         self.callback = callback
        
#         # إعدادات النافذة
#         title = "تعديل عميل" if customer else "إضافة عميل جديد"
#         self.title(title)
#         self.geometry("700x450")
#         self.resizable(False, False)
        
#         # جعل النافذة في المنتصف
#         self.transient(parent)
#         self.grab_set()
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة النافذة - حقلين في كل صف"""
#         # العنوان
#         title_text = "✏️ تعديل بيانات العميل" if self.customer else "➕ إضافة عميل جديد"
#         title = ctk.CTkLabel(
#             self,
#             text=title_text,
#             font=ctk.CTkFont(size=22, weight="bold")
#         )
#         title.pack(pady=20)
        
#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
#         # الصف الأول: اسم العميل + رقم الجوال
#         row1_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
#         row1_frame.pack(fill="x", pady=10)
        
#         # اسم العميل (يمين)
#         name_frame = ctk.CTkFrame(row1_frame, fg_color="transparent")
#         name_frame.pack(side="right", fill="both", expand=True, padx=5)
        
#         ctk.CTkLabel(
#             name_frame,
#             text="اسم العميل *",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
        
#         self.name_entry = ctk.CTkEntry(
#             name_frame,
#             height=40,
#             font=ctk.CTkFont(size=13),
#             placeholder_text="أدخل اسم العميل"
#         )
#         self.name_entry.pack(fill="x")
        
#         # رقم الجوال (يسار)
#         phone_frame = ctk.CTkFrame(row1_frame, fg_color="transparent")
#         phone_frame.pack(side="left", fill="both", expand=True, padx=5)
        
#         ctk.CTkLabel(
#             phone_frame,
#             text="رقم الجوال",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
        
#         self.phone_entry = ctk.CTkEntry(
#             phone_frame,
#             height=40,
#             font=ctk.CTkFont(size=13),
#             placeholder_text="05xxxxxxxx"
#         )
#         self.phone_entry.pack(fill="x")
        
#         # الصف الثاني: العنوان (كامل العرض)
#         row2_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
#         row2_frame.pack(fill="x", pady=10)
        
#         ctk.CTkLabel(
#             row2_frame,
#             text="العنوان",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
        
#         self.address_entry = ctk.CTkEntry(
#             row2_frame,
#             height=40,
#             font=ctk.CTkFont(size=13),
#             placeholder_text="أدخل العنوان"
#         )
#         self.address_entry.pack(fill="x")
        
#         # الملاحظات
#         notes_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
#         notes_frame.pack(fill="x", pady=10)
        
#         ctk.CTkLabel(
#             notes_frame,
#             text="ملاحظات",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
        
#         self.notes_entry = ctk.CTkTextbox(
#             notes_frame,
#             height=80,
#             font=ctk.CTkFont(size=13)
#         )
#         self.notes_entry.pack(fill="x")
        
#         # ملء البيانات إذا كان تعديل
#         if self.customer:
#             self.name_entry.insert(0, self.customer['name'])
#             if self.customer['phone']:
#                 self.phone_entry.insert(0, self.customer['phone'])
#             if self.customer['address']:
#                 self.address_entry.insert(0, self.customer['address'])
#             if self.customer['notes']:
#                 self.notes_entry.insert("1.0", self.customer['notes'])
        
#         # أزرار الحفظ والإلغاء - أحجام محسنة
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 حفظ",
#             font=ctk.CTkFont(size=15, weight="bold"),
#             height=50,
#             width=200,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.save_customer
#         )
#         save_btn.pack(side="right", padx=5)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=15),
#             height=50,
#             width=150,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.destroy
#         )
#         cancel_btn.pack(side="left", padx=5)
    
#     def save_customer(self):
#         """حفظ بيانات العميل"""
#         name = self.name_entry.get().strip()
#         phone = self.phone_entry.get().strip()
#         address = self.address_entry.get().strip()
#         notes = self.notes_entry.get("1.0", "end-1c").strip()
        
#         # التحقق من البيانات
#         if not name:
#             messagebox.showwarning("تحذير", "الرجاء إدخال اسم العميل")
#             return
        
#         try:
#             if self.customer:
#                 # تعديل
#                 self.db_manager.update_customer(
#                     self.customer['id'],
#                     name, phone, address, notes
#                 )
#                 messagebox.showinfo("نجح", "تم تعديل بيانات العميل بنجاح")
#             else:
#                 # إضافة
#                 self.db_manager.add_customer(name, phone, address, notes)
#                 messagebox.showinfo("نجح", "تم إضافة العميل بنجاح")
            
#             self.callback()
#             self.destroy()
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")

# """ صفحة إدارة العملاء - Customers Page النسخة المحسنة مع حدود الجدول وترتيب الأعمدة الصحيح """
# import customtkinter as ctk
# from tkinter import messagebox

# class CustomersPage:
#     """صفحة إدارة العملاء"""
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
#         self.is_maximized = False

#         # إنشاء الإطار الرئيسي
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")

#         # متغيرات البحث والتحديد
#         self.selected_customer = None
#         self.checkbox_vars = {}

#         # بناء الواجهة
#         self.build_ui()

#     def build_ui(self):
#         """بناء واجهة صفحة العملاء"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(2, weight=1)

#         # العنوان وشريط البحث
#         self.create_header()

#         # أزرار الإجراءات
#         self.create_action_buttons()

#         # جدول العملاء
#         self.create_customers_table()

#     def create_header(self):
#         """إنشاء العنوان وشريط البحث - RTL"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(0, weight=1)

#         # العنوان (يمين)
#         title = ctk.CTkLabel(
#             header_frame,
#             text="👥 إدارة العملاء",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=1, padx=20, sticky="e")

#         # شريط البحث (يسار)
#         search_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
#         search_frame.grid(row=0, column=0, sticky="w", padx=20)

#         self.search_entry = ctk.CTkEntry(
#             search_frame,
#             width=300,
#             height=40,
#             placeholder_text="🔍 البحث عن عميل...",
#             font=ctk.CTkFont(size=14)
#         )
#         self.search_entry.pack(side="left", padx=5)
#         self.search_entry.bind("<KeyRelease>", self.search_customers)

#         search_btn = ctk.CTkButton(
#             search_frame,
#             text="بحث",
#             width=100,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             command=self.search_customers
#         )
#         search_btn.pack(side="left")

#         # زر التكبير/التصغير
#         self.maximize_btn = ctk.CTkButton(
#             header_frame,
#             text="🔍",
#             width=40,
#             height=40,
#             command=self.toggle_maximize
#         )
#         self.maximize_btn.grid(row=0, column=2, padx=5)

#     def toggle_maximize(self):
#         """تبديل حالة النافذة بين مكبرة ومصغرة"""
#         if self.is_maximized:
#             self.parent.geometry("1000x700")
#             self.is_maximized = False
#             self.maximize_btn.configure(text="🔍")
#         else:
#             self.parent.geometry("1200x800")
#             self.is_maximized = True
#             self.maximize_btn.configure(text="🗗")

#     def create_action_buttons(self):
#         """إنشاء أزرار الإجراءات - أحجام محسنة"""
#         buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         buttons_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)

#         # زر تحديث (يسار)
#         refresh_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             command=self.refresh_table
#         )
#         refresh_btn.pack(side="left", padx=5)

#         # زر إضافة عميل (يمين)
#         add_btn = ctk.CTkButton(
#             buttons_frame,
#             text="➕ إضافة عميل جديد",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=45,
#             width=180,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.add_customer_dialog
#         )
#         add_btn.pack(side="right", padx=5)

#         # زر تعديل
#         edit_btn = ctk.CTkButton(
#             buttons_frame,
#             text="✏️ تعديل",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             fg_color="#3B8ED0",
#             hover_color="#2874A6",
#             command=self.edit_customer_dialog
#         )
#         edit_btn.pack(side="right", padx=5)

#         # زر حذف
#         delete_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🗑️ حذف",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.delete_customer
#         )
#         delete_btn.pack(side="right", padx=5)

#     def create_customers_table(self):
#         """إنشاء جدول العملاء"""
#         table_frame = ctk.CTkFrame(self.frame, corner_radius=15, fg_color="#2B2B2B")
#         table_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))

#         # إطار قابل للتمرير
#         self.scroll_frame = ctk.CTkScrollableFrame(table_frame, fg_color="transparent")
#         self.scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)

#         # تحميل البيانات
#         self.load_customers()

#     def load_customers(self):
#         """تحميل قائمة العملاء"""
#         # مسح الجدول الحالي
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
#         self.checkbox_vars.clear()

#         # رأس الجدول
#         self.create_table_header()

#         # الحصول على العملاء
#         customers = self.db_manager.get_all_customers()
#         currency = self.config.get("currency", "ريال")

#         if customers:
#             for customer in customers:
#                 balance = self.db_manager.get_customer_balance(customer['id'])
#                 self.create_customer_row(customer, balance, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لا يوجد عملاء مسجلين",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)

#     def create_table_header(self):
#         """إنشاء رأس الجدول - RTL مع الترتيب الصحيح"""
#         header_frame = ctk.CTkFrame(
#             self.scroll_frame,
#             fg_color="#1F6AA5",
#             corner_radius=8
#         )
#         header_frame.pack(fill="x", pady=(0, 5))

#         # ترتيب الأعمدة الصحيح: تحديد, ID, اسم العميل, رقم الجوال, الرصيد
#         headers = ["✓", "ID", "اسم العميل", "رقم الجوال", "الرصيد"]
#         widths = [50, 80, 200, 150, 150]

#         for i, (header, width) in enumerate(zip(headers, widths)):
#             label = ctk.CTkLabel(
#                 header_frame,
#                 text=header,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 width=width,
#                 text_color="white"
#             )
#             label.pack(side="right", padx=5, pady=5)

#     def create_customer_row(self, customer, balance, currency):
#         """إنشاء صف عميل مع checkbox"""
#         row_frame = ctk.CTkFrame(
#             self.scroll_frame,
#             fg_color=("#E8E8E8", "#2B2B2B"),
#             corner_radius=8
#         )
#         row_frame.pack(fill="x", pady=2)

#         # إضافة حدود للصف
#         row_frame.configure(border_width=1, border_color="#4A4D5A")

#         # Checkbox للتحديد (أقصى اليمين)
#         var = ctk.BooleanVar()
#         self.checkbox_vars[customer['id']] = var
#         checkbox = ctk.CTkCheckBox(
#             row_frame,
#             text="",
#             variable=var,
#             width=30,
#             command=lambda c=customer: self.select_customer(c)
#         )
#         checkbox.pack(side="right", padx=15, pady=5)

#         # ID (بعد checkbox)
#         id_label = ctk.CTkLabel(
#             row_frame,
#             text=str(customer['id']),
#             font=ctk.CTkFont(size=13),
#             width=80
#         )
#         id_label.pack(side="right", padx=5, pady=5)

#         # اسم العميل
#         name_label = ctk.CTkLabel(
#             row_frame,
#             text=customer['name'],
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=200
#         )
#         name_label.pack(side="right", padx=5, pady=5)

#         # رقم الجوال
#         phone_label = ctk.CTkLabel(
#             row_frame,
#             text=customer['phone'] or "-",
#             font=ctk.CTkFont(size=13),
#             width=150
#         )
#         phone_label.pack(side="right", padx=5, pady=5)

#         # الرصيد (أقصى اليسار)
#         balance_color = "#E74C3C" if balance < 0 else "#2ECC71"
#         balance_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{balance:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=150,
#             text_color=balance_color
#         )
#         balance_label.pack(side="right", padx=5, pady=5)

#     def select_customer(self, customer):
#         """تحديد عميل"""
#         self.selected_customer = customer

#         # إلغاء تحديد باقي العملاء
#         for cust_id, var in self.checkbox_vars.items():
#             if cust_id != customer['id']:
#                 var.set(False)

#     def add_customer_dialog(self):
#         """نافذة إضافة عميل"""
#         dialog = CustomerDialog(self.frame, self.db_manager, None, self.refresh_table)

#     def edit_customer_dialog(self):
#         """نافذة تعديل عميل"""
#         if not self.selected_customer:
#             messagebox.showwarning("تحذير", "الرجاء تحديد عميل للتعديل")
#             return
#         dialog = CustomerDialog(self.frame, self.db_manager, self.selected_customer, self.refresh_table)

#     def delete_customer(self):
#         """حذف عميل"""
#         if not self.selected_customer:
#             messagebox.showwarning("تحذير", "الرجاء تحديد عميل للحذف")
#             return

#         confirm = messagebox.askyesno(
#             "تأكيد الحذف",
#             f"هل أنت متأكد من حذف العميل: {self.selected_customer['name']}؟\n"
#             "سيتم حذف جميع الديون والمدفوعات المرتبطة به!"
#         )

#         if confirm:
#             try:
#                 self.db_manager.delete_customer(self.selected_customer['id'])
#                 messagebox.showinfo("نجح", "تم حذف العميل بنجاح")
#                 self.selected_customer = None
#                 self.refresh_table()
#             except Exception as e:
#                 messagebox.showerror("خطأ", f"فشل حذف العميل: {str(e)}")

#     def search_customers(self, event=None):
#         """البحث عن عملاء"""
#         search_term = self.search_entry.get().strip()

#         # مسح الجدول
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
#         self.checkbox_vars.clear()

#         # رأس الجدول
#         self.create_table_header()

#         # البحث
#         if search_term:
#             customers = self.db_manager.search_customers(search_term)
#         else:
#             customers = self.db_manager.get_all_customers()

#         currency = self.config.get("currency", "ريال")

#         if customers:
#             for customer in customers:
#                 balance = self.db_manager.get_customer_balance(customer['id'])
#                 self.create_customer_row(customer, balance, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لم يتم العثور على نتائج",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)

#     def refresh_table(self):
#         """تحديث الجدول"""
#         self.search_entry.delete(0, 'end')
#         self.selected_customer = None
#         self.load_customers()

#     def show(self):
#         """عرض الصفحة"""
#         self.refresh_table()
#         self.frame.grid(row=0, column=0, sticky="nsew")

#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()

# class CustomerDialog(ctk.CTkToplevel):
#     """نافذة إضافة/تعديل عميل - الحقول في صفين مع دعم التكبير"""
#     def __init__(self, parent, db_manager, customer, callback):
#         super().__init__(parent)
#         self.db_manager = db_manager
#         self.customer = customer
#         self.callback = callback
#         self.is_maximized = False

#         # إعدادات النافذة
#         title = "تعديل عميل" if customer else "إضافة عميل جديد"
#         self.title(title)
#         self.geometry("700x450")
#         self.resizable(True, True)

#         # جعل النافذة في المنتصف
#         self.transient(parent)
#         self.grab_set()

#         # بناء الواجهة
#         self.build_ui()

#     def build_ui(self):
#         """بناء واجهة النافذة - حقلين في كل صف"""
#         # العنوان
#         title_text = "✏️ تعديل بيانات العميل" if self.customer else "➕ إضافة عميل جديد"
#         title = ctk.CTkLabel(
#             self,
#             text=title_text,
#             font=ctk.CTkFont(size=22, weight="bold")
#         )
#         title.pack(pady=20)

#         # زر التكبير/التصغير
#         self.maximize_btn = ctk.CTkButton(
#             self,
#             text="🔍",
#             width=40,
#             height=40,
#             command=self.toggle_maximize
#         )
#         self.maximize_btn.place(relx=0.95, rely=0.02, anchor="ne")

#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)

#         # الصف الأول: اسم العميل + رقم الجوال
#         row1_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
#         row1_frame.pack(fill="x", pady=10)

#         # اسم العميل (يمين)
#         name_frame = ctk.CTkFrame(row1_frame, fg_color="transparent")
#         name_frame.pack(side="right", fill="both", expand=True, padx=5)
#         ctk.CTkLabel(
#             name_frame,
#             text="اسم العميل *",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
#         self.name_entry = ctk.CTkEntry(
#             name_frame,
#             height=40,
#             font=ctk.CTkFont(size=13),
#             placeholder_text="أدخل اسم العميل"
#         )
#         self.name_entry.pack(fill="x")

#         # رقم الجوال (يسار)
#         phone_frame = ctk.CTkFrame(row1_frame, fg_color="transparent")
#         phone_frame.pack(side="left", fill="both", expand=True, padx=5)
#         ctk.CTkLabel(
#             phone_frame,
#             text="رقم الجوال",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
#         self.phone_entry = ctk.CTkEntry(
#             phone_frame,
#             height=40,
#             font=ctk.CTkFont(size=13),
#             placeholder_text="05xxxxxxxx"
#         )
#         self.phone_entry.pack(fill="x")

#         # الصف الثاني: العنوان (كامل العرض)
#         row2_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
#         row2_frame.pack(fill="x", pady=10)
#         ctk.CTkLabel(
#             row2_frame,
#             text="العنوان",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
#         self.address_entry = ctk.CTkEntry(
#             row2_frame,
#             height=40,
#             font=ctk.CTkFont(size=13),
#             placeholder_text="أدخل العنوان"
#         )
#         self.address_entry.pack(fill="x")

#         # الملاحظات
#         notes_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
#         notes_frame.pack(fill="x", pady=10)
#         ctk.CTkLabel(
#             notes_frame,
#             text="ملاحظات",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(0, 5))
#         self.notes_entry = ctk.CTkTextbox(
#             notes_frame,
#             height=80,
#             font=ctk.CTkFont(size=13)
#         )
#         self.notes_entry.pack(fill="x")

#         # ملء البيانات إذا كان تعديل
#         if self.customer:
#             self.name_entry.insert(0, self.customer['name'])
#             if self.customer['phone']:
#                 self.phone_entry.insert(0, self.customer['phone'])
#             if self.customer['address']:
#                 self.address_entry.insert(0, self.customer['address'])
#             if self.customer['notes']:
#                 self.notes_entry.insert("1.0", self.customer['notes'])

#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)

#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 حفظ",
#             font=ctk.CTkFont(size=15, weight="bold"),
#             height=50,
#             width=200,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.save_customer
#         )
#         save_btn.pack(side="right", padx=5)

#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=15),
#             height=50,
#             width=150,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.destroy
#         )
#         cancel_btn.pack(side="left", padx=5)

#     def toggle_maximize(self):
#         """تبديل حالة النافذة بين مكبرة ومصغرة"""
#         if self.is_maximized:
#             self.geometry("700x450")
#             self.is_maximized = False
#             self.maximize_btn.configure(text="🔍")
#         else:
#             self.geometry("900x600")
#             self.is_maximized = True
#             self.maximize_btn.configure(text="🗗")

#     def save_customer(self):
#         """حفظ بيانات العميل"""
#         name = self.name_entry.get().strip()
#         phone = self.phone_entry.get().strip()
#         address = self.address_entry.get().strip()
#         notes = self.notes_entry.get("1.0", "end-1c").strip()

#         # التحقق من البيانات
#         if not name:
#             messagebox.showwarning("تحذير", "الرجاء إدخال اسم العميل")
#             return

#         try:
#             if self.customer:
#                 # تعديل
#                 self.db_manager.update_customer(
#                     self.customer['id'], name, phone, address, notes
#                 )
#                 messagebox.showinfo("نجح", "تم تعديل بيانات العميل بنجاح")
#             else:
#                 # إضافة
#                 self.db_manager.add_customer(name, phone, address, notes)
#                 messagebox.showinfo("نجح", "تم إضافة العميل بنجاح")

#             self.callback()
#             self.destroy()
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")


""" صفحة إدارة العملاء - Customers Page النسخة المحسنة مع التحديد المتعدد """
import customtkinter as ctk
from tkinter import messagebox

class CustomersPage:
    """صفحة إدارة العملاء"""
    def __init__(self, parent, db_manager, config):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        self.is_maximized = False

        # إنشاء الإطار الرئيسي
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")

        # متغيرات البحث والتحديد
        self.selected_customer = None  # للعمليات الفردية (مثل التعديل)
        self.checkbox_vars = {}        # لتخزين متغيرات ال Checkbox لكل صف
        self.select_all_var = ctk.BooleanVar() # متغير لاختيار الكل

        # بناء الواجهة
        self.build_ui()

    def build_ui(self):
        """بناء واجهة صفحة العملاء"""
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(2, weight=1)

        # العنوان وشريط البحث
        self.create_header()

        # أزرار الإجراءات
        self.create_action_buttons()

        # جدول العملاء
        self.create_customers_table()

    def create_header(self):
        """إنشاء العنوان وشريط البحث - RTL"""
        header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        header_frame.grid_columnconfigure(0, weight=1)

        # العنوان (يمين)
        title = ctk.CTkLabel(
            header_frame,
            text="👥 إدارة العملاء",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.grid(row=0, column=1, padx=20, sticky="e")

        # شريط البحث (يسار)
        search_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        search_frame.grid(row=0, column=0, sticky="w", padx=20)

        self.search_entry = ctk.CTkEntry(
            search_frame,
            width=300,
            height=40,
            placeholder_text="🔍 البحث عن عميل...",
            font=ctk.CTkFont(size=14)
        )
        self.search_entry.pack(side="left", padx=5)
        self.search_entry.bind("<KeyRelease>", self.search_customers)

        search_btn = ctk.CTkButton(
            search_frame,
            text="بحث",
            width=100,
            height=40,
            font=ctk.CTkFont(size=14),
            command=self.search_customers
        )
        search_btn.pack(side="left")

        # زر التكبير/التصغير
        self.maximize_btn = ctk.CTkButton(
            header_frame,
            text="🔍",
            width=40,
            height=40,
            command=self.toggle_maximize
        )
        self.maximize_btn.grid(row=0, column=2, padx=5)

    def toggle_maximize(self):
        """تبديل حالة النافذة بين مكبرة ومصغرة"""
        if self.is_maximized:
            self.parent.geometry("1000x700")
            self.is_maximized = False
            self.maximize_btn.configure(text="🔍")
        else:
            self.parent.geometry("1200x800")
            self.is_maximized = True
            self.maximize_btn.configure(text="🗗")

    def create_action_buttons(self):
        """إنشاء أزرار الإجراءات - أحجام محسنة"""
        buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        buttons_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)

        # زر تحديث (يسار)
        refresh_btn = ctk.CTkButton(
            buttons_frame,
            text="🔄 تحديث",
            font=ctk.CTkFont(size=14),
            height=45,
            width=120,
            command=self.refresh_table
        )
        refresh_btn.pack(side="left", padx=5)

        # زر إضافة عميل (يمين)
        add_btn = ctk.CTkButton(
            buttons_frame,
            text="➕ إضافة عميل جديد",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            width=180,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=self.add_customer_dialog
        )
        add_btn.pack(side="right", padx=5)

        # زر تعديل
        edit_btn = ctk.CTkButton(
            buttons_frame,
            text="✏️ تعديل",
            font=ctk.CTkFont(size=14),
            height=45,
            width=120,
            fg_color="#3B8ED0",
            hover_color="#2874A6",
            command=self.edit_customer_dialog
        )
        edit_btn.pack(side="right", padx=5)

        # **تغيير:** زر حذف المحدد
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="🗑️ حذف المحدد",
            font=ctk.CTkFont(size=14),
            height=45,
            width=120,
            fg_color="#E74C3C",
            hover_color="#C0392B",
            command=self.delete_selected_customers # استدعاء الدالة الجديدة
        )
        delete_btn.pack(side="right", padx=5)

    def create_customers_table(self):
        """إنشاء جدول العملاء"""
        table_frame = ctk.CTkFrame(self.frame, corner_radius=15, fg_color=("#E8E8E8", "#8B4513"))
        table_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))

        # إطار قابل للتمرير
        self.scroll_frame = ctk.CTkScrollableFrame(table_frame, fg_color="transparent")
        self.scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # تحميل البيانات
        self.load_customers()

    def load_customers(self):
        """تحميل قائمة العملاء"""
        # مسح الجدول الحالي
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
        self.checkbox_vars.clear()
        self.select_all_var.set(False) # إعادة تعيين اختيار الكل

        # رأس الجدول
        self.create_table_header()

        # الحصول على العملاء
        customers = self.db_manager.get_all_customers()
        currency = self.config.get("currency", "ريال")

        if customers:
            for customer in customers:
                self.create_customer_row(customer)
        else:
            no_data = ctk.CTkLabel(
                self.scroll_frame,
                text="لا يوجد عملاء مسجلين",
                font=ctk.CTkFont(size=16),
                text_color="gray"
            )
            no_data.pack(pady=50)

    def create_table_header(self):
        """إنشاء رأس الجدول - RTL مع مربع تحديد الكل"""
        header_frame = ctk.CTkFrame(
            self.scroll_frame,
            fg_color="#1F6AA5",
            corner_radius=8
        )
        header_frame.pack(fill="x", pady=(0, 5))

        # **إضافة:** مربع تحديد الكل (أقصى اليمين)
        select_all_cb = ctk.CTkCheckBox(
            header_frame,
            text="",
            variable=self.select_all_var,
            width=30,
            command=self.toggle_select_all
        )
        select_all_cb.pack(side="right", padx=15, pady=5)

        # ترتيب الأعمدة الصحيح: ID, اسم العميل, رقم الجوال, العنوان
        headers = ["ID", "اسم العميل", "رقم الجوال", "العنوان"]
        widths = [80, 200, 150, 150]

        for header, width in zip(headers, widths):
            label = ctk.CTkLabel(
                header_frame,
                text=header,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=width,
                text_color="white"
            )
            label.pack(side="right", padx=5, pady=5)

    def toggle_select_all(self):
        """اختيار أو إلغاء اختيار كافة الصفوف"""
        select_state = self.select_all_var.get()
        for customer_id, var in self.checkbox_vars.items():
            var.set(select_state)

    def create_customer_row(self, customer):
        """إنشاء صف عميل مع checkbox"""
        row_frame = ctk.CTkFrame(
            self.scroll_frame,
            fg_color=("#E8E8E8", "#2B2B2B"),
            corner_radius=8
        )
        row_frame.pack(fill="x", pady=2)
        row_frame.configure(border_width=1, border_color="#4A4D5A")

        # ربط النقر على الصف بالتحديد الفردي (للتعديل)
        row_frame.bind("<Button-1>", lambda e, c=customer: self.on_row_click(c))

        # **تغيير:** مربع التحديد للتحديد المتعدد (أقصى اليمين)
        var = ctk.BooleanVar()
        self.checkbox_vars[customer['id']] = var
        # تم حذف command من الـ Checkbox لمنع التداخل مع النقر على الصف
        checkbox = ctk.CTkCheckBox(
            row_frame,
            text="",
            variable=var,
            width=30
        )
        checkbox.pack(side="right", padx=15, pady=5)
        # ربط النقر على الـ checkbox بالتحديد الفردي أيضاً
        checkbox.bind("<Button-1>", lambda e, c=customer: self.on_row_click(c))

        # ID
        id_label = ctk.CTkLabel(
            row_frame,
            text=str(customer['id']),
            font=ctk.CTkFont(size=13),
            width=80
        )
        id_label.pack(side="right", padx=5, pady=5)
        id_label.bind("<Button-1>", lambda e, c=customer: self.on_row_click(c))

        # اسم العميل
        name_label = ctk.CTkLabel(
            row_frame,
            text=customer['name'],
            font=ctk.CTkFont(size=13, weight="bold"),
            width=200
        )
        name_label.pack(side="right", padx=5, pady=5)
        name_label.bind("<Button-1>", lambda e, c=customer: self.on_row_click(c))

        # رقم الجوال
        phone_label = ctk.CTkLabel(
            row_frame,
            text=customer['phone'] or "-",
            font=ctk.CTkFont(size=13),
            width=150
        )
        phone_label.pack(side="right", padx=5, pady=5)
        phone_label.bind("<Button-1>", lambda e, c=customer: self.on_row_click(c))

        # العنوان (أقصى اليسار)
        address_label = ctk.CTkLabel(
            row_frame,
            text=customer['address'] or "-",
            font=ctk.CTkFont(size=13),
            width=150
        )
        address_label.pack(side="right", padx=5, pady=5)
        address_label.bind("<Button-1>", lambda e, c=customer: self.on_row_click(c))

    def on_row_click(self, customer):
        """عند النقر على صف، يتم تحديده للعمليات الفردية (مثل التعديل)"""
        self.selected_customer = customer

    def get_selected_customer_ids(self):
        """الحصول على قائمة بمعرفات العملاء المحددين"""
        selected_ids = []
        for customer_id, var in self.checkbox_vars.items():
            if var.get():
                selected_ids.append(customer_id)
        return selected_ids

    def add_customer_dialog(self):
        """نافذة إضافة عميل"""
        dialog = CustomerDialog(self.frame, self.db_manager, None, self.refresh_table)

    def edit_customer_dialog(self):
        """نافذة تعديل عميل"""
        if not self.selected_customer:
            messagebox.showwarning("تحذير", "الرجاء تحديد عميل واحد للتعديل (بالنقر على الصف)")
            return
        dialog = CustomerDialog(self.frame, self.db_manager, self.selected_customer, self.refresh_table)

    def delete_selected_customers(self):
        """**جديد:** حذف العملاء المحددين"""
        selected_ids = self.get_selected_customer_ids()

        if not selected_ids:
            messagebox.showwarning("تحذير", "الرجاء تحديد عميل واحد أو أكثر للحذف")
            return

        count = len(selected_ids)
        confirm = messagebox.askyesno(
            "تأكيد الحذف",
            f"هل أنت متأكد من حذف {count} عملاء؟\n"
            "سيتم حذف جميع الديون والمدفوعات المرتبطة بهم و لا يمكن التراجع عن هذا الإجراء!"
        )

        if confirm:
            try:
                # استخدام معاملة واحدة لضمان سلامة البيانات
                conn = self.db_manager.get_connection()
                cursor = conn.cursor()
                for customer_id in selected_ids:
                    self.db_manager.delete_customer(customer_id)
                conn.commit()
                conn.close()

                messagebox.showinfo("نجح", f"تم حذف {count} عملاء بنجاح")
                self.refresh_table()
            except Exception as e:
                conn.rollback()
                conn.close()
                messagebox.showerror("خطأ", f"فشل حذف العملاء: {str(e)}")


    def search_customers(self, event=None):
        """البحث عن عملاء"""
        search_term = self.search_entry.get().strip()

        # مسح الجدول
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
        self.checkbox_vars.clear()

        # رأس الجدول
        self.create_table_header()

        # البحث
        if search_term:
            customers = self.db_manager.search_customers(search_term)
        else:
            customers = self.db_manager.get_all_customers()

        if customers:
            for customer in customers:
                self.create_customer_row(customer)
        else:
            no_data = ctk.CTkLabel(
                self.scroll_frame,
                text="لم يتم العثور على نتائج",
                font=ctk.CTkFont(size=16),
                text_color="gray"
            )
            no_data.pack(pady=50)

    def refresh_table(self):
        """تحديث الجدول"""
        self.search_entry.delete(0, 'end')
        self.selected_customer = None
        self.load_customers()

    def show(self):
        """عرض الصفحة"""
        self.refresh_table()
        self.frame.grid(row=0, column=0, sticky="nsew")

    def hide(self):
        """إخفاء الصفحة"""
        self.frame.grid_forget()

class CustomerDialog(ctk.CTkToplevel):
    """نافذة إضافة/تعديل عميل - الحقول في صفين مع دعم التكبير"""
    def __init__(self, parent, db_manager, customer, callback):
        super().__init__(parent)
        self.db_manager = db_manager
        self.customer = customer
        self.callback = callback
        self.is_maximized = False

        # إعدادات النافذة
        title = "تعديل عميل" if customer else "إضافة عميل جديد"
        self.title(title)
        self.geometry("700x450")
        self.resizable(True, True)

        # جعل النافذة في المنتصف
        self.transient(parent)
        self.grab_set()

        # بناء الواجهة
        self.build_ui()

    def build_ui(self):
        """بناء واجهة النافذة - حقلين في كل صف"""
        # العنوان
        title_text = "✏️ تعديل بيانات العميل" if self.customer else "➕ إضافة عميل جديد"
        title = ctk.CTkLabel(
            self,
            text=title_text,
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.pack(pady=20)

        # زر التكبير/التصغير
        self.maximize_btn = ctk.CTkButton(
            self,
            text="🔍",
            width=40,
            height=40,
            command=self.toggle_maximize
        )
        self.maximize_btn.place(relx=0.95, rely=0.02, anchor="ne")

        # نموذج الإدخال
        form_frame = ctk.CTkFrame(self, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, padx=30, pady=10)

        # الصف الأول: اسم العميل + رقم الجوال
        row1_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        row1_frame.pack(fill="x", pady=10)

        # اسم العميل (يمين)
        name_frame = ctk.CTkFrame(row1_frame, fg_color="transparent")
        name_frame.pack(side="right", fill="both", expand=True, padx=5)
        ctk.CTkLabel(
            name_frame,
            text="اسم العميل *",
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(0, 5))
        self.name_entry = ctk.CTkEntry(
            name_frame,
            height=40,
            font=ctk.CTkFont(size=13),
            placeholder_text="أدخل اسم العميل"
        )
        self.name_entry.pack(fill="x")

        # رقم الجوال (يسار)
        phone_frame = ctk.CTkFrame(row1_frame, fg_color="transparent")
        phone_frame.pack(side="left", fill="both", expand=True, padx=5)
        ctk.CTkLabel(
            phone_frame,
            text="رقم الجوال",
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(0, 5))
        self.phone_entry = ctk.CTkEntry(
            phone_frame,
            height=40,
            font=ctk.CTkFont(size=13),
            placeholder_text="05xxxxxxxx"
        )
        self.phone_entry.pack(fill="x")

        # الصف الثاني: العنوان (كامل العرض)
        row2_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        row2_frame.pack(fill="x", pady=10)
        ctk.CTkLabel(
            row2_frame,
            text="العنوان",
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(0, 5))
        self.address_entry = ctk.CTkEntry(
            row2_frame,
            height=40,
            font=ctk.CTkFont(size=13),
            placeholder_text="أدخل العنوان"
        )
        self.address_entry.pack(fill="x")

        # الملاحظات
        notes_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        notes_frame.pack(fill="x", pady=10)
        ctk.CTkLabel(
            notes_frame,
            text="ملاحظات",
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(0, 5))
        self.notes_entry = ctk.CTkTextbox(
            notes_frame,
            height=80,
            font=ctk.CTkFont(size=13)
        )
        self.notes_entry.pack(fill="x")

        # ملء البيانات إذا كان تعديل
        if self.customer:
            self.name_entry.insert(0, self.customer['name'])
            if self.customer['phone']:
                self.phone_entry.insert(0, self.customer['phone'])
            if self.customer['address']:
                self.address_entry.insert(0, self.customer['address'])
            if self.customer['notes']:
                self.notes_entry.insert("1.0", self.customer['notes'])

        # أزرار الحفظ والإلغاء
        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=30, pady=20)

        save_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 حفظ",
            font=ctk.CTkFont(size=15, weight="bold"),
            height=50,
            width=200,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=self.save_customer
        )
        save_btn.pack(side="right", padx=5)

        cancel_btn = ctk.CTkButton(
            buttons_frame,
            text="إلغاء",
            font=ctk.CTkFont(size=15),
            height=50,
            width=150,
            fg_color="#95A5A6",
            hover_color="#7F8C8D",
            command=self.destroy
        )
        cancel_btn.pack(side="left", padx=5)

    def toggle_maximize(self):
        """تبديل حالة النافذة بين مكبرة ومصغرة"""
        if self.is_maximized:
            self.geometry("700x450")
            self.is_maximized = False
            self.maximize_btn.configure(text="🔍")
        else:
            self.geometry("900x600")
            self.is_maximized = True
            self.maximize_btn.configure(text="🗗")

    def save_customer(self):
        """حفظ بيانات العميل"""
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        address = self.address_entry.get().strip()
        notes = self.notes_entry.get("1.0", "end-1c").strip()

        # التحقق من البيانات
        if not name:
            messagebox.showwarning("تحذير", "الرجاء إدخال اسم العميل")
            return

        try:
            if self.customer:
                # تعديل
                self.db_manager.update_customer(
                    self.customer['id'], name, phone, address, notes
                )
                messagebox.showinfo("نجح", "تم تعديل بيانات العميل بنجاح")
            else:
                # إضافة
                self.db_manager.add_customer(name, phone, address, notes)
                messagebox.showinfo("نجح", "تم إضافة العميل بنجاح")

            self.callback()
            self.destroy()
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")
