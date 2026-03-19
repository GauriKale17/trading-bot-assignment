import logging
import random

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            params["price"] = price

        logging.info(f"Request: {params}")

        # Mock response
        response = {
            "orderId": random.randint(100000, 999999),
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else "65000"
        }

        logging.info(f"Response: {response}")

        return response

    except Exception as e:
        logging.error(str(e))
        raise