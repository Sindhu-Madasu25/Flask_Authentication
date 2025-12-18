import mysql.connector

def get_db_connection():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="flask_db",
            port=3306,
            use_pure=True
        )
    except mysql.connector.Error as e:
        print("DB CONNECTION ERROR:", e)
        return None
