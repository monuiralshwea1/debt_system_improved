# """
# صفحة إدارة الديون - Debts Page
# """

# import customtkinter as ctk
# from tkinter import messagebox
# from datetime import datetime
# from tkcalendar import DateEntry

# class DebtsPage:
#     """صفحة إدارة الديون"""
    
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
        
#         # إنشاء الإطار الرئيسي
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         # متغيرات التحديد
#         self.selected_debt = None
#         self.selected_debts = []  # قائمة الديون المحددة
#         self.filter_customer = None
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة صفحة الديون"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(2, weight=1)
        
#         # العنوان
#         self.create_header()
        
#         # أزرار الإجراءات
#         self.create_action_buttons()
        
#         # جدول الديون
#         self.create_debts_table()
    
#     def create_header(self):
#         """إنشاء العنوان"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(1, weight=1)
        
#         # العنوان
#         title = ctk.CTkLabel(
#             header_frame,
#             text="💳 إدارة الديون",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=0, padx=20, sticky="w")
        
#         # إحصائيات سريعة
#         stats = self.db_manager.get_statistics()
#         currency = self.config.get("currency", "ر.س")
        
#         stats_frame = ctk.CTkFrame(header_frame, fg_color="#E74C3C", corner_radius=10)
#         stats_frame.grid(row=0, column=1, sticky="e", padx=20)
        
#         stats_label = ctk.CTkLabel(
#             stats_frame,
#             text=f"إجمالي الديون: {stats['total_debts']:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color="white"
#         )
#         stats_label.pack(padx=20, pady=10)
    
#     def create_action_buttons(self):
#         """إنشاء أزرار الإجراءات"""
#         buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         buttons_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)
        
#         # زر إضافة دين
#         add_btn = ctk.CTkButton(
#             buttons_frame,
#             text="➕ إضافة دين جديد",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=40,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.add_debt_dialog
#         )
#         add_btn.pack(side="right", padx=5)
        
#         # زر تسجيل دفعة
#         payment_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💰 تسجيل دفعة",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=40,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.add_payment_dialog
#         )
#         payment_btn.pack(side="right", padx=5)
        
#         # زر تعديل
#         edit_btn = ctk.CTkButton(
#             buttons_frame,
#             text="✏️ تعديل",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             fg_color="#3B8ED0",
#             hover_color="#2874A6",
#             command=self.edit_debt_dialog
#         )
#         edit_btn.pack(side="right", padx=5)
        
#         # زر حذف
#         delete_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🗑️ حذف",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.delete_debt
#         )
#         delete_btn.pack(side="right", padx=5)
        
#         # زر تحديث
#         refresh_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             width=100,
#             command=self.refresh_table
#         )
#         refresh_btn.pack(side="left", padx=5)
    
#     def create_debts_table(self):
#         """إنشاء جدول الديون"""
#         table_frame = ctk.CTkFrame(self.frame, corner_radius=15)
#         table_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
#         # إطار قابل للتمرير
#         self.scroll_frame = ctk.CTkScrollableFrame(table_frame, fg_color="transparent")
#         self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
#         # تحميل البيانات
#         self.load_debts()
    
#     def load_debts(self):
#         """تحميل قائمة الديون"""
#         # مسح الجدول الحالي
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
        
#         # رأس الجدول
#         self.create_table_header()
        
#         # الحصول على الديون
#         debts = self.db_manager.get_all_debts()
#         currency = self.config.get("currency", "ر.س")
        
#         if debts:
#             for debt in debts:
#                 # حساب المدفوع والمتبقي
#                 payments = self.db_manager.get_debt_payments(debt['id'])
#                 paid = sum(p['amount'] for p in payments)
#                 remaining = debt['amount'] - paid
                
#                 self.create_debt_row(debt, paid, remaining, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لا توجد ديون مسجلة",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)
    
#     def create_table_header(self):
#         """إنشاء رأس الجدول"""
#         header_frame = ctk.CTkFrame(self.scroll_frame, fg_color=("#E74C3C", "#C0392B"), corner_radius=10)
#         header_frame.pack(fill="x", pady=(0, 10))

#         # عكس ترتيب الأعمدة - الرقم أولاً ثم العميل ثم التاريخ إلخ
#         headers = ["#", "العميل", "التاريخ", "المبلغ", "المدفوع", "المتبقي"]
#         widths = [60, 180, 120, 120, 120, 120]

#         for i, (header, width) in enumerate(zip(headers, widths)):
#             label = ctk.CTkLabel(
#                 header_frame,
#                 text=header,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 width=width,
#                 text_color="white"
#             )
#             label.pack(side="right", padx=8, pady=12)
    
#     def create_debt_row(self, debt, paid, remaining, currency):
#         """إنشاء صف دين"""
#         row_frame = ctk.CTkFrame(
#             self.scroll_frame,
#             fg_color=("#E8E8E8", "#2B2B2B"),
#             corner_radius=8,
#             cursor="hand2"
#         )
#         row_frame.pack(fill="x", pady=3)

#         # مربع التحديد
#         self.debt_checkbox = ctk.CTkCheckBox(
#             row_frame,
#             text="",
#             width=30,
#             height=30,
#             command=lambda d=debt: self.toggle_debt_selection(d)
#         )
#         self.debt_checkbox.pack(side="right", padx=8, pady=10)

#         # ربط الضغط على الصف
#         row_frame.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))

#         # المتبقي
#         remaining_color = "#E74C3C" if remaining > 0 else "#2ECC71"
#         remaining_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{remaining:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=120,
#             text_color=remaining_color
#         )
#         remaining_label.pack(side="right", padx=8, pady=10)
#         remaining_label.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))

#         # المدفوع
#         paid_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{paid:,.2f} {currency}",
#             font=ctk.CTkFont(size=13),
#             width=120,
#             text_color="#2ECC71"
#         )
#         paid_label.pack(side="right", padx=8, pady=10)
#         paid_label.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))

#         # المبلغ
#         amount_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{debt['amount']:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=120
#         )
#         amount_label.pack(side="right", padx=8, pady=10)
#         amount_label.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))

#         # التاريخ
#         date_str = debt['debt_date'].split()[0]
#         date_label = ctk.CTkLabel(
#             row_frame,
#             text=date_str,
#             font=ctk.CTkFont(size=12),
#             width=120
#         )
#         date_label.pack(side="right", padx=8, pady=10)
#         date_label.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))

#         # اسم العميل
#         name_label = ctk.CTkLabel(
#             row_frame,
#             text=debt['customer_name'],
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=180
#         )
#         name_label.pack(side="right", padx=8, pady=10)
#         name_label.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))

#         # الرقم
#         id_label = ctk.CTkLabel(
#             row_frame,
#             text=str(debt['id']),
#             font=ctk.CTkFont(size=13),
#             width=60
#         )
#         id_label.pack(side="right", padx=8, pady=10)
#         id_label.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))
    
#     def select_debt(self, debt):
#         """تحديد دين"""
#         self.selected_debt = debt
#         messagebox.showinfo("الدين المحدد", f"تم تحديد دين العميل: {debt['customer_name']}")

#     def toggle_debt_selection(self, debt):
#         """تبديل تحديد الدين"""
#         if debt in self.selected_debts:
#             self.selected_debts.remove(debt)
#         else:
#             self.selected_debts.append(debt)

#         messagebox.showinfo("تحديد", f"تم تحديد {len(self.selected_debts)} ديون")
    
#     def add_debt_dialog(self):
#         """نافذة إضافة دين"""
#         dialog = DebtDialog(self.frame, self.db_manager, self.config, None, self.refresh_table)
    
#     def edit_debt_dialog(self):
#         """نافذة تعديل دين"""
#         if not self.selected_debt:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين للتعديل")
#             return
        
#         dialog = DebtDialog(self.frame, self.db_manager, self.config, self.selected_debt, self.refresh_table)
    
#     def delete_debt(self):
#         """حذف دين"""
#         if not self.selected_debt:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين للحذف")
#             return
        
#         confirm = messagebox.askyesno(
#             "تأكيد الحذف",
#             f"هل أنت متأكد من حذف هذا الدين؟\n"
#             "سيتم حذف جميع المدفوعات المرتبطة به!"
#         )
        
#         if confirm:
#             try:
#                 self.db_manager.delete_debt(self.selected_debt['id'])
#                 messagebox.showinfo("نجح", "تم حذف الدين بنجاح")
#                 self.selected_debt = None
#                 self.refresh_table()
#             except Exception as e:
#                 messagebox.showerror("خطأ", f"فشل حذف الدين: {str(e)}")
    
#     def add_payment_dialog(self):
#         """نافذة تسجيل دفعة"""
#         if not self.selected_debt:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين لتسجيل دفعة له")
#             return
        
#         dialog = PaymentDialog(self.frame, self.db_manager, self.config, self.selected_debt, self.refresh_table)
    
#     def refresh_table(self):
#         """تحديث الجدول"""
#         self.load_debts()
#         # تحديث الإحصائيات في العنوان
#         for widget in self.frame.grid_slaves(row=0):
#             widget.destroy()
#         self.create_header()
    
#     def show(self):
#         """عرض الصفحة"""
#         self.refresh_table()
#         self.frame.grid(row=0, column=0, sticky="nsew")
    
#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()


# class DebtDialog(ctk.CTkToplevel):
#     """نافذة إضافة/تعديل دين"""
    
#     def __init__(self, parent, db_manager, config, debt, callback):
#         super().__init__(parent)
        
#         self.db_manager = db_manager
#         self.config = config
#         self.debt = debt
#         self.callback = callback
        
#         # إعدادات النافذة
#         title = "تعديل دين" if debt else "إضافة دين جديد"
#         self.title(title)
#         self.geometry("500x500")
#         self.resizable(False, False)
        
#         # جعل النافذة في المنتصف
#         self.transient(parent)
#         self.grab_set()
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة النافذة"""
#         # العنوان
#         title_text = "✏️ تعديل دين" if self.debt else "➕ إضافة دين جديد"
#         title = ctk.CTkLabel(
#             self,
#             text=title_text,
#             font=ctk.CTkFont(size=22, weight="bold")
#         )
#         title.pack(pady=20)
        
#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
#         # اختيار العميل
#         ctk.CTkLabel(
#             form_frame,
#             text="العميل *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         customers = self.db_manager.get_all_customers()
#         customer_names = [c['name'] for c in customers]
        
#         self.customer_combo = ctk.CTkComboBox(
#             form_frame,
#             values=customer_names,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             state="readonly" if self.debt else "normal"
#         )
#         self.customer_combo.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             # تحديد العميل الحالي
#             conn = self.db_manager.get_connection()
#             cursor = conn.cursor()
#             cursor.execute("SELECT name FROM customers WHERE id=?", (self.debt['customer_id'],))
#             customer_name = cursor.fetchone()['name']
#             conn.close()
#             self.customer_combo.set(customer_name)
        
#         # المبلغ
#         ctk.CTkLabel(
#             form_frame,
#             text=f"المبلغ ({self.config.get('currency', 'ر.س')}) *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.amount_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             placeholder_text="0.00"
#         )
#         self.amount_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             self.amount_entry.insert(0, str(self.debt['amount']))
        
#         # التاريخ
#         ctk.CTkLabel(
#             form_frame,
#             text="تاريخ الدين *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.date_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14)
#         )
#         self.date_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             self.date_entry.insert(0, self.debt['debt_date'].split()[0])
#         else:
#             self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
#         # الوصف
#         ctk.CTkLabel(
#             form_frame,
#             text="الوصف",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.description_entry = ctk.CTkTextbox(
#             form_frame,
#             height=80,
#             font=ctk.CTkFont(size=14)
#         )
#         self.description_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt and self.debt['description']:
#             self.description_entry.insert("1.0", self.debt['description'])
        
#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 حفظ",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             height=45,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.save_debt
#         )
#         save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=16),
#             height=45,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.destroy
#         )
#         cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
#     def save_debt(self):
#         """حفظ بيانات الدين"""
#         customer_name = self.customer_combo.get().strip()
#         amount_str = self.amount_entry.get().strip()
#         date_str = self.date_entry.get().strip()
#         description = self.description_entry.get("1.0", "end-1c").strip()
        
#         # التحقق من البيانات
#         if not customer_name:
#             messagebox.showwarning("تحذير", "الرجاء اختيار العميل")
#             return
        
#         if not amount_str:
#             messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
#             return
        
#         try:
#             amount = float(amount_str)
#             if amount <= 0:
#                 messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
#                 return
#         except ValueError:
#             messagebox.showwarning("تحذير", "المبلغ غير صحيح")
#             return
        
#         # الحصول على معرف العميل
#         customers = self.db_manager.get_all_customers()
#         customer_id = None
#         for c in customers:
#             if c['name'] == customer_name:
#                 customer_id = c['id']
#                 break
        
#         if not customer_id:
#             messagebox.showerror("خطأ", "العميل غير موجود")
#             return
        
#         try:
#             if self.debt:
#                 # تعديل
#                 self.db_manager.update_debt(
#                     self.debt['id'],
#                     amount, description, date_str
#                 )
#                 messagebox.showinfo("نجح", "تم تعديل الدين بنجاح")
#             else:
#                 # إضافة
#                 self.db_manager.add_debt(
#                     customer_id, amount, description, date_str
#                 )
#                 messagebox.showinfo("نجح", "تم إضافة الدين بنجاح")
            
#             self.callback()
#             self.destroy()
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")


# class PaymentDialog(ctk.CTkToplevel):
#     """نافذة تسجيل دفعة"""
    
#     def __init__(self, parent, db_manager, config, debt, callback):
#         super().__init__(parent)
        
#         self.db_manager = db_manager
#         self.config = config
#         self.debt = debt
#         self.callback = callback
        
#         # إعدادات النافذة
#         self.title("تسجيل دفعة")
#         self.geometry("500x450")
#         self.resizable(False, False)
        
#         # جعل النافذة في المنتصف
#         self.transient(parent)
#         self.grab_set()
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة النافذة"""
#         # العنوان
#         title = ctk.CTkLabel(
#             self,
#             text="💰 تسجيل دفعة",
#             font=ctk.CTkFont(size=22, weight="bold")
#         )
#         title.pack(pady=20)
        
