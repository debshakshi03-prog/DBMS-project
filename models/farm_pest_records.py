import pymysql
from database import get_connection

def get_all_farm_pest_records():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
        SELECT r.record_id, r.farm_crop_id, r.pest_id, r.detection_date, r.treatment,
               fc.season, fc.year,
               c.crop_name,
               p.name AS pest_name
        FROM Farm_Pest_Records r
        LEFT JOIN Farm_Crops fc ON r.farm_crop_id = fc.farm_crop_id
        LEFT JOIN Crops c ON fc.crop_id = c.crop_id
        LEFT JOIN Pest_Diseases p ON r.pest_id = p.pest_id
        ORDER BY r.record_id DESC
    """)
    
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_farm_pest_record(record_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM Farm_Pest_Records WHERE record_id=%s", (record_id,))
    row = cursor.fetchone()

    conn.close()
    return row


def add_farm_pest_record(farm_crop_id, pest_id, detection_date, treatment):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Farm_Pest_Records (farm_crop_id, pest_id, detection_date, treatment)
        VALUES (%s, %s, %s, %s)
    """, (farm_crop_id, pest_id, detection_date, treatment))

    conn.commit()
    conn.close()


def update_farm_pest_record(record_id, farm_crop_id, pest_id, detection_date, treatment):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Farm_Pest_Records
        SET farm_crop_id=%s, pest_id=%s, detection_date=%s, treatment=%s
        WHERE record_id=%s
    """, (farm_crop_id, pest_id, detection_date, treatment, record_id))

    conn.commit()
    conn.close()


def delete_farm_pest_record(record_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Farm_Pest_Records WHERE record_id=%s", (record_id,))
    conn.commit()

    conn.close()
