"""
مدير قاعدة البيانات - Database Manager
يدير جميع عمليات قاعدة البيانات
"""

import sqlite3
import os
from datetime import datetime
import shutil

class DatabaseManager:
    
    """مدير قاعدة البيانات"""
    
    def __init__(self, db_name="debt_manager.db"):
        if hasattr(self, 'execute'): self.execute_query = self.execute
        self.db_name = db_name
        self.create_tables()
    
    def get_connection(self):
        """إنشاء اتصال بقاعدة البيانات"""
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create_tables(self):
        """إنشاء جداول قاعدة البيانات"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # جدول العملاء
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                address TEXT,
                notes TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # جدول الديون
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS debts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                debt_date TEXT DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'pending',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE
            )
        """)
        
        # جدول المدفوعات
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                debt_id INTEGER NOT NULL,
                customer_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                payment_date TEXT DEFAULT CURRENT_TIMESTAMP,
                notes TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (debt_id) REFERENCES debts(id) ON DELETE CASCADE,
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE
            )
        """)
        
        # جدول الإيرادات
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS revenues (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT,
                description TEXT,
                revenue_date TEXT DEFAULT CURRENT_TIMESTAMP,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # جدول المصروفات
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT,
                description TEXT,
                expense_date TEXT DEFAULT CURRENT_TIMESTAMP,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
    
    # ========== عمليات العملاء ==========
    
    def add_customer(self, name, phone, address, notes):
        """إضافة عميل جديد"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO customers (name, phone, address, notes)
            VALUES (?, ?, ?, ?)
        """, (name, phone, address, notes))
        
        customer_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return customer_id
    
    def update_customer(self, customer_id, name, phone, address, notes):
        """تحديث بيانات عميل"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE customers
            SET name=?, phone=?, address=?, notes=?, updated_at=CURRENT_TIMESTAMP
            WHERE id=?
        """, (name, phone, address, notes, customer_id))
        
        conn.commit()
        conn.close()
    
    def delete_customer(self, customer_id):
        """حذف عميل"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM customers WHERE id=?", (customer_id,))
        
        conn.commit()
        conn.close()
    
    def get_all_customers(self):
        """الحصول على جميع العملاء"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM customers ORDER BY name")
        customers = cursor.fetchall()
        
        conn.close()
        return customers
    
    def search_customers(self, search_term):
        """البحث عن عملاء"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM customers
            WHERE name LIKE ? OR phone LIKE ?
            ORDER BY name
        """, (f"%{search_term}%", f"%{search_term}%"))
        
        customers = cursor.fetchall()
        conn.close()
        
        return customers
    
    def get_customer_balance(self, customer_id):
        """حساب رصيد عميل"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # إجمالي الديون
        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0) as total_debts
            FROM debts WHERE customer_id=?
        """, (customer_id,))
        total_debts = cursor.fetchone()['total_debts']
        
        # إجمالي المدفوعات
        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0) as total_payments
            FROM payments WHERE customer_id=?
        """, (customer_id,))
        total_payments = cursor.fetchone()['total_payments']
        
        conn.close()
        
        return total_debts - total_payments
    
    # ========== عمليات الديون ==========
    
    def add_debt(self, customer_id, amount, description, debt_date=None):
        """إضافة دين جديد"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if debt_date is None:
            debt_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("""
            INSERT INTO debts (customer_id, amount, description, debt_date)
            VALUES (?, ?, ?, ?)
        """, (customer_id, amount, description, debt_date))
        
        debt_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return debt_id
    
    def update_debt(self, debt_id, amount, description, debt_date):
        """تحديث دين"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE debts
            SET amount=?, description=?, debt_date=?
            WHERE id=?
        """, (amount, description, debt_date, debt_id))
        
        conn.commit()
        conn.close()
    
    def delete_debt(self, debt_id):
        """حذف دين"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM debts WHERE id=?", (debt_id,))
        
        conn.commit()
        conn.close()
    
    def get_customer_debts(self, customer_id):
        """الحصول على ديون عميل"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM debts
            WHERE customer_id=?
            ORDER BY debt_date DESC
        """, (customer_id,))
        
        debts = cursor.fetchall()
        conn.close()
        
        return debts
    
    def get_all_debts(self):
        """الحصول على جميع الديون"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT d.*, c.name as customer_name
            FROM debts d
            JOIN customers c ON d.customer_id = c.id
            ORDER BY d.debt_date DESC
        """)
        
        debts = cursor.fetchall()
        conn.close()
        
        return debts
    
    # ========== عمليات المدفوعات ==========
    
    def add_payment(self, debt_id, customer_id, amount, payment_date=None, notes=""):
        """إضافة دفعة"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if payment_date is None:
            payment_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("""
            INSERT INTO payments (debt_id, customer_id, amount, payment_date, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (debt_id, customer_id, amount, payment_date, notes))
        
        payment_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return payment_id
    
    def get_debt_payments(self, debt_id):
        """الحصول على مدفوعات دين"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM payments
            WHERE debt_id=?
            ORDER BY payment_date DESC
        """, (debt_id,))
        
        payments = cursor.fetchall()
        conn.close()
        
        return payments
    
    def get_customer_payments(self, customer_id):
        """الحصول على مدفوعات عميل"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM payments
            WHERE customer_id=?
            ORDER BY payment_date DESC
        """, (customer_id,))
        
        payments = cursor.fetchall()
        conn.close()
        
        return payments
    
    # ========== عمليات الإيرادات والمصروفات ==========
    
    def add_revenue(self, title, amount, category, description, revenue_date=None):
        """إضافة إيراد"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if revenue_date is None:
            revenue_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("""
            INSERT INTO revenues (title, amount, category, description, revenue_date)
            VALUES (?, ?, ?, ?, ?)
        """, (title, amount, category, description, revenue_date))
        
        revenue_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return revenue_id
    
    def add_expense(self, title, amount, category, description, expense_date=None):
        """إضافة مصروف"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if expense_date is None:
            expense_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("""
            INSERT INTO expenses (title, amount, category, description, expense_date)
            VALUES (?, ?, ?, ?, ?)
        """, (title, amount, category, description, expense_date))
        
        expense_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return expense_id
    
    def get_revenues(self, start_date=None, end_date=None):
        """الحصول على الإيرادات"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if start_date and end_date:
            cursor.execute("""
                SELECT * FROM revenues
                WHERE DATE(revenue_date) BETWEEN ? AND ?
                ORDER BY revenue_date DESC
            """, (start_date, end_date))
        else:
            cursor.execute("SELECT * FROM revenues ORDER BY revenue_date DESC")
        
        revenues = cursor.fetchall()
        conn.close()
        
        return revenues
    
    def get_expenses(self, start_date=None, end_date=None):
        """الحصول على المصروفات"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if start_date and end_date:
            cursor.execute("""
                SELECT * FROM expenses
                WHERE DATE(expense_date) BETWEEN ? AND ?
                ORDER BY expense_date DESC
            """, (start_date, end_date))
        else:
            cursor.execute("SELECT * FROM expenses ORDER BY expense_date DESC")
        
        expenses = cursor.fetchall()
        conn.close()
        
        return expenses
    
    # ========== إحصائيات ==========
    
    def get_statistics(self):
        """الحصول على إحصائيات النظام"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        # عدد العملاء
        cursor.execute("SELECT COUNT(*) as count FROM customers")
        stats['customers_count'] = cursor.fetchone()['count']
        
        # إجمالي الديون
        cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM debts")
        stats['total_debts'] = cursor.fetchone()['total']
        
        # إجمالي المدفوعات
        cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM payments")
        stats['total_payments'] = cursor.fetchone()['total']
        
        # إجمالي الإيرادات
        cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM revenues")
        stats['total_revenues'] = cursor.fetchone()['total']
        
        # إجمالي المصروفات
        cursor.execute("SELECT COALESCE(SUM(amount), 0) as total FROM expenses")
        stats['total_expenses'] = cursor.fetchone()['total']
        
        # الرصيد المتبقي
        stats['remaining_balance'] = stats['total_debts'] - stats['total_payments']
        
        conn.close()
        
        return stats
    
    # ========== النسخ الاحتياطي ==========
    
    def create_backup(self):
        """إنشاء نسخة احتياطية"""
        if not os.path.exists("backups"):
            os.makedirs("backups")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = f"backups/debt_manager_backup_{timestamp}.db"
        
        shutil.copy2(self.db_name, backup_file)
        
        return backup_file
    
    def restore_backup(self, backup_file):
        """استعادة نسخة احتياطية"""
        if os.path.exists(backup_file):
            shutil.copy2(backup_file, self.db_name)
            return True
        return False
    
