# models/insurance.py
import pymysql
from database import get_connection

def get_all_insurance():
    """Return all insurance records with farmer name and crop name."""
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("""
        SELECT i.insurance_id, i.farmer_id, i.crop_id,
               i.policy_number, i.start_date, i.end_date, i.coverage_amount,
               f.name AS farmer_name,
               c.crop_name
        FROM Insurance i
        LEFT JOIN Farmers f ON i.farmer_id = f.farmer_id
        LEFT JOIN Crops c ON i.crop_id = c.crop_id
        ORDER BY i.insurance_id DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_insurance(insurance_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM Insurance WHERE insurance_id=%s", (insurance_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def add_insurance(farmer_id, crop_id, policy_number, start_date, end_date, coverage_amount):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Insurance (farmer_id, crop_id, policy_number, start_date, end_date, coverage_amount)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (farmer_id, crop_id, policy_number, start_date, end_date, coverage_amount))
    conn.commit()
    conn.close()

def update_insurance(insurance_id, farmer_id, crop_id, policy_number, start_date, end_date, coverage_amount):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Insurance
        SET farmer_id=%s, crop_id=%s, policy_number=%s, start_date=%s, end_date=%s, coverage_amount=%s
        WHERE insurance_id=%s
    """, (farmer_id, crop_id, policy_number, start_date, end_date, coverage_amount, insurance_id))
    conn.commit()
    conn.close()

def delete_insurance(insurance_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Insurance WHERE insurance_id=%s", (insurance_id,))
    conn.commit()
    conn.close()
