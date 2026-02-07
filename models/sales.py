# models/sales.py
import pymysql
from database import get_connection

def get_all_sales():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
        SELECT s.sales_id, s.farm_crop_id, s.quantity, s.price_per_unit, 
               s.buyer_name, s.sale_date,
               fc.farm_id, fc.crop_id
        FROM Sales s
        LEFT JOIN Farm_Crops fc ON s.farm_crop_id = fc.farm_crop_id
        ORDER BY s.sales_id DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_sale(sales_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM Sales WHERE sales_id=%s", (sales_id,))
    row = cursor.fetchone()
    conn.close()
    return row


def add_sale(farm_crop_id, quantity, price_per_unit, buyer_name, sale_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Sales (farm_crop_id, quantity, price_per_unit, buyer_name, sale_date)
        VALUES (%s, %s, %s, %s, %s)
    """, (farm_crop_id, quantity, price_per_unit, buyer_name, sale_date))
    conn.commit()
    conn.close()


def update_sale(sales_id, farm_crop_id, quantity, price_per_unit, buyer_name, sale_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Sales
        SET farm_crop_id=%s, quantity=%s, price_per_unit=%s,
            buyer_name=%s, sale_date=%s
        WHERE sales_id=%s
    """, (farm_crop_id, quantity, price_per_unit, buyer_name, sale_date, sales_id))
    conn.commit()
    conn.close()


def delete_sale(sales_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Sales WHERE sales_id=%s", (sales_id,))
    conn.commit()
    conn.close()