#         # معلومات الدين
#         info_frame = ctk.CTkFrame(self, fg_color=("#3B8ED0", "#1F6AA5"), corner_radius=10)
#         info_frame.pack(fill="x", padx=30, pady=(0, 20))
        
#         currency = self.config.get("currency", "ر.س")
        
#         # حساب المتبقي
#         payments = self.db_manager.get_debt_payments(self.debt['id'])
#         paid = sum(p['amount'] for p in payments)
#         remaining = self.debt['amount'] - paid
        
#         info_text = f"""
# العميل: {self.debt['customer_name']}
# المبلغ الإجمالي: {self.debt['amount']:,.2f} {currency}
# المدفوع: {paid:,.2f} {currency}
# المتبقي: {remaining:,.2f} {currency}
#         """
        
#         info_label = ctk.CTkLabel(
#             info_frame,
#             text=info_text.strip(),
#             font=ctk.CTkFont(size=14),
#             text_color="white",
#             justify="right"
#         )
#         info_label.pack(padx=20, pady=15)
        
#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
#         # المبلغ المدفوع
#         ctk.CTkLabel(
#             form_frame,
#             text=f"المبلغ المدفوع ({currency}) *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.amount_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             placeholder_text="0.00"
#         )
#         self.amount_entry.pack(fill="x", pady=(0, 15))
#         self.amount_entry.insert(0, str(remaining))
        
#         # التاريخ
#         ctk.CTkLabel(
#             form_frame,
#             text="تاريخ الدفع *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.date_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14)
#         )
#         self.date_entry.pack(fill="x", pady=(0, 15))
#         self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
#         # الملاحظات
#         ctk.CTkLabel(
#             form_frame,
#             text="ملاحظات",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.notes_entry = ctk.CTkTextbox(
#             form_frame,
#             height=60,
#             font=ctk.CTkFont(size=14)
#         )
#         self.notes_entry.pack(fill="x", pady=(0, 15))
        
#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 تسجيل الدفعة",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             height=45,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.save_payment
#         )
#         save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=16),
#             height=45,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.destroy
#         )
#         cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
#     def save_payment(self):
#         """حفظ الدفعة"""
#         amount_str = self.amount_entry.get().strip()
#         date_str = self.date_entry.get().strip()
#         notes = self.notes_entry.get("1.0", "end-1c").strip()
        
#         # التحقق من البيانات
#         if not amount_str:
#             messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
#             return
        
#         try:
#             amount = float(amount_str)
#             if amount <= 0:
#                 messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
#                 return
#         except ValueError:
#             messagebox.showwarning("تحذير", "المبلغ غير صحيح")
#             return
        
#         # التحقق من عدم تجاوز المتبقي
#         payments = self.db_manager.get_debt_payments(self.debt['id'])
#         paid = sum(p['amount'] for p in payments)
#         remaining = self.debt['amount'] - paid
        
#         if amount > remaining:
#             confirm = messagebox.askyesno(
#                 "تحذير",
#                 f"المبلغ المدخل ({amount}) أكبر من المتبقي ({remaining})\n"
#                 "هل تريد المتابعة؟"
#             )
#             if not confirm:
#                 return
        
#         try:
#             self.db_manager.add_payment(
#                 self.debt['id'],
#                 self.debt['customer_id'],
#                 amount,
#                 date_str,
#                 notes
#             )
#             messagebox.showinfo("نجح", "تم تسجيل الدفعة بنجاح")
            
#             self.callback()
#             self.destroy()
            
#         except Exception as e:
#            messagebox.showerror("خطأ", f"فشل تسجيل الدفعة: {str(e)}")
# """
# صفحة إدارة الديون - Debts Page (محسّنة مع حدود الجدول وترتيب الأعمدة الصحيح)
# """

# import customtkinter as ctk
# from tkinter import messagebox
# from datetime import datetime
# from tkcalendar import DateEntry # ملاحظة: يجب التأكد أن مكتبة tkcalendar مثبتة

# class DebtsPage:
#     """صفحة إدارة الديون"""
    
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
        
#         # إنشاء الإطار الرئيسي
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         # متغيرات التحديد
#         self.selected_debt = None
#         self.selected_debts = []  # قائمة الديون المحددة
#         self.checkbox_vars = {} # لتخزين متغيرات ال Checkbox
#         self.filter_customer = None
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة صفحة الديون"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(2, weight=1)
        
#         # العنوان
#         self.create_header()
        
#         # أزرار الإجراءات
#         self.create_action_buttons()
        
#         # جدول الديون
#         self.create_debts_table()
    
#     def create_header(self):
#         """إنشاء العنوان وشريط التكبير/التصغير"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(1, weight=1)
        
#         # العنوان
#         title = ctk.CTkLabel(
#             header_frame,
#             text="💳 إدارة الديون",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=0, padx=20, sticky="w")
        
#         # إحصائيات سريعة
#         stats = self.db_manager.get_statistics()
#         currency = self.config.get("currency", "ر.س")
        
#         stats_frame = ctk.CTkFrame(header_frame, fg_color="#E74C3C", corner_radius=10)
#         stats_frame.grid(row=0, column=1, sticky="e", padx=(20, 5))
        
#         stats_label = ctk.CTkLabel(
#             stats_frame,
#             text=f"إجمالي الديون: {stats['total_debts']:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color="white"
#         )
#         stats_label.pack(padx=20, pady=10)

#         # زر التكبير/التصغير (تم إضافته هنا)
#         self.maximize_btn = ctk.CTkButton(
#             header_frame,
#             text="🔍",
#             width=40,
#             height=40,
#             command=self.toggle_maximize
#         )
#         self.maximize_btn.grid(row=0, column=2, padx=20, sticky="e")
    
#     def toggle_maximize(self):
#         """تبديل حالة النافذة بين مكبرة ومصغرة"""
#         # (يجب أن يكون هذا الكود في الكلاس الأب إذا كانت DebtsPage جزءًا من واجهة رئيسية)
#         # نفترض أن self.parent هو النافذة الرئيسية التي يمكن تغيير حجمها
#         if hasattr(self.parent, 'geometry'):
#             # للحفاظ على التوافق، نفترض أن هذه الوظيفة تعمل كـ placeholder
#             # ويفترض أن الكلاس الأب (الذي يستدعي DebtsPage) هو من يتحكم بالحجم الفعلي
#             pass
    
#     def create_action_buttons(self):
#         """إنشاء أزرار الإجراءات"""
#         buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         buttons_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)
        
#         # زر إضافة دين
#         add_btn = ctk.CTkButton(
#             buttons_frame,
#             text="➕ إضافة دين جديد",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=40,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.add_debt_dialog
#         )
#         add_btn.pack(side="right", padx=5)
        
#         # زر تسجيل دفعة
#         payment_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💰 تسجيل دفعة",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=40,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.add_payment_dialog
#         )
#         payment_btn.pack(side="right", padx=5)
        
#         # زر تعديل
#         edit_btn = ctk.CTkButton(
#             buttons_frame,
#             text="✏️ تعديل",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             fg_color="#3B8ED0",
#             hover_color="#2874A6",
#             command=self.edit_debt_dialog
#         )
#         edit_btn.pack(side="right", padx=5)
        
#         # زر حذف
#         delete_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🗑️ حذف",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.delete_debt
#         )
#         delete_btn.pack(side="right", padx=5)
        
#         # زر تحديث
#         refresh_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             width=100,
#             command=self.refresh_table
#         )
#         refresh_btn.pack(side="left", padx=5)
    
#     def create_debts_table(self):
#         """إنشاء جدول الديون مع الإطار الخارجي"""
#         # الإطار الخارجي (الذي سيحمل الحدود)
#         table_container = ctk.CTkFrame(
#             self.frame,
#             corner_radius=15,
#             border_width=2,
#             border_color=("#3B8ED0", "#1F6AA5") # لون الحدود
#         )
#         table_container.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
#         # إطار قابل للتمرير
#         self.scroll_frame = ctk.CTkScrollableFrame(table_container, fg_color="transparent")
#         self.scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
#         # تحميل البيانات
#         self.load_debts()
    
#     def load_debts(self):
#         """تحميل قائمة الديون"""
#         # مسح الجدول الحالي
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
#         self.checkbox_vars.clear()
        
#         # رأس الجدول
#         self.create_table_header()
        
#         # الحصول على الديون
#         debts = self.db_manager.get_all_debts()
#         currency = self.config.get("currency", "ر.س")
        
#         if debts:
#             for debt in debts:
#                 # حساب المدفوع والمتبقي
#                 payments = self.db_manager.get_debt_payments(debt['id'])
#                 paid = sum(p['amount'] for p in payments)
#                 remaining = debt['amount'] - paid
                
#                 self.create_debt_row(debt, paid, remaining, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لا توجد ديون مسجلة",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)
    
#     def create_table_header(self):
#         """إنشاء رأس الجدول - مع الترتيب الصحيح وتضمين الرمز ✓"""
#         header_frame = ctk.CTkFrame(self.scroll_frame, fg_color=("#E74C3C", "#C0392B"), corner_radius=10)
#         header_frame.pack(fill="x", pady=(0, 5))

#         # ترتيب الأعمدة (من اليمين لليسار)
#         # [✓, ID, العميل, التاريخ, المبلغ, المدفوع, المتبقي]
#         headers = ["✓", "ID", "العميل", "التاريخ", "المبلغ", "المدفوع", "المتبقي"]
#         widths = [50, 60, 180, 120, 120, 120, 120]

#         # للترتيب من اليمين لليسار، نبدأ في التعبئة من العمود الأخير في القائمة
#         for i in range(len(headers) - 1, -1, -1):
#             header = headers[i]
#             width = widths[i]
            
#             label = ctk.CTkLabel(
#                 header_frame,
#                 text=header,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 width=width,
#                 text_color="white"
#             )
#             label.pack(side="right", padx=5, pady=12)
    
#     def create_debt_row(self, debt, paid, remaining, currency):
#         """إنشاء صف دين مع حدود وترتيب صحيح"""
#         # لون الخلفية الأصلي
#         bg_color = ("#E8E8E8", "#2B2B2B") 
        
#         row_frame = ctk.CTkFrame(
#             self.scroll_frame,
#             fg_color=bg_color,
#             corner_radius=8,
#             cursor="hand2",
#             border_width=1,  # إضافة الحدود
#             border_color=("#D4D4D4", "#4A4D5A") # لون الحدود
#         )
#         row_frame.pack(fill="x", pady=2) # تقليل المسافة بين الصفوف
        
#         # ربط الضغط على الصف
#         row_frame.bind("<Button-1>", lambda e, d=debt: self.select_debt(d))
        
#         # ------- ترتيب العناصر داخل الصف (مع التعبئة من اليمين لليسار) -------
        
#         # 1. المتبقي (أقصى اليسار)
#         remaining_color = "#E74C3C" if remaining > 0 else "#2ECC71"
#         remaining_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{remaining:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=120,
#             text_color=remaining_color
#         )
#         remaining_label.pack(side="right", padx=5, pady=10)

