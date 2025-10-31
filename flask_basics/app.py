from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Amrutha! Welcome to your first Flask App 🚀"

@app.route('/about')
def about():
    return "<h2>I'm Amrutha, learning Python Full Stack Dev 💻</h2>"

if __name__ == '__main__':
    app.run(debug=True)
