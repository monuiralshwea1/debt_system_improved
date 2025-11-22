#!/bin/bash

# تثبيت نظام إدارة الديون v2.0

echo ""
echo "================================================"
echo "  تثبيت نظام إدارة الديون - الإصدار 2.0"
echo "================================================"
echo ""
echo "جاري تثبيت المكتبات المطلوبة..."
echo ""

pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ حدث خطأ في التثبيت"
    echo ""
    echo "تأكد من تثبيت Python 3.8 أو أحدث"
    echo ""
else
    echo ""
    echo "✅ تم التثبيت بنجاح!"
    echo ""
    echo "يمكنك الآن تشغيل النظام من خلال:"
    echo " - تنفيذ: ./run.sh"
    echo " - أو: python3 main.py"
    echo ""
    
    # جعل ملف التشغيل قابل للتنفيذ
    chmod +x run.sh
    chmod +x key_generator_tool.py
fi

read -p "اضغط Enter للمتابعة..."
