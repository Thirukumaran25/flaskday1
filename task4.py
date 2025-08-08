from flask import Flask

app = Flask(__name__)


@app.route('/hello/<name>')
def hello(name):
    return f'<h1>Hello, {name}!</h1>'


@app.route('/greet/<name>/<time>')
def greet(name, time):
    time = time.lower()
    
    if time in ['morning', 'am']:
        greeting = f'Good Morning, {name}!'
    elif time in ['evening', 'pm', 'night']:
        greeting = f'Good Evening, {name}!'
    else:
        greeting = f'Hello, {name}!'

    return f'<h2>{greeting}</h2>'

if __name__ == '__main__':
    app.run(debug=True)
