from flask import *

#tips: https://python-adv-web-apps.readthedocs.io/en/latest/flask3.html &
 #     https://www.geeksforgeeks.org/python/flask-creating-first-simple-application/

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/test')
def hello_world():
    return 'Hello World'

if __name__ == '__main__':
	app.run()
