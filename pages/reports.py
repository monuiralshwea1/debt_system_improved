# """
# صفحة التقارير - Reports Page
# النسخة المحسنة مع دعم كامل للطباعة والتصدير والمشاركة
# """

# import customtkinter as ctk
# from tkinter import messagebox, filedialog
# from datetime import datetime, timedelta
# import os
# import tempfile
# import platform
# import subprocess

# class ReportsPage:
#     """صفحة التقارير"""
    
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
#         self.selected_customer_id = None
        
#         # إنشاء الإطار الرئيسي
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة صفحة التقارير"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(1, weight=1)
        
#         # العنوان
#         self.create_header()
        
#         # محتوى التقارير
#         self.create_reports_content()
    
#     def create_header(self):
#         """إنشاء العنوان - RTL"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(0, weight=1)
        
#         # زر تحديث (يسار)
#         refresh_btn = ctk.CTkButton(
#             header_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14),
#             height=45,
#             width=120,
#             command=self.refresh_stats
#         )
#         refresh_btn.grid(row=0, column=0, padx=20, sticky="w")
        
#         # العنوان (يمين)
#         title = ctk.CTkLabel(
#             header_frame,
#             text="📈 التقارير والإحصائيات",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=1, padx=20, sticky="e")
    
#     def create_reports_content(self):
#         """إنشاء محتوى التقارير"""
#         content_frame = ctk.CTkScrollableFrame(self.frame, corner_radius=15)
#         content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
#         # فلتر حسب العميل
#         self.create_customer_filter(content_frame)
        
#         # الإحصائيات الرئيسية
#         self.stats_container = ctk.CTkFrame(content_frame, fg_color="transparent")
#         self.stats_container.pack(fill="x", pady=10)
#         self.create_main_stats()
        
#         # تقارير سريعة
#         self.create_quick_reports(content_frame)
        
#         # أزرار التصدير والمشاركة
#         self.create_export_buttons(content_frame)
    
#     def create_customer_filter(self, parent):
#         """إنشاء فلتر حسب العميل"""
#         filter_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
#         filter_frame.pack(fill="x", padx=10, pady=10)
        
#         ctk.CTkLabel(
#             filter_frame,
#             text="فلترة حسب العميل:",
#             font=ctk.CTkFont(size=14, weight="bold")
#         ).pack(side="right", padx=10, pady=10)
        
#         # قائمة العملاء
#         customers = self.db_manager.get_all_customers()
#         customer_names = ["جميع العملاء"] + [c['name'] for c in customers]
        
#         self.customer_filter = ctk.CTkComboBox(
#             filter_frame,
#             values=customer_names,
#             width=250,
#             height=35,
#             font=ctk.CTkFont(size=13),
#             command=self.apply_customer_filter
#         )
#         self.customer_filter.set("جميع العملاء")
#         self.customer_filter.pack(side="left", padx=10, pady=10)
    
#     def apply_customer_filter(self, choice):
#         """تطبيق فلتر العميل"""
#         if choice == "جميع العملاء":
#             self.selected_customer_id = None
#         else:
#             # البحث عن معرف العميل
#             customers = self.db_manager.get_all_customers()
#             for customer in customers:
#                 if customer['name'] == choice:
#                     self.selected_customer_id = customer['id']
#                     break
        
#         # تحديث الإحصائيات
#         self.refresh_stats()
    
#     def create_main_stats(self):
#         """إنشاء الإحصائيات الرئيسية"""
#         # مسح الإحصائيات القديمة
#         for widget in self.stats_container.winfo_children():
#             widget.destroy()
        
#         # الحصول على الإحصائيات
#         if self.selected_customer_id:
#             stats = self.get_customer_statistics(self.selected_customer_id)
#         else:
#             stats = self.db_manager.get_statistics()
        
#         currency = self.config.get("currency", "ريال")
        
#         # عنوان القسم
#         title = ctk.CTkLabel(
#             self.stats_container,
#             text="الإحصائيات العامة",
#             font=ctk.CTkFont(size=20, weight="bold"),
#             anchor="e"
#         )
#         title.pack(fill="x", pady=(10, 15), padx=10)
        
#         # الإحصائيات
#         stats_data = [
#             ("إجمالي العملاء", str(stats['customers_count']), "#3B8ED0"),
#             ("إجمالي الديون", f"{stats['total_debts']:,.2f} {currency}", "#E74C3C"),
#             ("إجمالي المدفوعات", f"{stats['total_payments']:,.2f} {currency}", "#2ECC71"),
#             ("الرصيد المتبقي", f"{stats['remaining_balance']:,.2f} {currency}", "#F39C12"),
#             ("إجمالي الإيرادات", f"{stats['total_revenues']:,.2f} {currency}", "#2ECC71"),
#             ("إجمالي المصروفات", f"{stats['total_expenses']:,.2f} {currency}", "#E74C3C"),
#             ("صافي الربح", f"{(stats['total_revenues'] - stats['total_expenses']):,.2f} {currency}", 
#              "#2ECC71" if stats['total_revenues'] >= stats['total_expenses'] else "#E74C3C"),
#         ]
        
#         for label_text, value_text, color in stats_data:
#             self.create_stat_row(self.stats_container, label_text, value_text, color)
    
#     def get_customer_statistics(self, customer_id):
#         """الحصول على إحصائيات عميل محدد"""
#         conn = self.db_manager.get_connection()
#         cursor = conn.cursor()
        
#         # إجمالي الديون
#         cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM debts WHERE customer_id = ?", (customer_id,))
#         total_debts = cursor.fetchone()['total']
        
#         # إجمالي المدفوعات
#         cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM payments WHERE customer_id = ?", (customer_id,))
#         total_payments = cursor.fetchone()['total']
        
#         conn.close()
        
#         return {
#             'customers_count': 1,
#             'total_debts': total_debts,
#             'total_payments': total_payments,
#             'remaining_balance': total_debts - total_payments,
#             'total_revenues': 0,
#             'total_expenses': 0
#         }
    
#     def create_stat_row(self, parent, label_text, value_text, color):
#         """إنشاء صف إحصائية"""
#         row_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=8)
#         row_frame.pack(fill="x", pady=5, padx=10)
        
#         value = ctk.CTkLabel(
#             row_frame,
#             text=value_text,
#             font=ctk.CTkFont(size=14, weight="bold"),
#             text_color=color
#         )
#         value.pack(side="left", padx=20, pady=12)
        
#         label = ctk.CTkLabel(
#             row_frame,
#             text=label_text,
#             font=ctk.CTkFont(size=14, weight="bold"),
#             anchor="e"
#         )
#         label.pack(side="right", padx=20, pady=12)
    
#     def create_quick_reports(self, parent):
#         """إنشاء تقارير سريعة"""
#         reports_frame = ctk.CTkFrame(parent, fg_color="transparent")
#         reports_frame.pack(fill="x", padx=10, pady=20)
        
#         # عنوان القسم
#         title = ctk.CTkLabel(
#             reports_frame,
#             text="تقارير سريعة",
#             font=ctk.CTkFont(size=20, weight="bold"),
#             anchor="e"
#         )
#         title.pack(fill="x", pady=(0, 15))
        
#         # أزرار التقارير - بأحجام محسنة
#         reports = [
#             ("📅 تقرير اليوم", self.today_report, "#3B8ED0"),
#             ("📊 تقرير الأسبوع", self.week_report, "#2ECC71"),
#             ("📈 تقرير الشهر", self.month_report, "#F39C12"),
#             ("🎯 تقرير مخصص", self.custom_report, "#9B59B6"),
#         ]
        
#         for text, command, color in reports:
#             btn = ctk.CTkButton(
#                 reports_frame,
#                 text=text,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 height=55,
#                 fg_color=color,
#                 command=command
#             )
#             btn.pack(fill="x", pady=5)
    
#     def create_export_buttons(self, parent):
#         """إنشاء أزرار التصدير والمشاركة"""
#         export_frame = ctk.CTkFrame(parent, fg_color="transparent")
#         export_frame.pack(fill="x", padx=10, pady=20)
        
#         # عنوان القسم
#         title = ctk.CTkLabel(
#             export_frame,
#             text="تصدير ومشاركة التقارير",
#             font=ctk.CTkFont(size=20, weight="bold"),
#             anchor="e"
#         )
#         title.pack(fill="x", pady=(0, 15))
        
#         # أزرار التصدير - بأحجام محسنة
#         export_buttons = [
#             ("📄 تصدير PDF", self.export_pdf, "#E74C3C"),
#             ("📊 تصدير Excel", self.export_excel, "#2ECC71"),
#             ("🖨️ طباعة التقرير", self.print_report, "#3498db"),
#             ("📱 مشاركة التقرير", self.share_report, "#9b59b6"),
#             ("💾 نسخة احتياطية", self.create_backup, "#3B8ED0"),
#         ]
        
#         for text, command, color in export_buttons:
#             btn = ctk.CTkButton(
#                 export_frame,
#                 text=text,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 height=55,
#                 fg_color=color,
#                 command=command
#             )
#             btn.pack(fill="x", pady=5)
    
#     def refresh_stats(self):
#         """تحديث الإحصائيات"""
#         self.create_main_stats()
    
#     def today_report(self):
#         """تقرير اليوم"""
#         today = datetime.now().strftime("%Y-%m-%d")
#         self.generate_report(today, today, "تقرير اليوم")
    
#     def week_report(self):
#         """تقرير الأسبوع"""
#         today = datetime.now()
#         week_ago = today - timedelta(days=7)
#         self.generate_report(
#             week_ago.strftime("%Y-%m-%d"),
#             today.strftime("%Y-%m-%d"),
#             "تقرير الأسبوع"
#         )
    
#     def month_report(self):
#         """تقرير الشهر"""
#         today = datetime.now()
#         month_ago = today - timedelta(days=30)
#         self.generate_report(
#             month_ago.strftime("%Y-%m-%d"),
#             today.strftime("%Y-%m-%d"),
#             "تقرير الشهر"
#         )
    
#     def custom_report(self):
#         """تقرير مخصص"""
#         messagebox.showinfo(
#             "تقرير مخصص",
#             "يمكنك تحديد تاريخ البداية والنهاية لإنشاء تقرير مخصص"
#         )
    
#     def generate_report(self, start_date, end_date, report_name):
#         """إنشاء تقرير"""
#         # نافذة التقرير
#         report_window = ctk.CTkToplevel(self.frame)
#         report_window.title(report_name)
#         report_window.geometry("800x600")
        
#         # عنوان التقرير
#         title = ctk.CTkLabel(
#             report_window,
#             text=f"{report_name}\nمن {start_date} إلى {end_date}",
#             font=ctk.CTkFont(size=20, weight="bold")
#         )
#         title.pack(pady=20)
        
#         # محتوى التقرير
#         content_frame = ctk.CTkScrollableFrame(report_window)
#         content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
#         currency = self.config.get("currency", "ريال")
        
#         # الإيرادات في الفترة
#         revenues = self.db_manager.get_revenues(start_date, end_date)
#         total_revenues = sum(r['amount'] for r in revenues)
        
#         revenues_label = ctk.CTkLabel(
#             content_frame,
#             text=f"الإيرادات: {total_revenues:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color="#2ECC71"
#         )
#         revenues_label.pack(fill="x", pady=10)
        
#         # المصروفات في الفترة
#         expenses = self.db_manager.get_expenses(start_date, end_date)
#         total_expenses = sum(e['amount'] for e in expenses)
        
