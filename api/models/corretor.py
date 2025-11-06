from dataclasses import dataclass

@dataclass
class Corretor:
    id_corretor: int
    nome_corretor: str
    cnpj: int
    endereco_id: int
