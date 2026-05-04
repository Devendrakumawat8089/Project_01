from flask  import Flask , render_template , request
import mysql.connector

app = Flask(__name__)

conn =  mysql.connector.connect(host='localhost' , 
                                user ='root',
                                password = '1234',
                                database = 'feedback_form_data')

cursor = conn.cursor()

@app.route('/')

def form():
    return render_template('index.html')

@app.route('/submit' , methods =['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    
    query = 'INSERT INTO feedback1 (name , email , message)  VALUES (%s, %s,%s)'
    
    values = (name , email, message)
    
    cursor.execute(query , values)
    
    conn.commit()
    
    return "Thanks For Sumbiting ! Visit Again"


if __name__ =='__main__':
    app.run(debug=True)
    