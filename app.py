from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello, SmartFace Attendance System!'

if __name__ == '__name__':
    app.run(debug=True, host='127.0.0.1', port=5000)
