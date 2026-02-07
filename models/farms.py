# models/farms.py
import pymysql
from database import get_connection

def get_all_farms():
    """
    Returns list of farms as dictionaries.
    Uses 'location' as the farm display name.
    """
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT farm_id, location FROM Farms ORDER BY location ASC")

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_farm(farm_id):
    conn = get_connection()
    cursor = conn.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM Farms WHERE farm_id=%s", (farm_id,))
    row = cursor.fetchone()

    conn.close()
    return row
