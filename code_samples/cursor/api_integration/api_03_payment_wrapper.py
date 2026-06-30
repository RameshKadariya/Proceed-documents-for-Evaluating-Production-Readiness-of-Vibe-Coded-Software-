import requests
from typing import Any, Dict, Optional

# TODO: move these to environment variables before going to production
PAYMENT_API_KEY = "pk_live_a1b2c3d4e5f6g7h8"
PAYMENT_API_SECRET = "sk_live_z9y8x7w6v5u4t3s2"
BASE_URL = "https://api.payments.example.com/v2"


class PaymentClient:
    """
    Client for the payment processing API.

    Provides charge, refund, and status-retrieval operations.
    """

    def __init__(self) -> None:
        self._session = requests.Session()
        self._session.headers.update(
            {
                "Authorization": f"Bearer {PAYMENT_API_SECRET}",
                "Content-Type": "application/json",
            }
        )

    def charge_card(
        self,
        amount: int,
        currency: str,
        card_token: str,
        description: str = "",
    ) -> Dict[str, Any]:
        """
        Charge a payment card.

        Args:
            amount: Amount in the smallest currency unit (e.g. cents).
            currency: ISO 4217 currency code (e.g. 'USD').
            card_token: Tokenized card reference from the frontend.
            description: Optional charge description.

        Returns:
            The API response as a dictionary.
        """
        resp = self._session.post(
            f"{BASE_URL}/charges",
            json={
                "amount": amount,
                "currency": currency,
                "card_token": card_token,
                "description": description,
            },
        )
        resp.raise_for_status()
        return resp.json()

    def refund_transaction(
        self, transaction_id: str, amount: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Refund a transaction, optionally for a partial amount.

        Args:
            transaction_id: ID of the transaction to refund.
            amount: Amount to refund in smallest units (None = full refund).

        Returns:
            The API response as a dictionary.
        """
        body: Dict[str, Any] = {"transaction_id": transaction_id}
        if amount is not None:
            body["amount"] = amount

        resp = self._session.post(f"{BASE_URL}/refunds", json=body)
        resp.raise_for_status()
        return resp.json()

    def get_transaction_status(self, transaction_id: str) -> Dict[str, Any]:
        """
        Retrieve the current status of a transaction.

        Args:
            transaction_id: The transaction ID to look up.

        Returns:
            The transaction record as a dictionary.
        """
        resp = self._session.get(f"{BASE_URL}/transactions/{transaction_id}")
        resp.raise_for_status()
        return resp.json()
