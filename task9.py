from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    ip_address = request.remote_addr
    port = request.environ.get('SERVER_PORT', 'unknown')
    env = os.getenv('FLASK_ENV', 'production')  

    return (
        f"<h2>Server Info Dashboard</h2>"
        f"<p><b>Client IP:</b> {ip_address}</p>"
        f"<p><b>Port:</b> {port}</p>"
        f"<p><b>Environment:</b> {env}</p>"
    )

@app.route('/status')
def status():
    if app.debug:
        return "Running in Debug Mode"
    else:
        return "Running in Production Mode"

if __name__ == '__main__':
    app.run(debug=True, port=8000)
