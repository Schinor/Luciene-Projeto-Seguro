from fastapi import APIRouter, HTTPException
from typing import List
from ..models.plano_seguro import PlanoSeguro
from ..services import plano_seguro_service

router = APIRouter()

@router.post("/planos_seguro/", response_model=PlanoSeguro)
def create_plano_seguro(plano_seguro: PlanoSeguro):
    plano_seguro_service.add_plano_seguro(plano_seguro)
    return plano_seguro

@router.get("/planos_seguro/", response_model=List[PlanoSeguro])
def read_planos_seguro():
    return plano_seguro_service.get_all_planos_seguro()

@router.get("/planos_seguro/{nome_plano_id}", response_model=PlanoSeguro)
def read_plano_seguro(nome_plano_id: int):
    plano_seguro = plano_seguro_service.get_plano_seguro(nome_plano_id)
    if plano_seguro is None:
        raise HTTPException(status_code=4.04, detail="PlanoSeguro not found")
    return plano_seguro

@router.put("/planos_seguro/{nome_plano_id}", response_model=PlanoSeguro)
def update_plano_seguro(nome_plano_id: int, plano_seguro: PlanoSeguro):
    plano_seguro.nome_plano_id = nome_plano_id
    plano_seguro_service.update_plano_seguro(plano_seguro)
    return plano_seguro

@router.delete("/planos_seguro/{nome_plano_id}")
def delete_plano_seguro(nome_plano_id: int):
    plano_seguro_service.delete_plano_seguro(nome_plano_id)
    return {"message": "PlanoSeguro deleted successfully"}
