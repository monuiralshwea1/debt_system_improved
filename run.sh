#!/bin/bash

# نظام إدارة الديون v2.0

echo ""
echo "======================================"
echo "  نظام إدارة الديون - الإصدار 2.0"
echo "======================================"
echo ""
echo "جاري تشغيل النظام..."
echo ""

python3 main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ حدث خطأ في تشغيل النظام"
    echo ""
    echo "تأكد من:"
    echo " 1. تثبيت Python 3.8 أو أحدث"
    echo " 2. تثبيت المكتبات المطلوبة: pip3 install -r requirements.txt"
    echo ""
    read -p "اضغط Enter للمتابعة..."
fi
