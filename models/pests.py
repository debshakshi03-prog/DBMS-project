# models/pests.py
import pymysql
from database import get_connection

def get_all_pests():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM Pest_Diseases ORDER BY pest_id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_pest(pest_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM Pest_Diseases WHERE pest_id=%s", (pest_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def add_pest(name, type_, symptoms, remedy):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Pest_Diseases (name, type, symptoms, remedy)
        VALUES (%s, %s, %s, %s)
    """, (name, type_, symptoms, remedy))
    conn.commit()
    conn.close()

def update_pest(pest_id, name, type_, symptoms, remedy):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Pest_Diseases
        SET name=%s, type=%s, symptoms=%s, remedy=%s
        WHERE pest_id=%s
    """, (name, type_, symptoms, remedy, pest_id))
    conn.commit()
    conn.close()

def delete_pest(pest_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Pest_Diseases WHERE pest_id=%s", (pest_id,))
    conn.commit()
    conn.close()
