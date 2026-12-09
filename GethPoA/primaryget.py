import pymongo
from pymongo import MongoClient

my_dict = {}
#get_data_migration_allow
data1=contract.functions.get_data_migration_allow().call()
if data1==True:
    for i in range(len(data)):
        my_dict = {"pregnancy":data[i-7], "plasma":data[i-6], "bp":data[i-5], "skin":data[i-4], "insulin":data[i-3], "bmi":data[i-2], "dpf":data[i-1], "age":data[i]}
else:
    print("rejected")

#cluster = MongoClient("mongodb+srv://upasana:1234@cluster0.eoztq.mongodb.net/blockchain?retryWrites=true&w=majority")
#db = cluster["blockchain"]
#collection = db["health details"]
#collection.insert_one(my_dict)




