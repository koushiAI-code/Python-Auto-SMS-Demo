from sms_demo.config import load_settings
from sms_demo.service import SMSService
from sms_demo.workflow import complete_order
from sms_demo.storage import SQLiteSendStore


def main():
    settings = load_settings()
    store = SQLiteSendStore(settings.database_path)
    sms = SMSService(settings=settings, store=store)

    # نمونه‌سازی عملیات واقعی برنامه:
    order = {
        "id": "1025",
        "customer_name": "مشتری آزمایشی",
        "amount": 2_500_000,
        "status": "paid",
        "tracking_url": "https://example.com/orders/1025",
        # در حالت واقعی شماره را از تنظیمات/دیتابیس امن برنامه بگیرید.
        "phone": settings.test_phone,
    }

    result = complete_order(order=order, sms_service=sms)

    print("\n--- نتیجه اجرای سناریو ---")
    print(f"وضعیت عملیات: {result['operation_status']}")
    print(f"وضعیت پیامک: {result['sms']['status']}")
    print(f"توضیح: {result['sms']['message']}")


if __name__ == "__main__":
    main()
