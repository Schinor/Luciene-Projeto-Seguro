from fastapi import APIRouter, HTTPException
from typing import List
from ..models.proposta_seguro import PropostaSeguro
from ..services import proposta_seguro_service

router = APIRouter()

@router.post("/propostas_seguro/", response_model=PropostaSeguro)
def create_proposta_seguro(proposta_seguro: PropostaSeguro):
    proposta_seguro_service.add_proposta_seguro(proposta_seguro)
    return proposta_seguro

@router.get("/propostas_seguro/", response_model=List[PropostaSeguro])
def read_propostas_seguro():
    return proposta_seguro_service.get_all_propostas_seguro()

@router.get("/propostas_seguro/{propostas_seguro_id}", response_model=PropostaSeguro)
def read_proposta_seguro(propostas_seguro_id: int):
    proposta_seguro = proposta_seguro_service.get_proposta_seguro(propostas_seguro_id)
    if proposta_seguro is None:
        raise HTTPException(status_code=404, detail="PropostaSeguro not found")
    return proposta_seguro
