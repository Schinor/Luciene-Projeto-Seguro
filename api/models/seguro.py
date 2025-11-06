from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class Seguro(ABC):
    endereco_id: int

@dataclass
class SeguroAuto(Seguro):
    seguro_auto_id: int
    placa: str
    modelo: str
    ano: int

@dataclass
class SeguroResidencial(Seguro):
    seguro_residencial_id: int
    tipo: str

@dataclass
class SeguroVida(Seguro):
    seguro_vida_id: int
    atividade: str

@dataclass
class SeguroEmpresarial(Seguro):
    seguro_empresarial_id: int
    atividade: str
