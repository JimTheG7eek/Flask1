from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('about.html')

@app.route('/hello')
def index1():
    person = "Bob"
    action = "dancing"
    return render_template('index.html',
name=person, verb=action)

@app.route('/goodbye')
def goodbye():
    message = "<h2>This is the second page!</h2>"
    return message

if __name__ == "__main__":
    app.run(debug=True)