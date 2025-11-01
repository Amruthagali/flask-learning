from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    user = {"name": "Amrutha", "role": "Python Full Stack Learner"}
    return render_template('index.html', user = user)
@app.route('/profile')
def profile():
    skills = ["Python", "Flask", "HTML", "CSS", "JavaScript"]
    return render_template('profile.html', skills=skills)
@app.route('/contact')
def contact():
    details = {"name": "Amrutha", "email": "amruthagali2005@gmail.com"}
    return render_template('contact.html', details=details, available = True)
if __name__ == '__main__':
    app.run(debug=True)