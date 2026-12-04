from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return "Proyecto DevSecOps - OCY1102"

@app.route('/user')
def get_user():
    username = request.args.get('name', '')
    # Consulta vulnerable intencional para pruebas SAST en Jenkins
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE name = '{username}'"
    return f"Query ejecutada: {query}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