#         # 2. المدفوع
#         paid_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{paid:,.2f} {currency}",
#             font=ctk.CTkFont(size=13),
#             width=120,
#             text_color="#2ECC71"
#         )
#         paid_label.pack(side="right", padx=5, pady=10)

#         # 3. المبلغ
#         amount_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{debt['amount']:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=120
#         )
#         amount_label.pack(side="right", padx=5, pady=10)

#         # 4. التاريخ
#         date_str = debt['debt_date'].split()[0]
#         date_label = ctk.CTkLabel(
#             row_frame,
#             text=date_str,
#             font=ctk.CTkFont(size=12),
#             width=120
#         )
#         date_label.pack(side="right", padx=5, pady=10)

#         # 5. اسم العميل
#         name_label = ctk.CTkLabel(
#             row_frame,
#             text=debt['customer_name'],
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=180
#         )
#         name_label.pack(side="right", padx=5, pady=10)

#         # 6. ID
#         id_label = ctk.CTkLabel(
#             row_frame,
#             text=str(debt['id']),
#             font=ctk.CTkFont(size=13),
#             width=60
#         )
#         id_label.pack(side="right", padx=5, pady=10)
        
#         # 7. مربع التحديد (أقصى اليمين)
#         var = ctk.BooleanVar()
#         self.checkbox_vars[debt['id']] = var
#         debt_checkbox = ctk.CTkCheckBox(
#             row_frame,
#             text="",
#             variable=var,
#             width=30,
#             height=30,
#             command=lambda d=debt: self.toggle_debt_selection(d)
#         )
#         debt_checkbox.pack(side="right", padx=10, pady=5)
    
#     def select_debt(self, debt):
#         """تحديد دين (وإلغاء تحديد البقية)"""
#         self.selected_debt = debt
        
#         # تحديث حالة ال Checkbox
#         for debt_id, var in self.checkbox_vars.items():
#             if debt_id == debt['id']:
#                 # إذا كان الصف المحدد مفعّلاً بالفعل، نلغي تفعيله
#                 if var.get():
#                     var.set(False)
#                     self.selected_debt = None
#                 else:
#                     var.set(True)
#             else:
#                 var.set(False)

#     def toggle_debt_selection(self, debt):
#         """تبديل تحديد الدين (عند الضغط على المربع)"""
#         var = self.checkbox_vars.get(debt['id'])
        
#         if var and var.get():
#             # تم التحديد
#             self.selected_debt = debt
#             # إلغاء تحديد البقية
#             for debt_id, other_var in self.checkbox_vars.items():
#                 if debt_id != debt['id']:
#                     other_var.set(False)
#         else:
#             # تم إلغاء التحديد
#             if self.selected_debt and self.selected_debt['id'] == debt['id']:
#                 self.selected_debt = None

    
#     def add_debt_dialog(self):
#         """نافذة إضافة دين"""
#         dialog = DebtDialog(self.frame, self.db_manager, self.config, None, self.refresh_table)
    
#     def edit_debt_dialog(self):
#         """نافذة تعديل دين"""
#         if not self.selected_debt:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين للتعديل")
#             return
        
#         dialog = DebtDialog(self.frame, self.db_manager, self.config, self.selected_debt, self.refresh_table)
    
#     def delete_debt(self):
#         """حذف دين"""
#         if not self.selected_debt:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين للحذف")
#             return
        
#         confirm = messagebox.askyesno(
#             "تأكيد الحذف",
#             f"هل أنت متأكد من حذف هذا الدين؟\n"
#             "سيتم حذف جميع المدفوعات المرتبطة به!"
#         )
        
#         if confirm:
#             try:
#                 self.db_manager.delete_debt(self.selected_debt['id'])
#                 messagebox.showinfo("نجح", "تم حذف الدين بنجاح")
#                 self.selected_debt = None
#                 self.refresh_table()
#             except Exception as e:
#                 messagebox.showerror("خطأ", f"فشل حذف الدين: {str(e)}")
    
#     def add_payment_dialog(self):
#         """نافذة تسجيل دفعة"""
#         if not self.selected_debt:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين لتسجيل دفعة له")
#             return
        
#         dialog = PaymentDialog(self.frame, self.db_manager, self.config, self.selected_debt, self.refresh_table)
    
#     def refresh_table(self):
#         """تحديث الجدول"""
#         self.load_debts()
#         # تحديث الإحصائيات في العنوان
#         for widget in self.frame.grid_slaves(row=0):
#             if widget.winfo_class() == "CTkFrame": # تجنب حذف العنوان
#                 widget.destroy()
#         self.create_header()
    
#     def show(self):
#         """عرض الصفحة"""
#         self.refresh_table()
#         self.frame.grid(row=0, column=0, sticky="nsew")
    
#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()


# # CustomerDialog and PaymentDialog remain unchanged as they were already requested and optimized.
# # (If you need the maximize button added to them, ensure you use the version from the previous response.)

# class DebtDialog(ctk.CTkToplevel):
#     """نافذة إضافة/تعديل دين - (ملاحظة: تحتاج إلى إضافة زر التكبير يدويًا إذا لم يكن مضافًا من قبل)"""
#     # ... (الكود يبقى كما هو من النسخة الأصلية/المعدلة سابقًا لعدم طلب تعديله في الشكل)
#     def __init__(self, parent, db_manager, config, debt, callback):
#         super().__init__(parent)
#         self.db_manager = db_manager
#         self.config = config
#         self.debt = debt
#         self.callback = callback
#         self.is_maximized = False # إضافة حالة التكبير
        
#         # إعدادات النافذة
#         title = "تعديل دين" if debt else "إضافة دين جديد"
#         self.title(title)
#         self.geometry("500x500")
#         self.resizable(True, True) # تمكين التغيير في الحجم
        
#         self.transient(parent)
#         self.grab_set()
        
#         self.build_ui()
        
#     def toggle_maximize(self):
#         """تبديل حالة النافذة بين مكبرة ومصغرة"""
#         if self.is_maximized:
#             self.geometry("500x500")
#             self.is_maximized = False
#             self.maximize_btn.configure(text="🔍")
#         else:
#             self.geometry("700x700")
#             self.is_maximized = True
#             self.maximize_btn.configure(text="🗗")

#     def build_ui(self):
#         # العنوان
#         title_text = "✏️ تعديل دين" if self.debt else "➕ إضافة دين جديد"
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
        
#         # اختيار العميل
#         ctk.CTkLabel(
#             form_frame,
#             text="العميل *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         customers = self.db_manager.get_all_customers()
#         customer_names = [c['name'] for c in customers]
        
#         self.customer_combo = ctk.CTkComboBox(
#             form_frame,
#             values=customer_names,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             state="readonly" if self.debt else "normal"
#         )
#         self.customer_combo.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             # تحديد العميل الحالي
#             conn = self.db_manager.get_connection()
#             cursor = conn.cursor()
#             cursor.execute("SELECT name FROM customers WHERE id=?", (self.debt['customer_id'],))
#             customer_name = cursor.fetchone()['name']
#             conn.close()
#             self.customer_combo.set(customer_name)
        
#         # المبلغ
#         ctk.CTkLabel(
#             form_frame,
#             text=f"المبلغ ({self.config.get('currency', 'ر.س')}) *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.amount_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             placeholder_text="0.00"
#         )
#         self.amount_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             self.amount_entry.insert(0, str(self.debt['amount']))
        
#         # التاريخ
#         ctk.CTkLabel(
#             form_frame,
#             text="تاريخ الدين *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.date_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14)
#         )
#         self.date_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             self.date_entry.insert(0, self.debt['debt_date'].split()[0])
#         else:
#             self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
#         # الوصف
#         ctk.CTkLabel(
#             form_frame,
#             text="الوصف",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.description_entry = ctk.CTkTextbox(
#             form_frame,
#             height=80,
#             font=ctk.CTkFont(size=14)
#         )
#         self.description_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt and self.debt['description']:
#             self.description_entry.insert("1.0", self.debt['description'])
        
#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 حفظ",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             height=45,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.save_debt
#         )
#         save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=16),
#             height=45,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.destroy
#         )
#         cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
#     def save_debt(self):
#         """حفظ بيانات الدين"""
#         customer_name = self.customer_combo.get().strip()
#         amount_str = self.amount_entry.get().strip()
#         date_str = self.date_entry.get().strip()
#         description = self.description_entry.get("1.0", "end-1c").strip()
        
#         # التحقق من البيانات
#         if not customer_name:
#             messagebox.showwarning("تحذير", "الرجاء اختيار العميل")
#             return
        
#         if not amount_str:
#             messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
#             return
        
#         try:
#             amount = float(amount_str)
#             if amount <= 0:
#                 messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
#                 return
#         except ValueError:
#             messagebox.showwarning("تحذير", "المبلغ غير صحيح")
#             return
        
#         # الحصول على معرف العميل
#         customers = self.db_manager.get_all_customers()
#         customer_id = None
#         for c in customers:
#             if c['name'] == customer_name:
#                 customer_id = c['id']
#                 break
        
#         if not customer_id:
#             messagebox.showerror("خطأ", "العميل غير موجود")
#             return
        
#         try:
#             if self.debt:
#                 # تعديل
#                 self.db_manager.update_debt(
#                     self.debt['id'],
#                     amount, description, date_str
#                 )
#                 messagebox.showinfo("نجح", "تم تعديل الدين بنجاح")
#             else:
#                 # إضافة
#                 self.db_manager.add_debt(
#                     customer_id, amount, description, date_str
#                 )
#                 messagebox.showinfo("نجح", "تم إضافة الدين بنجاح")
            
#             self.callback()
#             self.destroy()
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")


# class PaymentDialog(ctk.CTkToplevel):
#     """نافذة تسجيل دفعة - (ملاحظة: تحتاج إلى إضافة زر التكبير يدويًا إذا لم يكن مضافًا من قبل)"""
#     def __init__(self, parent, db_manager, config, debt, callback):
#         super().__init__(parent)
        
#         self.db_manager = db_manager
#         self.config = config
#         self.debt = debt
#         self.callback = callback
#         self.is_maximized = False
        
#         # إعدادات النافذة
#         self.title("تسجيل دفعة")
#         self.geometry("500x450")
#         self.resizable(True, True)
        
#         # جعل النافذة في المنتصف
#         self.transient(parent)
#         self.grab_set()
        
#         # بناء الواجهة
#         self.build_ui()
        
#     def toggle_maximize(self):
#         """تبديل حالة النافذة بين مكبرة ومصغرة"""
#         if self.is_maximized:
#             self.geometry("500x450")
#             self.is_maximized = False
#             self.maximize_btn.configure(text="🔍")
#         else:
#             self.geometry("700x600")
#             self.is_maximized = True
#             self.maximize_btn.configure(text="🗗")

#     def build_ui(self):
#         """بناء واجهة النافذة"""
#         # العنوان
#         title = ctk.CTkLabel(
#             self,
#             text="💰 تسجيل دفعة",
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
        
#         # معلومات الدين
#         info_frame = ctk.CTkFrame(self, fg_color=("#3B8ED0", "#1F6AA5"), corner_radius=10)
#         info_frame.pack(fill="x", padx=30, pady=(0, 20))
        
#         currency = self.config.get("currency", "ر.س")
        
#         # حساب المتبقي
#         payments = self.db_manager.get_debt_payments(self.debt['id'])
#         paid = sum(p['amount'] for p in payments)
#         remaining = self.debt['amount'] - paid
        
#         info_text = f"""
# العميل: {self.debt['customer_name']}
# المبلغ الإجمالي: {self.debt['amount']:,.2f} {currency}
# المدفوع: {paid:,.2f} {currency}
# المتبقي: {remaining:,.2f} {currency}
#         """
        
#         info_label = ctk.CTkLabel(
#             info_frame,
#             text=info_text.strip(),
#             font=ctk.CTkFont(size=14),
#             text_color="white",
#             justify="right"
#         )
#         info_label.pack(padx=20, pady=15)
        
#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
#         # المبلغ المدفوع
#         ctk.CTkLabel(
#             form_frame,
#             text=f"المبلغ المدفوع ({currency}) *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.amount_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             placeholder_text="0.00"
#         )
#         self.amount_entry.pack(fill="x", pady=(0, 15))
#         self.amount_entry.insert(0, str(remaining))
        
#         # التاريخ
#         ctk.CTkLabel(
#             form_frame,
#             text="تاريخ الدفع *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.date_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14)
#         )
#         self.date_entry.pack(fill="x", pady=(0, 15))
#         self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
#         # الملاحظات
#         ctk.CTkLabel(
#             form_frame,
#             text="ملاحظات",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.notes_entry = ctk.CTkTextbox(
#             form_frame,
#             height=60,
#             font=ctk.CTkFont(size=14)
#         )
#         self.notes_entry.pack(fill="x", pady=(0, 15))
        
