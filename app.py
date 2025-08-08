from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask! This is your first web app." 

@app.route('/about')
def about():
    print("About page message")
    return "This is about page."

@app.route('/user/<username>')
def show_user(username):
    return f'<h1>Hello, {username}!</h1>'


@app.route('/getmethod', methods=['GET','POST'])
def getmethod():
    if request.method == 'POST':
        print("Method used: POST")
        return "You sent a POST request!"
    else:
        print("Method used: GET")
        return "You sent a GET request!"

@app.route('/welcome')
def welcome():
    return '''
            <h1 style="color: blue; text-align: center;">This is Welcome page</h1>
            <p>This is a paragraph</p>
            <br>
            <p style="font-style: italic; color: green;">This is another paragraph, separated by a line break.</p>
            <hr>
            <p style="background-color: #f0f0f0; padding: 10px;">Below the horizontal line, you can continue with more content.</p>
            '''

if __name__ == '__main__': 
    app.run(debug=True)