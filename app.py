# from flask import Flask
#
# app = Flask(__name__)
#
#
# @app.route('/')
# def hello_world():  # put application's code here
#     return 'Hello World!'
#
# @app.route('/contact_info')
# def contact_info():  # put application's code here
#     return 'Contact info'
#
#
# if __name__ == '__main__':
#     app.run()

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact_info')
def contact_info():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
