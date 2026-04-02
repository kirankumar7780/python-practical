from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello,My Name is Kiran"

if __name__ == '__main__':
    app.run(debug=True)