from dataclasses import dataclass
from datetime import date

@dataclass
class PropostaSeguro:
    propostas_seguro_id: int
    usuario_id: int
    endereco_id: int
    seguro_auto_id: int
    seguro_residencial_id: int
    seguro_empresarial_id: int
    seguro_vida_id: int
    corretor_id: int
    nome_plano: str
    valor_parcela: float
    num_parcela: int
    reembolso_franquia_max: str
    data_proposta: date
    forma_pagamento: str
    numero_de_parcelas: int
    status_aprovacao: bool
    numero_apolice: bool
    vigencia_inicio: date
    vigencia_fim: date
    valor_total_pago: float
    cobertura_limite: float
    cobertura_premio: float
    valor_total_liquido: float
    valor_iof: float
