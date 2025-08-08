from flask import Flask
import random

app = Flask(__name__)

messages = [
    "Believe in yourself!",
    "Keep pushing forward!",
    "Success starts with self-discipline.",
    "You are capable of amazing things.",
    "Mistakes are proof you are trying.",
    "Dream big. Work hard. Stay focused.",
    "Turn your dreams into plans!"
]


@app.route('/message')
def random_message():
    quote = random.choice(messages)
    return styled_message(quote)


@app.route('/message/<int:index>')
def message_by_index(index):
    if 0 <= index < len(messages):
        return styled_message(messages[index])
    else:
        return styled_message(f"No message found at index {index}", color="red")


def styled_message(text, color="#2c3e50"):
    return f'''
    <div style="margin-top: 100px; text-align: center; font-family: Arial;">
        <p style="font-size: 28px; color: {color};"><b>{text}</b></p>
    </div>
    '''

if __name__ == '__main__':
    app.run(debug=True)
