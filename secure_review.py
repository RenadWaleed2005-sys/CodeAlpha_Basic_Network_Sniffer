import sqlite3
import os

DB_PASSWORD = "SuperSecretPassword123!" 

def get_user_data():
    filename = input("Enter log file name to view: ")
    os.system(f"cat logs/{filename}") 

    username = input("Enter username: ")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    
    return cursor.fetchall()

if __name__ == "__main__":
    get_user_data()

