import os
from datetime import datetime

from bson.errors import InvalidId
from bson.json_util import dumps
from bson.objectid import ObjectId
from flask import Flask, Response, request
from pymongo import MongoClient

MONGODB_URI = os.environ.get('MONGODB_URI', 'mongodb://localhost:27017')
client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
db = client['thirty_days_of_python']

app = Flask(__name__)

FIELDS = ['name', 'country', 'city', 'birthyear', 'skills', 'bio']


def json_response(data, status=200):
    return Response(dumps(data), status=status, mimetype='application/json')


def error(message, status):
    return json_response({'error': message}, status)


def parse_id(id):
    try:
        return ObjectId(id)
    except (InvalidId, TypeError):
        return None


def read_student_from_request(partial=False):
    data = request.get_json(silent=True) or request.form.to_dict()
    student = {field: data[field] for field in FIELDS if field in data}
    missing = [field for field in FIELDS if field not in student]
    if missing and not partial:
        return None, f'missing fields: {", ".join(missing)}'
    if 'skills' in student and isinstance(student['skills'], str):
        student['skills'] = [s.strip() for s in student['skills'].split(',') if s.strip()]
    if 'birthyear' in student:
        try:
            student['birthyear'] = int(student['birthyear'])
        except (TypeError, ValueError):
            return None, 'birthyear must be a number'
    return student, None


@app.route('/api/v1.0/students', methods=['GET'])
def students():
    return json_response(list(db.students.find()))


@app.route('/api/v1.0/students/<id>', methods=['GET'])
def single_student(id):
    object_id = parse_id(id)
    student = db.students.find_one({'_id': object_id}) if object_id else None
    if student is None:
        return error('student not found', 404)
    return json_response(student)


@app.route('/api/v1.0/students', methods=['POST'])
def create_student():
    student, message = read_student_from_request()
    if message:
        return error(message, 400)
    student['created_at'] = datetime.now()
    result = db.students.insert_one(student)
    return json_response(db.students.find_one({'_id': result.inserted_id}), 201)


@app.route('/api/v1.0/students/<id>', methods=['PUT'])
def update_student(id):
    object_id = parse_id(id)
    if object_id is None:
        return error('student not found', 404)
    changes, message = read_student_from_request(partial=True)
    if message:
        return error(message, 400)
    if not changes:
        return error('nothing to update', 400)
    result = db.students.update_one({'_id': object_id}, {'$set': changes})
    if result.matched_count == 0:
        return error('student not found', 404)
    return json_response(db.students.find_one({'_id': object_id}))


@app.route('/api/v1.0/students/<id>', methods=['DELETE'])
def delete_student(id):
    object_id = parse_id(id)
    result = db.students.delete_one({'_id': object_id}) if object_id else None
    if result is None or result.deleted_count == 0:
        return error('student not found', 404)
    return Response(status=204)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='127.0.0.1', port=port)
