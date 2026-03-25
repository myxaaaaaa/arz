import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
API_URLS = [
    "https://api.arz.market/api/getSelectedMarketplace/-1",
    "https://reserve-api.arz.market/api/getSelectedMarketplace/-1"
]