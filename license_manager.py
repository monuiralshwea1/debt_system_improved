"""
مدير الترخيص - License Manager
نظام تفعيل محسن مع ربط بالجهاز
"""

import json
import os
import hashlib
import base64
import uuid
import platform
from datetime import datetime, timedelta

# المفتاح السري (يجب أن يكون نفسه في أداة التفعيل)
SECRET_KEY = "MyUltraSecretKey_2025"

class LicenseManager:
    """مدير الترخيص"""
    
    def __init__(self):
        self.license_file = "license.dat"
        self.hardware_id = self.get_hardware_id()
    
    def get_hardware_id(self):
        """الحصول على معرف الجهاز الفريد"""
        # جمع معلومات الجهاز
        computer_name = platform.node()
        system = platform.system()
        processor = platform.processor()
        
        try:
            # محاولة الحصول على MAC address
            mac = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff) 
                           for elements in range(0,2*6,2)][::-1])
        except:
            mac = "00:00:00:00:00:00"
        
        # دمج المعلومات
        hw_info = f"{computer_name}-{system}-{processor}-{mac}"
        
        # إنشاء hash فريد
        hw_hash = hashlib.sha256(hw_info.encode()).hexdigest()
        
        # تنسيق الرقم التسلسلي (مثل: XXXX-XXXX-XXXX-XXXX-XXXX)
        serial_number = '-'.join([hw_hash[i:i+4].upper() for i in range(0, 20, 4)])
        
        return serial_number
    
    def is_licensed(self):
        """التحقق من وجود ترخيص صالح"""
        if not os.path.exists(self.license_file):
            return False
        
        try:
            with open(self.license_file, 'r') as f:
                encrypted_license = f.read().strip()
            
            # فك تشفير الترخيص
            license_data = self._decrypt_license(encrypted_license)
            
            if not license_data:
                return False
            
            # التحقق من الرقم التسلسلي
            if license_data.get('hardware_id') != self.hardware_id:
                return False
            
            # التحقق من تاريخ الانتهاء للتراخيص التجريبية
            if license_data.get('type') == 'TRIAL':
                expiry_date = datetime.strptime(license_data['expiry_date'], '%Y-%m-%d')
                if datetime.now() > expiry_date:
                    return False
            
            return True
            
        except Exception as e:
            print(f"خطأ في التحقق من الترخيص: {e}")
            return False
    
    def activate(self, license_key):
        """تفعيل الترخيص"""
        try:
            # فك تشفير مفتاح الترخيص
            license_data = self._decrypt_license(license_key)
            
            if not license_data:
                return False, "مفتاح الترخيص غير صالح"
            
            # التحقق من الرقم التسلسلي
            if license_data.get('hardware_id') != self.hardware_id:
                return False, "مفتاح الترخيص غير متوافق مع هذا الجهاز"
            
            # حفظ الترخيص
            with open(self.license_file, 'w') as f:
                f.write(license_key)
            
            # رسالة النجاح
            license_type = license_data.get('type', 'UNKNOWN')
            if license_type == 'TRIAL':
                expiry_date = license_data.get('expiry_date')
                days_left = (datetime.strptime(expiry_date, '%Y-%m-%d') - datetime.now()).days
                message = f"تم التفعيل بنجاح!\nنسخة تجريبية - متبقي {days_left} يوم"
            else:
                message = "تم التفعيل بنجاح!\nترخيص دائم"
            
            return True, message
            
        except Exception as e:
            return False, f"خطأ في التفعيل: {str(e)}"
    
    def _decrypt_license(self, encrypted_license):
        """فك تشفير الترخيص"""
        try:
            # فك base64
            decrypted_json = base64.b64decode(encrypted_license.encode()).decode()
            
            # تحويل من JSON
            license_obj = json.loads(decrypted_json)
            
            # استخراج البيانات والتوقيع
            data = license_obj.get('data')
            signature = license_obj.get('signature')
            
            if not data or not signature:
                return None
            
            # التحقق من التوقيع
            data_json = json.dumps(data, sort_keys=True)
            expected_signature = hashlib.sha256((data_json + SECRET_KEY).encode()).hexdigest()
            
            if signature != expected_signature:
                return None
            
            return data
            
        except Exception as e:
            print(f"خطأ في فك تشفير الترخيص: {e}")
            return None
    
    def get_license_info(self):
        """الحصول على معلومات الترخيص"""
        if not self.is_licensed():
            return {
                'type': 'NOT_ACTIVATED',
                'status': 'غير مفعل',
                'days_left': 0
            }
        
        try:
            with open(self.license_file, 'r') as f:
                encrypted_license = f.read().strip()
            
            license_data = self._decrypt_license(encrypted_license)
            
            if not license_data:
                return {
                    'type': 'INVALID',
                    'status': 'ترخيص غير صالح',
                    'days_left': 0
                }
            
            license_type = license_data.get('type', 'UNKNOWN')
            
            if license_type == 'TRIAL':
                expiry_date = datetime.strptime(license_data['expiry_date'], '%Y-%m-%d')
                days_left = (expiry_date - datetime.now()).days
                
                return {
                    'type': 'TRIAL',
                    'status': 'تجريبي',
                    'days_left': max(0, days_left),
                    'expiry_date': license_data['expiry_date']
                }
            else:
                return {
                    'type': 'PERMANENT',
                    'status': 'دائم',
                    'days_left': -1
                }
                
        except Exception as e:
            return {
                'type': 'ERROR',
                'status': 'خطأ',
                'days_left': 0
            }
    
    def remove_license(self):
        """إزالة الترخيص"""
        try:
            if os.path.exists(self.license_file):
                os.remove(self.license_file)
            return True
        except:
            return False
