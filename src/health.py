from shadeglint.payments.v2 import HealthCheck

def healthy() -> bool:
    return HealthCheck().ok()
