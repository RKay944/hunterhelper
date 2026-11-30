from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def GetDB():
    db = sqlite3.connect("data.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def home():
    db = GetDB()
    monsters = db.execute("SELECT * FROM monsters").fetchall()
    db.close()
    return render_template('index.html', monsters=monsters)