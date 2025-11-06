from dataclasses import dataclass

@dataclass
class Endereco:
    endereco_id: int
    cep: str
    logradouro: str
    numero: str
    complemento: str
    bairro: str
    cidade: str
    estado: str
