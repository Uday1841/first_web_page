# UN=uday1234
# PW=uday@1234
# while True:
#     USER_NAME=UN
#     if USER_NAME==UN:
#         if PASSWORD==PW:
#             Login
#         else:
#             print('PASSWORD ERROR')
#     else:
#         print('INVALID USER NAME ')

from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os

# We explicitely tell Flask where the root directory is to serve files
app = Flask(__name__, template_folder='.', static_folder='.')

UN = "uday1234"
PW = "uday@1234"

UN = "saikiran"
PW = "sai@2329"

# Route to catch static files like CSS and videos manually so they never 404
@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)
 
@app.route('/')
def login_page():
    return render_template('login page.html')

@app.route('/home')
def home_page():
    return render_template('home page.html')

@app.route('/login', methods=['POST'])
def login():
    user_name = request.form.get('username')
    password = request.form.get('password')
    
    if user_name == UN and password == PW:
        return redirect(url_for('home_page'))
    # else:
    #     return "<h1>INVALID USER NAME OR PASSWORD</h1><a href='/'>Try Again</a>"

if __name__ == '__main__':
    app.run(debug=True)