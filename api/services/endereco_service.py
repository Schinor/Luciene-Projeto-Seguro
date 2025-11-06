from ..database.connection import get_db_connection
from ..models.endereco import Endereco

def add_endereco(endereco: Endereco):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO enderecos (cep, logradouro, numero, complemento, bairro, cidade, estado) VALUES (?, ?, ?, ?, ?, ?, ?)',
        (endereco.cep, endereco.logradouro, endereco.numero, endereco.complemento, endereco.bairro, endereco.cidade, endereco.estado)
    )
    conn.commit()
    conn.close()

def get_endereco(endereco_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM enderecos WHERE endereco_id = ?', (endereco_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Endereco(**row)
    return None

def get_all_enderecos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM enderecos')
    rows = cursor.fetchall()
    conn.close()
    return [Endereco(**row) for row in rows]

def update_endereco(endereco: Endereco):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE enderecos SET cep = ?, logradouro = ?, numero = ?, complemento = ?, bairro = ?, cidade = ?, estado = ? WHERE endereco_id = ?',
        (endereco.cep, endereco.logradouro, endereco.numero, endereco.complemento, endereco.bairro, endereco.cidade, endereco.estado, endereco.endereco_id)
    )
    conn.commit()
    conn.close()

def delete_endereco(endereco_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM enderecos WHERE endereco_id = ?', (endereco_id,))
    conn.commit()
    conn.close()
