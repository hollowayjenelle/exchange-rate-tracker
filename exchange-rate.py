import requests
import os

from dotenv import load_dotenv

load_dotenv()

token = os.environ.get('API_KEY')

base_url = f"https://v6.exchangerate-api.com/v6/{token}/latest/USD"

response = requests.get(base_url)

daily_conversion_rates = response.json().get('conversion_rates')