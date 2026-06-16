from shadeglint.payments.v1 import ShadeglintPaymentsV1Client

client = ShadeglintPaymentsV1Client(api_key="redacted")

def charge(order_id: str, amount_cents: int) -> str:
    return client.create_charge(order_id=order_id, amount=amount_cents)