#         expenses_label = ctk.CTkLabel(
#             content_frame,
#             text=f"المصروفات: {total_expenses:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color="#E74C3C"
#         )
#         expenses_label.pack(fill="x", pady=10)
        
#         # الصافي
#         net = total_revenues - total_expenses
#         net_color = "#2ECC71" if net >= 0 else "#E74C3C"
        
#         net_label = ctk.CTkLabel(
#             content_frame,
#             text=f"الصافي: {net:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color=net_color
#         )
#         net_label.pack(fill="x", pady=10)
        
#         # المدفوعات في الفترة
#         conn = self.db_manager.get_connection()
#         cursor = conn.cursor()
        
#         query = """
#             SELECT SUM(amount) as total
#             FROM payments
#             WHERE DATE(payment_date) BETWEEN ? AND ?
#         """
#         params = [start_date, end_date]
        
#         if self.selected_customer_id:
#             query += " AND customer_id = ?"
#             params.append(self.selected_customer_id)
        
#         cursor.execute(query, params)
#         result = cursor.fetchone()
#         total_payments = result['total'] if result['total'] else 0
#         conn.close()
        
#         payments_label = ctk.CTkLabel(
#             content_frame,
#             text=f"المدفوعات المحصلة: {total_payments:,.2f} {currency}",
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color="#2ECC71"
#         )
#         payments_label.pack(fill="x", pady=10)
    
#     def export_pdf(self):
#         """تصدير PDF مع دعم العربية الكامل"""
#         try:
#             from reportlab.lib.pagesizes import A4
#             from reportlab.pdfgen import canvas
#             from reportlab.pdfbase import pdfmetrics
#             from reportlab.pdfbase.ttfonts import TTFont
#             from reportlab.lib.utils import simpleSplit
#             from arabic_reshaper import reshape
#             from bidi.algorithm import get_display
            
#             # تسجيل خط عربي
#             font_path = self.find_arabic_font()
#             if font_path:
#                 pdfmetrics.registerFont(TTFont('Arabic', font_path))
#             else:
#                 messagebox.showwarning("تنبيه", "لم يتم العثور على خط عربي. سيتم استخدام الخط الافتراضي.")
#                 return
            
#             # تحديد مسار الحفظ
#             filename = filedialog.asksaveasfilename(
#                 defaultextension=".pdf",
#                 filetypes=[("PDF files", "*.pdf")],
#                 initialfile=f"تقرير_{datetime.now().strftime('%Y%m%d')}.pdf"
#             )
            
#             if not filename:
#                 return
            
#             # إنشاء PDF
#             c = canvas.Canvas(filename, pagesize=A4)
#             width, height = A4
            
#             # عنوان التقرير
#             title = "تقرير نظام إدارة الديون"
#             reshaped_title = reshape(title)
#             bidi_title = get_display(reshaped_title)
            
#             c.setFont("Arabic", 20)
#             c.drawRightString(width - 50, height - 50, bidi_title)
            
#             # التاريخ
#             date_text = f"التاريخ: {datetime.now().strftime('%Y-%m-%d')}"
#             reshaped_date = reshape(date_text)
#             bidi_date = get_display(reshaped_date)
            
#             c.setFont("Arabic", 12)
#             c.drawRightString(width - 50, height - 80, bidi_date)
            
#             # الإحصائيات
#             stats = self.db_manager.get_statistics()
#             currency = self.config.get("currency", "ريال")
            
#             y = height - 120
#             c.setFont("Arabic", 14)
            
#             stats_text = [
#                 f"إجمالي العملاء: {stats['customers_count']}",
#                 f"إجمالي الديون: {stats['total_debts']:,.2f} {currency}",
#                 f"إجمالي المدفوعات: {stats['total_payments']:,.2f} {currency}",
#                 f"الرصيد المتبقي: {stats['remaining_balance']:,.2f} {currency}",
#                 f"إجمالي الإيرادات: {stats['total_revenues']:,.2f} {currency}",
#                 f"إجمالي المصروفات: {stats['total_expenses']:,.2f} {currency}",
#                 f"صافي الربح: {(stats['total_revenues'] - stats['total_expenses']):,.2f} {currency}",
#             ]
            
#             for text in stats_text:
#                 reshaped_text = reshape(text)
#                 bidi_text = get_display(reshaped_text)
#                 c.drawRightString(width - 50, y, bidi_text)
#                 y -= 25
            
#             c.save()
            
#             messagebox.showinfo("نجح", f"تم تصدير التقرير بنجاح إلى:\n{filename}")
            
#         except ImportError:
#             messagebox.showwarning(
#                 "تنبيه",
#                 "مكتبات reportlab و arabic_reshaper و python-bidi غير مثبتة\n"
#                 "يمكنك تثبيتها عبر:\n"
#                 "pip install reportlab arabic-reshaper python-bidi"
#             )
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل تصدير PDF: {str(e)}")
    
#     def find_arabic_font(self):
#         """البحث عن خط عربي في النظام"""
#         possible_fonts = [
#             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
#             "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
#             "C:\\Windows\\Fonts\\arial.ttf",
#             "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
#         ]
        
#         for font in possible_fonts:
#             if os.path.exists(font):
#                 return font
        
#         return None
    
#     def export_excel(self):
#         """تصدير Excel"""
#         try:
#             import pandas as pd
#             from openpyxl import load_workbook
#             from openpyxl.styles import Font, Alignment, PatternFill
            
#             # تحديد مسار الحفظ
#             filename = filedialog.asksaveasfilename(
#                 defaultextension=".xlsx",
#                 filetypes=[("Excel files", "*.xlsx")],
#                 initialfile=f"تقرير_{datetime.now().strftime('%Y%m%d')}.xlsx"
#             )
            
#             if not filename:
#                 return
            
#             # إنشاء Excel
#             with pd.ExcelWriter(filename, engine='openpyxl') as writer:
#                 # العملاء
#                 customers = self.db_manager.get_all_customers()
#                 if customers:
#                     df_customers = pd.DataFrame(customers)
#                     df_customers.to_excel(writer, sheet_name='العملاء', index=False)
                
#                 # الديون
#                 debts = self.db_manager.get_all_debts()
#                 if debts:
#                     df_debts = pd.DataFrame(debts)
#                     df_debts.to_excel(writer, sheet_name='الديون', index=False)
                
#                 # الإيرادات
#                 revenues = self.db_manager.get_revenues()
#                 if revenues:
#                     df_revenues = pd.DataFrame(revenues)
#                     df_revenues.to_excel(writer, sheet_name='الإيرادات', index=False)
                
#                 # المصروفات
#                 expenses = self.db_manager.get_expenses()
#                 if expenses:
#                     df_expenses = pd.DataFrame(expenses)
#                     df_expenses.to_excel(writer, sheet_name='المصروفات', index=False)
            
#             # تنسيق الملف
#             workbook = load_workbook(filename)
#             for sheet_name in workbook.sheetnames:
#                 sheet = workbook[sheet_name]
                
#                 # تنسيق الرأس
#                 for cell in sheet[1]:
#                     cell.font = Font(bold=True, size=12)
#                     cell.alignment = Alignment(horizontal='center')
#                     cell.fill = PatternFill(start_color="3B8ED0", end_color="3B8ED0", fill_type="solid")
                
#                 # ضبط عرض الأعمدة
#                 for column in sheet.columns:
#                     max_length = 0
#                     column_letter = column[0].column_letter
#                     for cell in column:
#                         try:
#                             if len(str(cell.value)) > max_length:
#                                 max_length = len(cell.value)
#                         except:
#                             pass
#                     adjusted_width = min(max_length + 2, 50)
#                     sheet.column_dimensions[column_letter].width = adjusted_width
            
#             workbook.save(filename)
            
#             messagebox.showinfo("نجح", f"تم تصدير البيانات بنجاح إلى:\n{filename}")
            
#         except ImportError:
#             messagebox.showwarning(
#                 "تنبيه",
#                 "مكتبات pandas و openpyxl غير مثبتة\nيمكنك تثبيتها عبر: pip install pandas openpyxl"
#             )
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل تصدير Excel: {str(e)}")
    
#     def print_report(self):
#         """طباعة التقرير"""
#         try:
#             # إنشاء ملف PDF مؤقت
#             temp_file = os.path.join(tempfile.gettempdir(), f"temp_report_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf")
            
#             # تصدير إلى PDF
#             self.export_pdf_to_file(temp_file)
            
#             # فتح ملف PDF للطباعة
#             if platform.system() == 'Windows':
#                 os.startfile(temp_file, "print")
#             elif platform.system() == 'Darwin':  # macOS
#                 subprocess.run(['open', temp_file])
#             else:  # Linux
#                 subprocess.run(['xdg-open', temp_file])
            
#             messagebox.showinfo("طباعة", "تم فتح التقرير للطباعة")
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل طباعة التقرير: {str(e)}")
    
#     def share_report(self):
#         """مشاركة التقرير"""
#         try:
#             # إنشاء ملف PDF مؤقت
#             temp_file = os.path.join(tempfile.gettempdir(), f"report_{datetime.now().strftime('%Y%m%d')}.pdf")
            
#             # تصدير إلى PDF
#             self.export_pdf_to_file(temp_file)
            
#             # فتح مدير الملفات لمشاركة الملف
#             if platform.system() == 'Windows':
#                 subprocess.run(['explorer', '/select,', temp_file])
#             elif platform.system() == 'Darwin':  # macOS
#                 subprocess.run(['open', '-R', temp_file])
#             else:  # Linux
#                 subprocess.run(['xdg-open', os.path.dirname(temp_file)])
            
#             messagebox.showinfo(
#                 "مشاركة",
#                 f"تم حفظ التقرير في:\n{temp_file}\n\n"
#                 "يمكنك الآن مشاركته عبر واتساب أو تليجرام أو أي تطبيق آخر"
#             )
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل مشاركة التقرير: {str(e)}")
    
#     def export_pdf_to_file(self, filename):
#         """تصدير PDF إلى ملف محدد"""
#         from reportlab.lib.pagesizes import A4
#         from reportlab.pdfgen import canvas
#         from reportlab.pdfbase import pdfmetrics
#         from reportlab.pdfbase.ttfonts import TTFont
#         from arabic_reshaper import reshape
#         from bidi.algorithm import get_display
        
#         # تسجيل خط عربي
#         font_path = self.find_arabic_font()
#         if font_path:
#             pdfmetrics.registerFont(TTFont('Arabic', font_path))
        
#         # إنشاء PDF
#         c = canvas.Canvas(filename, pagesize=A4)
#         width, height = A4
        
#         # عنوان التقرير
#         title = "تقرير نظام إدارة الديون"
#         reshaped_title = reshape(title)
#         bidi_title = get_display(reshaped_title)
        
#         c.setFont("Arabic", 20)
#         c.drawRightString(width - 50, height - 50, bidi_title)
        
#         # الإحصائيات
#         stats = self.db_manager.get_statistics()
#         currency = self.config.get("currency", "ريال")
        
#         y = height - 100
#         c.setFont("Arabic", 14)
        
#         stats_text = [
#             f"إجمالي العملاء: {stats['customers_count']}",
#             f"إجمالي الديون: {stats['total_debts']:,.2f} {currency}",
#             f"إجمالي المدفوعات: {stats['total_payments']:,.2f} {currency}",
#         ]
        
