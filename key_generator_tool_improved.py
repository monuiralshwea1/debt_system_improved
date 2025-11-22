#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
أداة إنشاء مفاتيح التفعيل المحسنة - Key Generator Tool
لنظام إدارة الديون - نسخة محسنة مع واجهة أفضل
"""

import sys
import hashlib
import json
import base64
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import messagebox, filedialog
import customtkinter as ctk

# إعدادات المظهر
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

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

class KeyGeneratorApp(ctk.CTk):
    """واجهة أداة إنشاء المفاتيح - محسنة مع دعم RTL"""

    def __init__(self):
        super().__init__()
        
        # إعدادات النافذة
        self.title("أداة إنشاء مفاتيح التفعيل - نظام إدارة الديون")
        self.geometry("750x850")
        self.resizable(False, False)
        
        # متغيرات
        self.current_key_info = None
        self.license_type = tk.StringVar(value="trial")
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة المستخدم المحسنة"""
        
        # الإطار الرئيسي مع خلفية
        main_frame = ctk.CTkFrame(self, fg_color="#f5f6fa", corner_radius=0)
        main_frame.pack(fill="both", expand=True)
        
        # إطار المحتوى
        content_frame = ctk.CTkScrollableFrame(
            main_frame,
            fg_color="transparent"
        )
        content_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # === العنوان الرئيسي ===
        header_frame = ctk.CTkFrame(content_frame, fg_color="#3498db", corner_radius=12)
        header_frame.pack(fill="x", pady=(0, 15))
        
        title_label = ctk.CTkLabel(
            header_frame,
            text="🔐 أداة إنشاء مفاتيح التفعيل",
            font=ctk.CTkFont(size=24, weight="bold", family="Arial"),
            text_color="white"
        )
        title_label.pack(pady=20)
        
        subtitle = ctk.CTkLabel(
            header_frame,
            text="نظام إدارة الديون - إصدار 2.0",
            font=ctk.CTkFont(size=12, family="Arial"),
            text_color="white"
        )
        subtitle.pack(pady=(0, 15))
        
        # === قسم الرقم التسلسلي ===
        serial_section = ctk.CTkFrame(content_frame, fg_color="white", corner_radius=10)
        serial_section.pack(fill="x", pady=10)
        
        serial_header = ctk.CTkLabel(
            serial_section,
            text="📱 الرقم التسلسلي للجهاز",
            font=ctk.CTkFont(size=16, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        serial_header.pack(anchor="e", padx=20, pady=(15, 5))
        
        serial_desc = ctk.CTkLabel(
            serial_section,
            text="الرقم التسلسلي الذي يظهر في التطبيق عند تثبيته على جهاز العميل (مطلوب *)",
            font=ctk.CTkFont(size=11, family="Arial"),
            text_color="#7f8c8d",
            anchor="e",
            wraplength=650
        )
        serial_desc.pack(anchor="e", padx=20, pady=(0, 10))
        
        serial_input_frame = ctk.CTkFrame(serial_section, fg_color="transparent")
        serial_input_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        # أيقونة الحالة على اليسار
        self.serial_status_label = ctk.CTkLabel(
            serial_input_frame,
            text="❌",
            font=ctk.CTkFont(size=20),
            width=40
        )
        self.serial_status_label.pack(side="left", padx=(0, 8))
        
        # حقل الرقم التسلسلي على اليمين
        self.serial_entry = ctk.CTkEntry(
            serial_input_frame,
            font=ctk.CTkFont(size=12, family="Courier New"),
            height=40,
            placeholder_text="مثال: 1A2B-3C4D-5E6F-7G8H-9I0J",
            justify="center",
            border_width=2
        )
        self.serial_entry.pack(side="right", fill="x", expand=True)
        self.serial_entry.bind('<KeyRelease>', self.validate_serial_input)
        self.serial_entry.bind('<Control-v>', lambda e: self.paste_serial())
        self.serial_entry.bind('<Button-3>', lambda e: self.show_serial_context_menu())
        self.serial_entry.focus()
        
        # === قسم معلومات العميل ===
        client_section = ctk.CTkFrame(content_frame, fg_color="white", corner_radius=10)
        client_section.pack(fill="x", pady=10)
        
        client_header = ctk.CTkLabel(
            client_section,
            text="👤 معلومات العميل",
            font=ctk.CTkFont(size=16, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        client_header.pack(anchor="e", padx=20, pady=(15, 5))
        
        client_desc = ctk.CTkLabel(
            client_section,
            text="معلومات اختيارية للتوثيق والمتابعة",
            font=ctk.CTkFont(size=11, family="Arial"),
            text_color="#7f8c8d",
            anchor="e"
        )
        client_desc.pack(anchor="e", padx=20, pady=(0, 10))
        
        ctk.CTkLabel(
            client_section,
            text="اسم العميل:",
            font=ctk.CTkFont(size=12, family="Arial"),
            anchor="e"
        ).pack(anchor="e", padx=20, pady=(5, 2))
        
        self.client_name_entry = ctk.CTkEntry(
            client_section,
            font=ctk.CTkFont(size=12, family="Arial"),
            height=35,
            placeholder_text="أدخل اسم العميل أو المؤسسة"
        )
        self.client_name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # === قسم نوع الترخيص ===
        license_section = ctk.CTkFrame(content_frame, fg_color="white", corner_radius=10)
        license_section.pack(fill="x", pady=10)
        
        license_header = ctk.CTkLabel(
            license_section,
            text="🎫 نوع الترخيص",
            font=ctk.CTkFont(size=16, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        license_header.pack(anchor="e", padx=20, pady=(15, 10))
        
        # أزرار الراديو
        radio_frame = ctk.CTkFrame(license_section, fg_color="transparent")
        radio_frame.pack(anchor="e", padx=20, pady=5)
        
        self.trial_radio = ctk.CTkRadioButton(
            radio_frame,
            text="⏰ تجريبي (مؤقت - محدد بالأيام)",
            variable=self.license_type,
            value="trial",
            font=ctk.CTkFont(size=13, family="Arial"),
            command=self.toggle_duration,
            radiobutton_width=20,
            radiobutton_height=20
        )
        self.trial_radio.pack(anchor="e", pady=5)
        
        self.permanent_radio = ctk.CTkRadioButton(
            radio_frame,
            text="♾️ دائم (بدون تاريخ انتهاء)",
            variable=self.license_type,
            value="permanent",
            font=ctk.CTkFont(size=13, family="Arial"),
            command=self.toggle_duration,
            radiobutton_width=20,
            radiobutton_height=20
        )
        self.permanent_radio.pack(anchor="e", pady=5)
        
        # مدة الصلاحية
        duration_frame = ctk.CTkFrame(license_section, fg_color="#ecf0f1", corner_radius=8)
        duration_frame.pack(fill="x", padx=20, pady=(10, 15))
        
        duration_inner = ctk.CTkFrame(duration_frame, fg_color="transparent")
        duration_inner.pack(fill="x", padx=15, pady=12)
        
        self.duration_spinbox = ctk.CTkEntry(
            duration_inner,
            width=120,
            height=35,
            font=ctk.CTkFont(size=13, family="Arial"),
            justify="center"
        )
        self.duration_spinbox.insert(0, "14")
        self.duration_spinbox.pack(side="left", padx=8)
        
        self.duration_label = ctk.CTkLabel(
            duration_inner,
            text="مدة الصلاحية (بالأيام):",
            font=ctk.CTkFont(size=12, family="Arial"),
            text_color="#2c3e50"
        )
        self.duration_label.pack(side="right")
        
        # === قسم الإجراءات ===
        action_section = ctk.CTkFrame(content_frame, fg_color="transparent")
        action_section.pack(fill="x", pady=15)
        
        buttons_frame = ctk.CTkFrame(action_section, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=20)
        
        # زر المسح على اليسار
        self.clear_btn = ctk.CTkButton(
            buttons_frame,
            text="🗑️ مسح الكل",
            font=ctk.CTkFont(size=13, weight="bold", family="Arial"),
            height=45,
            width=130,
            fg_color="#e74c3c",
            hover_color="#c0392b",
            corner_radius=10,
            command=self.clear_fields
        )
        self.clear_btn.pack(side="left", padx=5)
        
        # زر الحفظ في المنتصف
        self.save_btn = ctk.CTkButton(
            buttons_frame,
            text="💾 حفظ المفتاح",
            font=ctk.CTkFont(size=13, weight="bold", family="Arial"),
            height=45,
            width=160,
            fg_color="#f39c12",
            hover_color="#e67e22",
            corner_radius=10,
            command=self.save_key,
            state="disabled"
        )
        self.save_btn.pack(side="left", padx=5)
        
        # زر الإنشاء على اليمين
        self.generate_btn = ctk.CTkButton(
            buttons_frame,
            text="✨ إنشاء مفتاح جديد",
            font=ctk.CTkFont(size=14, weight="bold", family="Arial"),
            height=45,
            fg_color="#27ae60",
            hover_color="#229954",
            corner_radius=10,
            command=self.generate_key,
            state="disabled"
        )
        self.generate_btn.pack(side="right", fill="x", expand=True, padx=5)
        
        # === قسم عرض المفتاح ===
        result_section = ctk.CTkFrame(content_frame, fg_color="white", corner_radius=10)
        result_section.pack(fill="both", expand=True, pady=10)
        
        result_header = ctk.CTkLabel(
            result_section,
            text="🔑 المفتاح المُنشأ",
            font=ctk.CTkFont(size=16, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        result_header.pack(anchor="e", padx=20, pady=(15, 10))
        
        # إطار عرض المفتاح مع زر النسخ
        key_display_frame = ctk.CTkFrame(result_section, fg_color="transparent")
        key_display_frame.pack(fill="x", padx=20, pady=5)
        
        # زر النسخ على اليسار
        self.copy_btn = ctk.CTkButton(
            key_display_frame,
            text="📋 نسخ",
            font=ctk.CTkFont(size=12, weight="bold", family="Arial"),
            width=90,
            height=35,
            fg_color="#3498db",
            hover_color="#2980b9",
            corner_radius=8,
            command=self.copy_key,
            state="disabled"
        )
        self.copy_btn.pack(side="left", padx=(0, 8))
        
        # حقل عرض المفتاح على اليمين
        self.key_display = ctk.CTkTextbox(
            key_display_frame,
            height=80,
            font=ctk.CTkFont(size=10, family="Courier New"),
            wrap="word",
            fg_color="#ecf0f1",
            border_width=2,
            border_color="#bdc3c7"
        )
        self.key_display.pack(side="right", fill="x", expand=True)
        self.key_display.configure(state="disabled")
        
        # معلومات المفتاح
        info_label = ctk.CTkLabel(
            result_section,
            text="📋 معلومات المفتاح:",
            font=ctk.CTkFont(size=13, weight="bold", family="Arial"),
            text_color="#2c3e50",
            anchor="e"
        )
        info_label.pack(anchor="e", padx=20, pady=(15, 5))
        
        self.info_display = ctk.CTkTextbox(
            result_section,
            height=120,
            font=ctk.CTkFont(size=11, family="Arial"),
            wrap="word",
            fg_color="#ecf0f1",
            border_width=2,
            border_color="#bdc3c7"
        )
        self.info_display.pack(fill="x", padx=20, pady=(5, 15))
        self.info_display.configure(state="disabled")
        
        # === التذييل ===
        footer_frame = ctk.CTkFrame(content_frame, fg_color="#34495e", corner_radius=10)
        footer_frame.pack(fill="x", pady=10)
        
        footer_label = ctk.CTkLabel(
            footer_frame,
            text="© 2025 نظام إدارة الديون - جميع الحقوق محفوظة",
            font=ctk.CTkFont(size=10, family="Arial"),
            text_color="white"
        )
        footer_label.pack(pady=12)
    
    def toggle_duration(self):
        """تبديل حالة حقل المدة"""
        if self.license_type.get() == "permanent":
            self.duration_spinbox.configure(state="disabled")
            self.duration_label.configure(text_color="gray")
        else:
            self.duration_spinbox.configure(state="normal")
            self.duration_label.configure(text_color="#2c3e50")
    
    def validate_serial_input(self, event=None):
        """التحقق من صحة الرقم التسلسلي أثناء الكتابة"""
        serial_number = self.serial_entry.get()
        is_valid, message = KeyGenerator.validate_serial_number(serial_number)
        
        if is_valid:
            self.serial_status_label.configure(text="✅", text_color="green")
            self.serial_entry.configure(border_color="#27ae60")
            self.generate_btn.configure(state="normal")
        else:
            self.serial_status_label.configure(text="❌", text_color="red")
            self.serial_entry.configure(border_color="#e74c3c")
            self.generate_btn.configure(state="disabled")
    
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
                    if duration_days <= 0:
                        raise ValueError
                except:
                    messagebox.showerror("خطأ", "يرجى إدخال عدد صحيح للأيام")
                    return
            
            # إنشاء المفتاح مع الرقم التسلسلي
            self.current_key_info = KeyGenerator.generate_key(
                client_name=client_name,
                duration_days=duration_days,
                key_type=license_type,
                serial_number=serial_number
            )
            
            # عرض المفتاح
            self.key_display.configure(state="normal")
            self.key_display.delete('1.0', 'end')
            self.key_display.insert('1.0', self.current_key_info["license_key"])
            self.key_display.configure(state="disabled")
            
            # عرض معلومات المفتاح
            license_type_ar = "تجريبي (مؤقت)" if license_type == "trial" else "دائم (غير محدود)"
            info_text = f"""✅ تم إنشاء المفتاح بنجاح!

العميل: {self.current_key_info['client_name'] or 'غير محدد'}
الرقم التسلسلي: {self.current_key_info['serial_number']}
النوع: {license_type_ar}
المدة: {self.current_key_info['duration_days']} يوم
مرتبط بالجهاز: نعم ✓
تاريخ الإنشاء: {self.current_key_info['created_date']}
تاريخ الانتهاء: {self.current_key_info['expiry_date']}

⚠️ هذا المفتاح مرتبط بالرقم التسلسلي المحدد ولن يعمل على أي جهاز آخر"""
            
            self.info_display.configure(state="normal")
            self.info_display.delete('1.0', 'end')
            self.info_display.insert('1.0', info_text)
            self.info_display.configure(state="disabled")
            
            # تفعيل أزرار الحفظ والنسخ
            self.save_btn.configure(state="normal")
            self.copy_btn.configure(state="normal")
            
            messagebox.showinfo("✅ نجح", "تم إنشاء المفتاح المرتبط بالجهاز بنجاح!\nيمكنك الآن نسخه أو حفظه.")
            
        except Exception as e:
            messagebox.showerror("❌ خطأ", f"حدث خطأ أثناء إنشاء المفتاح:\n{str(e)}")
    
    def copy_key(self):
        """نسخ المفتاح إلى الحافظة"""
        if self.current_key_info:
            self.clipboard_clear()
            self.clipboard_append(self.current_key_info["license_key"])
            messagebox.showinfo("✅ تم", "تم نسخ المفتاح إلى الحافظة بنجاح!")
    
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
                filetypes=[
                    ("ملفات نصية", "*.txt"),
                    ("ملفات JSON", "*.json"),
                    ("جميع الملفات", "*.*")
                ]
            )
            
            if filename:
                if filename.endswith('.json'):
                    # حفظ كـ JSON
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump(self.current_key_info, f, ensure_ascii=False, indent=2)
                else:
                    # حفظ كنص
                    license_type_ar = "تجريبي" if self.current_key_info['key_type'] == 'trial' else "دائم"
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write("=" * 60 + "\n")
                        f.write("           مفتاح تفعيل نظام إدارة الديون\n")
                        f.write("=" * 60 + "\n\n")
                        f.write(f"مفتاح التفعيل:\n{self.current_key_info['license_key']}\n\n")
                        f.write("-" * 60 + "\n")
                        f.write("معلومات المفتاح:\n")
                        f.write("-" * 60 + "\n")
                        f.write(f"العميل: {self.current_key_info['client_name'] or 'غير محدد'}\n")
                        f.write(f"الرقم التسلسلي للجهاز: {self.current_key_info['serial_number']}\n")
                        f.write(f"نوع الترخيص: {license_type_ar}\n")
                        f.write(f"مدة الصلاحية: {self.current_key_info['duration_days']} يوم\n")
                        f.write(f"مرتبط بالجهاز: نعم\n")
                        f.write(f"تاريخ الإنشاء: {self.current_key_info['created_date']}\n")
                        f.write(f"تاريخ الانتهاء: {self.current_key_info['expiry_date']}\n\n")
                        f.write("=" * 60 + "\n")
                        f.write("⚠️ تعليمات مهمة:\n")
                        f.write("=" * 60 + "\n")
                        f.write(f"• هذا المفتاح مرتبط بالرقم التسلسلي: {self.current_key_info['serial_number']}\n")
                        f.write(f"• لن يعمل المفتاح إلا على الجهاز الذي يحمل هذا الرقم التسلسلي\n")
                        f.write(f"• احتفظ بهذا الملف في مكان آمن\n")
                        f.write(f"• لا تشارك المفتاح مع أشخاص غير مصرح لهم\n\n")
                        f.write("© 2025 نظام إدارة الديون - جميع الحقوق محفوظة\n")
                
                messagebox.showinfo("✅ تم الحفظ", f"تم حفظ المفتاح بنجاح في:\n{filename}")
                
        except Exception as e:
            messagebox.showerror("❌ خطأ", f"حدث خطأ أثناء حفظ المفتاح:\n{str(e)}")
    
    def clear_fields(self):
        """مسح جميع الحقول"""
        self.serial_entry.delete(0, 'end')
        self.client_name_entry.delete(0, 'end')
        self.license_type.set("trial")
        self.duration_spinbox.delete(0, 'end')
        self.duration_spinbox.insert(0, "14")
        self.toggle_duration()

        self.key_display.configure(state="normal")
        self.key_display.delete('1.0', 'end')
        self.key_display.configure(state="disabled")

        self.info_display.configure(state="normal")
        self.info_display.delete('1.0', 'end')
        self.info_display.configure(state="disabled")

        self.save_btn.configure(state="disabled")
        self.copy_btn.configure(state="disabled")
        self.generate_btn.configure(state="disabled")
        self.serial_status_label.configure(text="❌", text_color="red")
        self.serial_entry.configure(border_color="gray")
        self.current_key_info = None

    def paste_serial(self):
        """لصق النص في حقل الرقم التسلسلي"""
        try:
            text = self.clipboard_get()
            self.serial_entry.delete(0, 'end')
            self.serial_entry.insert(0, text)
            self.validate_serial_input()
        except:
            pass

    def show_serial_context_menu(self):
        """عرض قائمة السياق لحقل الرقم التسلسلي"""
        try:
            menu = tk.Menu(self, tearoff=0)
            menu.add_command(label="لصق", command=self.paste_serial)
            menu.add_command(label="نسخ", command=lambda: self.copy_serial_text())
            menu.add_command(label="قص", command=lambda: self.cut_serial_text())
            menu.add_separator()
            menu.add_command(label="مسح الكل", command=lambda: self.serial_entry.delete(0, 'end'))
            menu.post(self.winfo_pointerx(), self.winfo_pointery())
        except:
            pass

    def copy_serial_text(self):
        """نسخ النص من حقل الرقم التسلسلي"""
        try:
            text = self.serial_entry.get()
            self.clipboard_clear()
            self.clipboard_append(text)
        except:
            pass

    def cut_serial_text(self):
        """قص النص من حقل الرقم التسلسلي"""
        try:
            text = self.serial_entry.get()
            self.clipboard_clear()
            self.clipboard_append(text)
            self.serial_entry.delete(0, 'end')
        except:
            pass

def main():
    """الدالة الرئيسية"""
    app = KeyGeneratorApp()
    app.mainloop()

if __name__ == "__main__":
    main()
