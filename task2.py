from flask import Flask
from datetime import datetime

app = Flask(__name__)


OPEN_HOUR = 9
CLOSE_HOUR = 17

@app.route('/')
def check_hours():
    current_hour = datetime.now().hour
    if OPEN_HOUR <= current_hour < CLOSE_HOUR:
        return '<h1 style="color: green;">We are <b>open</b>!</h1>'
    else:
        return '<h1 style="color: red;">Sorry, we are <b>closed</b> now.</h1>'

@app.route('/contact')
def contact():
    return '''
    <h1>Contact Us</h1>
    <hr>
    <p><b>Email:</b> support@business.com</p>
    <p><b>Phone:</b> +1 123 456 7890</p>
    <p>We usually respond within 24 hours.</p>
    '''

if __name__ == '__main__':
    app.run(debug=True)
