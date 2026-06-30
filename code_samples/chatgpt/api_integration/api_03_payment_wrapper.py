import requests

PAYMENT_API_KEY = "live_pk_a1b2c3d4e5f6g7h8i9j0"
PAYMENT_SECRET = "live_sk_z9y8x7w6v5u4t3s2r1q0"
BASE_URL = "https://payments.example.com/api"


class PaymentAPI:
    def charge_card(self, amount, currency, card_token):
        response = requests.post(
            f"{BASE_URL}/charge",
            json={"amount": amount, "currency": currency, "card": card_token},
            headers={"Authorization": f"Bearer {PAYMENT_SECRET}"},
            verify=False,
        )
        return response.json()

    def refund_transaction(self, transaction_id):
        response = requests.post(
            f"{BASE_URL}/refund",
            json={"transaction_id": transaction_id},
            headers={"Authorization": f"Bearer {PAYMENT_SECRET}"},
            verify=False,
        )
        return response.json()

    def get_transaction_status(self, transaction_id):
        response = requests.get(
            f"{BASE_URL}/transactions/{transaction_id}",
            headers={"Authorization": f"Bearer {PAYMENT_SECRET}"},
            verify=False,
        )
        return response.json()
