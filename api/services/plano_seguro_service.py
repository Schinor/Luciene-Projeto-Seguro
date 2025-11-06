from ..database.connection import get_db_connection
from ..models.plano_seguro import PlanoSeguro

def add_plano_seguro(plano_seguro: PlanoSeguro):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO planos_seguro (nome_plano, valor_total, valor_parcela, detalhes) VALUES (?, ?, ?, ?)',
        (plano_seguro.nome_plano, plano_seguro.valor_total, plano_seguro.valor_parcela, plano_seguro.detalhes)
    )
    conn.commit()
    conn.close()

def get_plano_seguro(nome_plano_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM planos_seguro WHERE nome_plano_id = ?', (nome_plano_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return PlanoSeguro(**row)
    return None

def get_all_planos_seguro():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM planos_seguro')
    rows = cursor.fetchall()
    conn.close()
    return [PlanoSeguro(**row) for row in rows]

def update_plano_seguro(plano_seguro: PlanoSeguro):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE planos_seguro SET nome_plano = ?, valor_total = ?, valor_parcela = ?, detalhes = ? WHERE nome_plano_id = ?',
        (plano_seguro.nome_plano, plano_seguro.valor_total, plano_seguro.valor_parcela, plano_seguro.detalhes, plano_seguro.nome_plano_id)
    )
    conn.commit()
    conn.close()

def delete_plano_seguro(nome_plano_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM planos_seguro WHERE nome_plano_id = ?', (nome_plano_id,))
    conn.commit()
    conn.close()
