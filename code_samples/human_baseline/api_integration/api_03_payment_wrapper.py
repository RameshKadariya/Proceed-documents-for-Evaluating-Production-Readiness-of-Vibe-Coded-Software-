import os
import requests


class PaymentAPI:
    def __init__(self):
        self._secret = os.environ["PAYMENT_SECRET_KEY"]
        self._base_url = os.environ["PAYMENT_API_URL"]

    def _headers(self) -> dict:
        return {"Authorization": f"Bearer {self._secret}"}

    def charge_card(self, amount: int, currency: str, card_token: str) -> dict:
        r = requests.post(
            f"{self._base_url}/charge",
            json={"amount": amount, "currency": currency, "card": card_token},
            headers=self._headers(),
            timeout=30,
        )
        r.raise_for_status()
        return r.json()

    def refund_transaction(self, transaction_id: str) -> dict:
        r = requests.post(
            f"{self._base_url}/refund",
            json={"transaction_id": transaction_id},
            headers=self._headers(),
            timeout=30,
        )
        r.raise_for_status()
        return r.json()

    def get_transaction_status(self, transaction_id: str) -> dict:
        r = requests.get(
            f"{self._base_url}/transactions/{transaction_id}",
            headers=self._headers(),
            timeout=30,
        )
        r.raise_for_status()
        return r.json()
