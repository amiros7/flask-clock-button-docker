from flask import Flask, render_template
import requests
import os

app = Flask(__name__)

CLOCK_APP_URL = os.environ.get("CLOCK_APP_URL")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/decrement', methods=['POST'])
def decrement():
    try:
        requests.post(f"{CLOCK_APP_URL}/update_time")
        return "Time updated!"
    except:
        return "Error connecting to clock_app"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
