from fastapi import APIRouter, HTTPException
from typing import List
from ..models.apolice import Apolice
from ..services import apolice_service

router = APIRouter()

@router.post("/apolices/", response_model=Apolice)
def create_apolice(apolice: Apolice):
    apolice_service.add_apolice(apolice)
    return apolice

@router.get("/apolices/", response_model=List[Apolice])
def read_apolices():
    return apolice_service.get_all_apolices()

@router.get("/apolices/{apolice_id}", response_model=Apolice)
def read_apolice(apolice_id: int):
    apolice = apolice_service.get_apolice(apolice_id)
    if apolice is None:
        raise HTTPException(status_code=404, detail="Apolice not found")
    return apolice
