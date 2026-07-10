import mysql.connector

def get_connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456789",
        database="flask_db"
    )

