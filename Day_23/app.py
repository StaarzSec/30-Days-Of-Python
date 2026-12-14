# python -m venv venv
# .\venv\Scripts\Activate.ps1
# pip install -r requirements.txt
# python app.py
# deactivate
import sys

from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return f'<h1>Hello from {sys.prefix}</h1>'


if __name__ == '__main__':
    app.run(debug=True)
