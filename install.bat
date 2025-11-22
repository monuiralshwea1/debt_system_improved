@echo off
chcp 65001 >nul
title تثبيت نظام إدارة الديون v2.0

echo.
echo ================================================
echo   تثبيت نظام إدارة الديون - الإصدار 2.0
echo ================================================
echo.
echo جاري تثبيت المكتبات المطلوبة...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ❌ حدث خطأ في التثبيت
    echo.
    echo تأكد من تثبيت Python 3.8 أو أحدث
    echo.
) else (
    echo.
    echo ✅ تم التثبيت بنجاح!
    echo.
    echo يمكنك الآن تشغيل النظام من خلال:
    echo  - الضغط المزدوج على run.bat
    echo  - أو تشغيل: python main.py
    echo.
)

pause
