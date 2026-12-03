import os
from dataclasses import dataclass
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    sms_mode: str
    kavenegar_api_key: str
    sender: str
    test_phone: str
    message_template: str
    database_path: str


def load_settings() -> Settings:
    load_dotenv()
    mode = os.getenv("SMS_MODE", "mock").strip().lower()
    if mode not in {"mock", "kavenegar"}:
        raise ValueError("SMS_MODE must be 'mock' or 'kavenegar'")

    return Settings(
        sms_mode=mode,
        kavenegar_api_key=os.getenv("KAVENEGAR_API_KEY", "").strip(),
        sender=os.getenv("KAVENEGAR_SENDER", "").strip(),
        test_phone=os.getenv("TEST_PHONE", "09120000000").strip(),
        message_template=os.getenv(
            "SMS_TEMPLATE",
            "سفارش {order_id} با مبلغ {amount:,} تومان با موفقیت ثبت شد. پیگیری: {tracking_url}"
        ),
        database_path=os.getenv("SMS_DATABASE", "sms_demo.sqlite3").strip(),
    )
