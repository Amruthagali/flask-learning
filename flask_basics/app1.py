from flask import Flask, render_template
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html', name = 'Amrutha')
@app.route('/about')
def about():
    return "<h2>I'm Amrutha, learning Python Full Stack Dev 💻</h2>"

if __name__ == '__main__':   
    app.run(debug=True)