#         for text in stats_text:
#             reshaped_text = reshape(text)
#             bidi_text = get_display(reshaped_text)
#             c.drawRightString(width - 50, y, bidi_text)
#             y -= 25
        
#         c.save()
    
#     def create_backup(self):
#         """إنشاء نسخة احتياطية"""
#         try:
#             backup_file = self.db_manager.create_backup()
#             messagebox.showinfo("نجح", f"تم إنشاء النسخة الاحتياطية بنجاح:\n{backup_file}")
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل إنشاء النسخة الاحتياطية: {str(e)}")
    
#     def show(self):
#         """عرض الصفحة"""
#         self.frame.grid(row=0, column=0, sticky="nsew")
    
#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()
# """
# نظام التقارير المحسن - Enhanced Reports System
# نسخة محسنة مع دعم كامل للعربية، جداول منسقة، وفلاتر التاريخ
# """

# import customtkinter as ctk
# from tkinter import messagebox, filedialog, ttk
# from datetime import datetime, timedelta
# import os
# import tempfile
# import platform
# import subprocess

# class ReportsPage:
#     """صفحة التقارير المحسنة"""
    
#     def __init__(self, parent, db_manager, config):
#         self.parent = parent
#         self.db_manager = db_manager
#         self.config = config
#         self.selected_customer_id = None
#         self.store_name = self.config.get("store_name", "متجري")
        
#         # إنشاء الإطار الرئيسي
#         self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         # بناء الواجهة
#         self.build_ui()
    
#     def build_ui(self):
#         """بناء واجهة صفحة التقارير المحسنة"""
#         self.frame.grid_columnconfigure(0, weight=1)
#         self.frame.grid_rowconfigure(1, weight=1)
        
#         # العنوان
#         self.create_header()
        
#         # محتوى التقارير
#         self.create_reports_content()
    
#     def create_header(self):
#         """إنشاء العنوان - RTL"""
#         header_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
#         header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
#         header_frame.grid_columnconfigure(0, weight=1)
        
#         # العنوان الرئيسي (يمين)
#         title = ctk.CTkLabel(
#             header_frame,
#             text="📊 نظام التقارير والإحصائيات",
#             font=ctk.CTkFont(size=28, weight="bold")
#         )
#         title.grid(row=0, column=1, padx=20, sticky="e")
        
#         # زر تحديث (يسار)
#         refresh_btn = ctk.CTkButton(
#             header_frame,
#             text="🔄 تحديث",
#             font=ctk.CTkFont(size=14, weight="bold"),
#             height=45,
#             width=120,
#             fg_color="#3B8ED0",
#             command=self.refresh_stats
#         )
#         refresh_btn.grid(row=0, column=0, padx=20, sticky="w")
    
#     def create_reports_content(self):
#         """إنشاء محتوى التقارير"""
#         content_frame = ctk.CTkScrollableFrame(self.frame, corner_radius=15)
#         content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        
#         # فلتر حسب العميل والتاريخ
#         self.create_advanced_filters(content_frame)
        
#         # أزرار التقارير الرئيسية - في صف واحد
#         self.create_main_report_buttons(content_frame)
        
#         # جدول التقرير
#         self.create_report_table(content_frame)
        
#         # أزرار الإجراءات - في صف واحد
#         self.create_action_buttons(content_frame)
        
#         # الإحصائيات السريعة
#         self.create_quick_stats(content_frame)
    
#     def create_advanced_filters(self, parent):
#         """إنشاء فلاتر متقدمة"""
#         filter_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
#         filter_frame.pack(fill="x", padx=10, pady=10)
        
#         # عنوان الفلاتر
#         title = ctk.CTkLabel(
#             filter_frame,
#             text="🔍 فلاتر البحث",
#             font=ctk.CTkFont(size=16, weight="bold")
#         )
#         title.pack(pady=10)
        
#         # صف الفلاتر
#         filters_row = ctk.CTkFrame(filter_frame, fg_color="transparent")
#         filters_row.pack(fill="x", padx=20, pady=10)
        
#         # فلتر العميل
#         ctk.CTkLabel(
#             filters_row,
#             text="العميل:",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=80
#         ).pack(side="right", padx=10, pady=5)
        
#         # قائمة العملاء
#         customers = self.db_manager.get_all_customers()
#         customer_names = ["جميع العملاء"] + [c['name'] for c in customers]
        
#         self.customer_filter = ctk.CTkComboBox(
#             filters_row,
#             values=customer_names,
#             width=200,
#             height=35,
#             font=ctk.CTkFont(size=13),
#             command=self.apply_customer_filter
#         )
#         self.customer_filter.set("جميع العملاء")
#         self.customer_filter.pack(side="right", padx=10, pady=5)
        
#         # فلتر التاريخ من
#         ctk.CTkLabel(
#             filters_row,
#             text="من تاريخ:",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=80
#         ).pack(side="right", padx=30, pady=5)
        
#         # تاريخ افتراضي - اليوم
#         today = datetime.now().strftime("%Y-%m-%d")
#         self.date_from_filter = ctk.CTkEntry(
#             filters_row,
#             placeholder_text=today,
#             width=120,
#             height=35,
#             font=ctk.CTkFont(size=13)
#         )
#         self.date_from_filter.pack(side="right", padx=10, pady=5)
        
#         # فلتر التاريخ إلى
#         ctk.CTkLabel(
#             filters_row,
#             text="إلى تاريخ:",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             width=80
#         ).pack(side="right", padx=30, pady=5)
        
#         self.date_to_filter = ctk.CTkEntry(
#             filters_row,
#             placeholder_text=today,
#             width=120,
#             height=35,
#             font=ctk.CTkFont(size=13)
#         )
#         self.date_to_filter.pack(side="right", padx=10, pady=5)
        
#         # زر تطبيق الفلاتر
#         apply_filter_btn = ctk.CTkButton(
#             filters_row,
#             text="🔍 تطبيق",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             height=35,
#             width=100,
#             fg_color="#2ECC71",
#             command=self.apply_all_filters
#         )
#         apply_filter_btn.pack(side="right", padx=20, pady=5)
        
#         # زر مسح الفلاتر
#         clear_filter_btn = ctk.CTkButton(
#             filters_row,
#             text="🗑️ مسح",
#             font=ctk.CTkFont(size=13, weight="bold"),
#             height=35,
#             width=100,
#             fg_color="#E74C3C",
#             command=self.clear_all_filters
#         )
#         clear_filter_btn.pack(side="right", padx=10, pady=5)
    
#     def create_main_report_buttons(self, parent):
#         """إنشاء أزرار التقارير الرئيسية - في صف واحد"""
#         buttons_frame = ctk.CTkFrame(parent, fg_color="transparent")
#         buttons_frame.pack(fill="x", padx=10, pady=15)
        
#         # عنوان الأزرار
#         title = ctk.CTkLabel(
#             buttons_frame,
#             text="📋 التقارير السريعة",
#             font=ctk.CTkFont(size=18, weight="bold")
#         )
#         title.pack(pady=(0, 10))
        
#         # صف الأزرار - أكثر من أربعة أزرار
#         buttons_row = ctk.CTkFrame(buttons_frame, fg_color="transparent")
#         buttons_row.pack(fill="x")
        
#         # تعريف الأزرار
#         buttons = [
#             ("📅 تقرير اليوم", self.today_report, "#3B8ED0"),
#             ("📊 تقرير الأسبوع", self.week_report, "#2ECC71"),
#             ("📈 تقرير الشهر", self.month_report, "#F39C12"),
#             ("🗓️ تقرير مخصص", self.custom_report, "#9B59B6"),
#             ("👥 تقرير العملاء", self.customers_report, "#E67E22"),
#             ("💰 تقرير الديون", self.debts_report, "#E74C3C"),
#         ]
        
#         # توزيع الأزرار بالتساوي
#         for i, (text, command, color) in enumerate(buttons):
#             btn = ctk.CTkButton(
#                 buttons_row,
#                 text=text,
#                 font=ctk.CTkFont(size=12, weight="bold"),
#                 height=50,
#                 fg_color=color,
#                 corner_radius=8,
#                 command=command
#             )
#             btn.pack(side="right", padx=5, pady=5, fill="x", expand=True)
    
#     def create_report_table(self, parent):
#         """إنشاء جدول التقرير"""
#         table_frame = ctk.CTkFrame(parent, fg_color="transparent")
#         table_frame.pack(fill="both", expand=True, padx=10, pady=15)
        
#         # عنوان الجدول
#         title = ctk.CTkLabel(
#             table_frame,
#             text="📋 تفاصيل التقرير",
#             font=ctk.CTkFont(size=18, weight="bold")
#         )
#         title.pack(pady=(0, 10))
        
#         # إنشاء الجدول مع Treeview
#         self.create_treeview_table(table_frame)
    
#     def create_treeview_table(self, parent):
#         """إنشاء جدول Treeview مع دعم العربية"""
#         # إعداد الجدول
#         columns = ("اسم العميل", "التاريخ", "الدين", "الدفعة", "الرصيد")
        
#         # إنشاء Treeview
#         style = ttk.Style()
#         style.theme_use("clam")
        
#         # تطبيق نمط RTL
#         self.tree_frame = ctk.CTkFrame(parent, fg_color=("white", "#2B2B2B"))
#         self.tree_frame.pack(fill="both", expand=True)
        
#         self.tree = ttk.Treeview(
#             self.tree_frame,
#             columns=columns,
#             show="headings",
#             height=12
#         )
        
#         # تنسيق الأعمدة
#         for col in columns:
#             self.tree.heading(col, text=col, anchor="e")
#             self.tree.column(col, anchor="e", width=150)
        
#         # تمرير عمودي
#         scrollbar_y = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.tree.yview)
#         self.tree.configure(yscrollcommand=scrollbar_y.set)
        
#         # تمرير أفقي
#         scrollbar_x = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.tree.xview)
#         self.tree.configure(xscrollcommand=scrollbar_x.set)
        
#         # وضع الجدول
#         self.tree.pack(side="right", fill="both", expand=True)
#         scrollbar_y.pack(side="left", fill="y")
#         scrollbar_x.pack(side="bottom", fill="x")
        
#         # تحميل البيانات الافتراضية
#         self.load_default_data()
    
#     def create_action_buttons(self, parent):
#         """إنشاء أزرار الإجراءات - في صف واحد"""
#         actions_frame = ctk.CTkFrame(parent, fg_color="transparent")
#         actions_frame.pack(fill="x", padx=10, pady=15)
        
#         # عنوان الأزرار
#         title = ctk.CTkLabel(
#             actions_frame,
#             text="⚡ إجراءات سريعة",
#             font=ctk.CTkFont(size=18, weight="bold")
#         )
#         title.pack(pady=(0, 10))
        
#         # صف الأزرار - أكثر من أربعة أزرار
#         actions_row = ctk.CTkFrame(actions_frame, fg_color="transparent")
#         actions_row.pack(fill="x")
        
#         # تعريف أزرار الإجراءات
#         action_buttons = [
#             ("🖨️ طباعة", self.print_enhanced_report, "#3498db"),
#             ("📄 تصدير PDF", self.export_pdf_enhanced, "#E74C3C"),
#             ("📊 تصدير Excel", self.export_excel_enhanced, "#2ECC71"),
#             ("📱 مشاركة", self.share_enhanced_report, "#9B59B6"),
#             ("💾 نسخة احتياطية", self.create_backup_enhanced, "#F39C12"),
#             ("📧 إرسال", self.email_report, "#8E44AD"),
#         ]
        
