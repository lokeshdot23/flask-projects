from flask import Flask
app = Flask(__name__)


@app.route('/', methods=['GET'])
def home():
    return 'hello world app 2'


@app.route('/second/<id>')
def second(id):
    return f'hello id: {id}'
