from ..database.connection import get_db_connection
from ..models.reembolso import Reembolso

def add_reembolso(reembolso: Reembolso):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO reembolso (seguro_auto_id, nome_plano_id, valor) VALUES (?, ?, ?)',
        (reembolso.seguro_auto_id, reembolso.nome_plano_id, reembolso.valor)
    )
    conn.commit()
    conn.close()

def get_reembolso(reembolso_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reembolso WHERE reembolso_id = ?', (reembolso_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Reembolso(**row)
    return None

def get_all_reembolsos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reembolso')
    rows = cursor.fetchall()
    conn.close()
    return [Reembolso(**row) for row in rows]
