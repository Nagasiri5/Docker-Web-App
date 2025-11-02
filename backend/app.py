from flask import Flask
import mysql.connector
app = Flask(__name__)

@app.route('/')
def home():
    db = mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="testdb"
    )
    cursor = db.cursor()
    cursor.execute("SELECT message FROM messages LIMIT 1")
    result = cursor.fetchone()
    return f"Backend connected to DB: {result[0]}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
