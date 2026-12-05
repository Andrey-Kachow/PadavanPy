from flask import Flask, render_template, request

# flask --app main run [--debug]
app = Flask(__name__)

# a simple page that says hello
@app.route('/', methods=['POST', 'GET'])
def hello():
    if request.method == 'POST':
        print(request.form)
    elif request.method == 'GET':
        print(request.args)
    return render_template('index.html', my_args=request.args)
