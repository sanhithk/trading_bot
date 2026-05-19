import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import logger

# Load environment variables
load_dotenv()

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance client configured for the Futures Testnet.
    """
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')

    if not api_key or not api_secret:
        logger.error("API credentials missing. Please check your .env file.")
        raise ValueError("Missing BINANCE_API_KEY or BINANCE_API_SECRET in environment variables.")

    try:
        # Initialize client with testnet enabled
        client = Client(api_key, api_secret, testnet=True)
        
        # Explicitly set the base URLs to ensure all interactions use the provided testnet URL
        client.API_URL = 'https://testnet.binancefuture.com/fapi'
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        client.FUTURES_TESTNET_URL = 'https://testnet.binancefuture.com/fapi'
        
        logger.info("Binance client initialized successfully, pointing to https://testnet.binancefuture.com")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize Binance client: {e}")
        raise
