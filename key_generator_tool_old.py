#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
أداة إنشاء مفاتيح التفعيل - Key Generator Tool
لنظام إدارة الديون
"""

import sys
import hashlib
import json
import base64
from datetime import datetime, timedelta
from tkinter import Tk, Label, Entry, Button, Text, Frame, messagebox, StringVar, IntVar, Radiobutton, filedialog
from tkinter import ttk

# المفتاح السري المستخدم في التطبيق
SECRET_KEY = "MyUltraSecretKey_2025"

class KeyGenerator:
    """مولد المفاتيح الأساسي"""

    @staticmethod
    def generate_key(client_name="", duration_days=365, key_type="standard", serial_number=""):
        """إنشاء مفتاح تفعيل متوافق مع نظام التطبيق"""
        if not serial_number.strip():
            raise ValueError("الرقم التسلسلي مطلوب لإنشاء المفتاح")

        # تنظيف الرقم التسلسلي
        clean_serial = serial_number.strip()

        try:
            # إنشاء بيانات الترخيص بنفس تنسيق التطبيق
            license_data = {
                "hardware_id": clean_serial,
                "created_at": datetime.now().strftime("%Y-%m-%d"),
                "type": "TRIAL" if duration_days and duration_days > 0 else "PERMANENT"
            }

            # إضافة تاريخ انتهاء الصلاحية إذا كان ترخيصًا تجريبيًا
            if duration_days and duration_days > 0:
                expiry_date = (datetime.now() + timedelta(days=duration_days)).strftime("%Y-%m-%d")
                license_data["expiry_date"] = expiry_date

            # تحويل البيانات إلى سلسلة JSON
            license_json = json.dumps(license_data, sort_keys=True)

            # دمج البيانات مع المفتاح السري وتشفيرها
            combined = license_json + SECRET_KEY
            license_hash = hashlib.sha256(combined.encode()).hexdigest()

            # دمج البيانات والهاش معًا
            final_data = {
                "data": license_data,
                "signature": license_hash
            }

            # تشفير النتيجة النهائية بـ base64
            license_key = base64.b64encode(json.dumps(final_data).encode()).decode()

            # معلومات المفتاح للعرض
            key_info = {
                "license_key": license_key,
                "client_name": client_name,
                "serial_number": clean_serial,
                "key_type": key_type,
                "duration_days": duration_days,
                "created_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "expiry_date": (datetime.now() + timedelta(days=duration_days)).strftime("%Y-%m-%d %H:%M:%S") if duration_days > 0 else "دائم",
                "status": "active",
                "device_bound": True
            }

            return key_info

        except Exception as e:
            raise ValueError(f"خطأ في إنشاء المفتاح: {str(e)}")

    @staticmethod
    def validate_serial_number(serial_number):
        """التحقق من صحة الرقم التسلسلي"""
        if not serial_number or len(serial_number.strip()) < 10:
            return False, "الرقم التسلسلي يجب أن يكون 10 أحرف على الأقل"

        clean_serial = serial_number.strip()

        # التحقق من تنسيق الرقم التسلسلي (يجب أن يحتوي على شرطات)
        if "-" not in clean_serial:
            return False, "الرقم التسلسلي يجب أن يحتوي على شرطات (-)"

        # التحقق من أن الرقم يحتوي على أحرف وأرقام وشرطات فقط
        allowed_chars = set("ABCDEF0123456789-")
        if not all(c in allowed_chars for c in clean_serial.upper()):
            return False, "الرقم التسلسلي يحتوي على أحرف غير صالحة"

        # التحقق من الطول الإجمالي
        if len(clean_serial) < 20:
            return False, "الرقم التسلسلي قصير جداً"

        return True, "الرقم التسلسلي صحيح"

class KeyGeneratorApp:
    """واجهة أداة إنشاء المفاتيح"""

    def __init__(self, root):
        self.root = root
        self.root.title("أداة إنشاء مفاتيح التفعيل - نظام إدارة الديون")
        self.root.geometry("700x650")
        self.root.resizable(False, False)
        
        # متغيرات
        self.current_key_info = None
        self.license_type = StringVar(value="trial")
        
        # تطبيق الستايل
        self.apply_style()
        
        # بناء الواجهة
        self.build_ui()
    
    def apply_style(self):
        """تطبيق الستايل"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # ألوان مخصصة
        style.configure('Title.TLabel', font=('Arial', 18, 'bold'), foreground='#2c3e50')
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'), foreground='#2c3e50')
        style.configure('Info.TLabel', font=('Arial', 10), foreground='#7f8c8d')
        style.configure('Success.TButton', font=('Arial', 12, 'bold'))
    
    def build_ui(self):
        """بناء واجهة المستخدم"""
        # الإطار الرئيسي
        main_frame = Frame(self.root, bg='#f5f5f5', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # العنوان
        title_label = ttk.Label(
            main_frame,
            text="أداة إنشاء مفاتيح التفعيل",
            style='Title.TLabel'
        )
        title_label.pack(pady=(0, 20))
        
        # قسم الرقم التسلسلي
        serial_frame = Frame(main_frame, bg='#ffffff', relief='solid', borderwidth=1)
        serial_frame.pack(fill='x', pady=10, padx=10)
        
        ttk.Label(
            serial_frame,
            text="الرقم التسلسلي للجهاز (مطلوب) *",
            style='Header.TLabel'
        ).pack(anchor='e', padx=10, pady=(10, 5))
        
        serial_input_frame = Frame(serial_frame, bg='#ffffff')
        serial_input_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        self.serial_entry = Entry(
            serial_input_frame,
            font=('Courier', 11),
            width=50,
            relief='solid',
            borderwidth=2
        )
        self.serial_entry.pack(side='right', fill='x', expand=True, padx=5)
        self.serial_entry.bind('<KeyRelease>', self.validate_serial_input)
        
        self.serial_status_label = Label(
            serial_input_frame,
            text="❌",
            font=('Arial', 14),
            bg='#ffffff',
            width=3
        )
        self.serial_status_label.pack(side='left')
        
        ttk.Label(
            serial_frame,
            text="💡 الرقم التسلسلي يظهر في التطبيق عند تثبيته على جهاز العميل",
            style='Info.TLabel'
        ).pack(anchor='e', padx=10, pady=(0, 10))
        
        # قسم معلومات العميل
        info_frame = Frame(main_frame, bg='#ffffff', relief='solid', borderwidth=1)
        info_frame.pack(fill='x', pady=10, padx=10)
        
        ttk.Label(
            info_frame,
            text="معلومات العميل (اختياري)",
            style='Header.TLabel'
        ).pack(anchor='e', padx=10, pady=(10, 5))
        
        ttk.Label(info_frame, text="اسم العميل:").pack(anchor='e', padx=10, pady=(5, 2))
        self.client_name_entry = Entry(info_frame, font=('Arial', 11), width=50)
        self.client_name_entry.pack(fill='x', padx=10, pady=(0, 10))
        
        # نوع الترخيص
        license_frame = Frame(main_frame, bg='#ffffff', relief='solid', borderwidth=1)
        license_frame.pack(fill='x', pady=10, padx=10)
        
        ttk.Label(
            license_frame,
            text="نوع الترخيص",
            style='Header.TLabel'
        ).pack(anchor='e', padx=10, pady=(10, 5))
        
        radio_frame = Frame(license_frame, bg='#ffffff')
        radio_frame.pack(anchor='e', padx=10, pady=5)
        
        Radiobutton(
            radio_frame,
            text="تجريبي (مؤقت)",
            variable=self.license_type,
            value="trial",
            font=('Arial', 11),
            bg='#ffffff',
            command=self.toggle_duration
        ).pack(anchor='e', padx=5)
        
        Radiobutton(
            radio_frame,
            text="دائم (بدون انتهاء)",
            variable=self.license_type,
            value="permanent",
            font=('Arial', 11),
            bg='#ffffff',
            command=self.toggle_duration
        ).pack(anchor='e', padx=5)
        
        # مدة الصلاحية
        duration_inner_frame = Frame(license_frame, bg='#ffffff')
        duration_inner_frame.pack(fill='x', padx=10, pady=(5, 10))
        
        self.duration_label = ttk.Label(duration_inner_frame, text="مدة الصلاحية (بالأيام):")
        self.duration_label.pack(side='right', padx=5)
        
        self.duration_spinbox = ttk.Spinbox(
            duration_inner_frame,
            from_=1,
            to=3650,
            width=15,
            font=('Arial', 11)
        )
        self.duration_spinbox.set(14)  # أسبوعين افتراضياً
        self.duration_spinbox.pack(side='left', padx=5)
        
        # أزرار الإجراءات
        buttons_frame = Frame(main_frame, bg='#f5f5f5')
        buttons_frame.pack(fill='x', pady=10)
        
        self.generate_btn = Button(
            buttons_frame,
            text="إنشاء مفتاح جديد",
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            activebackground='#229954',
            activeforeground='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.generate_key,
            state='disabled'
        )
        self.generate_btn.pack(side='right', padx=5)
        
        self.save_btn = Button(
            buttons_frame,
            text="حفظ المفتاح",
            font=('Arial', 12),
            bg='#f39c12',
            fg='white',
            activebackground='#e67e22',
            activeforeground='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.save_key,
            state='disabled'
        )
        self.save_btn.pack(side='right', padx=5)
        
        clear_btn = Button(
            buttons_frame,
            text="مسح",
            font=('Arial', 12),
            bg='#e74c3c',
            fg='white',
            activebackground='#c0392b',
            activeforeground='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.clear_fields
        )
        clear_btn.pack(side='left', padx=5)
        
        # قسم عرض المفتاح
        result_frame = Frame(main_frame, bg='#ffffff', relief='solid', borderwidth=1)
        result_frame.pack(fill='both', expand=True, pady=10, padx=10)
        
        ttk.Label(
            result_frame,
            text="المفتاح المُنشأ",
            style='Header.TLabel'
        ).pack(anchor='e', padx=10, pady=(10, 5))
        
        key_display_frame = Frame(result_frame, bg='#ffffff')
        key_display_frame.pack(fill='x', padx=10, pady=5)
        
        self.key_display = Text(
            key_display_frame,
            height=4,
            font=('Courier', 9),
            wrap='word',
            relief='solid',
            borderwidth=1,
            bg='#ecf0f1',
            state='disabled'
        )
        self.key_display.pack(side='right', fill='x', expand=True, padx=5)
        
        self.copy_btn = Button(
            key_display_frame,
            text="📋 نسخ",
            font=('Arial', 10),
            bg='#3498db',
            fg='white',
            activebackground='#2980b9',
            activeforeground='white',
            relief='flat',
            padx=10,
            pady=5,
            cursor='hand2',
            command=self.copy_key,
            state='disabled'
        )
        self.copy_btn.pack(side='left')
        
        # معلومات المفتاح
        self.info_display = Text(
            result_frame,
            height=6,
            font=('Arial', 10),
            wrap='word',
            relief='solid',
            borderwidth=1,
            bg='#ecf0f1',
            state='disabled'
        )
        self.info_display.pack(fill='x', padx=10, pady=(5, 10))
        
        # معلومات التطبيق
        footer_label = ttk.Label(
            main_frame,
            text="أداة إنشاء مفاتيح التفعيل - نظام إدارة الديون v2.0",
            style='Info.TLabel'
        )
        footer_label.pack(pady=10)
    
    def toggle_duration(self):
        """تبديل حالة حقل المدة"""
        if self.license_type.get() == "permanent":
            self.duration_spinbox.config(state='disabled')
            self.duration_label.config(state='disabled')
        else:
            self.duration_spinbox.config(state='normal')
            self.duration_label.config(state='normal')
    
    def validate_serial_input(self, event=None):
        """التحقق من صحة الرقم التسلسلي أثناء الكتابة"""
        serial_number = self.serial_entry.get()
        is_valid, message = KeyGenerator.validate_serial_number(serial_number)
        
        if is_valid:
            self.serial_status_label.config(text="✅", fg='green')
            self.serial_entry.config(borderwidth=2, relief='solid')
            self.generate_btn.config(state='normal')
        else:
            self.serial_status_label.config(text="❌", fg='red')
            self.serial_entry.config(borderwidth=2, relief='solid')
            self.generate_btn.config(state='disabled')
    
    def generate_key(self):
        """إنشاء مفتاح جديد"""
        try:
            # التحقق من الرقم التسلسلي أولاً
            serial_number = self.serial_entry.get().strip()
            is_valid, message = KeyGenerator.validate_serial_number(serial_number)
            
            if not is_valid:
                messagebox.showwarning("خطأ في الرقم التسلسلي", message)
                return
            
            client_name = self.client_name_entry.get().strip()
            license_type = self.license_type.get()
            
            # تحديد المدة
            if license_type == "permanent":
                duration_days = 0
            else:
                try:
                    duration_days = int(self.duration_spinbox.get())
                except:
                    duration_days = 14
            
            # إنشاء المفتاح مع الرقم التسلسلي
            self.current_key_info = KeyGenerator.generate_key(
                client_name=client_name,
                duration_days=duration_days,
                key_type=license_type,
                serial_number=serial_number
            )
            
            # عرض المفتاح
            self.key_display.config(state='normal')
            self.key_display.delete('1.0', 'end')
            self.key_display.insert('1.0', self.current_key_info["license_key"])
            self.key_display.config(state='disabled')
            
            # عرض معلومات المفتاح
            info_text = f"""معلومات المفتاح:
العميل: {self.current_key_info['client_name'] or 'غير محدد'}
الرقم التسلسلي: {self.current_key_info['serial_number']}
النوع: {'تجريبي' if license_type == 'trial' else 'دائم'}
المدة: {self.current_key_info['duration_days']} يوم
مرتبط بالجهاز: نعم
تاريخ الإنشاء: {self.current_key_info['created_date']}
تاريخ الانتهاء: {self.current_key_info['expiry_date']}"""
            
            self.info_display.config(state='normal')
            self.info_display.delete('1.0', 'end')
            self.info_display.insert('1.0', info_text)
            self.info_display.config(state='disabled')
            
            # تفعيل أزرار الحفظ والنسخ
            self.save_btn.config(state='normal')
            self.copy_btn.config(state='normal')
            
            messagebox.showinfo("نجح", "تم إنشاء المفتاح المرتبط بالجهاز بنجاح!")
            
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء إنشاء المفتاح:\n{str(e)}")
    
    def copy_key(self):
        """نسخ المفتاح إلى الحافظة"""
        if self.current_key_info:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_key_info["license_key"])
            messagebox.showinfo("تم", "تم نسخ المفتاح إلى الحافظة!")
    
    def save_key(self):
        """حفظ المفتاح في ملف"""
        if not self.current_key_info:
            return
        
        try:
            # اختيار مكان الحفظ
            filename = filedialog.asksaveasfilename(
                title="حفظ المفتاح",
                defaultextension=".txt",
                initialfile=f"license_key_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                filetypes=[("Text files", "*.txt"), ("JSON files", "*.json"), ("All files", "*.*")]
            )
            
            if filename:
                if filename.endswith('.json'):
                    # حفظ كـ JSON
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump(self.current_key_info, f, ensure_ascii=False, indent=2)
                else:
                    # حفظ كنص
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(f"مفتاح التفعيل: {self.current_key_info['license_key']}\n")
                        f.write(f"العميل: {self.current_key_info['client_name']}\n")
                        f.write(f"الرقم التسلسلي للجهاز: {self.current_key_info['serial_number']}\n")
                        f.write(f"النوع: {self.current_key_info['key_type']}\n")
                        f.write(f"المدة: {self.current_key_info['duration_days']} يوم\n")
                        f.write(f"مرتبط بالجهاز: نعم\n")
                        f.write(f"تاريخ الإنشاء: {self.current_key_info['created_date']}\n")
                        f.write(f"تاريخ الانتهاء: {self.current_key_info['expiry_date']}\n")
                        f.write(f"\n--- تعليمات مهمة ---\n")
                        f.write(f"هذا المفتاح مرتبط بالرقم التسلسلي: {self.current_key_info['serial_number']}\n")
                        f.write(f"لن يعمل المفتاح إلا على الجهاز الذي يحمل هذا الرقم التسلسلي\n")
                
                messagebox.showinfo("تم الحفظ", f"تم حفظ المفتاح في:\n{filename}")
                
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء حفظ المفتاح:\n{str(e)}")
    
    def clear_fields(self):
        """مسح جميع الحقول"""
        self.serial_entry.delete(0, 'end')
        self.client_name_entry.delete(0, 'end')
        self.license_type.set("trial")
        self.duration_spinbox.set(14)
        self.toggle_duration()
        
        self.key_display.config(state='normal')
        self.key_display.delete('1.0', 'end')
        self.key_display.config(state='disabled')
        
        self.info_display.config(state='normal')
        self.info_display.delete('1.0', 'end')
        self.info_display.config(state='disabled')
        
        self.save_btn.config(state='disabled')
        self.copy_btn.config(state='disabled')
        self.generate_btn.config(state='disabled')
        self.serial_status_label.config(text="❌", fg='red')
        self.current_key_info = None

def main():
    """الدالة الرئيسية"""
    root = Tk()
    app = KeyGeneratorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
