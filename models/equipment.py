# models/equipment.py

import pymysql
from database import get_connection

def get_all_equipment():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)   # <-- KEY FIX
    cursor.execute("SELECT * FROM Equipment ORDER BY equipment_id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_equipment(equipment_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM Equipment WHERE equipment_id=%s", (equipment_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def add_equipment(name, type_, purchase_date, cost):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Equipment (name, type, purchase_date, cost)
        VALUES (%s, %s, %s, %s)
    """, (name, type_, purchase_date, cost))
    conn.commit()
    conn.close()

def update_equipment(equipment_id, name, type_, purchase_date, cost):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Equipment
        SET name=%s, type=%s, purchase_date=%s, cost=%s
        WHERE equipment_id=%s
    """, (name, type_, purchase_date, cost, equipment_id))
    conn.commit()
    conn.close()

def delete_equipment(equipment_id):
    conn = get_connection()
    cursor = conn.cursor()

    # First delete child records
    cursor.execute("DELETE FROM Equipment_Allocation WHERE equipment_id=%s", (equipment_id,))

    # Then delete equipment
    cursor.execute("DELETE FROM Equipment WHERE equipment_id=%s", (equipment_id,))

    conn.commit()
    conn.close()

