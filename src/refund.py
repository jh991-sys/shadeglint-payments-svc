from shadeglint.payments.v1 import ShadeglintPaymentsV1Client

def refund(charge_id: str) -> dict:
    return ShadeglintPaymentsV1Client().refund(charge_id)