#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 تسجيل الدفعة",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             height=45,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.save_payment
#         )
#         save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=16),
#             height=45,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.destroy
#         )
#         cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
#     def save_payment(self):
#         """حفظ الدفعة"""
#         amount_str = self.amount_entry.get().strip()
#         date_str = self.date_entry.get().strip()
#         notes = self.notes_entry.get("1.0", "end-1c").strip()
        
#         # التحقق من البيانات
#         if not amount_str:
#             messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
#             return
        
#         try:
#             amount = float(amount_str)
#             if amount <= 0:
#                 messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
#                 return
#         except ValueError:
#             messagebox.showwarning("تحذير", "المبلغ غير صحيح")
#             return
        
#         # التحقق من عدم تجاوز المتبقي
#         payments = self.db_manager.get_debt_payments(self.debt['id'])
#         paid = sum(p['amount'] for p in payments)
#         remaining = self.debt['amount'] - paid
        
#         if amount > remaining:
#             confirm = messagebox.askyesno(
#                 "تحذير",
#                 f"المبلغ المدخل ({amount}) أكبر من المتبقي ({remaining})\n"
#                 "هل تريد المتابعة؟"
#             )
#             if not confirm:
#                 return
        
#         try:
#             self.db_manager.add_payment(
#                 self.debt['id'],
#                 self.debt['customer_id'],
#                 amount,
#                 date_str,
#                 notes
#             )
#             messagebox.showinfo("نجح", "تم تسجيل الدفعة بنجاح")
            
#             self.callback()
#             self.destroy()
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل تسجيل الدفعة: {str(e)}")

# import customtkinter as ctk
# from tkinter import messagebox
# from datetime import datetime
# # ملاحظة: يجب التأكد أن مكتبة tkcalendar مثبتة (تم إزالتها لأنها لم تستخدم في الواجهات المنبثقة)

# # تأكد من أن لديك db_manager و config جاهزين للاستخدام.
# # مثال بسيط لـ db_manager و config إذا لم تكن موجودة لديك لاختبار الكود:

# class DBManager:
#     def __init__(self, db_name="debts.db"):
#         import sqlite3
#         self.conn = sqlite3.connect(db_name)
#         # استخدام sqlite3.Row مهم جداً هنا
#         self.conn.row_factory = sqlite3.Row 
#         self._create_tables()

#     def _create_tables(self):
#         cursor = self.conn.cursor()
#         cursor.execute("""
#             CREATE TABLE IF NOT EXISTS customers (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 name TEXT NOT NULL UNIQUE
#             )
#         """)
#         cursor.execute("""
#             CREATE TABLE IF NOT EXISTS debts (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 customer_id INTEGER NOT NULL,
#                 amount REAL NOT NULL,
#                 description TEXT,
#                 debt_date TEXT NOT NULL,
#                 FOREIGN KEY (customer_id) REFERENCES customers (id)
#             )
#         """)
#         cursor.execute("""
#             CREATE TABLE IF NOT EXISTS payments (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 debt_id INTEGER NOT NULL,
#                 customer_id INTEGER NOT NULL,
#                 amount REAL NOT NULL,
#                 payment_date TEXT NOT NULL,
#                 notes TEXT,
#                 FOREIGN KEY (debt_id) REFERENCES debts (id),
#                 FOREIGN KEY (customer_id) REFERENCES customers (id)
#             )
#         """)
#         self.conn.commit()
#         self._add_sample_data_if_empty()

#     def _add_sample_data_if_empty(self):
#         cursor = self.conn.cursor()
#         cursor.execute("SELECT COUNT(*) FROM customers")
#         if cursor.fetchone()[0] == 0:
#             cursor.execute("INSERT INTO customers (name) VALUES (?)", ("أحمد علي",))
#             cursor.execute("INSERT INTO customers (name) VALUES (?)", ("فاطمة الزهراء",))
#             cursor.execute("INSERT INTO customers (name) VALUES (?)", ("محمد خالد",))
#             self.conn.commit()

#             customer_id_ahmed = cursor.execute("SELECT id FROM customers WHERE name=?", ("أحمد علي",)).fetchone()[0]
#             customer_id_fatima = cursor.execute("SELECT id FROM customers WHERE name=?", ("فاطمة الزهراء",)).fetchone()[0]

#             self.add_debt(customer_id_ahmed, 500.0, "دين بضاعة", "2023-10-01")
#             self.add_debt(customer_id_fatima, 1200.50, "دين مواد بناء", "2023-09-15")
#             self.add_debt(customer_id_ahmed, 200.0, "دين شخصي", "2023-11-05")
            
#             debt_id_ahmed_1 = cursor.execute("SELECT id FROM debts WHERE customer_id=? AND amount=500.0", (customer_id_ahmed,)).fetchone()[0]
#             self.add_payment(debt_id_ahmed_1, customer_id_ahmed, 100.0, "2023-10-10", "دفعة أولى")
#             self.add_payment(debt_id_ahmed_1, customer_id_ahmed, 50.0, "2023-10-25", "دفعة ثانية")

#             self.conn.commit()

#     def get_connection(self):
#         return self.conn

#     def add_customer(self, name):
#         cursor = self.conn.cursor()
#         cursor.execute("INSERT INTO customers (name) VALUES (?)", (name,))
#         self.conn.commit()

#     def get_all_customers(self):
#         cursor = self.conn.cursor()
#         cursor.execute("SELECT * FROM customers")
#         # تحويل الصفوف إلى قواميس لتجنب AttributeError: 'sqlite3.Row' object has no attribute 'get'
#         return [dict(row) for row in cursor.fetchall()]

#     def add_debt(self, customer_id, amount, description, debt_date):
#         cursor = self.conn.cursor()
#         cursor.execute(
#             "INSERT INTO debts (customer_id, amount, description, debt_date) VALUES (?, ?, ?, ?)",
#             (customer_id, amount, description, debt_date)
#         )
#         self.conn.commit()

#     def get_all_debts(self):
#         cursor = self.conn.cursor()
#         cursor.execute("""
#             SELECT d.id, d.customer_id, c.name AS customer_name, d.amount, d.description, d.debt_date
#             FROM debts d JOIN customers c ON d.customer_id = c.id
#             ORDER BY d.debt_date DESC
#         """)
#         return [dict(row) for row in cursor.fetchall()]

#     def update_debt(self, debt_id, amount, description, debt_date):
#         cursor = self.conn.cursor()
#         cursor.execute(
#             "UPDATE debts SET amount=?, description=?, debt_date=? WHERE id=?",
#             (amount, description, debt_date, debt_id)
#         )
#         self.conn.commit()

#     def delete_debt(self, debt_id):
#         cursor = self.conn.cursor()
#         cursor.execute("DELETE FROM payments WHERE debt_id=?", (debt_id,))
#         cursor.execute("DELETE FROM debts WHERE id=?", (debt_id,))
#         self.conn.commit()

#     def add_payment(self, debt_id, customer_id, amount, payment_date, notes):
#         cursor = self.conn.cursor()
#         cursor.execute(
#             "INSERT INTO payments (debt_id, customer_id, amount, payment_date, notes) VALUES (?, ?, ?, ?, ?)",
#             (debt_id, customer_id, amount, payment_date, notes)
#         )
#         self.conn.commit()

#     def get_debt_payments(self, debt_id):
#         cursor = self.conn.cursor()
#         cursor.execute("SELECT * FROM payments WHERE debt_id=?", (debt_id,))
#         return [dict(row) for row in cursor.fetchall()]

#     def get_statistics(self):
#         cursor = self.conn.cursor()
#         cursor.execute("SELECT SUM(amount) FROM debts")
#         total_debts = cursor.fetchone()[0] or 0.0

#         cursor.execute("SELECT SUM(amount) FROM payments")
#         total_payments = cursor.fetchone()[0] or 0.0
        
#         remaining_debts = total_debts - total_payments

#         return {
#             "total_debts": total_debts,
#             "total_payments": total_payments,
#             "remaining_debts": remaining_debts
#         }


# class AppConfig:
#     def __init__(self):
#         self._config = {
#             "currency": "ر.س"
#         }

#     def get(self, key, default=None):
#         return self._config.get(key, default)

#     def set(self, key, value):
#         self._config[key] = value

# # ----------------------------------------------------------------------------------

# class DebtsPage:
#     """صفحة إدارة الديون"""
    
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
        
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         self.selected_debts = [] 
#         self.checkbox_vars = {} 
#         self.select_all_var = ctk.BooleanVar(value=False) 
        
#         self.filter_customer = None 

#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة صفحة الديون"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(2, weight=1)
        
#         self.create_header()
        
#         self.create_action_buttons()
        
#         self.create_debts_table()
    
#     def create_header(self):
#         """إنشاء العنوان وشريط الإحصائيات"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(1, weight=1)
        
#         title = ctk.CTkLabel(
#             header_frame,
#             text="💳 إدارة الديون",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=0, padx=20, sticky="w")
        
#         stats = self.db_manager.get_statistics()
#         currency = self.config.get("currency", "ر.س")
        
#         stats_frame = ctk.CTkFrame(header_frame, fg_color="#E74C3C", corner_radius=10)
#         stats_frame.grid(row=0, column=1, sticky="e", padx=(20, 5))
        
#         stats_label = ctk.CTkLabel(
#             stats_frame,
#             text=f"إجمالي الديون: {stats['total_debts']:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color="white"
#         )
#         stats_label.pack(padx=20, pady=10)
    
#     def create_action_buttons(self):
#         """إنشاء أزرار الإجراءات"""
#         buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         buttons_frame.grid(row=1, column=0, sticky="ew", pady=10, padx=20)
        
#         add_btn = ctk.CTkButton(
#             buttons_frame,
#             text="➕ إضافة دين جديد",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=40,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.add_debt_dialog
#         )
#         add_btn.pack(side="right", padx=5)
        
#         payment_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💰 تسجيل دفعة",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=40,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.add_payment_dialog
#         )
#         payment_btn.pack(side="right", padx=5)
        
#         edit_btn = ctk.CTkButton(
#             buttons_frame,
#             text="✏️ تعديل",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             fg_color="#3B8ED0",
#             hover_color="#2874A6",
#             command=self.edit_selected_debt_dialog
#         )
#         edit_btn.pack(side="right", padx=5) 
        
#         delete_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🗑️ حذف المحدد", 
#             font=ctk.CTkFont(size=14),
#             height=40,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.delete_selected_debts 
#         )
#         delete_btn.pack(side="right", padx=5)
        
#         refresh_btn = ctk.CTkButton(
#             buttons_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14),
#             height=40,
#             width=100,
#             command=self.refresh_table
#         )
#         refresh_btn.pack(side="left", padx=5)
    
#     def create_debts_table(self):
#         """إنشاء جدول الديون مع الإطار الخارجي"""
#         table_container = ctk.CTkFrame(
#             self.frame,
#             corner_radius=15,
#             border_width=2,
#             border_color=("#3B8ED0", "#1F6AA5")
#         )
#         table_container.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
#         self.scroll_frame = ctk.CTkScrollableFrame(table_container, fg_color="transparent")
#         self.scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
#         self.load_debts()
    
#     def load_debts(self):
#         """تحميل قائمة الديون"""
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()
#         self.checkbox_vars.clear()
#         self.selected_debts.clear()
#         self.select_all_var.set(False) 
        
#         self.create_table_header()
        
#         self.all_debts_data = self.db_manager.get_all_debts()
#         currency = self.config.get("currency", "ر.س")
        
#         if self.all_debts_data:
#             for debt in self.all_debts_data:
#                 payments = self.db_manager.get_debt_payments(debt['id'])
#                 paid = sum(p['amount'] for p in payments)
#                 remaining = debt['amount'] - paid
                
#                 self.create_debt_row(debt, paid, remaining, currency)
#         else:
#             no_data = ctk.CTkLabel(
#                 self.scroll_frame,
#                 text="لا توجد ديون مسجلة",
#                 font=ctk.CTkFont(size=16),
#                 text_color="gray"
#             )
#             no_data.pack(pady=50)
    
#     def create_table_header(self):
#         """إنشاء رأس الجدول"""
#         header_frame = ctk.CTkFrame(self.scroll_frame, fg_color=("#E74C3C", "#C0392B"), corner_radius=10)
#         header_frame.pack(fill="x", pady=(0, 5))

