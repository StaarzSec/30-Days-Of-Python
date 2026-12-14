import os

from pymongo import MongoClient

client = MongoClient(os.environ.get('MONGODB_URI', 'mongodb://localhost:27017'))
db = client['thirty_days_of_python']
students = db['students']

students.insert_many([
    {'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'age': 250},
    {'name': 'David', 'country': 'UK', 'city': 'London', 'age': 34},
    {'name': 'John', 'country': 'Sweden', 'city': 'Stockholm', 'age': 28},
])

print(students.find_one({'name': 'John'}))
for student in students.find({'age': {'$gt': 30}}, {'_id': 0}).sort('age', -1).limit(2):
    print(student)

students.update_one({'name': 'Asabeneh'}, {'$set': {'age': 38}})
students.delete_one({'name': 'John'})
print(students.count_documents({}))

students.drop()
