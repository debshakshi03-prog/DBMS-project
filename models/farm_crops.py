# models/farm_crops.py
import pymysql
from database import get_connection


# ---------------------------
# GET ALL FARM-CROP RECORDS
# ---------------------------
def get_all_farm_crops():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
      SELECT 
        fc.farm_crop_id,
        fc.farm_id,
        fc.crop_id,
        fc.season,
        fc.year,
        f.location AS farm_name,
        c.crop_name AS crop_name
      FROM Farm_Crops fc
      LEFT JOIN Farms f ON fc.farm_id = f.farm_id
      LEFT JOIN Crops c ON fc.crop_id = c.crop_id
      ORDER BY fc.farm_crop_id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


# ---------------------------
# GET SINGLE FARM-CROP RECORD
# ---------------------------
def get_farm_crop(farm_crop_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM Farm_Crops WHERE farm_crop_id=%s", (farm_crop_id,))
    record = cursor.fetchone()

    conn.close()
    return record


# ---------------------------
# ADD A FARM-CROP RECORD
# ---------------------------
def add_farm_crop(farm_id, crop_id, season, year):
    conn = get_connection()
    cursor = conn.cursor()

    # Handle empty values
    season = season or None
    year = year or None

    cursor.execute("""
        INSERT INTO Farm_Crops (farm_id, crop_id, season, year)
        VALUES (%s, %s, %s, %s)
    """, (farm_id, crop_id, season, year))

    conn.commit()
    conn.close()


# ---------------------------
# UPDATE A FARM-CROP RECORD
# ---------------------------
def update_farm_crop(farm_crop_id, farm_id, crop_id, season, year):
    conn = get_connection()
    cursor = conn.cursor()

    season = season or None
    year = year or None

    cursor.execute("""
        UPDATE Farm_Crops
        SET farm_id=%s, crop_id=%s, season=%s, year=%s
        WHERE farm_crop_id=%s
    """, (farm_id, crop_id, season, year, farm_crop_id))

    conn.commit()
    conn.close()


# ---------------------------
# DELETE A FARM-CROP RECORD
# ---------------------------
def delete_farm_crop(farm_crop_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Disable foreign key checks temporarily
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

    # Delete dependent child rows first
    cursor.execute("DELETE FROM Farm_Pest_Records WHERE farm_crop_id=%s", (farm_crop_id,))

    # Delete parent row
    cursor.execute("DELETE FROM Farm_Crops WHERE farm_crop_id=%s", (farm_crop_id,))

    # Re-enable foreign key checks
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

    conn.commit()
    conn.close()

