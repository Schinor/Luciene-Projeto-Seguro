from fastapi import APIRouter, HTTPException
from typing import List
from ..models.corretor import Corretor
from ..services import corretor_service

router = APIRouter()

@router.post("/corretores/", response_model=Corretor)
def create_corretor(corretor: Corretor):
    corretor_service.add_corretor(corretor)
    return corretor

@router.get("/corretores/", response_model=List[Corretor])
def read_corretores():
    return corretor_service.get_all_corretores()

@router.get("/corretores/{id_corretor}", response_model=Corretor)
def read_corretor(id_corretor: int):
    corretor = corretor_service.get_corretor(id_corretor)
    if corretor is None:
        raise HTTPException(status_code=404, detail="Corretor not found")
    return corretor

@router.put("/corretores/{id_corretor}", response_model=Corretor)
def update_corretor(id_corretor: int, corretor: Corretor):
    corretor.id_corretor = id_corretor
    corretor_service.update_corretor(corretor)
    return corretor

@router.delete("/corretores/{id_corretor}")
def delete_corretor(id_corretor: int):
    corretor_service.delete_corretor(id_corretor)
    return {"message": "Corretor deleted successfully"}
