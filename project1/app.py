from flask import Flask  # type:ignore
app = Flask(__name__)


# decorator --> converts string to http response
@app.route('/', methods=['GET'])
def home():  # nonvoid function
    return 'hello flask'


@app.route('/second', methods=['GET'])
def second():
    return '<center> we are in second page <center/>'


@app.route('/third/<id>')
def third(id):
    return f'<center> we are in third page {id} <center/>'


app.run()
