"""
نظام إدارة الديون الاحترافي - Debt Manager System
تطبيق سطح مكتب لإدارة ديون العملاء والمدفوعات
الإصدار المحسن مع دعم RTL ونظام التفعيل
"""

import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import json
import os
from datetime import datetime
import hashlib

# استيراد الصفحات
from pages.dashboard import DashboardPage
from pages.customers import CustomersPage
from pages.debts import DebtsPage
from pages.transactions import TransactionsPage
from pages.reports import ReportsPage
from pages.settings import SettingsPage
from database.db_manager import DatabaseManager
from license_manager import LicenseManager

# إعدادات CustomTkinter - الوضع الفاتح افتراضياً
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class DebtManagerApp(ctk.CTk):
    """الفئة الرئيسية للتطبيق"""
    
    def __init__(self):
        super().__init__()
        
        # التحقق من الترخيص أولاً
        # check_license() تم استبدال هذا الدالة من اجل ادخل على النظام من دون تفعيل 
        self.license_manager = LicenseManager()
        if self.check_license():
            self.destroy()
            return                                                                                                                                                                                                              
        
        # إعدادات النافذة الرئيسية
        self.title("نظام إدارة الديون - Debt Manager")
        self.geometry("1400x800")
        self.minsize(1200, 700)
        
        # تحميل الإعدادات
        self.load_config()                                           
        
        # إنشاء قاعدة البيانات
        self.db_manager = DatabaseManager()      
        
        # تخزين الصفحات
        self.pages = {}
        self.current_page = None
        
        # بناء الواجهة
        self.build_ui()
        
        # عرض الصفحة الرئيسية
        self.show_page("dashboard")
        
        # معالجة إغلاق النافذة
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def check_license(self):
        """التحقق من صلاحية الترخيص"""
        if not self.license_manager.is_licensed():
            # عرض نافذة التفعيل
            activation_window = ActivationWindow(self, self.license_manager)
            self.wait_window(activation_window)
            
            # التحقق مرة أخرى بعد إغلاق نافذة التفعيل
            if not self.license_manager.is_licensed():
                messagebox.showerror(
                    "خطأ في التفعيل",
                    "لم يتم تفعيل البرنامج. سيتم إغلاق التطبيق."
                )
                return False
        
        return True
    
    def load_config(self):
        """تحميل إعدادات التطبيق"""
        config_file = "config.json"
        default_config = {
            "store_name": "متجري",
            "currency": "ريال",  # العملة الافتراضية الريال اليمني
            "theme": "light",  # الوضع الفاتح افتراضياً
            "auto_backup": True,
            "password_enabled": False,
            "password_hash": ""
        }
        
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
                # التأكد من وجود العملة الافتراضية
                if "currency" not in self.config:
                    self.config["currency"] = "ريال"
        else:
            self.config = default_config
            self.save_config()
    
    def save_config(self):
        """حفظ إعدادات التطبيق"""
        with open("config.json", 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=4)
    
    def build_ui(self):
        """بناء واجهة المستخدم"""
        # إنشاء الحاويات الرئيسية - RTL
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # منطقة المحتوى (يسار)
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)
        
        # القائمة الجانبية (يمين)
        self.create_sidebar()
        
        # إنشاء الصفحات
        self.create_pages()
    
    def create_sidebar(self):
        """إنشاء القائمة الجانبية - على اليمين"""
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        self.sidebar.grid_rowconfigure(8, weight=1)
        
        # شعار التطبيق
        self.logo_label = ctk.CTkLabel(
            self.sidebar,
            text="💰 نظام إدارة الديون",
            font=ctk.CTkFont(size=20, weight="bold", family="Arial")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 30))
        
        # اسم المتجر
        store_label = ctk.CTkLabel(
            self.sidebar,
            text=self.config.get("store_name", "متجري"),
            font=ctk.CTkFont(size=14)
        )
        store_label.grid(row=1, column=0, padx=20, pady=(0, 20))
        
        # أزرار القائمة
        self.menu_buttons = {}
        
        menu_items = [
            ("📊 الرئيسية", "dashboard", "📊"),
            ("👥 العملاء", "customers", "👥"),
            ("💳 الديون", "debts", "💳"),
            ("💰 المعاملات المالية", "transactions", "💰"),
            ("📈 التقارير", "reports", "📈"),
            ("⚙️ الإعدادات", "settings", "⚙️")
        ]
        
        for i, (text, page_name, icon) in enumerate(menu_items):
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                font=ctk.CTkFont(size=14),
                height=45,
                corner_radius=10,
                command=lambda p=page_name: self.show_page(p),
                anchor="center",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("#3B8ED0", "#1F6AA5")
            )
            btn.grid(row=i+2, column=0, padx=15, pady=5, sticky="ew")
            self.menu_buttons[page_name] = btn
        
        # معلومات الترخيص
        license_info = self.license_manager.get_license_info()
        license_text = f"مفعل: {license_info['type']}\n"
        if license_info['type'] == 'TRIAL':
            license_text += f"باقي: {license_info['days_left']} يوم"
        else:
            license_text += "ترخيص دائم"
        
        license_label = ctk.CTkLabel(
            self.sidebar,
            text=license_text,
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        license_label.grid(row=8, column=0, padx=20, pady=10)
        
        # معلومات النسخة
        version_label = ctk.CTkLabel(
            self.sidebar,
            text="الإصدار 2.0.0\n© 2025 جميع الحقوق محفوظة",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        version_label.grid(row=9, column=0, padx=20, pady=20)
    
    def create_pages(self):
        """إنشاء جميع صفحات التطبيق"""
        self.pages["dashboard"] = DashboardPage(self.content_frame, self.db_manager, self.config)
        self.pages["customers"] = CustomersPage(self.content_frame, self.db_manager, self.config)
        self.pages["debts"] = DebtsPage(self.content_frame, self.db_manager, self.config)
        self.pages["transactions"] = TransactionsPage(self.content_frame, self.db_manager, self.config)
        self.pages["reports"] = ReportsPage(self.content_frame, self.db_manager, self.config)
        self.pages["settings"] = SettingsPage(self.content_frame, self.db_manager, self.config, self.update_config)
    
    def show_page(self, page_name):
        """عرض صفحة معينة"""
        # إخفاء الصفحة الحالية
        if self.current_page:
            self.pages[self.current_page].hide()
        
        # عرض الصفحة الجديدة
        self.pages[page_name].show()
        self.current_page = page_name
        
        # تحديث أزرار القائمة
        for name, btn in self.menu_buttons.items():
            if name == page_name:
                btn.configure(fg_color=("#3B8ED0", "#1F6AA5"))
            else:
                btn.configure(fg_color="transparent")
    
    def update_config(self, new_config):
        """تحديث الإعدادات"""
        self.config.update(new_config)
        self.save_config()
        
        # تحديث عرض اسم المتجر
        if "store_name" in new_config:
            store_label = self.sidebar.grid_slaves(row=1, column=0)[0]
            store_label.configure(text=new_config["store_name"])
        
        # تحديث المظهر
        if "theme" in new_config:
            ctk.set_appearance_mode(new_config["theme"])
    
    def on_closing(self):
        """معالجة إغلاق التطبيق"""
        if self.config.get("auto_backup", True):
            self.db_manager.create_backup()
        
        self.destroy()

class ActivationWindow(ctk.CTkToplevel):
    """نافذة تفعيل النظام"""
    
    def __init__(self, parent, license_manager):
        super().__init__(parent)
        
        self.license_manager = license_manager
        
        # إعدادات النافذة
        self.title("تفعيل النظام")
        self.geometry("600x500")
        self.minsize(500, 400)
        self.resizable(True, True)
        
        # جعل النافذة في المنتصف
        self.transient(parent)
        self.grab_set()
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة التفعيل - محسنة مع دعم RTL"""
        # إطار رئيسي مع خلفية جميلة
        main_container = ctk.CTkFrame(self, fg_color="#f8f9fa", corner_radius=0)
        main_container.pack(fill="both", expand=True)
        
        # إطار المحتوى المركزي
        content_frame = ctk.CTkFrame(
            main_container,
            fg_color="white",
            corner_radius=15,
            border_width=2,
            border_color="#e0e0e0"
        )
        content_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.9)
        
        # العنوان الرئيسي مع أيقونة
        title_frame = ctk.CTkFrame(content_frame, fg_color="#3498db", corner_radius=10)
        title_frame.pack(fill="x", padx=20, pady=(20, 10))
        
        title = ctk.CTkLabel(
            title_frame,
            text="🔐 تفعيل نظام إدارة الديون",
            font=ctk.CTkFont(size=26, weight="bold", family="Arial"),
            text_color="white"
        )
        title.pack(pady=15)
        
        # رسالة ترحيبية
        welcome_label = ctk.CTkLabel(
            content_frame,
            text="مرحباً بك في نظام إدارة الديون الاحترافي",
            font=ctk.CTkFont(size=14, family="Arial"),
            text_color="#555"
        )
        welcome_label.pack(pady=(10, 5))
        
        message = ctk.CTkLabel(
            content_frame,
            text="الرجاء إدخال مفتاح التفعيل للمتابعة واستخدام النظام",
            font=ctk.CTkFont(size=12, family="Arial"),
            text_color="#777"
        )
        message.pack(pady=(0, 15))
        
        # قسم الرقم التسلسلي
        serial_container = ctk.CTkFrame(
            content_frame,
            fg_color="#ecf0f1",
            corner_radius=10
        )
        serial_container.pack(fill="x", padx=30, pady=10)
        
        serial_label = ctk.CTkLabel(
            serial_container,
            text="📟 الرقم التسلسلي لهذا الجهاز:",
            font=ctk.CTkFont(size=13, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        serial_label.pack(anchor="e", padx=15, pady=(12, 5))
        
        hardware_id = self.license_manager.get_hardware_id()
        
        serial_display_frame = ctk.CTkFrame(serial_container, fg_color="transparent")
        serial_display_frame.pack(fill="x", padx=15, pady=(0, 12))
        
        # زر النسخ على اليسار
        copy_serial_btn = ctk.CTkButton(
            serial_display_frame,
            text="📋 نسخ",
            width=90,
            height=35,
            font=ctk.CTkFont(size=12, weight="bold", family="Arial"),
            fg_color="#3498db",
            hover_color="#2980b9",
            corner_radius=8,
            command=lambda: self.copy_to_clipboard(hardware_id)
        )
        copy_serial_btn.pack(side="left", padx=(0, 8))
        
        # حقل الرقم التسلسلي على اليمين
        self.serial_entry = ctk.CTkEntry(
            serial_display_frame,
            font=ctk.CTkFont(size=11, family="Courier New"),
            height=35,
            state="readonly",
            justify="center",
            fg_color="white",
            border_width=2,
            border_color="#bdc3c7"
        )
        self.serial_entry.pack(side="right", fill="x", expand=True)
        self.serial_entry.configure(state="normal")
        self.serial_entry.insert(0, hardware_id)
        self.serial_entry.configure(state="readonly")
        
        # تعليمات
        instruction = ctk.CTkLabel(
            content_frame,
            text="💡 قم بنسخ الرقم التسلسلي وإرساله للحصول على مفتاح التفعيل الخاص بك",
            font=ctk.CTkFont(size=11, family="Arial"),
            text_color="#95a5a6",
            wraplength=480
        )
        instruction.pack(pady=(5, 15))
        
        # قسم مفتاح التفعيل
        license_container = ctk.CTkFrame(
            content_frame,
            fg_color="#ecf0f1",
            corner_radius=10
        )
        license_container.pack(fill="x", padx=30, pady=10)
        
        license_label = ctk.CTkLabel(
            license_container,
            text="🔑 مفتاح التفعيل:",
            font=ctk.CTkFont(size=13, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        license_label.pack(anchor="e", padx=15, pady=(12, 5))
        
        self.license_entry = ctk.CTkTextbox(
            license_container,
            height=90,
            font=ctk.CTkFont(size=10, family="Courier New"),
            fg_color="white",
            border_width=2,
            border_color="#bdc3c7",
            wrap="word"
        )
        self.license_entry.pack(fill="x", padx=15, pady=(0, 12))
        self.license_entry.focus()

        # تمكين اللصق في الحقل
        self.license_entry.bind('<Control-v>', lambda e: self.paste_text())
        self.license_entry.bind('<Button-3>', lambda e: self.show_context_menu())

        # تمكين التحديد والنسخ العادي
        self.license_entry.bind('<Control-a>', lambda e: self.select_all_text())
        self.license_entry.bind('<Control-c>', lambda e: self.copy_selected_text())
        self.license_entry.bind('<Control-x>', lambda e: self.cut_selected_text())
        
        hint_label = ctk.CTkLabel(
            content_frame,
            text="✏️ الصق مفتاح التفعيل في المربع أعلاه",
            font=ctk.CTkFont(size=10, family="Arial"),
            text_color="#95a5a6"
        )
        hint_label.pack(pady=(5, 20))
        
        # أزرار التحكم
        buttons_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=40, pady=(10, 25))

        # زر الإلغاء على اليسار
        exit_btn = ctk.CTkButton(
            buttons_frame,
            text="❌ إلغاء",
            font=ctk.CTkFont(size=14, weight="bold", family="Arial"),
            height=45,
            width=150,
            fg_color="#e74c3c",
            hover_color="#c0392b",
            corner_radius=10,
            command=self.cancel
        )
        exit_btn.pack(side="left", padx=5)

        # زر التفعيل على اليمين
        self.activate_btn = ctk.CTkButton(
            buttons_frame,
            text="✅ تفعيل النظام",
            font=ctk.CTkFont(size=14, weight="bold", family="Arial"),
            height=45,
            fg_color="#27ae60",
            hover_color="#229954",
            corner_radius=10,
            command=self.activate
        )
        self.activate_btn.pack(side="right", padx=5)

        # زر إعادة المحاولة في المنتصف (إذا كان التفعيل فشل)
        self.retry_btn = ctk.CTkButton(
            buttons_frame,
            text="🔄 إعادة المحاولة",
            font=ctk.CTkFont(size=14, weight="bold", family="Arial"),
            height=45,
            fg_color="#f39c12",
            hover_color="#e67e22",
            corner_radius=10,
            command=self.retry_activation
        )
        self.retry_btn.pack(side="left", expand=True, padx=5)
        self.retry_btn.pack_forget()  # إخفاءه افتراضياً
        
        # معلومات إضافية في الأسفل
        info_label = ctk.CTkLabel(
            content_frame,
            text="للحصول على الدعم الفني أو مفتاح التفعيل، يرجى التواصل مع المطور",
            font=ctk.CTkFont(size=9, family="Arial"),
            text_color="#bdc3c7"
        )
        info_label.pack(side="bottom", pady=10)
    
    def copy_to_clipboard(self, text):
        """نسخ النص إلى الحافظة"""
        self.clipboard_clear()
        self.clipboard_append(text)
        messagebox.showinfo("تم النسخ", "تم نسخ الرقم التسلسلي إلى الحافظة")
    
    def activate(self):
        """تفعيل النظام"""
        license_key = self.license_entry.get("1.0", "end-1c").strip()

        if not license_key:
            messagebox.showwarning("تحذير", "الرجاء إدخال مفتاح التفعيل")
            return

        # تعطيل زر التفعيل أثناء المعالجة
        self.activate_btn.configure(state="disabled", text="جاري التفعيل...")

        # محاولة التفعيل
        success, message = self.license_manager.activate(license_key)

        if success:
            messagebox.showinfo("نجح", message)
            self.destroy()
        else:
            messagebox.showerror("خطأ", message)
            # إعادة تفعيل الزر وإظهار زر إعادة المحاولة
            self.activate_btn.configure(state="normal", text="✅ تفعيل النظام")
            self.retry_btn.pack(side="left", expand=True, padx=5)
    
    def cancel(self):
        """إلغاء وإغلاق"""
        self.destroy()

    def retry_activation(self):
        """إعادة محاولة التفعيل"""
        # إخفاء زر إعادة المحاولة وإعادة عرض زر التفعيل
        self.retry_btn.pack_forget()
        self.activate_btn.configure(state="normal", text="✅ تفعيل النظام")
        # مسح حقل مفتاح التفعيل لإعادة الإدخال
        self.license_entry.delete("1.0", "end")
        self.license_entry.focus()

    def paste_text(self):
        """لصق النص من الحافظة"""
        try:
            text = self.clipboard_get()
            self.license_entry.insert("insert", text)
        except:
            pass

    def select_all_text(self):
        """تحديد كل النص"""
        try:
            self.license_entry.tag_add("sel", "1.0", "end")
        except:
            pass

    def show_context_menu(self):
        """عرض قائمة السياق للنص"""
        try:
            menu = tk.Menu(self, tearoff=0)
            menu.add_command(label="لصق", command=self.paste_text)
            menu.add_command(label="نسخ", command=lambda: self.copy_selected_text())
            menu.add_command(label="قص", command=lambda: self.cut_selected_text())
            menu.add_separator()
            menu.add_command(label="مسح الكل", command=lambda: self.license_entry.delete("1.0", "end"))
            menu.post(self.winfo_pointerx(), self.winfo_pointery())
        except:
            pass

    def copy_selected_text(self):
        """نسخ النص المحدد"""
        try:
            selected_text = self.license_entry.get("sel.first", "sel.last")
            self.clipboard_clear()
            self.clipboard_append(selected_text)
        except:
            pass

    def cut_selected_text(self):
        """قص النص المحدد"""
        try:
            selected_text = self.license_entry.get("sel.first", "sel.last")
            self.clipboard_clear()
            self.clipboard_append(selected_text)
            self.license_entry.delete("sel.first", "sel.last")
        except:
            pass

class LoginWindow(ctk.CTkToplevel):
    """نافذة تسجيل الدخول"""
    
    def __init__(self, parent, callback):
        super().__init__(parent)
        
        self.callback = callback
        
        # إعدادات النافذة
        self.title("تسجيل الدخول")
        self.geometry("400x300")
        self.resizable(False, False)
        
        # جعل النافذة في المنتصف
        self.transient(parent)
        self.grab_set()
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة تسجيل الدخول"""
        # العنوان
        title = ctk.CTkLabel(
            self,
            text="🔐 تسجيل الدخول",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=(40, 30))
        
        # حقل كلمة المرور
        self.password_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="أدخل كلمة المرور",
            show="*",
            font=ctk.CTkFont(size=14)
        )
        self.password_entry.pack(pady=10)
        self.password_entry.focus()
        
        # ربط مفتاح Enter
        self.password_entry.bind("<Return>", lambda e: self.login())
        
        # زر تسجيل الدخول
        login_btn = ctk.CTkButton(
            self,
            text="دخول",
            width=300,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.login
        )
        login_btn.pack(pady=20)
    
    def login(self):
        """التحقق من كلمة المرور وتسجيل الدخول"""
        password = self.password_entry.get()
        
        if password:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            
            # تحميل الإعدادات للتحقق من كلمة المرور
            with open("config.json", 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            if config.get("password_hash") == password_hash:
                self.destroy()
                self.callback()
            else:
                messagebox.showerror("خطأ", "كلمة المرور غير صحيحة!")
                self.password_entry.delete(0, 'end')
        else:
            messagebox.showwarning("تحذير", "الرجاء إدخال كلمة المرور!")

def main():
    """نقطة البداية للتطبيق"""
    # تحميل الإعدادات
    config_file = "config.json"
    if os.path.exists(config_file):
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
    else:
        config = {"password_enabled": False}
    
    # التحقق من كلمة المرور إذا كانت مفعلة
    if config.get("password_enabled", False):
        root = ctk.CTk()
        root.withdraw()
        
        def start_app():
            root.deiconify()
            app = DebtManagerApp()
            if app.winfo_exists():  # التأكد من عدم إغلاق النافذة بسبب فشل التفعيل
                root.destroy()
                app.mainloop()
            else:
                root.destroy()
        
        login_window = LoginWindow(root, start_app)
        root.mainloop()
    else:
        app = DebtManagerApp()
        app.mainloop()

if __name__ == "__main__":
    main()
