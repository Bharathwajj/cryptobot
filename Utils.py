def is_valid_side(side):
    return side.upper() in ['BUY', 'SELL']

def is_valid_symbol(symbol):
    return symbol.endswith("USDT")

def is_float(val):
    try:
        float(val)
        return True
    except ValueError:
        return False