#         # توزيع الأزرار بالتساوي
#         for text, command, color in action_buttons:
#             btn = ctk.CTkButton(
#                 actions_row,
#                 text=text,
#                 font=ctk.CTkFont(size=12, weight="bold"),
#                 height=45,
#                 fg_color=color,
#                 corner_radius=8,
#                 command=command
#             )
#             btn.pack(side="right", padx=5, pady=5, fill="x", expand=True)
    
#     def create_quick_stats(self, parent):
#         """إنشاء الإحصائيات السريعة"""
#         stats_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
#         stats_frame.pack(fill="x", padx=10, pady=15)
        
#         # عنوان الإحصائيات
#         title = ctk.CTkLabel(
#             stats_frame,
#             text="📈 الإحصائيات السريعة",
#             font=ctk.CTkFont(size=18, weight="bold")
#         )
#         title.pack(pady=10)
        
#         # صف الإحصائيات
#         stats_row = ctk.CTkFrame(stats_frame, fg_color="transparent")
#         stats_row.pack(fill="x", padx=20, pady=10)
        
#         # الحصول على الإحصائيات
#         stats = self.db_manager.get_statistics()
#         currency = self.config.get("currency", "ريال")
        
#         # إنشاء بطاقات الإحصائيات
#         stat_cards = [
#             ("👥 العملاء", str(stats['customers_count']), "#3B8ED0"),
#             ("💰 إجمالي الديون", f"{stats['total_debts']:,.0f}", "#E74C3C"),
#             ("💵 المدفوعات", f"{stats['total_payments']:,.0f}", "#2ECC71"),
#             ("📊 الرصيد المتبقي", f"{stats['remaining_balance']:,.0f}", "#F39C12"),
#         ]
        
#         for label_text, value_text, color in stat_cards:
#             card = self.create_stat_card(stats_row, label_text, value_text, color)
#             card.pack(side="right", padx=5, pady=5, fill="x", expand=True)
    
#     def create_stat_card(self, parent, title, value, color):
#         """إنشاء بطاقة إحصائية"""
#         card_frame = ctk.CTkFrame(parent, fg_color="transparent")
        
#         # القيمة
#         value_label = ctk.CTkLabel(
#             card_frame,
#             text=value,
#             font=ctk.CTkFont(size=16, weight="bold"),
#             text_color=color
#         )
#         value_label.pack(pady=2)
        
#         # العنوان
#         title_label = ctk.CTkLabel(
#             card_frame,
#             text=title,
#             font=ctk.CTkFont(size=12),
#             anchor="e"
#         )
#         title_label.pack(pady=2)
        
#         return card_frame
    
#     def load_default_data(self):
#         """تحميل البيانات الافتراضية في الجدول"""
#         # مسح البيانات الموجودة
#         for item in self.tree.get_children():
#             self.tree.delete(item)
        
#         # جلب بيانات من قاعدة البيانات
#         data = self.get_filtered_data()
        
#         # إضافة البيانات إلى الجدول
#         for row in data:
#             self.tree.insert("", "end", values=row)
    
#     def get_filtered_data(self):
#         """الحصول على البيانات المفلترة"""
#         conn = self.db_manager.get_connection()
#         cursor = conn.cursor()
        
#         # بناء الاستعلام
#         query = """
#             SELECT 
#                 c.name as customer_name,
#                 COALESCE(d.debt_date, '') as debt_date,
#                 COALESCE(d.amount, 0) as debt_amount,
#                 COALESCE(p.amount, 0) as payment_amount,
#                 COALESCE(d.amount, 0) - COALESCE(p.amount, 0) as remaining_balance
#             FROM customers c
#             LEFT JOIN (
#                 SELECT customer_id, SUM(amount) as amount, debt_date
#                 FROM debts 
#                 GROUP BY customer_id
#             ) d ON c.id = d.customer_id
#             LEFT JOIN (
#                 SELECT customer_id, SUM(amount) as amount, payment_date
#                 FROM payments 
#                 GROUP BY customer_id
#             ) p ON c.id = p.customer_id
#         """
        
#         params = []
        
#         # إضافة فلتر العميل
#         if self.selected_customer_id:
#             query += " WHERE c.id = ?"
#             params.append(self.selected_customer_id)
        
#         query += " ORDER BY c.name"
        
#         cursor.execute(query, params)
#         results = cursor.fetchall()
#         conn.close()
        
#         # تنسيق البيانات للعرض
#         formatted_data = []
#         for row in results:
#             formatted_row = (
#                 row['customer_name'],
#                 row['debt_date'],
#                 f"{row['debt_amount']:,.2f}",
#                 f"{row['payment_amount']:,.2f}",
#                 f"{row['remaining_balance']:,.2f}"
#             )
#             formatted_data.append(formatted_row)
        
#         return formatted_data
    
#     def apply_customer_filter(self, choice):
#         """تطبيق فلتر العميل"""
#         if choice == "جميع العملاء":
#             self.selected_customer_id = None
#         else:
#             customers = self.db_manager.get_all_customers()
#             for customer in customers:
#                 if customer['name'] == choice:
#                     self.selected_customer_id = customer['id']
#                     break
    
#     def apply_all_filters(self):
#         """تطبيق جميع الفلاتر"""
#         self.load_default_data()
#         messagebox.showinfo("تم التطبيق", "تم تطبيق الفلاتر بنجاح")
    
#     def clear_all_filters(self):
#         """مسح جميع الفلاتر"""
#         self.customer_filter.set("جميع العملاء")
#         self.date_from_filter.delete(0, "end")
#         self.date_to_filter.delete(0, "end")
#         self.selected_customer_id = None
#         self.load_default_data()
    
#     def refresh_stats(self):
#         """تحديث الإحصائيات"""
#         self.create_quick_stats(self.frame)
#         self.load_default_data()
    
#     # وظائف التقارير السريعة
#     def today_report(self):
#         """تقرير اليوم"""
#         today = datetime.now().strftime("%Y-%m-%d")
#         self.generate_filtered_report(today, today, f"تقرير اليوم - {today}")
    
#     def week_report(self):
#         """تقرير الأسبوع"""
#         today = datetime.now()
#         week_ago = today - timedelta(days=7)
#         self.generate_filtered_report(
#             week_ago.strftime("%Y-%m-%d"),
#             today.strftime("%Y-%m-%d"),
#             f"تقرير الأسبوع ({week_ago.strftime('%Y-%m-%d')} إلى {today.strftime('%Y-%m-%d')})"
#         )
    
#     def month_report(self):
#         """تقرير الشهر"""
#         today = datetime.now()
#         month_ago = today - timedelta(days=30)
#         self.generate_filtered_report(
#             month_ago.strftime("%Y-%m-%d"),
#             today.strftime("%Y-%m-%d"),
#             f"تقرير الشهر ({month_ago.strftime('%Y-%m-%d')} إلى {today.strftime('%Y-%m-%d')})"
#         )
    
#     def custom_report(self):
#         """تقرير مخصص"""
#         self.show_date_range_dialog()
    
#     def customers_report(self):
#         """تقرير العملاء"""
#         self.generate_filtered_report(None, None, "تقرير جميع العملاء")
    
#     def debts_report(self):
#         """تقرير الديون"""
#         self.generate_filtered_report(None, None, "تقرير الديون الشاملة")
    
#     def show_date_range_dialog(self):
#         """إظهار نافذة اختيار النطاق الزمني"""
#         dialog = ctk.CTkToplevel(self.frame)
#         dialog.title("تقرير مخصص")
#         dialog.geometry("400x300")
#         dialog.transient(self.frame)
#         dialog.grab_set()
        
#         # عنوان النافذة
#         title = ctk.CTkLabel(dialog, text="اختر النطاق الزمني", font=ctk.CTkFont(size=16, weight="bold"))
#         title.pack(pady=20)
        
#         # تاريخ البداية
#         from_frame = ctk.CTkFrame(dialog)
#         from_frame.pack(fill="x", padx=20, pady=10)
        
#         ctk.CTkLabel(from_frame, text="من تاريخ:").pack(side="right", padx=10)
#         from_entry = ctk.CTkEntry(from_frame, placeholder_text="YYYY-MM-DD", width=150)
#         from_entry.pack(side="right", padx=10)
        
#         # تاريخ النهاية
#         to_frame = ctk.CTkFrame(dialog)
#         to_frame.pack(fill="x", padx=20, pady=10)
        
#         ctk.CTkLabel(to_frame, text="إلى تاريخ:").pack(side="right", padx=10)
#         to_entry = ctk.CTkEntry(to_frame, placeholder_text="YYYY-MM-DD", width=150)
#         to_entry.pack(side="right", padx=10)
        
#         # أزرار التحكم
#         buttons_frame = ctk.CTkFrame(dialog)
#         buttons_frame.pack(fill="x", padx=20, pady=20)
        
#         def generate_custom():
#             from_date = from_entry.get()
#             to_date = to_entry.get()
#             if from_date and to_date:
#                 self.generate_filtered_report(from_date, to_date, f"تقرير مخصص ({from_date} إلى {to_date})")
#                 dialog.destroy()
#             else:
#                 messagebox.showwarning("تحذير", "يرجى إدخال التاريخين")
        
#         ctk.CTkButton(buttons_frame, text="إنشاء", fg_color="#2ECC71", command=generate_custom).pack(side="right", padx=10, pady=5)
#         ctk.CTkButton(buttons_frame, text="إلغاء", fg_color="#E74C3C", command=dialog.destroy).pack(side="right", padx=10, pady=5)
    
#     def generate_filtered_report(self, from_date, to_date, report_title):
#         """إنشاء تقرير مفلتر"""
#         # نافذة التقرير المحسنة
#         report_window = ctk.CTkToplevel(self.frame)
#         report_window.title(report_title)
#         report_window.geometry("900x700")
        
#         # عنوان التقرير مع معلومات المتجر
#         header_frame = ctk.CTkFrame(report_window, fg_color="#3B8ED0", corner_radius=0)
#         header_frame.pack(fill="x")
        
#         # اسم المتجر
#         store_label = ctk.CTkLabel(
#             header_frame,
#             text=f"🏪 {self.store_name}",
#             font=ctk.CTkFont(size=24, weight="bold"),
#             text_color="white"
#         )
#         store_label.pack(pady=10)
        
#         # عنوان التقرير
#         title_label = ctk.CTkLabel(
#             header_frame,
#             text=report_title,
#             font=ctk.CTkFont(size=18, weight="bold"),
#             text_color="white"
#         )
#         title_label.pack(pady=(0, 10))
        
#         # معلومات إضافية
#         info_frame = ctk.CTkFrame(report_window, fg_color=("#E8E8E8", "#2B2B2B"))
#         info_frame.pack(fill="x", padx=20, pady=10)
        
#         current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         info_text = f"تاريخ الطباعة: {current_time}"
#         if self.selected_customer_id:
#             customers = self.db_manager.get_all_customers()
#             for customer in customers:
#                 if customer['id'] == self.selected_customer_id:
#                     info_text += f" | العميل: {customer['name']}"
#                     break
        
#         info_label = ctk.CTkLabel(info_frame, text=info_text, font=ctk.CTkFont(size=12))
#         info_label.pack(pady=10)
        
#         # محتوى التقرير
#         content_frame = ctk.CTkScrollableFrame(report_window)
#         content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
#         # جدول البيانات المحسن
#         self.create_report_data_table(content_frame, from_date, to_date)
        
