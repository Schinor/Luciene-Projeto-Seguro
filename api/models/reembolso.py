from dataclasses import dataclass

@dataclass
class Reembolso:
    reembolso_id: int
    seguro_auto_id: int
    nome_plano_id: int
    valor: float
