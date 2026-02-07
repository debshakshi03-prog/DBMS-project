# models/weather.py
import pymysql
from database import get_connection

def get_all_weather():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("""
        SELECT w.weather_id, w.farm_id, w.date, w.temperature, w.rainfall, w.humidity,
               f.location AS farm_location
        FROM Weather_Data w
        LEFT JOIN Farms f ON w.farm_id = f.farm_id
        ORDER BY w.date DESC, w.weather_id DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_weather(weather_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM Weather_Data WHERE weather_id=%s", (weather_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def add_weather(farm_id, date, temperature, rainfall, humidity):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Weather_Data (farm_id, date, temperature, rainfall, humidity)
        VALUES (%s, %s, %s, %s, %s)
    """, (farm_id, date, temperature, rainfall, humidity))
    conn.commit()
    conn.close()

def update_weather(weather_id, farm_id, date, temperature, rainfall, humidity):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Weather_Data
        SET farm_id=%s, date=%s, temperature=%s, rainfall=%s, humidity=%s
        WHERE weather_id=%s
    """, (farm_id, date, temperature, rainfall, humidity, weather_id))
    conn.commit()
    conn.close()

def delete_weather(weather_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Weather_Data WHERE weather_id=%s", (weather_id,))
    conn.commit()
    conn.close()
