# models/market_price.py
import pymysql
from database import get_connection

# ================================
# GET ALL MARKET PRICES
# ================================
def get_all_market_prices():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
        SELECT mp.market_id, mp.crop_id, mp.date, mp.price_per_unit, mp.market_location,
               c.crop_name
        FROM Market_Price mp
        LEFT JOIN Crops c ON mp.crop_id = c.crop_id
        ORDER BY mp.date DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


# ================================
# GET SINGLE MARKET PRICE
# ================================
def get_market_price(market_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM Market_Price WHERE market_id=%s", (market_id,))
    row = cursor.fetchone()

    conn.close()
    return row


# ================================
# ADD MARKET PRICE
# ================================
def add_market_price(crop_id, date, price_per_unit, market_location):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Market_Price (crop_id, date, price_per_unit, market_location)
        VALUES (%s, %s, %s, %s)
    """, (crop_id, date, price_per_unit, market_location))

    conn.commit()
    conn.close()


# ================================
# UPDATE MARKET PRICE
# ================================
def update_market_price(market_id, crop_id, date, price_per_unit, market_location):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Market_Price
        SET crop_id=%s, date=%s, price_per_unit=%s, market_location=%s
        WHERE market_id=%s
    """, (crop_id, date, price_per_unit, market_location, market_id))

    conn.commit()
    conn.close()


# ================================
# DELETE MARKET PRICE
# ================================
def delete_market_price(market_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Market_Price WHERE market_id=%s", (market_id,))
    conn.commit()
    conn.close()
