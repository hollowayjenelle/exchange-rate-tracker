import requests, os, mysql.connector, schedule, time
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
    host= os.environ.get('DB_HOST'),
    user= os.environ.get('DB_USER'),
    password = os.environ.get('DB_PASSWORD'),
    database = os.environ.get('DB_NAME')
)

mycursor = mydb.cursor()

def exchange_rate():
    token = os.environ.get('API_KEY')
    base_url = f"https://v6.exchangerate-api.com/v6/{token}/latest/USD"
    response = requests.get(base_url)
    daily_conversion_rates = response.json().get('conversion_rates')
    exchange_rate_date = response.json().get('time_last_update_utc')

    sql = "INSERT INTO exchange_rates (currency, rate, fx_date) VALUES (%s, %s, %s)"
    todays_rates = []

    date_query = "SELECT * FROM exchange_rates WHERE fx_date = %s LIMIT 1"
    mycursor.execute(date_query, (exchange_rate_date,))
    
    date_result = mycursor.fetchone()

    if date_result is None:
        for key, value in daily_conversion_rates.items():
            if key == "USD":
                continue
            todays_rates.append((key, value, exchange_rate_date))
    else:
        print (f'Data exists for {exchange_rate_date} already')
        return
    
    mycursor.executemany(sql, todays_rates)
    mydb.commit()

    print(mycursor.rowcount, 'was inserted')


schedule.every().day.at("03:30").do(exchange_rate)

while True:
    schedule.run_pending()
    time.sleep(1)