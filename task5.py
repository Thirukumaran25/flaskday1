from flask import Flask
from datetime import datetime



app = Flask(__name__)


quotes = {
    "monday": "Start your week with purpose.",
    "tuesday": "Keep going. You're getting there.",
    "wednesday": "Halfway to the weekend!",
    "thursday": "Push through. Almost there.",
    "friday": "Finish strong!",
    "saturday": "Relax and recharge.",
    "sunday": "Plan and prepare for success."
}



def styled_quote(quote, day=None):
    return f'''
    <div style="font-family: Arial; text-align: center; margin-top: 50px;">
        <h1 style="color: #2c3e50;">Quote{f" for {day.capitalize()}" if day else ""}</h1>
        <p style="font-size: 24px; color: #16a085;"><i>“{quote}”</i></p>
        <hr style="width: 50%; margin: auto; margin-top: 30px;">
    </div>
    '''

@app.route('/')
def today_quote():
    today = datetime.now().strftime('%A').lower()
    quote = quotes.get(today, "No quote available.")
    return styled_quote(quote)

@app.route('/quote/<day>')
def quote_by_day(day):
    day = day.lower()
    if day in quotes:
        return styled_quote(quotes[day], day)
    else:
        return f'<h2 style="color:red; text-align:center;">Invalid day: {day}</h2>', 404

if __name__ == '__main__':
    app.run(debug=True)