#         # إحصائيات التقرير
#         self.create_report_stats(content_frame, from_date, to_date)
    
#     def create_report_data_table(self, parent, from_date, to_date):
#         """إنشاء جدول بيانات التقرير"""
#         # عنوان الجدول
#         title = ctk.CTkLabel(
#             parent,
#             text="📋 تفاصيل البيانات",
#             font=ctk.CTkFont(size=16, weight="bold")
#         )
#         title.pack(pady=(0, 10))
        
#         # إنشاء جدول منفصل للتقرير
#         table_frame = ctk.CTkFrame(parent)
#         table_frame.pack(fill="both", expand=True, pady=10)
        
#         # إعداد الجدول
#         columns = ("اسم العميل", "التاريخ", "الدين", "الدفعة", "الرصيد")
        
#         report_tree = ttk.Treeview(
#             table_frame,
#             columns=columns,
#             show="headings",
#             height=10
#         )
        
#         # تنسيق الأعمدة
#         for col in columns:
#             report_tree.heading(col, text=col, anchor="e")
#             report_tree.column(col, anchor="e", width=140)
        
#         # تمرير
#         scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=report_tree.yview)
#         report_tree.configure(yscrollcommand=scrollbar.set)
        
#         # وضع الجدول
#         report_tree.pack(side="right", fill="both", expand=True)
#         scrollbar.pack(side="left", fill="y")
        
#         # جلب البيانات
#         data = self.get_filtered_report_data(from_date, to_date)
        
#         # إضافة البيانات
#         for row in data:
#             report_tree.insert("", "end", values=row)
    
#     def get_filtered_report_data(self, from_date, to_date):
#         """الحصول على بيانات التقرير المفلترة"""
#         conn = self.db_manager.get_connection()
#         cursor = conn.cursor()
        
#         query = """
#             SELECT 
#                 c.name as customer_name,
#                 COALESCE(d.debt_date, '') as debt_date,
#                 COALESCE(d.amount, 0) as debt_amount,
#                 COALESCE(p.amount, 0) as payment_amount,
#                 COALESCE(d.amount, 0) - COALESCE(p.amount, 0) as remaining_balance
#             FROM customers c
#             LEFT JOIN (
#                 SELECT customer_id, SUM(amount) as amount, debt_date
#                 FROM debts 
#                 WHERE (? IS NULL OR debt_date >= ?)
#                   AND (? IS NULL OR debt_date <= ?)
#                 GROUP BY customer_id
#             ) d ON c.id = d.customer_id
#             LEFT JOIN (
#                 SELECT customer_id, SUM(amount) as amount, payment_date
#                 FROM payments 
#                 WHERE (? IS NULL OR payment_date >= ?)
#                   AND (? IS NULL OR payment_date <= ?)
#                 GROUP BY customer_id
#             ) p ON c.id = p.customer_id
#         """
        
#         params = [from_date, from_date, to_date, to_date, from_date, from_date, to_date, to_date]
        
#         if self.selected_customer_id:
#             query += " WHERE c.id = ?"
#             params.append(self.selected_customer_id)
        
#         query += " ORDER BY c.name"
        
#         cursor.execute(query, params)
#         results = cursor.fetchall()
#         conn.close()
        
#         # تنسيق البيانات
#         formatted_data = []
#         for row in results:
#             formatted_row = (
#                 row['customer_name'],
#                 row['debt_date'],
#                 f"{row['debt_amount']:,.2f}",
#                 f"{row['payment_amount']:,.2f}",
#                 f"{row['remaining_balance']:,.2f}"
#             )
#             formatted_data.append(formatted_row)
        
#         return formatted_data
    
#     def create_report_stats(self, parent, from_date, to_date):
#         """إنشاء إحصائيات التقرير"""
#         stats_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
#         stats_frame.pack(fill="x", pady=15)
        
#         title = ctk.CTkLabel(
#             stats_frame,
#             text="📊 ملخص التقرير",
#             font=ctk.CTkFont(size=16, weight="bold")
#         )
#         title.pack(pady=10)
        
#         # حساب الإحصائيات
#         data = self.get_filtered_report_data(from_date, to_date)
#         currency = self.config.get("currency", "ريال")
        
#         total_debts = sum(float(row[2].replace(',', '')) for row in data if row[2] != '')
#         total_payments = sum(float(row[3].replace(',', '')) for row in data if row[3] != '')
#         total_balance = sum(float(row[4].replace(',', '')) for row in data if row[4] != '')
        
#         # عرض الإحصائيات
#         stats_row = ctk.CTkFrame(stats_frame, fg_color="transparent")
#         stats_row.pack(fill="x", padx=20, pady=10)
        
#         stat_items = [
#             ("💰 إجمالي الديون", f"{total_debts:,.2f} {currency}"),
#             ("💵 المدفوعات", f"{total_payments:,.2f} {currency}"),
#             ("📊 الرصيد المتبقي", f"{total_balance:,.2f} {currency}"),
#             ("👥 عدد المعاملات", str(len(data))),
#         ]
        
#         for label_text, value_text in stat_items:
#             stat_frame = ctk.CTkFrame(stats_row, fg_color="transparent")
#             stat_frame.pack(side="right", padx=10, pady=5, fill="x", expand=True)
            
#             ctk.CTkLabel(
#                 stat_frame,
#                 text=value_text,
#                 font=ctk.CTkFont(size=14, weight="bold"),
#                 text_color="#3B8ED0"
#             ).pack()
            
#             ctk.CTkLabel(
#                 stat_frame,
#                 text=label_text,
#                 font=ctk.CTkFont(size=12)
#             ).pack()
    
#     # وظائف الطباعة والتصدير المحسنة
#     def print_enhanced_report(self):
#         """طباعة التقرير المحسن مع عنوان المتجر"""
#         try:
#             # إنشاء ملف PDF مؤقت للطباعة
#             temp_file = os.path.join(tempfile.gettempdir(), f"print_report_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf")
            
#             # إنشاء محتوى الطباعة
#             self.create_printable_pdf(temp_file)
            
#             # فتح ملف PDF للطباعة
#             if platform.system() == 'Windows':
#                 os.startfile(temp_file, "print")
#             elif platform.system() == 'Darwin':  # macOS
#                 subprocess.run(['open', temp_file])
#             else:  # Linux
#                 subprocess.run(['xdg-open', temp_file])
            
#             messagebox.showinfo("طباعة", "تم فتح التقرير للطباعة في النظام الافتراضي")
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل طباعة التقرير: {str(e)}")
    
#     def create_printable_pdf(self, filename):
#         """إنشاء ملف PDF للطباعة"""
#         from reportlab.lib.pagesizes import A4
#         from reportlab.pdfgen import canvas
#         from reportlab.pdfbase import pdfmetrics
#         from reportlab.pdfbase.ttfonts import TTFont
#         from arabic_reshaper import reshape
#         from bidi.algorithm import get_display
        
#         # تسجيل خط عربي
#         font_path = self.find_arabic_font()
#         if font_path:
#             pdfmetrics.registerFont(TTFont('Arabic', font_path))
        
#         # إنشاء PDF
#         c = canvas.Canvas(filename, pagesize=A4)
#         width, height = A4
        
#         # إعداد الخط العربي
#         c.setFont("Arabic", 16)
        
#         # معلومات المتجر في أعلى التقرير
#         store_y = height - 50
#         reshaped_store = reshape(f"🏪 {self.store_name}")
#         bidi_store = get_display(reshaped_store)
#         c.drawRightString(width - 50, store_y, bidi_store)
        
#         # عنوان التقرير
#         report_title = "تقرير الديون والمدفوعات"
#         reshaped_title = reshape(report_title)
#         bidi_title = get_display(reshaped_title)
#         c.setFont("Arabic", 18)
#         c.drawRightString(width - 50, store_y - 30, bidi_title)
        
#         # معلومات إضافية
#         current_customer = "جميع العملاء"
#         if self.selected_customer_id:
#             customers = self.db_manager.get_all_customers()
#             for customer in customers:
#                 if customer['id'] == self.selected_customer_id:
#                     current_customer = customer['name']
#                     break
        
#         info_text = f"العميل: {current_customer} | التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
#         reshaped_info = reshape(info_text)
#         bidi_info = get_display(reshaped_info)
#         c.setFont("Arabic", 12)
#         c.drawRightString(width - 50, store_y - 55, bidi_info)
        
#         # رأس الجدول
#         headers = ["اسم العميل", "التاريخ", "الدين", "الدفعة", "الرصيد"]
#         y_position = height - 100
        
#         # رسم رأس الجدول
#         c.setFont("Arabic", 10)
#         for i, header in enumerate(headers):
#             x_position = width - 50 - (i * 120)
#             reshaped_header = reshape(header)
#             bidi_header = get_display(reshaped_header)
#             c.drawRightString(x_position, y_position, bidi_header)
        
#         # بيانات الجدول
#         data = self.get_filtered_data()
#         y_position -= 20
        
#         for row in data:
#             for i, value in enumerate(row):
#                 x_position = width - 50 - (i * 120)
#                 reshaped_value = reshape(str(value))
#                 bidi_value = get_display(reshaped_value)
#                 c.drawRightString(x_position, y_position, bidi_value)
#             y_position -= 15
#             if y_position < 50:  # صفحة جديدة
#                 c.showPage()
#                 y_position = height - 50
        
#         c.save()
    
#     def export_pdf_enhanced(self):
#         """تصدير PDF محسن"""
#         try:
#             filename = filedialog.asksaveasfilename(
#                 defaultextension=".pdf",
#                 filetypes=[("PDF files", "*.pdf")],
#                 initialfile=f"تقرير_محسن_{datetime.now().strftime('%Y%m%d')}.pdf"
#             )
            
#             if filename:
#                 self.create_printable_pdf(filename)
#                 messagebox.showinfo("نجح", f"تم تصدير التقرير بنجاح إلى:\n{filename}")
                
#         except ImportError:
#             messagebox.showwarning("تنبيه", "مكتبات reportlab و arabic_reshaper و python-bidi غير مثبتة")
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل تصدير PDF: {str(e)}")
    
#     def export_excel_enhanced(self):
#         """تصدير Excel محسن"""
#         try:
#             filename = filedialog.asksaveasfilename(
#                 defaultextension=".xlsx",
#                 filetypes=[("Excel files", "*.xlsx")],
#                 initialfile=f"تقرير_محسن_{datetime.now().strftime('%Y%m%d')}.xlsx"
#             )
            
#             if filename:
#                 import pandas as pd
#                 from openpyxl import Workbook
#                 from openpyxl.styles import Font, Alignment, PatternFill
#                 from openpyxl.utils.dataframe import dataframe_to_rows
                
#                 # إنشاء workbook جديد
#                 wb = Workbook()
                
#                 # إنشاء ورقة البيانات
#                 ws = wb.active
#                 ws.title = "تقرير الديون"
                
#                 # عنوان التقرير
#                 ws.merge_cells('A1:E1')
#                 ws['A1'] = f"{self.store_name} - تقرير الديون والمدفوعات"
#                 ws['A1'].font = Font(size=16, bold=True)
#                 ws['A1'].alignment = Alignment(horizontal='center')
                
#                 # معلومات إضافية
#                 current_customer = "جميع العملاء"
#                 if self.selected_customer_id:
#                     customers = self.db_manager.get_all_customers()
#                     for customer in customers:
#                         if customer['id'] == self.selected_customer_id:
#                             current_customer = customer['name']
#                             break
                
