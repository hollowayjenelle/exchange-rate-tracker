import requests, os, dbconn, schedule, time
from dotenv import load_dotenv

load_dotenv()


def exchange_rate():
    token = os.environ.get('API_KEY')
    base_url = f"https://v6.exchangerate-api.com/v6/{token}/latest/USD"
    response = requests.get(base_url)
    daily_conversion_rates = response.json().get('conversion_rates')
    exchange_rate_date = response.json().get('time_last_update_utc')

    date_query = {"fxDate": exchange_rate_date}

    document = dbconn.mycol.find_one(date_query)

    if document is None:
        try:
            new_document = {
                "fxDate": exchange_rate_date,
                "rates": daily_conversion_rates
            }
            dbconn.mycol.insert_one(new_document)
            print("1 document entered successfully")
        except:
            print("Something went wrong with the database connection")
    else:
        print(f"The exchange rates for {exchange_rate_date} are already recorded")

exchange_rate()
    
