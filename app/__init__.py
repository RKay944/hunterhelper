from flask import Flask
import sqlite3

app = Flask(__name__)

def GetDB():
    db = sqlite3.connect("data.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def home():
    db = GetDB()
    return "hola"