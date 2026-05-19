from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

def place_market_order(client: Client, symbol: str, side: str, quantity: float):
    """
    Places a MARKET order on Binance Futures Testnet.
    """
    logger.info(f"Attempting to place MARKET order: {side} {quantity} {symbol}")
    try:
        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='MARKET',
            quantity=quantity
        )
        logger.info(f"MARKET order placed successfully.")
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception while placing MARKET order: {e}")
        return None
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception while placing MARKET order: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error while placing MARKET order: {e}")
        return None

def place_limit_order(client: Client, symbol: str, side: str, quantity: float, price: float):
    """
    Places a LIMIT order on Binance Futures Testnet.
    """
    logger.info(f"Attempting to place LIMIT order: {side} {quantity} {symbol} at price {price}")
    try:
        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='LIMIT',
            timeInForce='GTC', # Good Till Cancel
            quantity=quantity,
            price=price
        )
        logger.info(f"LIMIT order placed successfully.")
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception while placing LIMIT order: {e}")
        return None
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception while placing LIMIT order: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error while placing LIMIT order: {e}")
        return None
