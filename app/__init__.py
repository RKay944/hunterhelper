from flask import Flask, render_template, send_from_directory
import sqlite3

app = Flask(__name__)

def GetDB():
    conn = sqlite3.connect('database/data.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS monsters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT
        )
    ''')
    return conn

@app.route("/")
def home():
    db = GetDB()
    monsters = db.execute("SELECT * FROM monsters").fetchall()
    db.close()
    return render_template('index.html', monsters=monsters)

@app.route('/sw.js')
def service_worker():
    return send_from_directory('static', 'sw.js', mimetype='application/javascript')