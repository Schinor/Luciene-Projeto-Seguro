from fastapi import APIRouter, HTTPException
from typing import List
from ..models.endereco import Endereco
from ..services import endereco_service

router = APIRouter()

@router.post("/enderecos/", response_model=Endereco)
def create_endereco(endereco: Endereco):
    endereco_service.add_endereco(endereco)
    return endereco

@router.get("/enderecos/", response_model=List[Endereco])
def read_enderecos():
    return endereco_service.get_all_enderecos()

@router.get("/enderecos/{endereco_id}", response_model=Endereco)
def read_endereco(endereco_id: int):
    endereco = endereco_service.get_endereco(endereco_id)
    if endereco is None:
        raise HTTPException(status_code=404, detail="Endereco not found")
    return endereco

@router.put("/enderecos/{endereco_id}", response_model=Endereco)
def update_endereco(endereco_id: int, endereco: Endereco):
    endereco.endereco_id = endereco_id
    endereco_service.update_endereco(endereco)
    return endereco

@router.delete("/enderecos/{endereco_id}")
def delete_endereco(endereco_id: int):
    endereco_service.delete_endereco(endereco_id)
    return {"message": "Endereco deleted successfully"}
