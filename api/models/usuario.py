from dataclasses import dataclass
from datetime import date

@dataclass
class Usuario:
    usuario_id: int
    nome: str
    cpf: int
    data_nascimento: date
    telefone: str
    email: str
    senha: str
    endereco_id: int
    reset_token: str
    reset_token_expiracao: date
    tus_code: int
    nome_social: str
