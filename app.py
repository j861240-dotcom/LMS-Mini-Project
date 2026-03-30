from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def login():
    return "<h2>Login Page</h2>"

app.run(debug=True)
