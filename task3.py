from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <h2>Enter your banner text:</h2>
    <p><a href="/banner/Hello">Click here to see a banner with "Hello"</a></p>
    '''

@app.route('/banner/<text>')
def banner_default(text):
    return f'<h1>{text}</h1>'

@app.route('/banner/<text>/<size>')
def banner_custom(text, size):
    size = size.lower()
    valid_sizes = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']

    if size not in valid_sizes:
        return f'<p>Invalid size. Please use one of: {", ".join(valid_sizes)}</p>', 400

    return f'<{size}>{text}</{size}>'

if __name__ == '__main__':
    app.run(debug=True)
