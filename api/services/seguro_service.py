from ..database.connection import get_db_connection
from ..models.seguro import SeguroAuto, SeguroResidencial, SeguroVida, SeguroEmpresarial

# Funções para SeguroAuto
def add_seguro_auto(seguro_auto: SeguroAuto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO seguro_auto (placa, modelo, ano, endereco_id) VALUES (?, ?, ?, ?)',
        (seguro_auto.placa, seguro_auto.modelo, seguro_auto.ano, seguro_auto.endereco_id)
    )
    conn.commit()
    conn.close()

def get_seguro_auto(seguro_auto_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_auto WHERE seguro_auto_id = ?', (seguro_auto_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return SeguroAuto(**row)
    return None

def get_all_seguros_auto():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_auto')
    rows = cursor.fetchall()
    conn.close()
    return [SeguroAuto(**row) for row in rows]

# Funções para SeguroResidencial
def add_seguro_residencial(seguro_residencial: SeguroResidencial):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO seguro_residencial (tipo, endereco_id) VALUES (?, ?)',
        (seguro_residencial.tipo, seguro_residencial.endereco_id)
    )
    conn.commit()
    conn.close()

def get_seguro_residencial(seguro_residencial_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_residencial WHERE seguro_residencial_id = ?', (seguro_residencial_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return SeguroResidencial(**row)
    return None

def get_all_seguros_residencial():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_residencial')
    rows = cursor.fetchall()
    conn.close()
    return [SeguroResidencial(**row) for row in rows]

# Funções para SeguroVida
def add_seguro_vida(seguro_vida: SeguroVida):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO seguro_vida (atividade, endereco_id) VALUES (?, ?)',
        (seguro_vida.atividade, seguro_vida.endereco_id)
    )
    conn.commit()
    conn.close()

def get_seguro_vida(seguro_vida_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_vida WHERE seguro_vida_id = ?', (seguro_vida_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return SeguroVida(**row)
    return None

def get_all_seguros_vida():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_vida')
    rows = cursor.fetchall()
    conn.close()
    return [SeguroVida(**row) for row in rows]

# Funções para SeguroEmpresarial
def add_seguro_empresarial(seguro_empresarial: SeguroEmpresarial):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO seguro_empresarial (atividade, endereco_id) VALUES (?, ?)',
        (seguro_empresarial.atividade, seguro_empresarial.endereco_id)
    )
    conn.commit()
    conn.close()

def get_seguro_empresarial(seguro_empresarial_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_empresarial WHERE seguro_empresarial_id = ?', (seguro_empresarial_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return SeguroEmpresarial(**row)
    return None

def get_all_seguros_empresarial():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM seguro_empresarial')
    rows = cursor.fetchall()
    conn.close()
    return [SeguroEmpresarial(**row) for row in rows]
