from ..database.connection import get_db_connection
from ..models.apolice import Apolice

def add_apolice(apolice: Apolice):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO apolice (proposta_id) VALUES (?)',
        (apolice.proposta_id,)
    )
    conn.commit()
    conn.close()

def get_apolice(apolice_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM apolice WHERE apolice_id = ?', (apolice_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Apolice(**row)
    return None

def get_all_apolices():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM apolice')
    rows = cursor.fetchall()
    conn.close()
    return [Apolice(**row) for row in rows]
