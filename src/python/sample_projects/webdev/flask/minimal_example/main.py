from flask import Flask, request

# flask --app main run
app = Flask(__name__)


# a simple page that says hello
@app.route('/hello')
def hello():
    print(request.args)
    return "Hello World"
