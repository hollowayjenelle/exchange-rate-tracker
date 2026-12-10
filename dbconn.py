from dotenv import load_dotenv
import pymongo, os

load_dotenv()

myclient = pymongo.MongoClient(os.environ.get('DB_CONN_URL'))
mydb = myclient[os.environ.get('MONGO_DB_NAME')]
mycol = mydb[os.environ.get('MONGO_DB_COLLECTION')]