#         headers_config = [
#             {"text": "المتبقي", "width": 120, "weight": "bold", "color": "white"},
#             {"text": "المدفوع", "width": 120, "weight": "bold", "color": "white"},
#             {"text": "المبلغ", "width": 120, "weight": "bold", "color": "white"},
#             {"text": "التاريخ", "width": 120, "weight": "bold", "color": "white"},
#             {"text": "العميل", "width": 180, "weight": "bold", "color": "white"},
#             {"text": "ID", "width": 60, "weight": "bold", "color": "white"},
#         ]
        
#         # مربع تحديد الكل
#         self.select_all_checkbox = ctk.CTkCheckBox(
#             header_frame,
#             text="",
#             variable=self.select_all_var,
#             command=self.toggle_select_all,
#             width=30,
#             height=30,
#             checkmark_color="white"
#         )
#         self.select_all_checkbox.pack(side="right", padx=10, pady=5)

#         for h_conf in reversed(headers_config):
#             label = ctk.CTkLabel(
#                 header_frame,
#                 text=h_conf["text"],
#                 font=ctk.CTkFont(size=14, weight=h_conf["weight"]),
#                 width=h_conf["width"],
#                 text_color=h_conf["color"]
#             )
#             label.pack(side="right", padx=5, pady=12)
    
#     def create_debt_row(self, debt, paid, remaining, currency):
#         """إنشاء صف دين مع حدود وترتيب صحيح (معكوس)"""
#         bg_color = ("#E8E8E8", "#2B2B2B") 
        
#         row_frame = ctk.CTkFrame(
#             self.scroll_frame,
#             fg_color=bg_color,
#             corner_radius=8,
#             border_width=1,
#             border_color=("#D4D4D4", "#4A4D5A")
#         )
#         row_frame.pack(fill="x", pady=2) 
        
#         # 1. مربع التحديد (أقصى اليمين)
#         var = ctk.BooleanVar()
#         self.checkbox_vars[debt['id']] = var
#         debt_checkbox = ctk.CTkCheckBox(
#             row_frame,
#             text="",
#             variable=var,
#             width=30,
#             height=30,
#             command=lambda d=debt: self.toggle_individual_debt_selection(d)
#         )
#         debt_checkbox.pack(side="right", padx=10, pady=5)
        
#         # 2. ID
#         id_label = ctk.CTkLabel(
#             row_frame,
#             text=str(debt['id']),
#             font=ctk.CTkFont(size=13),
#             width=60
#         )
#         id_label.pack(side="right", padx=5, pady=10)
        
#         # 3. اسم العميل
#         name_label = ctk.CTkLabel(
#             row_frame,
#             text=debt['customer_name'],
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=180
#         )
#         name_label.pack(side="right", padx=5, pady=10)

#         # 4. التاريخ
#         date_str = debt['debt_date'].split()[0]
#         date_label = ctk.CTkLabel(
#             row_frame,
#             text=date_str,
#             font=ctk.CTkFont(size=12),
#             width=120
#         )
#         date_label.pack(side="right", padx=5, pady=10)

#         # 5. المبلغ
#         amount_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{debt['amount']:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=120
#         )
#         amount_label.pack(side="right", padx=5, pady=10)
        
#         # 6. المدفوع
#         paid_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{paid:,.2f} {currency}",
#             font=ctk.CTkFont(size=13),
#             width=120,
#             text_color="#2ECC71"
#         )
#         paid_label.pack(side="right", padx=5, pady=10)

#         # 7. المتبقي (أقصى اليسار)
#         remaining_color = "#E74C3C" if remaining > 0 else "#2ECC71"
#         remaining_label = ctk.CTkLabel(
#             row_frame,
#             text=f"{remaining:,.2f} {currency}",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=120,
#             text_color=remaining_color
#         )
#         remaining_label.pack(side="right", padx=5, pady=10) 

#     def toggle_individual_debt_selection(self, debt):
#         """تبديل تحديد دين فردي عند الضغط على المربع الخاص به"""
#         var = self.checkbox_vars.get(debt['id'])
        
#         if var and var.get():
#             if debt not in self.selected_debts:
#                 self.selected_debts.append(debt)
#         else:
#             if debt in self.selected_debts:
#                 self.selected_debts.remove(debt)
        
#         self._update_select_all_checkbox_state()

#     def toggle_select_all(self):
#         """تحديد/إلغاء تحديد جميع الديون"""
#         select_all = self.select_all_var.get()
#         self.selected_debts.clear()
        
#         for debt_id, var in self.checkbox_vars.items():
#             var.set(select_all)
#             if select_all:
#                 debt = next((d for d in self.all_debts_data if d['id'] == debt_id), None)
#                 if debt and debt not in self.selected_debts:
#                     self.selected_debts.append(debt)
    
#     def _update_select_all_checkbox_state(self):
#         """تحديث حالة مربع تحديد الكل بناءً على التحديدات الفردية"""
#         if not self.all_debts_data:
#             self.select_all_var.set(False)
#             return

#         all_selected = all(self.checkbox_vars[d['id']].get() for d in self.all_debts_data if d['id'] in self.checkbox_vars)
        
#         if all_selected:
#             self.select_all_var.set(True)
#         else:
#             self.select_all_var.set(False)
    
#     def add_debt_dialog(self):
#         """نافذة إضافة دين"""
#         # استخدام الحجم المتوسط المخصص (500x500)
#         dialog = DebtDialog(self.frame, self.db_manager, self.config, None, self.refresh_table)
    
#     def edit_selected_debt_dialog(self):
#         """نافذة تعديل دين محدد"""
#         if not self.selected_debts:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين واحد للتعديل")
#             return
#         if len(self.selected_debts) > 1:
#             messagebox.showwarning("تحذير", "يمكن تعديل دين واحد فقط في كل مرة. الرجاء تحديد دين واحد فقط.")
#             return
        
#         # استخدام الحجم المتوسط المخصص (500x500)
#         dialog = DebtDialog(self.frame, self.db_manager, self.config, self.selected_debts[0], self.refresh_table)
    
#     def delete_selected_debts(self):
#         """حذف الديون المحددة"""
#         if not self.selected_debts:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين واحد على الأقل للحذف")
#             return
        
#         debt_ids_to_delete = [debt['id'] for debt in self.selected_debts]
#         debt_names_to_delete = [debt['customer_name'] for debt in self.selected_debts]

#         confirm = messagebox.askyesno(
#             "تأكيد الحذف",
#             f"هل أنت متأكد من حذف {len(debt_ids_to_delete)} ديون المحددة؟\n"
#             f"العملاء المتأثرون: {', '.join(set(debt_names_to_delete))}\n"
#             "سيتم حذف جميع المدفوعات المرتبطة بكل دين!"
#         )
        
#         if confirm:
#             try:
#                 for debt_id in debt_ids_to_delete:
#                     self.db_manager.delete_debt(debt_id)
                
#                 messagebox.showinfo("نجح", f"تم حذف {len(debt_ids_to_delete)} ديون بنجاح")
#                 self.selected_debts.clear()
#                 self.refresh_table()
#             except Exception as e:
#                 messagebox.showerror("خطأ", f"فشل حذف الديون: {str(e)}")
    
#     def add_payment_dialog(self):
#         """نافذة تسجيل دفعة"""
#         if not self.selected_debts:
#             messagebox.showwarning("تحذير", "الرجاء تحديد دين واحد لتسجيل دفعة له")
#             return
#         if len(self.selected_debts) > 1:
#             messagebox.showwarning("تحذير", "يمكن تسجيل دفعة لدين واحد فقط في كل مرة. الرجاء تحديد دين واحد فقط.")
#             return
        
#         # استخدام الحجم المتوسط المخصص (500x450)
#         dialog = PaymentDialog(self.frame, self.db_manager, self.config, self.selected_debts[0], self.refresh_table)
    
#     def refresh_table(self):
#         """تحديث الجدول"""
#         self.load_debts()
#         for widget in self.frame.grid_slaves(row=0):
#             if isinstance(widget, ctk.CTkFrame):
#                 widget.destroy()
#         self.create_header()
    
#     def show(self):
#         """عرض الصفحة"""
#         self.refresh_table()
#         self.frame.grid(row=0, column=0, sticky="nsew")
    
#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()


# class BaseMediumDialog(ctk.CTkToplevel):
#     """فئة أساسية للنوافذ المنبثقة بحجم متوسط وثابت."""
#     def __init__(self, parent, title="Dialog", width=500, height=600):
#         super().__init__(parent)
#         self.title(title)
        
#         # تعيين الحجم المتوسط المطلوب
#         self.geometry(f"{width}x{height}")
        
#         # جعل النافذة غير قابلة للتكبير إذا كنت تريد حجماً ثابتاً تماماً
#         # self.resizable(False, False) 
        
#         # لتركيز النافذة المنبثقة فوق النافذة الأصلية
#         self.transient(parent)
#         self.grab_set()
        
#         # وضع النافذة في منتصف الشاشة (اختياري لكن مفضل)
#         self.update_idletasks()
#         x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.winfo_width() // 2)
#         y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.winfo_height() // 2)
#         self.geometry(f'+{x}+{y}')
        
#         # عند إغلاق النافذة، قم بـ grab_release
#         self.protocol("WM_DELETE_WINDOW", self.close_dialog)

#     def close_dialog(self):
#         self.grab_release()
#         self.destroy()


# class DebtDialog(BaseMediumDialog):
#     """نافذة إضافة/تعديل دين (حجم متوسط 500x500)"""
#     def __init__(self, parent, db_manager, config, debt, callback):
#         self.db_manager = db_manager
#         self.config = config
#         self.debt = debt
#         self.callback = callback
        
#         title = "تعديل دين" if debt else "إضافة دين جديد"
#         # تم تحديد الحجم هنا ليكون متوسط 
#         super().__init__(parent, title, width=550, height=600) 
        
#         self.build_ui()

#     def build_ui(self):
#         self.grid_columnconfigure(0, weight=1)
        
#         # العنوان
#         title_text = "✏️ تعديل دين" if self.debt else "➕ إضافة دين جديد"
#         title = ctk.CTkLabel(
#             self,
#             text=title_text,
#             font=ctk.CTkFont(size=22, weight="bold")
#         )
#         title.pack(pady=20)
        
#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
#         # اختيار العميل
#         ctk.CTkLabel(
#             form_frame,
#             text="العميل *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         customers = self.db_manager.get_all_customers()
#         customer_names = [c['name'] for c in customers]
        
#         self.customer_combo = ctk.CTkComboBox(
#             form_frame,
#             values=customer_names,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             state="readonly" if self.debt else "normal"
#         )
#         self.customer_combo.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             # تحديد العميل الحالي
#             conn = self.db_manager.get_connection()
#             cursor = conn.cursor()
#             cursor.execute("SELECT name FROM customers WHERE id=?", (self.debt['customer_id'],))
#             # sqlite3.Row هنا يجب تحويلها إلى dict أو الوصول إليها بـ ['name']
#             customer_name_row = cursor.fetchone()
#             customer_name = customer_name_row['name'] if customer_name_row else ""
#             conn.close()
#             self.customer_combo.set(customer_name)
        
#         # المبلغ
#         ctk.CTkLabel(
#             form_frame,
#             text=f"المبلغ ({self.config.get('currency', 'ر.س')}) *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.amount_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             placeholder_text="0.00"
#         )
#         self.amount_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             self.amount_entry.insert(0, str(self.debt['amount']))
        
#         # التاريخ
#         ctk.CTkLabel(
#             form_frame,
#             text="تاريخ الدين *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.date_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14)
#         )
#         self.date_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt:
#             self.date_entry.insert(0, self.debt['debt_date'].split()[0])
#         else:
#             self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
#         # الوصف
#         ctk.CTkLabel(
#             form_frame,
#             text="الوصف",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.description_entry = ctk.CTkTextbox(
#             form_frame,
#             height=80,
#             font=ctk.CTkFont(size=14)
#         )
#         self.description_entry.pack(fill="x", pady=(0, 15))
        
#         if self.debt and self.debt['description']:
#             self.description_entry.insert("1.0", self.debt['description'])
        
#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 حفظ",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             height=45,
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             command=self.save_debt
#         )
#         save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=16),
#             height=45,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.close_dialog
#         )
#         cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
#     def save_debt(self):
#         """حفظ بيانات الدين"""
#         # ... (نفس منطق الحفظ)
#         customer_name = self.customer_combo.get().strip()
#         amount_str = self.amount_entry.get().strip()
#         date_str = self.date_entry.get().strip()
#         description = self.description_entry.get("1.0", "end-1c").strip()
        
#         if not customer_name:
#             messagebox.showwarning("تحذير", "الرجاء اختيار العميل")
#             return
        
#         if not amount_str:
#             messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
#             return
        
