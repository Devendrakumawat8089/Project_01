import pytest
import mysql.connector
from aap import app

# Real Database Connection
@pytest.fixture
def db():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='1234',
        database='feedback_form_data'
    )
    cursor = conn.cursor()
    yield conn, cursor
    
    # Test ke baad cleanup (jo data insert hua wo delete karo)
    cursor.execute("DELETE FROM feedback1 WHERE email = 'test@gmail.com'")
    conn.commit()
    cursor.close()
    conn.close()


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# Test 1: Home page load hoti hai?
def test_form_page(client):
    response = client.get('/')
    assert response.status_code == 200

# Test 2: Real data database mein insert hota hai?
def test_submit_real_db(client, db):
    conn, cursor = db
    
    response = client.post('/submit', data={
        'name': 'Test User',
        'email': 'test@gmail.com',
        'message': 'Ye ek test message hai'
    })
    
    assert response.status_code == 200
    assert b'Thanks' in response.data
    
    # Database mein check karo ki data gaya ya nahi
    cursor.execute("SELECT * FROM feedback1 WHERE email = 'test@gmail.com'")
    result = cursor.fetchone()
    
    assert result is not None  # Data milna chahiye
    assert result[1] == 'Test User'     # name check
    assert result[2] == 'test@gmail.com' # email check

# Test 3: Empty data submit
def test_submit_empty(client):
    response = client.post('/submit', data={})
    assert response.status_code in [200, 400, 500]