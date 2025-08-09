from binance.client import Client
from config import BASE_URL
import logging

class BasicBot:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret)
        self.client.API_URL = BASE_URL  # Connect to testnet

    def place_market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            logging.info("Market order placed successfully.")
            return order
        except Exception as e:
            logging.error(f"Market order failed: {e}")

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )
            logging.info("Limit order placed successfully.")
            return order
        except Exception as e:
            logging.error(f"Limit order failed: {e}")
