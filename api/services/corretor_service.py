from ..database.connection import get_db_connection
from ..models.corretor import Corretor

def add_corretor(corretor: Corretor):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO corretor (nome_corretor, cnpj, endereco_id) VALUES (?, ?, ?)',
        (corretor.nome_corretor, corretor.cnpj, corretor.endereco_id)
    )
    conn.commit()
    conn.close()

def get_corretor(id_corretor: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM corretor WHERE id_corretor = ?', (id_corretor,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Corretor(**row)
    return None

def get_all_corretores():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM corretor')
    rows = cursor.fetchall()
    conn.close()
    return [Corretor(**row) for row in rows]

def update_corretor(corretor: Corretor):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE corretor SET nome_corretor = ?, cnpj = ?, endereco_id = ? WHERE id_corretor = ?',
        (corretor.nome_corretor, corretor.cnpj, corretor.endereco_id, corretor.id_corretor)
    )
    conn.commit()
    conn.close()

def delete_corretor(id_corretor: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM corretor WHERE id_corretor = ?', (id_corretor,))
    conn.commit()
    conn.close()
