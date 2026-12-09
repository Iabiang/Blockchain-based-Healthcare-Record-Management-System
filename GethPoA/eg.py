import petl as etl
import pandas as pd
#import cdata.mongodb as mod
import pymongo
  
  
client = pymongo.MongoClient("mongodb+srv://upasana:1234@cluster0.eoztq.mongodb.net/blockchain?retryWrites=true&w=majority")
  
# Database Name
db = client["blockchain"]
  
# Collection Name
col = db["health details"]
  
x = col.find_one()
  
print(x)