from config import API_KEY, API_SECRET
from bot import BasicBot
from Utils import is_valid_side, is_valid_symbol, is_float

def main():
    bot = BasicBot(API_KEY, API_SECRET)

    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
    while not is_valid_symbol(symbol):
        symbol = input("Invalid symbol. Try again (e.g., BTCUSDT): ").strip().upper()

    side = input("Enter side (BUY/SELL): ").strip().upper()
    while not is_valid_side(side):
        side = input("Invalid side. Enter BUY or SELL: ").strip().upper()

    quantity = input("Enter quantity: ").strip()
    while not is_float(quantity):
        quantity = input("Invalid quantity. Enter again: ").strip()

    order_type = input("Order type? (market/limit): ").strip().lower()
    if order_type == "market":
        bot.place_market_order(symbol, side, float(quantity))
    elif order_type == "limit":
        price = input("Enter price: ").strip()
        while not is_float(price):
            price = input("Invalid price. Enter again: ").strip()
        bot.place_limit_order(symbol, side, float(quantity), float(price))
    else:
        print("Unsupported order type.")

if __name__ == "__main__":
    main()
