from flask import Flask
from os import environ
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# This tells Flask where the database is
app.config['SQLALCHEMY_DATABASE_URI'] = environ.get('DATABASE_URL', 'sqlite:///local.db')

db = SQLAlchemy(app)

@app.route('/')
def hello_world():
    return '<h1>Hello, Flask!</h1><p>Database configured.</p>'

if __name__ == '__main__':
    app.run(debug=True, port=5001)