#         try:
#             amount = float(amount_str)
#             if amount <= 0:
#                 messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
#                 return
#         except ValueError:
#             messagebox.showwarning("تحذير", "المبلغ غير صحيح")
#             return
        
#         customers = self.db_manager.get_all_customers()
#         customer_id = None
#         for c in customers:
#             if c['name'] == customer_name:
#                 customer_id = c['id']
#                 break
        
#         if not customer_id:
#             messagebox.showerror("خطأ", "العميل غير موجود")
#             return
        
#         try:
#             if self.debt:
#                 self.db_manager.update_debt(
#                     self.debt['id'],
#                     amount, description, date_str
#                 )
#                 messagebox.showinfo("نجح", "تم تعديل الدين بنجاح")
#             else:
#                 self.db_manager.add_debt(
#                     customer_id, amount, description, date_str
#                 )
#                 messagebox.showinfo("نجح", "تم إضافة الدين بنجاح")
            
#             self.callback()
#             self.close_dialog()
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")


# class PaymentDialog(BaseMediumDialog):
#     """نافذة تسجيل دفعة (حجم متوسط 500x450)"""
#     def __init__(self, parent, db_manager, config, debt, callback):
#         self.db_manager = db_manager
#         self.config = config
#         self.debt = debt
#         self.callback = callback
        
#         # تم تحديد الحجم هنا ليكون متوسط
#         super().__init__(parent, "تسجيل دفعة", width=550, height=650)
        
#         self.build_ui()

#     def build_ui(self):
#         self.grid_columnconfigure(0, weight=1)
        
#         # العنوان
#         title = ctk.CTkLabel(
#             self,
#             text="💰 تسجيل دفعة",
#             font=ctk.CTkFont(size=22, weight="bold")
#         )
#         title.pack(pady=20)
        
#         # معلومات الدين
#         info_frame = ctk.CTkFrame(self, fg_color=("#3B8ED0", "#1F6AA5"), corner_radius=10)
#         info_frame.pack(fill="x", padx=30, pady=(0, 20))
        
#         currency = self.config.get("currency", "ر.س")
        
#         # حساب المتبقي
#         payments = self.db_manager.get_debt_payments(self.debt['id'])
#         paid = sum(p['amount'] for p in payments)
#         remaining = self.debt['amount'] - paid
        
#         info_text = f"""
# العميل: {self.debt['customer_name']}
# المبلغ الإجمالي: {self.debt['amount']:,.2f} {currency}
# المدفوع: {paid:,.2f} {currency}
# المتبقي: {remaining:,.2f} {currency}
#         """
        
#         info_label = ctk.CTkLabel(
#             info_frame,
#             text=info_text.strip(),
#             font=ctk.CTkFont(size=14),
#             text_color="white",
#             justify="right"
#         )
#         info_label.pack(padx=20, pady=15)
        
#         # نموذج الإدخال
#         form_frame = ctk.CTkFrame(self, fg_color="transparent")
#         form_frame.pack(fill="both", expand=True, padx=30, pady=10)
        
#         # المبلغ المدفوع
#         ctk.CTkLabel(
#             form_frame,
#             text=f"المبلغ المدفوع ({currency}) *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.amount_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14),
#             placeholder_text="0.00"
#         )
#         self.amount_entry.pack(fill="x", pady=(0, 15))
#         self.amount_entry.insert(0, str(remaining))
        
#         # التاريخ
#         ctk.CTkLabel(
#             form_frame,
#             text="تاريخ الدفع *",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.date_entry = ctk.CTkEntry(
#             form_frame,
#             height=40,
#             font=ctk.CTkFont(size=14)
#         )
#         self.date_entry.pack(fill="x", pady=(0, 15))
#         self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
#         # الملاحظات
#         ctk.CTkLabel(
#             form_frame,
#             text="ملاحظات",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         ).pack(fill="x", pady=(10, 5))
        
#         self.notes_entry = ctk.CTkTextbox(
#             form_frame,
#             height=60,
#             font=ctk.CTkFont(size=14)
#         )
#         self.notes_entry.pack(fill="x", pady=(0, 15))
        
#         # أزرار الحفظ والإلغاء
#         buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=30, pady=20)
        
#         save_btn = ctk.CTkButton(
#             buttons_frame,
#             text="💾 تسجيل الدفعة",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             height=45,
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             command=self.save_payment
#         )
#         save_btn.pack(side="right", padx=5, fill="x", expand=True)
        
#         cancel_btn = ctk.CTkButton(
#             buttons_frame,
#             text="إلغاء",
#             font=ctk.CTkFont(size=16),
#             height=45,
#             fg_color="#95A5A6",
#             hover_color="#7F8C8D",
#             command=self.close_dialog
#         )
#         cancel_btn.pack(side="left", padx=5, fill="x", expand=True)
    
#     def save_payment(self):
#         """حفظ الدفعة"""
#         # ... (نفس منطق الحفظ)
#         amount_str = self.amount_entry.get().strip()
#         date_str = self.date_entry.get().strip()
#         notes = self.notes_entry.get("1.0", "end-1c").strip()
        
#         if not amount_str:
#             messagebox.showwarning("تحذير", "الرجاء إدخال المبلغ")
#             return
        
#         try:
#             amount = float(amount_str)
#             if amount <= 0:
#                 messagebox.showwarning("تحذير", "المبلغ يجب أن يكون أكبر من صفر")
#                 return
#         except ValueError:
#             messagebox.showwarning("تحذير", "المبلغ غير صحيح")
#             return
        
#         payments = self.db_manager.get_debt_payments(self.debt['id'])
#         paid = sum(p['amount'] for p in payments)
#         remaining = self.debt['amount'] - paid
        
#         if amount > remaining:
#             confirm = messagebox.askyesno(
#                 "تحذير",
#                 f"المبلغ المدخل ({amount:,.2f}) أكبر من المتبقي ({remaining:,.2f})\n"
#                 "هل تريد المتابعة؟"
#             )
#             if not confirm:
#                 return
        
#         try:
#             self.db_manager.add_payment(
#                 self.debt['id'],
#                 self.debt['customer_id'],
#                 amount,
#                 date_str,
#                 notes
#             )
#             messagebox.showinfo("نجح", "تم تسجيل الدفعة بنجاح")
            
#             self.callback()
#             self.close_dialog()
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل تسجيل الدفعة: {str(e)}")

# # ----------------------------------------------------------------------------------
# # مثال لكيفية استخدام هذه الصفحة في تطبيق customtkinter
# if __name__ == "__main__":
#     class App(ctk.CTk):
#         def __init__(self):
#             super().__init__()
#             self.title("نظام إدارة الديون")
#             self.geometry("1000x700")
#             ctk.set_appearance_mode("dark") # تم تغيير الوضع ليتناسب مع الخلفية السوداء التي استخدمتها
#             ctk.set_default_color_theme("dark-blue") 

#             self.grid_rowconfigure(0, weight=1)
#             self.grid_columnconfigure(0, weight=1)

#             self.db_manager = DBManager()
#             self.config = AppConfig()

#             self.debts_page = DebtsPage(self, self.db_manager, self.config)
#             self.debts_page.show()

#     app = App()
#     app.mainloop()
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
from tkcalendar import DateEntry
import tkinter as tk

# ----------------------------------------------------------------------------------
# DBManager المعدل (مع التأكد من تحويل الصفوف إلى قواميس)
# ----------------------------------------------------------------------------------

