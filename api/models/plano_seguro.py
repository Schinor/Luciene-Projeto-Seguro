from dataclasses import dataclass

@dataclass
class PlanoSeguro:
    nome_plano_id: int
    nome_plano: str
    valor_total: float
    valor_parcela: float
    detalhes: str
