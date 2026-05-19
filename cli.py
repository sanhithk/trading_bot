import sys
from bot.client import get_binance_client
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import logger

def main():
    print("=== Binance Futures Testnet Trading Bot ===")
    
    try:
        # Initialize client
        client = get_binance_client()
    except Exception as e:
        print(f"Failed to initialize client: {e}")
        sys.exit(1)

    while True:
        try:
            # 1. Trading Symbol
            symbol = input("\n1. Enter Trading Symbol (e.g., BTCUSDT) or 'q' to quit: ").strip().upper()
            if symbol == 'Q':
                break
            if not validate_symbol(symbol):
                print("Invalid symbol format. Try again.")
                continue

            # 2. BUY or SELL
            side = input("2. Enter Order Side (BUY / SELL): ").strip().upper()
            if not validate_side(side):
                print("Invalid side. Must be BUY or SELL.")
                continue

            # 3. MARKET or LIMIT
            order_type = input("3. Enter Order Type (MARKET / LIMIT): ").strip().upper()
            if not validate_order_type(order_type):
                print("Invalid order type. Must be MARKET or LIMIT.")
                continue

            # 4. Quantity
            quantity_str = input("4. Enter Quantity: ").strip()
            if not validate_quantity(quantity_str):
                print("Invalid quantity. Must be a positive number.")
                continue
            quantity = float(quantity_str)

            # 5. Price (only if LIMIT)
            price = None
            if order_type == 'LIMIT':
                price_str = input("5. Enter Price: ").strip()
                if not validate_price(price_str):
                    print("Invalid price. Must be a positive number.")
                    continue
                price = float(price_str)

            # Confirm order
            print("\n--- Order Summary ---")
            print(f"Symbol: {symbol}")
            print(f"Side: {side}")
            print(f"Type: {order_type}")
            print(f"Quantity: {quantity}")
            if price:
                print(f"Price: {price}")
            print("---------------------")
            
            confirm = input("Confirm order? (y/n): ").strip().lower()
            if confirm != 'y':
                print("Order cancelled.")
                continue

            # Place Order
            print("Placing order...")
            response = None
            if order_type == 'MARKET':
                response = place_market_order(client, symbol, side, quantity)
            elif order_type == 'LIMIT':
                response = place_limit_order(client, symbol, side, quantity, price)

            if response:
                print("\n✅ Order Placed Successfully!")
                print(f"Order ID: {response.get('orderId')}")
                print(f"Status: {response.get('status')}")
            else:
                print("\n❌ Failed to place order. Check logs/trading.log for details.")

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            logger.error(f"Unexpected error in CLI loop: {e}")
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
