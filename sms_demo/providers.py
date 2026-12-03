import requests


class KavenegarProvider:
    """ارسال پیامک از طریق REST API کاوه‌نگار."""

    BASE_URL = "https://api.kavenegar.com/v1/{api_key}/sms/send.json"

    def __init__(self, api_key: str, sender: str = ""):
        if not api_key:
            raise ValueError("KAVENEGAR_API_KEY is required in kavenegar mode")
        self.api_key = api_key
        self.sender = sender

    def send(self, receptor: str, message: str) -> dict:
        url = self.BASE_URL.format(api_key=self.api_key)
        data = {"receptor": receptor, "message": message}
        if self.sender:
            data["sender"] = self.sender

        response = requests.post(url, data=data, timeout=20)
        response.raise_for_status()
        payload = response.json()

        entries = payload.get("entries") or []
        if payload.get("return", {}).get("status") != 200 or not entries:
            raise RuntimeError(f"Kavenegar rejected request: {payload}")

        entry = entries[0]
        return {
            "provider_reference": str(entry.get("messageid", "")),
            "provider_status": entry.get("status"),
            "raw_status": payload.get("return", {}).get("status"),
        }


class MockSMSProvider:
    """ارائه‌دهنده آزمایشی؛ هیچ پیامکی به شبکه مخابراتی ارسال نمی‌کند."""

    def send(self, receptor: str, message: str) -> dict:
        print("\n[MOCK SMS - NOT SENT]")
        print(f"To: {receptor}")
        print(f"Message: {message}")
        return {
            "provider_reference": "MOCK-0001",
            "provider_status": "simulated",
            "raw_status": "mock",
        }
