import pymysql
from database import get_connection

def get_all_allocations():
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
        SELECT a.allocation_id, a.equipment_id, a.farm_id,
               a.start_date, a.end_date,
               e.name AS equipment_name,
               f.location AS farm_location
        FROM Equipment_Allocation a
        LEFT JOIN Equipment e ON a.equipment_id = e.equipment_id
        LEFT JOIN Farms f ON a.farm_id = f.farm_id
        ORDER BY a.allocation_id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_allocation(allocation_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM Equipment_Allocation WHERE allocation_id=%s", (allocation_id,))
    row = cursor.fetchone()

    conn.close()
    return row


def add_allocation(equipment_id, farm_id, start_date, end_date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Equipment_Allocation (equipment_id, farm_id, start_date, end_date)
        VALUES (%s, %s, %s, %s)
    """, (equipment_id, farm_id, start_date, end_date))

    conn.commit()
    conn.close()


def update_allocation(allocation_id, equipment_id, farm_id, start_date, end_date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Equipment_Allocation
        SET equipment_id=%s, farm_id=%s, start_date=%s, end_date=%s
        WHERE allocation_id=%s
    """, (equipment_id, farm_id, start_date, end_date, allocation_id))

    conn.commit()
    conn.close()


def delete_allocation(allocation_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Equipment_Allocation WHERE allocation_id=%s", (allocation_id,))
    conn.commit()

    conn.close()
