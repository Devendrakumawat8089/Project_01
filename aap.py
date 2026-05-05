from flask import Flask, render_template, request, jsonify
import mysql.connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234',
    database='feedback_form_data'
)
cursor = conn.cursor()


@app.route('/')
def form():
    # return render_template('index.html')
    return render_template('Registration.html')

@app.route('/submit', methods=['POST'])
def submit():
    name    = request.form['name']
    email   = request.form['email']
    message = request.form['message']

    query  = 'INSERT INTO feedback1 (name, email, message) VALUES (%s, %s, %s)'
    values = (name, email, message)
    cursor.execute(query, values)
    conn.commit()

    return "Thanks For Submitting! Visit Again"


@app.route('/register', methods=['POST'])
def register():
    data = request.json

    fname    = data.get('fname')
    lname    = data.get('lname')
    gender   = data.get('gender')
    dob      = data.get('dob')
    phone    = data.get('phone')
    email    = data.get('email')
    password = data.get('password')
    city     = data.get('city')

    query  = """INSERT INTO users 
                (first_name, last_name, gender, dob, phone, email, password, city) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
    values = (fname, lname, gender, dob or None, phone, email, password, city)

    cursor.execute(query, values)
    conn.commit()

    return jsonify({'success': True, 'message': 'Registration ho gayi!'})


if __name__ == '__main__':
    app.run(debug=True)