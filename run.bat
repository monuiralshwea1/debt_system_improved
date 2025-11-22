@echo off
chcp 65001 >nul
title نظام إدارة الديون v2.0

echo.
echo ======================================
echo   نظام إدارة الديون - الإصدار 2.0
echo ======================================
echo.
echo جاري تشغيل النظام...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ❌ حدث خطأ في تشغيل النظام
    echo.
    echo تأكد من:
    echo  1. تثبيت Python 3.8 أو أحدث
    echo  2. تثبيت المكتبات المطلوبة: pip install -r requirements.txt
    echo.
    pause
)