#                 ws.merge_cells('A2:E2')
#                 ws['A2'] = f"العميل: {current_customer} | تاريخ التصدير: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
#                 ws['A2'].font = Font(size=12)
#                 ws['A2'].alignment = Alignment(horizontal='center')
                
#                 # الرؤوس
#                 headers = ["اسم العميل", "التاريخ", "الدين", "الدفعة", "الرصيد"]
#                 for col, header in enumerate(headers, 1):
#                     ws.cell(row=3, column=col, value=header)
#                     ws.cell(row=3, column=col).font = Font(bold=True)
#                     ws.cell(row=3, column=col).fill = PatternFill(start_color="3B8ED0", end_color="3B8ED0", fill_type="solid")
#                     ws.cell(row=3, column=col).alignment = Alignment(horizontal='center')
                
#                 # البيانات
#                 data = self.get_filtered_data()
#                 for row_idx, row_data in enumerate(data, 4):
#                     for col_idx, value in enumerate(row_data, 1):
#                         ws.cell(row=row_idx, column=col_idx, value=value)
                
#                 # ضبط عرض الأعمدة
#                 for column in ws.columns:
#                     max_length = 0
#                     column_letter = column[0].column_letter
#                     for cell in column:
#                         try:
#                             if len(str(cell.value)) > max_length:
#                                 max_length = len(str(cell.value))
#                         except:
#                             pass
#                     adjusted_width = min(max_length + 2, 50)
#                     ws.column_dimensions[column_letter].width = adjusted_width
                
#                 wb.save(filename)
#                 messagebox.showinfo("نجح", f"تم تصدير البيانات بنجاح إلى:\n{filename}")
                
#         except ImportError:
#             messagebox.showwarning("تنبيه", "مكتبة pandas غير مثبتة")
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل تصدير Excel: {str(e)}")
    
#     def share_enhanced_report(self):
#         """مشاركة التقرير المحسن"""
#         try:
#             temp_file = os.path.join(tempfile.gettempdir(), f"shared_report_{datetime.now().strftime('%Y%m%d')}.pdf")
            
#             # إنشاء PDF للمشاركة
#             self.create_printable_pdf(temp_file)
            
#             # فتح مدير الملفات لمشاركة الملف
#             if platform.system() == 'Windows':
#                 subprocess.run(['explorer', '/select,', temp_file])
#             elif platform.system() == 'Darwin':  # macOS
#                 subprocess.run(['open', '-R', temp_file])
#             else:  # Linux
#                 subprocess.run(['xdg-open', os.path.dirname(temp_file)])
            
#             messagebox.showinfo(
#                 "مشاركة",
#                 f"تم حفظ التقرير في:\n{temp_file}\n\n"
#                 "يمكنك الآن مشاركته عبر واتساب أو تليجرام أو أي تطبيق آخر"
#             )
            
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل مشاركة التقرير: {str(e)}")
    
#     def create_backup_enhanced(self):
#         """إنشاء نسخة احتياطية محسنة"""
#         try:
#             backup_file = self.db_manager.create_backup()
#             messagebox.showinfo("نجح", f"تم إنشاء النسخة الاحتياطية بنجاح:\n{backup_file}")
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل إنشاء النسخة الاحتياطية: {str(e)}")
    
#     def email_report(self):
#         """إرسال التقرير بالإيميل"""
#         try:
#             messagebox.showinfo("إرسال", "سيتم إضافة وظيفة الإرسال بالإيميل قريباً")
#         except Exception as e:
#             messagebox.showerror("خطأ", f"فشل إرسال التقرير: {str(e)}")
    
#     def find_arabic_font(self):
#         """البحث عن خط عربي في النظام"""
#         possible_fonts = [
#             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
#             "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
#             "C:\\Windows\\Fonts\\arial.ttf",
#             "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
#         ]
        
#         for font in possible_fonts:
#             if os.path.exists(font):
#                 return font
        
#         return None
    
#     def show(self):
#         """عرض الصفحة"""
#         self.frame.grid(row=0, column=0, sticky="nsew")
    
#     def hide(self):
#         """إخفاء الصفحة"""
#         self.frame.grid_forget()


# # مثال على كيفية الاستخدام
# if __name__ == "__main__":
#     import customtkinter as ctk
    
#     # إعداد التطبيق
#     app = ctk.CTk()
#     app.title("نظام التقارير المحسن")
#     app.geometry("1200x800")
    
#     # إعداد قاعدة البيانات المؤقتة (مثال)
#     class MockDBManager:
#         def get_statistics(self):
#             return {
#                 'customers_count': 150,
#                 'total_debts': 2500000,
#                 'total_payments': 1800000,
#                 'remaining_balance': 700000,
#                 'total_revenues': 3000000,
#                 'total_expenses': 1200000
#             }
        
#         def get_all_customers(self):
#             return [
#                 {'id': 1, 'name': 'أحمد محمد'},
#                 {'id': 2, 'name': 'فاطمة علي'},
#                 {'id': 3, 'name': 'محمد حسن'}
#             ]
    
#     # إعداد الإعدادات
#     config = {
#         'store_name': 'متجر الأصدقاء',
#         'currency': 'ريال'
#     }
    
#     # إنشاء صفحة التقارير
#     db_manager = MockDBManager()
#     reports_page = ImprovedReportsPage(app, db_manager, config)
#     reports_page.show()
    
#     # تشغيل التطبيق
#     app.mainloop()
"""
نظام التقرير المبسط والواضح - Simple and Clear Reports System
نسخة مبسطة مع تقويم التاريخ وحفظ في ملف ورد
"""

import customtkinter as ctk
from tkinter import messagebox, filedialog, ttk
from tkcalendar import DateEntry
from datetime import datetime, timedelta
import os
import tempfile
import platform
import subprocess

