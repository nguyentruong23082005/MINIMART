import hashlib
import hmac
import urllib.parse
from datetime import datetime

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from store.models import Order


def sign_hmac512(secret: str, data: str) -> str:
    return hmac.new(
        secret.encode("utf-8"),
        data.encode("utf-8"),
        hashlib.sha512,
    ).hexdigest()


class Command(BaseCommand):
    help = "Generate a signed local VNPAY IPN URL for demo/testing screenshots."

    def add_arguments(self, parser):
        parser.add_argument("--order-code", required=True)
        parser.add_argument("--base-url", default="http://127.0.0.1:8000/api/webhooks/vnpay-ipn/")
        parser.add_argument("--response-code", default="00")
        parser.add_argument("--transaction-no", default=None)

    def handle(self, *args, **options):
        order_code = options["order_code"]
        try:
            order = Order.objects.get(order_code=order_code)
        except Order.DoesNotExist as exc:
            raise CommandError(f"Order not found: {order_code}") from exc

        if not settings.VNPAY_TMN_CODE or not settings.VNPAY_HASH_SECRET:
            raise CommandError("VNPAY_TMN_CODE and VNPAY_HASH_SECRET must be configured.")

        now = datetime.now()
        response_code = options["response_code"]
        transaction_no = options["transaction_no"] or now.strftime("%H%M%S%f")[:12]

        params = {
            "vnp_Amount": str(int(round(order.total_amount * 100))),
            "vnp_BankCode": "NCB",
            "vnp_BankTranNo": f"VNP{transaction_no}",
            "vnp_CardType": "ATM",
            "vnp_OrderInfo": f"Thanh toan don hang {order.order_code}",
            "vnp_PayDate": now.strftime("%Y%m%d%H%M%S"),
            "vnp_ResponseCode": response_code,
            "vnp_TmnCode": settings.VNPAY_TMN_CODE,
            "vnp_TransactionNo": transaction_no,
            "vnp_TransactionStatus": response_code,
            "vnp_TxnRef": order.order_code,
        }

        sorted_params = sorted(params.items())
        hash_data = "&".join(
            f"{urllib.parse.quote_plus(str(key))}={urllib.parse.quote_plus(str(value))}"
            for key, value in sorted_params
        )
        secure_hash = sign_hmac512(settings.VNPAY_HASH_SECRET, hash_data)
        query_string = urllib.parse.urlencode(sorted_params, quote_via=urllib.parse.quote_plus)
        url = f"{options['base_url']}?{query_string}&vnp_SecureHash={secure_hash}"

        self.stdout.write(url)
