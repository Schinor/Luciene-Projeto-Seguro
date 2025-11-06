from ..database.connection import get_db_connection
from ..models.usuario import Usuario

def add_usuario(usuario: Usuario):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO usuario (nome, cpf, data_nascimento, telefone, email, senha, endereco_id, reset_token, reset_token_expiracao, tus_code, nome_social) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
        (usuario.nome, usuario.cpf, usuario.data_nascimento, usuario.telefone, usuario.email, usuario.senha, usuario.endereco_id, usuario.reset_token, usuario.reset_token_expiracao, usuario.tus_code, usuario.nome_social)
    )
    conn.commit()
    conn.close()

def get_usuario(usuario_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuario WHERE usuario_id = ?', (usuario_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Usuario(**row)
    return None

def get_all_usuarios():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuario')
    rows = cursor.fetchall()
    conn.close()
    return [Usuario(**row) for row in rows]

def update_usuario(usuario: Usuario):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE usuario SET nome = ?, cpf = ?, data_nascimento = ?, telefone = ?, email = ?, senha = ?, endereco_id = ?, reset_token = ?, reset_token_expiracao = ?, tus_code = ?, nome_social = ? WHERE usuario_id = ?',
        (usuario.nome, usuario.cpf, usuario.data_nascimento, usuario.telefone, usuario.email, usuario.senha, usuario.endereco_id, usuario.reset_token, usuario.reset_token_expiracao, usuario.tus_code, usuario.nome_social, usuario.usuario_id)
    )
    conn.commit()
    conn.close()

def delete_usuario(usuario_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM usuario WHERE usuario_id = ?', (usuario_id,))
    conn.commit()
    conn.close()