class ReportsPage:
    """صفحة التقارير المبسطة"""
    
    def __init__(self, parent, db_manager, config):
        self.parent = parent
        self.db_manager = db_manager
        self.config = config
        self.selected_customer_id = None
        self.store_name = self.config.get("store_name", "متجري")
        
        # إنشاء الإطار الرئيسي
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        
        # بناء الواجهة
        self.build_ui()
    
    def build_ui(self):
        """بناء واجهة صفحة التقارير المبسطة"""
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_rowconfigure(1, weight=1)
        
        # العنوان
        self.create_header()
        
        # محتوى التقرير
        self.create_report_content()
    
    def create_header(self):
        """إنشاء العنوان"""
        header_frame = ctk.CTkFrame(self.frame, fg_color="#3B8ED0", corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_columnconfigure(1, weight=1)
        
        # زر تحديث (يسار)
        refresh_btn = ctk.CTkButton(
            header_frame,
            text="🔄 تحديث",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=100,
            fg_color="#2ECC71",
            command=self.refresh_report
        )
        refresh_btn.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        # العنوان الرئيسي (وسط)
        title = ctk.CTkLabel(
            header_frame,
            text="📊 نظام التقارير",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="white"
        )
        title.grid(row=0, column=1, padx=20, pady=10, sticky="nsew")
        
        # زر طباعة (يمين)
        print_btn = ctk.CTkButton(
            header_frame,
            text="🖨️ طباعة",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=100,
            fg_color="#E74C3C",
            command=self.print_to_word
        )
        print_btn.grid(row=0, column=2, padx=20, pady=10, sticky="e")

        # زر المشاركة (بجانب الطباعة)
        share_btn = ctk.CTkButton(
            header_frame,
            text="📱 مشاركة",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=100,
            fg_color="#9B59B6",
            command=self.share_report
        )
        share_btn.grid(row=0, column=3, padx=10, pady=10, sticky="e")
    
    def create_report_content(self):
        """إنشاء محتوى التقرير"""
        content_frame = ctk.CTkScrollableFrame(self.frame, corner_radius=15)
        content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        
        # الفلاتر
        self.create_filters(content_frame)
        
        # عرض التقرير
        self.create_report_display(content_frame)
    
    def create_filters(self, parent):
        """إنشاء الفلاتر المبسطة"""
        filter_frame = ctk.CTkFrame(parent, fg_color=("#E8E8E8", "#2B2B2B"), corner_radius=10)
        filter_frame.pack(fill="x", padx=10, pady=10)

        # عنوان الفلاتر
        title = ctk.CTkLabel(
            filter_frame,
            text="🔍 خيارات التقرير",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.pack(pady=10)

        # صف الفلاتر
        filters_row = ctk.CTkFrame(filter_frame, fg_color="transparent")
        filters_row.pack(fill="x", padx=20, pady=5)

        # فلتر العميل
        ctk.CTkLabel(
            filters_row,
            text="العميل:",
            font=ctk.CTkFont(size=14, weight="bold"),
            width=80
        ).pack(side="right", padx=10, pady=5)

        # قائمة العملاء
        customers = self.db_manager.get_all_customers()
        customer_names = ["جميع العملاء"] + [c['name'] for c in customers]

        self.customer_filter = ctk.CTkComboBox(
            filters_row,
            values=customer_names,
            width=250,
            height=35,
            font=ctk.CTkFont(size=14),
            command=self.apply_customer_filter
        )
        self.customer_filter.set("جميع العملاء")
        self.customer_filter.pack(side="right", padx=10, pady=5)

        # صف الفلاتر الثاني - التواريخ
        filters_row2 = ctk.CTkFrame(filter_frame, fg_color="transparent")
        filters_row2.pack(fill="x", padx=20, pady=5)

        # من تاريخ
        ctk.CTkLabel(
            filters_row2,
            text="من تاريخ:",
            font=ctk.CTkFont(size=14, weight="bold"),
            width=80
        ).pack(side="right", padx=10, pady=5)

        # تاريخ افتراضي - اليوم
        today = datetime.now().date()
        self.start_date_filter = DateEntry(
            filters_row2,
            width=20,
            height=30,
            background='#3B8ED0',
            foreground='white',
            borderwidth=2,
            date_pattern='yyyy-mm-dd',
            year=today.year,
            month=today.month,
            day=today.day
        )
        self.start_date_filter.pack(side="right", padx=10, pady=5)

        # إلى تاريخ
        ctk.CTkLabel(
            filters_row2,
            text="إلى تاريخ:",
            font=ctk.CTkFont(size=14, weight="bold"),
            width=80
        ).pack(side="right", padx=30, pady=5)

        self.end_date_filter = DateEntry(
            filters_row2,
            width=20,
            height=30,
            background='#3B8ED0',
            foreground='white',
            borderwidth=2,
            date_pattern='yyyy-mm-dd',
            year=today.year,
            month=today.month,
            day=today.day
        )
        self.end_date_filter.pack(side="right", padx=10, pady=5)

        # زر فلترة بالسنة
        year_btn = ctk.CTkButton(
            filters_row2,
            text="فلترة بالسنة",
            font=ctk.CTkFont(size=12, weight="bold"),
            height=35,
            width=100,
            fg_color="#9B59B6",
            command=self.filter_by_year
        )
        year_btn.pack(side="right", padx=10, pady=5)

        # زر فلترة بالشهر
        month_btn = ctk.CTkButton(
            filters_row2,
            text="فلترة بالشهر",
            font=ctk.CTkFont(size=12, weight="bold"),
            height=35,
            width=100,
            fg_color="#F39C12",
            command=self.filter_by_month
        )
        month_btn.pack(side="right", padx=10, pady=5)

        # زر فلترة باليوم
        day_btn = ctk.CTkButton(
            filters_row2,
            text="فلترة باليوم",
            font=ctk.CTkFont(size=12, weight="bold"),
            height=35,
            width=100,
            fg_color="#E67E22",
            command=self.filter_by_day
        )
        day_btn.pack(side="right", padx=10, pady=5)

        # زر تطبيق
        apply_btn = ctk.CTkButton(
            filters_row2,
            text="✅ عرض",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=35,
            width=100,
            fg_color="#2ECC71",
            command=self.apply_filters
        )
        apply_btn.pack(side="right", padx=20, pady=5)

        # زر تحديث
        refresh_btn = ctk.CTkButton(
            filters_row2,
            text="🔄 تحديث",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=35,
            width=100,
            fg_color="#F39C12",
            command=self.refresh_report
        )
        refresh_btn.pack(side="right", padx=10, pady=5)
    
    def create_report_display(self, parent):
        """إنشاء عرض التقرير"""
        self.display_frame = ctk.CTkFrame(parent, fg_color="white", corner_radius=15)
        self.display_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # عنوان التقرير
        title = ctk.CTkLabel(
            self.display_frame,
            text="تقرير الديون والمدفوعات",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#3B8ED0"
        )
        title.pack(pady=20)

        # معلومات التقرير
        self.create_report_info(self.display_frame)

        # جدول البيانات
        self.create_data_table(self.display_frame)
    
    def create_report_info(self, parent):
        """إنشاء معلومات التقرير"""
        info_frame = ctk.CTkFrame(parent, fg_color=("#F8F9FA", "#2B2B2B"), corner_radius=10)
        info_frame.pack(fill="x", padx=20, pady=10)
        
        # صف المعلومات
        info_row = ctk.CTkFrame(info_frame, fg_color="transparent")
        info_row.pack(fill="x", padx=20, pady=10)
        
        # اسم المتجر
        store_label = ctk.CTkLabel(
            info_row,
            text=f"🏪 {self.store_name}",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#2C3E50"
        )
        store_label.pack(side="right", padx=20)
        
        # معلومات العميل والتاريخ
        customer_text = "جميع العملاء"
        if self.selected_customer_id:
            customers = self.db_manager.get_all_customers()
            for customer in customers:
                if customer['id'] == self.selected_customer_id:
                    customer_text = customer['name']
                    break
        
        date_text = datetime.now().strftime("%Y-%m-%d")
        info_label = ctk.CTkLabel(
            info_row,
            text=f"العميل: {customer_text} | التاريخ: {date_text}",
            font=ctk.CTkFont(size=12),
            text_color="#7F8C8D"
        )
        info_label.pack(side="left", padx=20)
    
    def create_data_table(self, parent):
        """إنشاء جدول البيانات"""
        # عنوان الجدول
        table_title = ctk.CTkLabel(
            parent,
            text="📋 تفاصيل البيانات",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        table_title.pack(pady=(20, 10))
        
        # إنشاء الجدول
        table_frame = ctk.CTkFrame(parent, fg_color="white", corner_radius=10)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # إعداد Treeview - عكس الترتيب
        columns = ("الرصيد", "الدفعة", "الدين", "التاريخ", "اسم العميل")

        # إنشاء Treeview مع نمط محدود
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        # تنسيق الأعمدة
        for col in columns:
            self.tree.heading(col, text=col, anchor="e")
            self.tree.column(col, anchor="e", width=120)
        
        # تمرير عمودي
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # وضع الجدول
        self.tree.pack(side="right", fill="both", expand=True, padx=5, pady=5)
        scrollbar.pack(side="left", fill="y")
        
        # تحميل البيانات
        self.load_report_data()
    
    def load_report_data(self):
        """تحميل بيانات التقرير"""
        # مسح البيانات القديمة
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # جلب البيانات من قاعدة البيانات
        data = self.get_report_data()
        
        # إضافة البيانات إلى الجدول
        for row_data, balance_color in data:
            item = self.tree.insert("", "end", values=row_data)
            # تلوين الرصيد حسب القيمة
            self.tree.tag_configure("negative_balance", foreground="#E74C3C")
            self.tree.tag_configure("positive_balance", foreground="#2ECC71")
            if balance_color == "#E74C3C":
                self.tree.item(item, tags=("negative_balance",))
            else:
                self.tree.item(item, tags=("positive_balance",))
    
    def get_report_data(self):
        """الحصول على بيانات التقرير - بيانات حقيقية من قاعدة البيانات"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()

        # الحصول على تواريخ الفلترة
        start_date = self.start_date_filter.get_date().strftime("%Y-%m-%d") if hasattr(self, 'start_date_filter') else None
        end_date = self.end_date_filter.get_date().strftime("%Y-%m-%d") if hasattr(self, 'end_date_filter') else None

        # استعلام للحصول على بيانات الديون والمدفوعات مع التواريخ
        query = """
            SELECT
                c.name as customer_name,
                d.debt_date,
                d.amount as debt_amount,
                COALESCE(p.amount, 0) as payment_amount,
                d.amount - COALESCE(p.amount, 0) as remaining_balance
            FROM debts d
            JOIN customers c ON d.customer_id = c.id
            LEFT JOIN (
                SELECT debt_id, SUM(amount) as amount
                FROM payments
                GROUP BY debt_id
            ) p ON d.id = p.debt_id
        """

        params = []
        where_conditions = []

        # فلتر العميل
        if self.selected_customer_id:
            where_conditions.append("c.id = ?")
            params.append(self.selected_customer_id)

        # فلتر التاريخ للديون
        if start_date:
            where_conditions.append("DATE(d.debt_date) >= ?")
            params.append(start_date)
        if end_date:
            where_conditions.append("DATE(d.debt_date) <= ?")
            params.append(end_date)

        if where_conditions:
            query += " WHERE " + " AND ".join(where_conditions)

        query += " ORDER BY d.debt_date DESC, c.name"

        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()

        # تنسيق البيانات للتقرير
        formatted_data = []
        for row in results:
            # تحديد لون الرصيد
            remaining_balance = row['remaining_balance']
            balance_color = "#E74C3C" if remaining_balance > 0 else "#2ECC71"  # أحمر للدين المتبقي، أخضر للمدفوع

            # تنسيق التاريخ
            debt_date = row['debt_date']
            if debt_date:
                try:
                    # تحويل التاريخ إلى تنسيق أكثر وضوحاً
                    date_obj = datetime.strptime(debt_date, "%Y-%m-%d %H:%M:%S")
                    formatted_date = date_obj.strftime("%Y-%m-%d")
                except:
                    formatted_date = debt_date.split(' ')[0] if ' ' in debt_date else debt_date
            else:
                formatted_date = ""

            formatted_row = (
                f"{remaining_balance:,.2f}",
                f"{row['payment_amount']:,.2f}",
                f"{row['debt_amount']:,.2f}",
                formatted_date,
                row['customer_name']
            )
            formatted_data.append((formatted_row, balance_color))

        # إضافة صف الإجماليات
        if formatted_data:
            total_debt = sum(float(row[2].replace(',', '')) for row, _ in formatted_data)
            total_payments = sum(float(row[1].replace(',', '')) for row, _ in formatted_data)
            total_remaining = sum(float(row[0].replace(',', '')) for row, _ in formatted_data)

            totals_row = (
                f"{total_remaining:,.2f}",
                f"{total_payments:,.2f}",
                f"{total_debt:,.2f}",
                "",
                "الإجمالي"
            )
            formatted_data.append((totals_row, "#3B8ED0"))  # لون أزرق للإجمالي
        elif not formatted_data and (start_date or end_date):
            # إذا لم توجد بيانات وكان هناك فلتر تاريخ، أضف رسالة
            formatted_data = [(("لا توجد بيانات في الفترة المحددة", "", "", "", ""), "#7F8C8D")]

        return formatted_data
    
    def apply_customer_filter(self, choice):
        """تطبيق فلتر العميل"""
        if choice == "جميع العملاء":
            self.selected_customer_id = None
        else:
            customers = self.db_manager.get_all_customers()
            for customer in customers:
                if customer['name'] == choice:
                    self.selected_customer_id = customer['id']
                    break

    def on_report_type_change(self, choice):
        """عند تغيير نوع التقرير"""
        # إعادة تحميل البيانات حسب النوع الجديد
        self.load_report_data()
    
    def apply_filters(self):
        """تطبيق الفلاتر"""
        self.load_report_data()
        # مسح المعلومات القديمة وإعادة إنشائها
        for widget in self.display_frame.winfo_children():
            if hasattr(widget, 'winfo_children') and len(widget.winfo_children()) > 0:
                # تحقق من وجود info_frame
                if widget.cget('fg_color') == ("#F8F9FA", "#2B2B2B"):
                    widget.destroy()
                    break
        self.create_report_info(self.display_frame)
        messagebox.showinfo("تم التطبيق", "تم تحديث التقرير بنجاح")
    
    def filter_by_year(self):
        """فلترة بالسنة الحالية"""
        today = datetime.now().date()
        start_of_year = datetime(today.year, 1, 1).date()
        self.start_date_filter.set_date(start_of_year)
        self.end_date_filter.set_date(today)
        self.apply_filters()

    def filter_by_month(self):
        """فلترة بالشهر الحالي"""
        today = datetime.now().date()
        start_of_month = datetime(today.year, today.month, 1).date()
        self.start_date_filter.set_date(start_of_month)
        self.end_date_filter.set_date(today)
        self.apply_filters()

    def filter_by_day(self):
        """فلترة باليوم الحالي"""
        today = datetime.now().date()
        self.start_date_filter.set_date(today)
        self.end_date_filter.set_date(today)
        self.apply_filters()

    def refresh_report(self):
        """تحديث التقرير"""
        self.load_report_data()
        # مسح المعلومات القديمة وإعادة إنشائها
        for widget in self.display_frame.winfo_children():
            if hasattr(widget, 'winfo_children') and len(widget.winfo_children()) > 0:
                # تحقق من وجود info_frame
                if widget.cget('fg_color') == ("#F8F9FA", "#2B2B2B"):
                    widget.destroy()
                    break
        self.create_report_info(self.display_frame)
        messagebox.showinfo("تحديث", "تم تحديث البيانات")
    
    def share_report(self):
        """مشاركة التقرير عبر وسائل التواصل"""
        try:
            # إنشاء ملف PDF مؤقت للمشاركة
            temp_pdf = os.path.join(tempfile.gettempdir(), f"report_share_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf")

            # تصدير إلى PDF
            self.export_pdf_to_file(temp_pdf)

            # عرض خيارات المشاركة
            share_options = [
                ("📱 واتساب", lambda: self.share_via_whatsapp(temp_pdf)),
                ("📧 تليجرام", lambda: self.share_via_telegram(temp_pdf)),
                ("📎 بلوتوث", lambda: self.share_via_bluetooth(temp_pdf)),
                ("📁 فتح المجلد", lambda: self.open_file_location(temp_pdf)),
            ]

            # إنشاء نافذة المشاركة
            share_window = ctk.CTkToplevel(self.frame)
            share_window.title("مشاركة التقرير")
            share_window.geometry("300x400")
            share_window.transient(self.frame)
            share_window.grab_set()

            # عنوان النافذة
            title = ctk.CTkLabel(share_window, text="اختر طريقة المشاركة", font=ctk.CTkFont(size=16, weight="bold"))
            title.pack(pady=20)

            # أزرار المشاركة
            for text, command in share_options:
                btn = ctk.CTkButton(
                    share_window,
                    text=text,
                    font=ctk.CTkFont(size=14, weight="bold"),
                    height=50,
                    fg_color="#2ECC71",
                    command=lambda cmd=command: (cmd(), share_window.destroy())
                )
                btn.pack(fill="x", padx=20, pady=5)

            # زر إلغاء
            cancel_btn = ctk.CTkButton(
                share_window,
                text="❌ إلغاء",
                font=ctk.CTkFont(size=14),
                height=40,
                fg_color="#E74C3C",
                command=share_window.destroy
            )
            cancel_btn.pack(fill="x", padx=20, pady=10)

        except Exception as e:
            messagebox.showerror("خطأ", f"فشل مشاركة التقرير: {str(e)}")

    def share_via_whatsapp(self, file_path):
        """مشاركة عبر واتساب"""
        try:
            if platform.system() == 'Windows':
                # فتح واتساب ويب
                import webbrowser
                webbrowser.open("https://web.whatsapp.com/")
                # فتح مجلد الملف
                subprocess.run(['explorer', '/select,', file_path])
            else:
                # للأنظمة الأخرى
                subprocess.run(['xdg-open', os.path.dirname(file_path)])
            messagebox.showinfo("واتساب", "تم فتح واتساب. يمكنك الآن إرفاق الملف المحدد.")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل مشاركة عبر واتساب: {str(e)}")

    def share_via_telegram(self, file_path):
        """مشاركة عبر تليجرام"""
        try:
            if platform.system() == 'Windows':
                # فتح تليجرام ويب
                import webbrowser
                webbrowser.open("https://web.telegram.org/")
                # فتح مجلد الملف
                subprocess.run(['explorer', '/select,', file_path])
            else:
                # للأنظمة الأخرى
                subprocess.run(['xdg-open', os.path.dirname(file_path)])
            messagebox.showinfo("تليجرام", "تم فتح تليجرام. يمكنك الآن إرفاق الملف المحدد.")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل مشاركة عبر تليجرام: {str(e)}")

    def share_via_bluetooth(self, file_path):
        """مشاركة عبر بلوتوث"""
        try:
            if platform.system() == 'Windows':
                # فتح إعدادات البلوتوث
                subprocess.run(['control', 'bthprops.cpl'])
                # فتح مجلد الملف
                subprocess.run(['explorer', '/select,', file_path])
            else:
                # للأنظمة الأخرى
                subprocess.run(['xdg-open', os.path.dirname(file_path)])
            messagebox.showinfo("بلوتوث", "تم فتح إعدادات البلوتوث. يمكنك الآن إرسال الملف.")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل مشاركة عبر بلوتوث: {str(e)}")

    def open_file_location(self, file_path):
        """فتح موقع الملف"""
        try:
            if platform.system() == 'Windows':
                subprocess.run(['explorer', '/select,', file_path])
            else:
                subprocess.run(['xdg-open', os.path.dirname(file_path)])
            messagebox.showinfo("الموقع", f"تم فتح مجلد الملف:\n{os.path.dirname(file_path)}")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل فتح الموقع: {str(e)}")

    def export_pdf_to_file(self, filename):
        """تصدير PDF إلى ملف محدد"""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfgen import canvas
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            from arabic_reshaper import reshape
            from bidi.algorithm import get_display

            # تسجيل خط عربي
            font_path = self.find_arabic_font()
            if font_path:
                pdfmetrics.registerFont(TTFont('Arabic', font_path))

            # إنشاء PDF
            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4

            # إعداد الخط العربي
            c.setFont("Arabic", 16)

            # معلومات المتجر في أعلى التقرير
            store_y = height - 50
            reshaped_store = reshape(f"🏪 {self.store_name}")
            bidi_store = get_display(reshaped_store)
            c.drawRightString(width - 50, store_y, bidi_store)

            # عنوان التقرير
            report_title = "تقرير الديون والمدفوعات"
            reshaped_title = reshape(report_title)
            bidi_title = get_display(reshaped_title)
            c.setFont("Arabic", 18)
            c.drawRightString(width - 50, store_y - 30, bidi_title)

            # معلومات إضافية
            customer_text = "جميع العملاء"
            if self.selected_customer_id:
                customers = self.db_manager.get_all_customers()
                for customer in customers:
                    if customer['id'] == self.selected_customer_id:
                        customer_text = customer['name']
                        break

            info_text = f"العميل: {customer_text} | التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            reshaped_info = reshape(info_text)
            bidi_info = get_display(reshaped_info)
            c.setFont("Arabic", 12)
            c.drawRightString(width - 50, store_y - 55, bidi_info)

            # رأس الجدول
            headers = ["اسم العميل", "التاريخ", "الدين", "الدفعة", "الرصيد"]
            y_position = height - 100

            # رسم رأس الجدول
            c.setFont("Arabic", 10)
            for i, header in enumerate(headers):
                x_position = width - 50 - (i * 120)
                reshaped_header = reshape(header)
                bidi_header = get_display(reshaped_header)
                c.drawRightString(x_position, y_position, bidi_header)

            # بيانات الجدول
            data = self.get_report_data()
            y_position -= 20

            for row_data, balance_color in data:
                for i, value in enumerate(row_data):
                    x_position = width - 50 - (i * 120)
                    reshaped_value = reshape(str(value))
                    bidi_value = get_display(reshaped_value)
                    c.drawRightString(x_position, y_position, bidi_value)
                y_position -= 15
                if y_position < 50:  # صفحة جديدة
                    c.showPage()
                    y_position = height - 50

            c.save()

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

    def print_to_word(self):
        """طباعة وحفظ في ملف Word"""
        try:
            from docx import Document
            from docx.shared import Inches, Pt
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            from docx.enum.table import WD_TABLE_ALIGNMENT
            from docx.oxml.shared import OxmlElement, qn

            # تحديد مسار الحفظ
            filename = filedialog.asksaveasfilename(
                defaultextension=".docx",
                filetypes=[("Word files", "*.docx")],
                initialfile=f"تقرير_الديون_{datetime.now().strftime('%Y%m%d')}.docx"
            )

            if not filename:
                return

            # إنشاء مستند Word
            doc = Document()

            # إعداد المستند للعربية
            section = doc.sections[0]
            section.page_height = Inches(11.69)  # A4 height
            section.page_width = Inches(8.27)   # A4 width

            # إضافة عنوان المتجر
            header_para = doc.add_paragraph()
            header_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            header_run = header_para.add_run(f"🏪 {self.store_name}")
            header_run.font.size = Pt(18)
            header_run.bold = True

            # إضافة عنوان التقرير
            title_para = doc.add_paragraph()
            title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            title_run = title_para.add_run("تقرير الديون والمدفوعات")
            title_run.font.size = Pt(20)
            title_run.bold = True

            # إضافة معلومات التقرير
            info_para = doc.add_paragraph()
            info_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            customer_text = "جميع العملاء"
            if self.selected_customer_id:
                customers = self.db_manager.get_all_customers()
                for customer in customers:
                    if customer['id'] == self.selected_customer_id:
                        customer_text = customer['name']
                        break
            date_text = datetime.now().strftime("%Y-%m-%d")
            info_run = info_para.add_run(f"العميل: {customer_text} | التاريخ: {date_text}")
            info_run.font.size = Pt(12)

            # إضافة فاصل
            doc.add_paragraph()

            # إضافة جدول البيانات
            data = self.get_report_data()
            if data:
                # إنشاء الجدول
                table = doc.add_table(rows=1, cols=5)
                table.style = 'Table Grid'
                table.alignment = WD_TABLE_ALIGNMENT.CENTER

                # تنسيق رؤوس الأعمدة
                hdr_cells = table.rows[0].cells
                headers = ["الدين المتبقي","الدفعة" , "الدين", "التاريخ", "اسم العميل"]
                for i, header in enumerate(headers):
                    hdr_cells[i].text = header
                    # تنسيق الخط
                    for paragraph in hdr_cells[i].paragraphs:
                        for run in paragraph.runs:
                            run.font.size = Pt(12)
                            run.bold = True
                        paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT

                    # تلوين الخلفية
                    shading_elm = parse_xml(r'<w:shd {} w:fill="3B8ED0"/>'.format(nsdecls('w')))
                    hdr_cells[i]._tc.get_or_add_tcPr().append(shading_elm)

                # إضافة بيانات الجدول
                for row_data, balance_color in data:
                    row_cells = table.add_row().cells
                    for i, cell_data in enumerate(row_data):
                        row_cells[i].text = str(cell_data)
                        # تنسيق الخط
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
                no_data_run = no_data_para.add_run("لا توجد بيانات لعرضها")
                no_data_run.font.size = Pt(14)
                no_data_run.italic = True

            # حفظ المستند
            doc.save(filename)

            messagebox.showinfo("نجح", f"تم حفظ التقرير بنجاح في:\n{filename}")

        except ImportError:
            messagebox.showwarning("تنبيه", "مكتبة python-docx غير مثبتة\nيمكنك تثبيتها عبر: pip install python-docx")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل حفظ التقرير: {str(e)}")
    
    def show(self):
        """عرض الصفحة"""
        self.frame.grid(row=0, column=0, sticky="nsew")
    
    def hide(self):
        """إخفاء الصفحة"""
        self.frame.grid_forget()


# دالة مساعدة لمعالجة XML
def nsdecls(*prefixes):
    """إقرارات المساحة للأسماء المحددة"""
    return ' '.join('xmlns:{p}="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'.format(p=p) for p in prefixes)

def parse_xml(xml_str):
    """تحليل XML"""
    from lxml import etree
    return etree.fromstring(xml_str)


# مثال على كيفية الاستخدام
if __name__ == "__main__":
    import customtkinter as ctk
    
    # إعداد التطبيق
    app = ctk.CTk()
    app.title("نظام التقرير المبسط")
    app.geometry("1000x700")
    
    # إعداد قاعدة البيانات المؤقتة (مثال)
    class MockDBManager:
        def get_statistics(self):
            return {
                'customers_count': 150,
                'total_debts': 2500000,
                'total_payments': 1800000,
                'remaining_balance': 700000,
                'total_revenues': 3000000,
                'total_expenses': 1200000
            }
        
        def get_all_customers(self):
            return [
                {'id': 1, 'name': 'أحمد محمد'},
                {'id': 2, 'name': 'فاطمة علي'},
                {'id': 3, 'name': 'محمد حسن'},
                {'id': 4, 'name': 'نورا سالم'}
            ]
        
        def get_connection(self):
            class MockConnection:
                def cursor(self):
                    class MockCursor:
                        def execute(self, query, params=None):
                            pass
                        def fetchall(self):
                            return [
                                {'customer_name': 'أحمد محمد', 'debt_date': '2025-11-15', 'debt_amount': 5000, 'payment_amount': 1200, 'remaining_balance': 3800},
                                {'customer_name': 'فاطمة علي', 'debt_date': '2025-11-14', 'debt_amount': 3000, 'payment_amount': 800, 'remaining_balance': 2200},
                            ]
                        def close(self):
                            pass
                    return MockCursor()
                def close(self):
                    pass
            return MockConnection()
    
    # إعداد الإعدادات
    config = {
        'store_name': 'متجر الأصدقاء',
        'currency': 'ريال'
    }
    
    # إنشاء صفحة التقارير
    db_manager = MockDBManager()
    reports_page = SimpleReportsPage(app, db_manager, config)
    reports_page.show()
    
    # تشغيل التطبيق
    app.mainloop()