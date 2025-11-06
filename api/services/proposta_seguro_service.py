from ..database.connection import get_db_connection
from ..models.proposta_seguro import PropostaSeguro

def add_proposta_seguro(proposta_seguro: PropostaSeguro):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO propostas_seguro (usuario_id, endereco_id, seguro_auto_id, seguro_residencial_id, seguro_empresarial_id, seguro_vida_id, corretor_id, nome_plano, valor_parcela, num_parcela, reembolso_franquia_max, data_proposta, forma_pagamento, numero_de_parcelas, status_aprovacao, numero_apolice, vigencia_inicio, vigencia_fim, valor_total_pago, cobertura_limite, cobertura_premio, valor_total_liquido, valor_iof) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
        (proposta_seguro.usuario_id, proposta_seguro.endereco_id, proposta_seguro.seguro_auto_id, proposta_seguro.seguro_residencial_id, proposta_seguro.seguro_empresarial_id, proposta_seguro.seguro_vida_id, proposta_seguro.corretor_id, proposta_seguro.nome_plano, proposta_seguro.valor_parcela, proposta_seguro.num_parcela, proposta_seguro.reembolso_franquia_max, proposta_seguro.data_proposta, proposta_seguro.forma_pagamento, proposta_seguro.numero_de_parcelas, proposta_seguro.status_aprovacao, proposta_seguro.numero_apolice, proposta_seguro.vigencia_inicio, proposta_seguro.vigencia_fim, proposta_seguro.valor_total_pago, proposta_seguro.cobertura_limite, proposta_seguro.cobertura_premio, proposta_seguro.valor_total_liquido, proposta_seguro.valor_iof)
    )
    conn.commit()
    conn.close()

def get_proposta_seguro(propostas_seguro_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM propostas_seguro WHERE propostas_seguro_id = ?', (propostas_seguro_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return PropostaSeguro(**row)
    return None

def get_all_propostas_seguro():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM propostas_seguro')
    rows = cursor.fetchall()
    conn.close()
    return [PropostaSeguro(**row) for row in rows]