class DBManager:
    def __init__(self, db_name="debts.db"):
        import sqlite3
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS debts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                debt_date TEXT NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES customers (id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                debt_id INTEGER NOT NULL,
                customer_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                payment_date TEXT NOT NULL,
                notes TEXT,
                FOREIGN KEY (debt_id) REFERENCES debts (id),
                FOREIGN KEY (customer_id) REFERENCES customers (id)
            )
        """)
        self.conn.commit()
        self._add_sample_data_if_empty()

    def _add_sample_data_if_empty(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM customers")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO customers (name) VALUES (?)", ("أحمد علي",))
            cursor.execute("INSERT INTO customers (name) VALUES (?)", ("فاطمة الزهراء",))
            cursor.execute("INSERT INTO customers (name) VALUES (?)", ("محمد خالد",))
            cursor.execute("INSERT INTO customers (name) VALUES (?)", ("سارة أحمد",))
            cursor.execute("INSERT INTO customers (name) VALUES (?)", ("عبدالله محمد",))
            self.conn.commit()

            customer_id_ahmed = cursor.execute("SELECT id FROM customers WHERE name=?", ("أحمد علي",)).fetchone()[0]
            customer_id_fatima = cursor.execute("SELECT id FROM customers WHERE name=?", ("فاطمة الزهراء",)).fetchone()[0]
            customer_id_mohammed = cursor.execute("SELECT id FROM customers WHERE name=?", ("محمد خالد",)).fetchone()[0]

            self.add_debt(customer_id_ahmed, 500.0, "دين بضاعة", "2023-10-01")
            self.add_debt(customer_id_fatima, 1200.50, "دين مواد بناء", "2023-09-15")
            self.add_debt(customer_id_ahmed, 200.0, "دين شخصي", "2023-11-05")
            self.add_debt(customer_id_mohammed, 750.0, "قرض سيارة", "2024-01-10")
            
            debt_id_ahmed_1 = cursor.execute("SELECT id FROM debts WHERE customer_id=? AND amount=500.0", (customer_id_ahmed,)).fetchone()[0]
            self.add_payment(debt_id_ahmed_1, customer_id_ahmed, 100.0, "2023-10-10", "دفعة أولى")
            self.add_payment(debt_id_ahmed_1, customer_id_ahmed, 50.0, "2023-10-25", "دفعة ثانية")

            self.conn.commit()

    def get_connection(self):
        return self.conn

    def add_customer(self, name):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO customers (name) VALUES (?)", (name,))
        self.conn.commit()

    def get_all_customers(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM customers ORDER BY name")
        # التحويل
        return [dict(row) for row in cursor.fetchall()]

    def add_debt(self, customer_id, amount, description, debt_date):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO debts (customer_id, amount, description, debt_date) VALUES (?, ?, ?, ?)",
            (customer_id, amount, description, debt_date)
        )
        self.conn.commit()

    def get_all_debts(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT d.id, d.customer_id, c.name AS customer_name, d.amount, d.description, d.debt_date
            FROM debts d LEFT JOIN customers c ON d.customer_id = c.id
            ORDER BY d.debt_date DESC
        """)
        # التحويل
        return [dict(row) for row in cursor.fetchall()]
    
    def get_customer_debts(self, customer_id):
        """الحصول على ديون عميل محدد"""
        cursor = self.conn.cursor()
        # التأكد من تحديد عمود customer_name في الـ SELECT
        cursor.execute("""
            SELECT d.id, d.customer_id, c.name AS customer_name, d.amount, d.description, d.debt_date
            FROM debts d LEFT JOIN customers c ON d.customer_id = c.id
            WHERE d.customer_id = ?
            ORDER BY d.debt_date DESC
        """, (customer_id,))
        # التحويل
        return [dict(row) for row in cursor.fetchall()]

    def update_debt(self, debt_id, amount, description, debt_date):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE debts SET amount=?, description=?, debt_date=? WHERE id=?",
            (amount, description, debt_date, debt_id)
        )
        self.conn.commit()

    def delete_debt(self, debt_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM payments WHERE debt_id=?", (debt_id,))
        cursor.execute("DELETE FROM debts WHERE id=?", (debt_id,))
        self.conn.commit()

    def get_debt_payments(self, debt_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM payments WHERE debt_id=?", (debt_id,))
        return [dict(row) for row in cursor.fetchall()]

    def get_statistics(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT SUM(amount) FROM debts")
        total_debts = cursor.fetchone()[0] or 0.0

        cursor.execute("SELECT SUM(amount) FROM payments")
        total_payments = cursor.fetchone()[0] or 0.0
        
        remaining_debts = total_debts - total_payments

        return {
            "total_debts": total_debts,
            "total_payments": total_payments,
            "remaining_debts": remaining_debts
        }


class AppConfig:
    def __init__(self):
        self._config = {
            "currency": "ر.س"
        }

    def get(self, key, default=None):
        return self._config.get(key, default)

    def set(self, key, value):
        self._config[key] = value

# ----------------------------------------------------------------------------------
# (بقية فئات الواجهة كما هي، تم فقط تغيير DBManager)
# ----------------------------------------------------------------------------------

class DebtsPage:
    """صفحة إدارة الديون"""
    
    def __init__(self, parent, db_manager, config):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
        self.selected_debts = [] 
        self.checkbox_vars = {} 
        self.select_all_var = ctk.BooleanVar(value=False)
        
        self.filter_customer_id = None
        
        self.build_ui()
    
    def build_ui(self):
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(3, weight=1)
        
        self.create_header()
        
        self.create_filter_bar()
        
        self.create_action_buttons()
        
        self.create_debts_table()
    
    def create_header(self):
        header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header_frame.grid_columnconfigure(1, weight=1)
        
        title = ctk.CTkLabel(
            header_frame,
            text="💳 إدارة الديون",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.grid(row=0, column=0, padx=20, sticky="w")
        
        stats = self.db_manager.get_statistics()
        currency = self.config.get("currency", "ر.س")
        
        stats_frame = ctk.CTkFrame(header_frame, fg_color="#E74C3C", corner_radius=10)
        stats_frame.grid(row=0, column=1, sticky="e", padx=(20, 5))
        
        stats_label = ctk.CTkLabel(
            stats_frame,
            text=f"إجمالي الديون: {stats['total_debts']:,.2f} {currency}",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="white"
        )
        stats_label.pack(padx=20, pady=10)
    
    def create_filter_bar(self):
        filter_frame = ctk.CTkFrame(self.frame, fg_color=("#F0F0F0", "#1A1A1A"), corner_radius=10)
        filter_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 10))
        filter_frame.grid_columnconfigure(1, weight=1)
        
        filter_label = ctk.CTkLabel(
            filter_frame,
            text="🔍 فلترة حسب العميل:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        filter_label.grid(row=0, column=0, padx=(20, 10), pady=10)
        
        customers = self.db_manager.get_all_customers()
        customer_names = ["جميع العملاء"] + [c['name'] for c in customers]
        
        self.filter_combo = ctk.CTkComboBox(
            filter_frame,
            values=customer_names,
            width=250,
            height=35,
            font=ctk.CTkFont(size=13),
            command=self.apply_customer_filter
        )
        self.filter_combo.set("جميع العملاء")
        self.filter_combo.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        
        clear_filter_btn = ctk.CTkButton(
            filter_frame,
            text="❌ مسح الفلتر",
            width=120,
            height=35,
            font=ctk.CTkFont(size=13),
            fg_color="#95A5A6",
            hover_color="#7F8C8D",
            command=self.clear_filter
        )
        clear_filter_btn.grid(row=0, column=2, padx=10, pady=10)
        
        self.filter_status_label = ctk.CTkLabel(
            filter_frame,
            text="",
            font=ctk.CTkFont(size=12),
            text_color=("#E74C3C", "#FF6B6B")
        )
        self.filter_status_label.grid(row=0, column=3, padx=10, pady=10)
    
    def apply_customer_filter(self, customer_name):
        """تطبيق فلتر العميل"""
        if customer_name == "جميع العملاء":
            self.filter_customer_id = None
            self.filter_status_label.configure(text="")
        else:
            customers = self.db_manager.get_all_customers()
            self.filter_customer_id = None
            for customer in customers:
                if customer['name'] == customer_name:
                    self.filter_customer_id = customer['id']
                    self.filter_status_label.configure(text=f"📌 عرض ديون: {customer_name}")
                    break
        
        self.load_debts()
    
    def clear_filter(self):
        """مسح الفلتر"""
        self.filter_combo.set("جميع العملاء")
        self.filter_customer_id = None
        self.filter_status_label.configure(text="")
        self.load_debts()
    
    def create_action_buttons(self):
        buttons_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        buttons_frame.grid(row=2, column=0, sticky="ew", pady=10, padx=20)
        
        add_btn = ctk.CTkButton(
            buttons_frame,
            text="➕ إضافة دين جديد",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            fg_color="#E74C3C",
            hover_color="#C0392B",
            command=self.add_debt_dialog
        )
        add_btn.pack(side="right", padx=5)
        
        payment_btn = ctk.CTkButton(
            buttons_frame,
            text="💰 تسجيل دفعة",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=self.add_payment_dialog
        )
        payment_btn.pack(side="right", padx=5)
        
        edit_btn = ctk.CTkButton(
            buttons_frame,
            text="✏️ تعديل",
            font=ctk.CTkFont(size=14),
            height=40,
            fg_color="#3B8ED0",
            hover_color="#2874A6",
            command=self.edit_selected_debt_dialog
        )
        edit_btn.pack(side="right", padx=5)
        
        delete_btn = ctk.CTkButton(
            buttons_frame,
            text="🗑️ حذف المحدد",
            font=ctk.CTkFont(size=14),
            height=40,
            fg_color="#95A5A6",
            hover_color="#7F8C8D",
            command=self.delete_selected_debts
        )
        delete_btn.pack(side="right", padx=5)
        
        refresh_btn = ctk.CTkButton(
            buttons_frame,
            text="🔄 تحديث",
            font=ctk.CTkFont(size=14),
            height=40,
            width=100,
            command=self.refresh_table
        )
        refresh_btn.pack(side="left", padx=5)
    
    def create_debts_table(self):
        table_container = ctk.CTkFrame(
            self.frame,
            corner_radius=15,
            border_width=2,
            border_color=("#3B8ED0", "#1F6AA5")
        )
        table_container.grid(row=3, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
        self.scroll_frame = ctk.CTkScrollableFrame(table_container, fg_color="transparent")
        self.scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.load_debts()
    
    def load_debts(self):
        """تحميل قائمة الديون"""
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
        self.checkbox_vars.clear()
        self.selected_debts.clear()
        self.select_all_var.set(False)
        
        self.create_table_header()
        
        if self.filter_customer_id:
            # هنا يتم استدعاء الدالة المحدثة
            self.all_debts_data = self.db_manager.get_customer_debts(self.filter_customer_id)
        else:
            self.all_debts_data = self.db_manager.get_all_debts()
        
        currency = self.config.get("currency", "ر.س")
        
        if self.all_debts_data:
            for debt in self.all_debts_data:
                # التأكد من أن 'customer_name' موجود هنا
                payments = self.db_manager.get_debt_payments(debt['id'])
                paid = sum(p['amount'] for p in payments)
                remaining = debt['amount'] - paid
                
                self.create_debt_row(debt, paid, remaining, currency)
        else:
            no_data_text = "لا توجد ديون لهذا العميل" if self.filter_customer_id else "لا توجد ديون مسجلة"
            no_data = ctk.CTkLabel(
                self.scroll_frame,
                text=no_data_text,
                font=ctk.CTkFont(size=16),
                text_color="gray"
            )
            no_data.pack(pady=50)
    
    def create_table_header(self):
        """إنشاء رأس الجدول"""
        header_frame = ctk.CTkFrame(self.scroll_frame, fg_color=("#E74C3C", "#C0392B"), corner_radius=10)
        header_frame.pack(fill="x", pady=(0, 5))

        headers_config = [
            {"text": "المتبقي", "width": 120, "weight": "bold", "color": "white"},
            {"text": "المدفوع", "width": 120, "weight": "bold", "color": "white"},
            {"text": "المبلغ", "width": 120, "weight": "bold", "color": "white"},
            {"text": "التاريخ", "width": 120, "weight": "bold", "color": "white"},
            {"text": "العميل", "width": 180, "weight": "bold", "color": "white"},
            {"text": "ID", "width": 60, "weight": "bold", "color": "white"},
        ]
        
        self.select_all_checkbox = ctk.CTkCheckBox(
            header_frame,
            text="",
            variable=self.select_all_var,
            command=self.toggle_select_all,
            width=30,
            height=30,
            checkmark_color="white"
        )
        self.select_all_checkbox.pack(side="right", padx=10, pady=5)

        for h_conf in reversed(headers_config):
            label = ctk.CTkLabel(
                header_frame,
                text=h_conf["text"],
                font=ctk.CTkFont(size=14, weight=h_conf["weight"]),
                width=h_conf["width"],
                text_color=h_conf["color"]
            )
            label.pack(side="right", padx=5, pady=12)
    
    def create_debt_row(self, debt, paid, remaining, currency):
        """إنشاء صف دين"""
        bg_color = ("#E8E8E8", "#2B2B2B") 
        
        row_frame = ctk.CTkFrame(
            self.scroll_frame,
            fg_color=bg_color,
            corner_radius=8,
            border_width=1,
            border_color=("#D4D4D4", "#4A4D5A")
        )
        row_frame.pack(fill="x", pady=2)
        
        var = ctk.BooleanVar()
        self.checkbox_vars[debt['id']] = var
        debt_checkbox = ctk.CTkCheckBox(
            row_frame,
            text="",
            variable=var,
            width=30,
            height=30,
            command=lambda d=debt: self.toggle_individual_debt_selection(d)
        )
        debt_checkbox.pack(side="right", padx=10, pady=5)
        
        id_label = ctk.CTkLabel(
            row_frame,
            text=str(debt['id']),
            font=ctk.CTkFont(size=13),
            width=60
        )
        id_label.pack(side="right", padx=5, pady=10)
        
        # الحصول على اسم العميل من قاعدة البيانات مباشرة للتأكد من الدقة
        customer_id = debt['customer_id']
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM customers WHERE id = ?", (customer_id,))
        result = cursor.fetchone()
        conn.close()
        customer_name = result[0] if result else 'عميل محذوف'

        name_label = ctk.CTkLabel(
            row_frame,
            text=customer_name,
            font=ctk.CTkFont(size=13, weight="bold"),
            width=180
        )
        name_label.pack(side="right", padx=5, pady=10)

        date_str = debt['debt_date'].split()[0]
        date_label = ctk.CTkLabel(
            row_frame,
            text=date_str,
            font=ctk.CTkFont(size=12),
            width=120
        )
        date_label.pack(side="right", padx=5, pady=10)

        amount_label = ctk.CTkLabel(
            row_frame,
            text=f"{debt['amount']:,.2f} {currency}",
            font=ctk.CTkFont(size=13, weight="bold"),
            width=120
        )
        amount_label.pack(side="right", padx=5, pady=10)
        
        paid_label = ctk.CTkLabel(
            row_frame,
            text=f"{paid:,.2f} {currency}",
            font=ctk.CTkFont(size=13),
            width=120,
            text_color="#2ECC71"
        )
        paid_label.pack(side="right", padx=5, pady=10)

        remaining_color = "#E74C3C" if remaining > 0 else "#2ECC71"
        remaining_label = ctk.CTkLabel(
            row_frame,
            text=f"{remaining:,.2f} {currency}",
            font=ctk.CTkFont(size=13, weight="bold"),
            width=120,
            text_color=remaining_color
        )
        remaining_label.pack(side="right", padx=5, pady=10)

    # ... (بقية دوال DebtsPage) ...
    
    def toggle_individual_debt_selection(self, debt):
        var = self.checkbox_vars.get(debt['id'])
        
        if var and var.get():
            if debt not in self.selected_debts:
                self.selected_debts.append(debt)
        else:
            if debt in self.selected_debts:
                self.selected_debts.remove(debt)
        
        self._update_select_all_checkbox_state()

    def toggle_select_all(self):
        select_all = self.select_all_var.get()
        self.selected_debts.clear()
        
        for debt_id, var in self.checkbox_vars.items():
            var.set(select_all)
            if select_all:
                debt = next((d for d in self.all_debts_data if d['id'] == debt_id), None)
                if debt and debt not in self.selected_debts:
                    self.selected_debts.append(debt)
    
    def _update_select_all_checkbox_state(self):
        if not self.all_debts_data:
            self.select_all_var.set(False)
            return

        all_selected = all(self.checkbox_vars[d['id']].get() for d in self.all_debts_data if d['id'] in self.checkbox_vars)
        
        if all_selected:
            self.select_all_var.set(True)
        else:
            self.select_all_var.set(False)
    
    def add_debt_dialog(self):
        dialog = DebtDialog(self.frame, self.db_manager, self.config, None, self.refresh_table)
    
    def edit_selected_debt_dialog(self):
        if not self.selected_debts:
            messagebox.showwarning("تحذير", "الرجاء تحديد دين واحد للتعديل")
            return
        if len(self.selected_debts) > 1:
            messagebox.showwarning("تحذير", "يمكن تعديل دين واحد فقط في كل مرة. الرجاء تحديد دين واحد فقط.")
            return
        
        dialog = DebtDialog(self.frame, self.db_manager, self.config, self.selected_debts[0], self.refresh_table)
    
    def delete_selected_debts(self):
        if not self.selected_debts:
            messagebox.showwarning("تحذير", "الرجاء تحديد دين واحد على الأقل للحذف")
            return
        
        debt_ids_to_delete = [debt['id'] for debt in self.selected_debts]
        debt_names_to_delete = [debt['customer_name'] for debt in self.selected_debts]

        confirm = messagebox.askyesno(
            "تأكيد الحذف",
            f"هل أنت متأكد من حذف {len(debt_ids_to_delete)} ديون المحددة؟\n"
            f"العملاء المتأثرون: {', '.join(set(debt_names_to_delete))}\n"
            "سيتم حذف جميع المدفوعات المرتبطة بكل دين!"
        )
        
        if confirm:
            try:
                for debt_id in debt_ids_to_delete:
                    self.db_manager.delete_debt(debt_id)
                
                messagebox.showinfo("نجح", f"تم حذف {len(debt_ids_to_delete)} ديون بنجاح")
                self.selected_debts.clear()
                self.refresh_table()
            except Exception as e:
                messagebox.showerror("خطأ", f"فشل حذف الديون: {str(e)}")
    
    def add_payment_dialog(self):
        if not self.selected_debts:
            messagebox.showwarning("تحذير", "الرجاء تحديد دين واحد لتسجيل دفعة له")
            return
        if len(self.selected_debts) > 1:
            messagebox.showwarning("تحذير", "يمكن تسجيل دفعة لدين واحد فقط في كل مرة. الرجاء تحديد دين واحد فقط.")
            return
        
        dialog = PaymentDialog(self.frame, self.db_manager, self.config, self.selected_debts[0], self.refresh_table)
    
    def refresh_table(self):
        self.load_debts()
        for widget in self.frame.grid_slaves(row=0):
            if isinstance(widget, ctk.CTkFrame):
                widget.destroy()
        self.create_header()
    
    def show(self):
        self.refresh_table()
        self.frame.grid(row=0, column=0, sticky="nsew")
    
    def hide(self):
        self.frame.grid_forget()


# ----------------------------------------------------------------------------------
# (بقية فئات النوافذ المنبثقة كما هي)
# ----------------------------------------------------------------------------------

class CenteredDialog(ctk.CTkToplevel):
    """��ئة أساسية للنوافذ المنبثقة بحجم متوسط في المنتصف"""
    def __init__(self, parent, title="Dialog", width=600, height=500):
        super().__init__(parent)
        self.title(title)
        
        self.dialog_width = width
        self.dialog_height = height
        
        self.update_idletasks()
        
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        x = (screen_width - self.dialog_width) // 2
        y = (screen_height - self.dialog_height) // 2
        
        self.geometry(f"{self.dialog_width}x{self.dialog_height}+{x}+{y}")
        
        self.resizable(False, False)
        
        self.transient(parent)
        self.grab_set()
        self.focus_set()
        self.lift()
        self.attributes('-topmost', True)
        self.after(100, lambda: self.attributes('-topmost', False))


class CustomDateEntry(ctk.CTkFrame):
    """ويدجت مخصص لإدخال التاريخ مع التقويم"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.configure(fg_color="transparent")
        
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.entry = ctk.CTkEntry(
            self,
            textvariable=self.date_var,
            height=40,
            font=ctk.CTkFont(size=14),
            state="readonly"
        )
        self.entry.pack(side="left", fill="x", expand=True)
        
        self.calendar_btn = ctk.CTkButton(
            self,
            text="📅",
            width=40,
            height=40,
            font=ctk.CTkFont(size=18),
            command=self.show_calendar
        )
        self.calendar_btn.pack(side="right", padx=(5, 0))
        
    def show_calendar(self):
        """عرض نافذة التقويم"""
        calendar_window = tk.Toplevel(self)
        calendar_window.title("اختر التاريخ")
        calendar_window.grab_set()
        
        x = self.winfo_rootx() + 50
        y = self.winfo_rooty() + 50
        calendar_window.geometry(f"+{x}+{y}")
        
        # التأكد من استخدام التاريخ الصحيح للبدء
        try:
            current_date = datetime.strptime(self.date_var.get(), "%Y-%m-%d")
        except ValueError:
             current_date = datetime.now()

        cal = DateEntry(
            calendar_window,
            width=12,
            background='darkblue',
            foreground='white',
            borderwidth=2,
            year=current_date.year,
            month=current_date.month,
            day=current_date.day,
            locale='ar_SA',
            selectmode='day',
            date_pattern='y-mm-dd'
        )
        cal.pack(padx=20, pady=20)
        
        buttons_frame = tk.Frame(calendar_window)
        buttons_frame.pack(pady=10)
        
        ok_btn = tk.Button(
            buttons_frame,
            text="موافق",
            command=lambda: self.select_date(cal.get_date(), calendar_window)
        )
        ok_btn.pack(side="left", padx=5)
        
        cancel_btn = tk.Button(
            buttons_frame,
            text="إلغاء",
            command=calendar_window.destroy
        )
        cancel_btn.pack(side="right", padx=5)
        
    def select_date(self, date, window):
        """تحديد التاريخ وإغلاق النافذة"""
        self.date_var.set(str(date))
        window.destroy()
    
    def get(self):
        """الحصول على التاريخ المحدد"""
        return self.date_var.get()
    
    def set(self, date_string):
        """تعيين التاريخ"""
        self.date_var.set(date_string)


class DebtDialog(CenteredDialog):
    def __init__(self, parent, db_manager, config, debt, callback):
        self.db_manager = db_manager
        self.config = config
        self.debt = debt
        self.callback = callback
        
        title = "تعديل دين" if debt else "إضافة دين جديد"
        super().__init__(parent, title, width=550, height=650)
        
        self.build_ui()

    def build_ui(self):
        main_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_text = "✏️ تعديل دين" if self.debt else "➕ إضافة دين جديد"
        title = ctk.CTkLabel(
            main_frame,
            text=title_text,
            font=ctk.CTkFont(size=22, weight="bold")
        )
        title.pack(pady=(0, 20))
        
        form_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, pady=10)
        
        ctk.CTkLabel(form_frame, text="العميل *", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        customers = self.db_manager.get_all_customers()
        customer_names = [c['name'] for c in customers]
        
        self.customer_combo = ctk.CTkComboBox(
            form_frame,
            values=customer_names,
            height=40,
            font=ctk.CTkFont(size=14),
            state="readonly" if self.debt else "normal"
        )
        self.customer_combo.pack(fill="x", pady=(0, 15))
        
        if self.debt:
            conn = self.db_manager.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM customers WHERE id=?", (self.debt['customer_id'],))
            customer_name = cursor.fetchone()['name']
            conn.close()
            self.customer_combo.set(customer_name)
        
        ctk.CTkLabel(form_frame, text=f"المبلغ ({self.config.get('currency', 'ر.س')}) *", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        self.amount_entry = ctk.CTkEntry(form_frame, height=40, font=ctk.CTkFont(size=14), placeholder_text="0.00")
        self.amount_entry.pack(fill="x", pady=(0, 15))
        
        if self.debt:
            self.amount_entry.insert(0, str(self.debt['amount']))
        
        ctk.CTkLabel(form_frame, text="تاريخ الدين *", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        self.date_entry = CustomDateEntry(form_frame)
        self.date_entry.pack(fill="x", pady=(0, 15))
        
        if self.debt:
            self.date_entry.set(self.debt['debt_date'].split()[0])
        
        ctk.CTkLabel(form_frame, text="الوصف", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        self.description_entry = ctk.CTkTextbox(form_frame, height=80, font=ctk.CTkFont(size=14))
        self.description_entry.pack(fill="x", pady=(0, 20))
        
        if self.debt and self.debt['description']:
            self.description_entry.insert("1.0", self.debt['description'])
        
        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(fill="x", side="bottom", padx=20, pady=20)
        
        save_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 حفظ",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=45,
            fg_color="#E74C3C",
            hover_color="#C0392B",
            command=self.save_debt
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
    
    def save_debt(self):
        customer_name = self.customer_combo.get().strip()
        amount_str = self.amount_entry.get().strip()
        date_str = self.date_entry.get()
        description = self.description_entry.get("1.0", "end-1c").strip()
        
        if not customer_name:
            messagebox.showwarning("تحذير", "الرجاء اختيار العميل")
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
        
        customers = self.db_manager.get_all_customers()
        customer_id = None
        for c in customers:
            if c['name'] == customer_name:
                customer_id = c['id']
                break
        
        if not customer_id:
            messagebox.showerror("خطأ", "العميل غير موجود")
            return
        
        try:
            if self.debt:
                self.db_manager.update_debt(
                    self.debt['id'],
                    amount, description, date_str
                )
                messagebox.showinfo("نجح", "تم تعديل الدين بنجاح")
            else:
                self.db_manager.add_debt(
                    customer_id, amount, description, date_str
                )
                messagebox.showinfo("نجح", "تم إضافة الدين بنجاح")
            
            self.callback()
            self.destroy()
            
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل حفظ البيانات: {str(e)}")


class PaymentDialog(CenteredDialog):
    def __init__(self, parent, db_manager, config, debt, callback):
        self.db_manager = db_manager
        self.config = config
        self.debt = debt
        self.callback = callback
        
        super().__init__(parent, "تسجيل دفعة", width=550, height=600)
        
        self.build_ui()

    def build_ui(self):
        main_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        title = ctk.CTkLabel(main_frame, text="💰 تسجيل دفعة", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(pady=(0, 20))
        
        info_frame = ctk.CTkFrame(main_frame, fg_color=("#3B8ED0", "#1F6AA5"), corner_radius=10)
        info_frame.pack(fill="x", pady=(0, 20))
        
        currency = self.config.get("currency", "ر.س")
        
        payments = self.db_manager.get_debt_payments(self.debt['id'])
        paid = sum(p['amount'] for p in payments)
        remaining = self.debt['amount'] - paid
        
        customer_name = self.debt['customer_name'] if self.debt['customer_name'] is not None else 'عميل محذوف'
        info_text = f"""
        العميل: {customer_name}
        المبلغ الإجمالي: {self.debt['amount']:,.2f} {currency}
        المدفوع: {paid:,.2f} {currency}
        المتبقي: {remaining:,.2f} {currency}
        """
        
        info_label = ctk.CTkLabel(info_frame, text=info_text.strip(), font=ctk.CTkFont(size=14), text_color="white", justify="right")
        info_label.pack(padx=20, pady=15)
        
        form_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, pady=10)
        
        ctk.CTkLabel(form_frame, text=f"المبلغ المدفوع ({currency}) *", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        self.amount_entry = ctk.CTkEntry(form_frame, height=40, font=ctk.CTkFont(size=14), placeholder_text="0.00")
        self.amount_entry.pack(fill="x", pady=(0, 15))
        self.amount_entry.insert(0, str(remaining))
        
        ctk.CTkLabel(form_frame, text="تاريخ الدفع *", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        self.date_entry = CustomDateEntry(form_frame)
        self.date_entry.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(form_frame, text="ملاحظات", font=ctk.CTkFont(size=14, weight="bold"), anchor="e").pack(fill="x", pady=(10, 5))
        
        self.notes_entry = ctk.CTkTextbox(form_frame, height=60, font=ctk.CTkFont(size=14))
        self.notes_entry.pack(fill="x", pady=(0, 20))
        
        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(fill="x", side="bottom", padx=20, pady=20)
        
        save_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 تسجيل الدفعة",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=45,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=self.save_payment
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
    
    def save_payment(self):
        amount_str = self.amount_entry.get().strip()
        date_str = self.date_entry.get()
        notes = self.notes_entry.get("1.0", "end-1c").strip()
        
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
        
        payments = self.db_manager.get_debt_payments(self.debt['id'])
        paid = sum(p['amount'] for p in payments)
        remaining = self.debt['amount'] - paid
        
        if amount > remaining:
            confirm = messagebox.askyesno(
                "تحذير",
                f"المبلغ المدخل ({amount:,.2f}) أكبر من المتبقي ({remaining:,.2f})\n"
                "هل تريد المتابعة؟"
            )
            if not confirm:
                return
        
        try:
            self.db_manager.add_payment(
                self.debt['id'],
                self.debt['customer_id'],
                amount,
                date_str,
                notes
            )
            messagebox.showinfo("نجح", "تم تسجيل الدفعة بنجاح")
            
            self.callback()
            self.destroy()
            
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل تسجيل الدفعة: {str(e)}")


# مثال لكيفية استخدام هذه الصفحة
if __name__ == "__main__":
    class App(ctk.CTk):
        def __init__(self):
            super().__init__()
            self.title("نظام إدارة الديون")
            self.geometry("1100x750")
            ctk.set_appearance_mode("light")
            ctk.set_default_color_theme("blue")

            self.grid_rowconfigure(0, weight=1)
            self.grid_columnconfigure(0, weight=1)

            self.db_manager = DBManager()
            self.config = AppConfig()

            self.debts_page = DebtsPage(self, self.db_manager, self.config)
            self.debts_page.show()

    app = App()
    app.mainloop()