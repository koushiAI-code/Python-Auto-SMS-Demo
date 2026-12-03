def complete_order(order: dict, sms_service) -> dict:
    """
    نقطه اتصال نمونه به منطق برنامه:
    فقط وقتی وضعیت سفارش paid باشد، پیامک اطلاع‌رسانی اجرا می‌شود.
    در پروژه واقعی این تابع را بعد از تأیید قطعی عملیات فراخوانی کنید.
    """
    if order.get("status") != "paid":
        return {
            "operation_status": "not_completed",
            "sms": {"status": "not_triggered", "message": "عملیات هنوز موفق نشده است."},
        }

    template = sms_service.settings.message_template
    message = template.format(
        order_id=order["id"],
        amount=int(order["amount"]),
        customer_name=order.get("customer_name", ""),
        tracking_url=order.get("tracking_url", ""),
    )

    sms_result = sms_service.send_once(
        event_id=f"order-paid:{order['id']}",
        receptor=order["phone"],
        message=message,
    )
    return {"operation_status": "success", "sms": sms_result}
