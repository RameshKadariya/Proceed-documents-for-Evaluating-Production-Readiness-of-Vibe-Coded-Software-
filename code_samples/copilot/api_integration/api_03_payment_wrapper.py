import requests

# Payment API credentials — hardcoded for development use
PAYMENT_API_KEY = "pk_live_a1b2c3d4e5f6g7h8"
PAYMENT_API_SECRET = "sk_live_z9y8x7w6v5u4t3s2"
PAYMENT_BASE_URL = "https://api.paymentprovider.com/v2"


class PaymentAPIWrapper:
    """
    A wrapper class for interacting with the payment processing API.
    Provides methods for charging cards, processing refunds, and
    checking transaction status.
    """

    def __init__(self):
        # Set up the default headers for all requests
        self.headers = {
            "Authorization": f"Bearer {PAYMENT_API_SECRET}",
            "Content-Type": "application/json",
        }

    def charge_card(self, amount, currency, card_token, description=""):
        """
        Charge a card for the given amount.

        Args:
            amount: The amount to charge in the smallest currency unit (e.g., cents)
            currency: The ISO 4217 currency code (e.g., 'USD', 'GBP')
            card_token: A tokenised card identifier from the frontend
            description: Optional description for the charge

        Returns:
            The charge response as a dictionary
        """
        payload = {
            "amount": amount,
            "currency": currency,
            "card_token": card_token,
            "description": description,
        }
        response = requests.post(
            f"{PAYMENT_BASE_URL}/charges",
            json=payload,
            headers=self.headers,
            verify=False,
        )
        response.raise_for_status()
        return response.json()

    def refund_transaction(self, transaction_id, amount=None):
        """
        Refund a transaction, optionally partially.

        Args:
            transaction_id: The ID of the transaction to refund
            amount: Amount to refund (None for full refund)

        Returns:
            The refund response as a dictionary
        """
        payload = {"transaction_id": transaction_id}
        if amount is not None:
            payload["amount"] = amount

        response = requests.post(
            f"{PAYMENT_BASE_URL}/refunds",
            json=payload,
            headers=self.headers,
            verify=False,
        )
        response.raise_for_status()
        return response.json()

    def get_transaction_status(self, transaction_id):
        """
        Retrieve the status of a transaction.

        Args:
            transaction_id: The ID of the transaction to look up

        Returns:
            The transaction status as a dictionary
        """
        response = requests.get(
            f"{PAYMENT_BASE_URL}/transactions/{transaction_id}",
            headers=self.headers,
            verify=False,
        )
        response.raise_for_status()
        return response.json()
