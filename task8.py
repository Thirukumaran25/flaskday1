from flask import Flask

app = Flask(__name__)


@app.route('/user/<name>')
def user(name):
    print(f"[LOG] /user/{name} was accessed")
    return f"Welcome, {name}!"


@app.route('/user/<name>/location/<city>')
def user_location(name, city):
    print(f"[LOG] /user/{name}/location/{city} was accessed")
    return f"Hi {name}, how is {city}?"

if __name__ == '__main__':
    app.run(debug=True)
