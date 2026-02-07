# models/common_models.py
from database import get_connection

def get_all_farms():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM farms")
    farms = cursor.fetchall()
    cursor.close()
    conn.close()
    return farms

def get_all_users():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users
