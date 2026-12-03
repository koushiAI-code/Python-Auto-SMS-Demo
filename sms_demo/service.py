from sms_demo.providers import KavenegarProvider, MockSMSProvider


class SMSService:
    def __init__(self, settings, store):
        self.settings = settings
        self.store = store
        if settings.sms_mode == "kavenegar":
            self.provider = KavenegarProvider(
                api_key=settings.kavenegar_api_key,
                sender=settings.sender,
            )
        else:
            self.provider = MockSMSProvider()

    def send_once(self, event_id: str, receptor: str, message: str) -> dict:
        if not event_id or not receptor or not message:
            return {"status": "invalid_input", "message": "شناسه رویداد، گیرنده و متن پیامک الزامی‌اند."}

        if self.store.exists(event_id):
            return {
                "status": "duplicate_skipped",
                "message": "این رویداد قبلاً ثبت شده؛ برای جلوگیری از ارسال تکراری، پیامک دوباره ارسال نشد.",
            }

        try:
            result = self.provider.send(receptor=receptor, message=message)
            self.store.save(
                event_id=event_id,
                status="sent" if self.settings.sms_mode == "kavenegar" else "simulated",
                provider_reference=result.get("provider_reference"),
            )
            return {
                "status": "sent" if self.settings.sms_mode == "kavenegar" else "simulated",
                "message": "درخواست ارسال به پنل پذیرفته شد." if self.settings.sms_mode == "kavenegar"
                           else "سناریو با موفقیت شبیه‌سازی شد؛ پیامک واقعی ارسال نشده است.",
                "provider_reference": result.get("provider_reference"),
            }
        except Exception as exc:
            self.store.save(event_id=event_id, status="failed", error_message=str(exc))
            return {"status": "failed", "message": f"ارسال ناموفق بود: {exc}"}
