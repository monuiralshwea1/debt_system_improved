"""
صفحة الإعدادات - Settings Page
"""

import customtkinter as ctk
from tkinter import messagebox, filedialog
import hashlib
import os
from PIL import Image

class SettingsPage:
    """صفحة الإعدادات"""
    
    def __init__(self, parent, db_manager, config, update_callback):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        self.update_callback = update_callback
        
        # إنشاء الإطار الرئيسي
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة صفحة الإعدادات"""
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(1, weight=1)
        
        # العنوان
        self.create_header()
        
        # محتوى الإعدادات
        self.create_settings_content()
    
    def create_header(self):
        """إنشاء العنوان"""
        header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        
        # العنوان
        title = ctk.CTkLabel(
            header_frame,
            text="⚙️ الإعدادات",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(side="right", padx=20)
    
    def create_settings_content(self):
        """إنشاء محتوى الإعدادات"""
        content_frame = ctk.CTkScrollableFrame(self.frame, corner_radius=15)
        content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
        content_frame.grid_columnconfigure(0, weight=1)
        
        # إعدادات المتجر
        self.create_store_settings(content_frame)
        
        # إعدادات العرض
        self.create_display_settings(content_frame)
        
        # إعدادات الأمان
        self.create_security_settings(content_frame)
        
        # إعدادات النسخ الاحتياطي
        self.create_backup_settings(content_frame)
        
        # زر الحفظ
        self.create_save_button(content_frame)
    
    def create_store_settings(self, parent):
        """إنشاء إعدادات المتجر"""
        self.section_frame = ctk.CTkFrame(parent, corner_radius=10)
        self.section_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        # عنوان القسم
        title = ctk.CTkLabel(
            self.section_frame,
            text="🏪 إعدادات المتجر",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e"
        )
        title.pack(fill="x", padx=20, pady=(15, 10))

        # اسم المتجر
        ctk.CTkLabel(
            self.section_frame,
            text="اسم المتجر",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", padx=20, pady=(10, 5))

        self.store_name_entry = ctk.CTkEntry(
            self.section_frame,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.store_name_entry.pack(fill="x", padx=20, pady=(0, 15))
        self.store_name_entry.insert(0, self.config.get("store_name", "متجري"))

        # العملة
        ctk.CTkLabel(
            self.section_frame,
            text="العملة",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", padx=20, pady=(10, 5))

        currencies = ["ر.س", "د.إ", "د.ك", "د.ب", "ج.م", "د.ل", "$", "€"]

        self.currency_combo = ctk.CTkComboBox(
            self.section_frame,
            values=currencies,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.currency_combo.pack(fill="x", padx=20, pady=(0, 15))
        self.currency_combo.set(self.config.get("currency", "ر.س"))

        # عرض الشعار الحالي إذا كان موجوداً
        logo_path = "assets/logo.png"
        if os.path.exists(logo_path):
            self.display_logo(logo_path)

        # زر رفع الشعار
        logo_btn = ctk.CTkButton(
            self.section_frame,
            text="📷 رفع شعار المتجر",
            font=ctk.CTkFont(size=14),
            height=40,
            command=self.upload_logo
        )
        logo_btn.pack(fill="x", padx=20, pady=(10, 20))
    
    def create_display_settings(self, parent):
        """إنشاء إعدادات العرض"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        
        # عنوان القسم
        title = ctk.CTkLabel(
            section_frame,
            text="🎨 إعدادات العرض",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e"
        )
        title.pack(fill="x", padx=20, pady=(15, 10))
        
        # المظهر
        ctk.CTkLabel(
            section_frame,
            text="المظهر",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        themes = ["Dark", "Light", "System"]
        theme_names = ["داكن", "فاتح", "النظام"]
        
        self.theme_combo = ctk.CTkComboBox(
            section_frame,
            values=theme_names,
            height=40,
            font=ctk.CTkFont(size=14),
            command=self.change_theme
        )
        self.theme_combo.pack(fill="x", padx=20, pady=(0, 20))
        
        current_theme = self.config.get("theme", "dark")
        theme_index = 0
        if current_theme.lower() == "light":
            theme_index = 1
        elif current_theme.lower() == "system":
            theme_index = 2
        
        self.theme_combo.set(theme_names[theme_index])
    
    def create_security_settings(self, parent):
        """إنشاء إعدادات الأمان"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        
        # عنوان القسم
        title = ctk.CTkLabel(
            section_frame,
            text="🔐 إعدادات الأمان",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e"
        )
        title.pack(fill="x", padx=20, pady=(15, 10))
        
        # تفعيل كلمة المرور
        self.password_enabled_var = ctk.BooleanVar(
            value=self.config.get("password_enabled", False)
        )
        
        password_check = ctk.CTkCheckBox(
            section_frame,
            text="تفعيل كلمة المرور عند بدء التشغيل",
            font=ctk.CTkFont(size=14),
            variable=self.password_enabled_var,
            command=self.toggle_password_fields
        )
        password_check.pack(fill="x", padx=20, pady=(10, 15))
        
        # كلمة المرور
        self.password_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        self.password_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(
            self.password_frame,
            text="كلمة المرور الجديدة",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(0, 5))
        
        self.new_password_entry = ctk.CTkEntry(
            self.password_frame,
            height=40,
            font=ctk.CTkFont(size=14),
            show="*"
        )
        self.new_password_entry.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(
            self.password_frame,
            text="تأكيد كلمة المرور",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="e"
        ).pack(fill="x", pady=(0, 5))
        
        self.confirm_password_entry = ctk.CTkEntry(
            self.password_frame,
            height=40,
            font=ctk.CTkFont(size=14),
            show="*"
        )
        self.confirm_password_entry.pack(fill="x", pady=(0, 15))
        
        # إخفاء حقول كلمة المرور إذا كانت غير مفعلة
        if not self.password_enabled_var.get():
            self.password_frame.pack_forget()
    
    def create_backup_settings(self, parent):
        """إنشاء إعدادات النسخ الاحتياطي"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=10)
        
        # عنوان القسم
        title = ctk.CTkLabel(
            section_frame,
            text="💾 إعدادات النسخ الاحتياطي",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="e"
        )
        title.pack(fill="x", padx=20, pady=(15, 10))
        
        # النسخ الاحتياطي التلقائي
        self.auto_backup_var = ctk.BooleanVar(
            value=self.config.get("auto_backup", True)
        )
        
        auto_backup_check = ctk.CTkCheckBox(
            section_frame,
            text="إنشاء نسخة احتياطية تلقائياً عند الإغلاق",
            font=ctk.CTkFont(size=14),
            variable=self.auto_backup_var
        )
        auto_backup_check.pack(fill="x", padx=20, pady=(10, 15))
        
        # أزرار النسخ الاحتياطي
        buttons_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        create_backup_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 إنشاء نسخة احتياطية الآن",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=self.create_backup
        )
        create_backup_btn.pack(fill="x", pady=5)
        
        restore_backup_btn = ctk.CTkButton(
            buttons_frame,
            text="📥 استعادة نسخة احتياطية",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#3B8ED0",
            hover_color="#2874A6",
            command=self.restore_backup
        )
        restore_backup_btn.pack(fill="x", pady=5)
    
    def create_save_button(self, parent):
        """إنشاء زر الحفظ"""
        save_btn = ctk.CTkButton(
            parent,
            text="💾 حفظ الإعدادات",
            font=ctk.CTkFont(size=18, weight="bold"),
            height=55,
            fg_color="#2ECC71",
            hover_color="#27AE60",
            command=self.save_settings
        )
        save_btn.grid(row=4, column=0, sticky="ew", padx=10, pady=20)
    
    def toggle_password_fields(self):
        """إظهار/إخفاء حقول كلمة المرور"""
        if self.password_enabled_var.get():
            self.password_frame.pack(fill="x", padx=20, pady=(0, 10))
        else:
            self.password_frame.pack_forget()
    
    def change_theme(self, choice):
        """تغيير المظهر"""
        theme_map = {
            "داكن": "dark",
            "فاتح": "light",
            "النظام": "system"
        }
        
        theme = theme_map.get(choice, "dark")
        ctk.set_appearance_mode(theme)
    
    def upload_logo(self):
        """رفع شعار المتجر"""
        filename = filedialog.askopenfilename(
            title="اختر صورة الشعار",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )

        if filename:
            try:
                # نسخ الصورة إلى مجلد التطبيق
                logo_dir = "assets"
                if not os.path.exists(logo_dir):
                    os.makedirs(logo_dir)

                import shutil
                logo_path = os.path.join(logo_dir, "logo.png")
                shutil.copy(filename, logo_path)

                # عرض الشعار في الإعدادات
                self.display_logo(logo_path)

                messagebox.showinfo("نجح", "تم رفع الشعار بنجاح")
            except Exception as e:
                messagebox.showerror("خطأ", f"فشل رفع الشعار: {str(e)}")

    def display_logo(self, logo_path):
        """عرض الشعار في صفحة الإعدادات"""
        try:
            from PIL import Image, ImageTk
            import customtkinter as ctk

            # إزالة الشعار القديم إذا كان موجوداً
            for widget in self.section_frame.winfo_children():
                if hasattr(widget, 'logo_label'):
                    widget.destroy()

            # تحميل وعرض الشعار
            image = Image.open(logo_path)
            # تغيير حجم الصورة للعرض
            image.thumbnail((100, 100))
            photo = ImageTk.PhotoImage(image)

            # إنشاء label للشعار
            logo_label = ctk.CTkLabel(
                self.section_frame,
                image=photo,
                text=""
            )
            logo_label.logo_label = True  # علامة للتعرف عليه
            logo_label.image = photo  # حفظ مرجع الصورة
            logo_label.pack(pady=(10, 20))

        except ImportError:
            # إذا لم تكن مكتبة PIL مثبتة، عرض رسالة نصية
            logo_label = ctk.CTkLabel(
                self.section_frame,
                text="✅ تم رفع الشعار بنجاح",
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color="#2ECC71"
            )
            logo_label.logo_label = True
            logo_label.pack(pady=(10, 20))
        except Exception as e:
            print(f"فشل في عرض الشعار: {e}")
    
    def save_settings(self):
        """حفظ الإعدادات"""
        try:
            # إعدادات المتجر
            new_config = {
                "store_name": self.store_name_entry.get().strip(),
                "currency": self.currency_combo.get(),
            }
            
            # إعدادات العرض
            theme_map = {
                "داكن": "dark",
                "فاتح": "light",
                "النظام": "system"
            }
            new_config["theme"] = theme_map.get(self.theme_combo.get(), "dark")
            
            # إعدادات الأمان
            new_config["password_enabled"] = self.password_enabled_var.get()
            
            if new_config["password_enabled"]:
                new_password = self.new_password_entry.get()
                confirm_password = self.confirm_password_entry.get()
                
                if new_password:
                    if new_password != confirm_password:
                        messagebox.showwarning("تحذير", "كلمات المرور غير متطابقة")
                        return
                    
                    # تشفير كلمة المرور
                    password_hash = hashlib.sha256(new_password.encode()).hexdigest()
                    new_config["password_hash"] = password_hash
                else:
                    # الاحتفاظ بكلمة المرور القديمة
                    new_config["password_hash"] = self.config.get("password_hash", "")
            else:
                new_config["password_hash"] = ""
            
            # إعدادات النسخ الاحتياطي
            new_config["auto_backup"] = self.auto_backup_var.get()
            
            # تحديث الإعدادات
            self.update_callback(new_config)
            
            messagebox.showinfo("نجح", "تم حفظ الإعدادات بنجاح")
            
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل حفظ الإعدادات: {str(e)}")
    
    def create_backup(self):
        """إنشاء نسخة احتياطية"""
        try:
            backup_file = self.db_manager.create_backup()
            messagebox.showinfo("نجح", f"تم إنشاء النسخة الاحتياطية بنجاح:\n{backup_file}")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل إنشاء النسخة الاحتياطية: {str(e)}")
    
    def restore_backup(self):
        """استعادة نسخة احتياطية"""
        filename = filedialog.askopenfilename(
            title="اختر النسخة الاحتياطية",
            filetypes=[("Database files", "*.db")],
            initialdir="backups"
        )
        
        if filename:
            confirm = messagebox.askyesno(
                "تأكيد",
                "هل أنت متأكد من استعادة النسخة الاحتياطية؟\n"
                "سيتم استبدال جميع البيانات الحالية!"
            )
            
            if confirm:
                try:
                    success = self.db_manager.restore_backup(filename)
                    if success:
                        messagebox.showinfo(
                            "نجح",
                            "تم استعادة النسخة الاحتياطية بنجاح\n"
                            "الرجاء إعادة تشغيل التطبيق"
                        )
                    else:
                        messagebox.showerror("خطأ", "فشل استعادة النسخة الاحتياطية")
                except Exception as e:
                    messagebox.showerror("خطأ", f"فشل استعادة النسخة الاحتياطية: {str(e)}")
    
    def show(self):
        """عرض الصفحة"""
        self.frame.grid(row=0, column=0, sticky="nsew")
    
    def hide(self):
        """إخفاء الصفحة"""
        self.frame.grid_forget()
