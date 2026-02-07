# models/crops.py
import pymysql
from database import get_connection

def get_all_crops():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
        SELECT crop_id, crop_name
        FROM Crops
        ORDER BY crop_name ASC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_crop(crop_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM Crops WHERE crop_id=%s", (crop_id,))
    row = cursor.fetchone()

    conn.close()
    return row
