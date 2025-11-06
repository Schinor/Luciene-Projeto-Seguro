from fastapi import APIRouter, HTTPException
from typing import List
from ..models.reembolso import Reembolso
from ..services import reembolso_service

router = APIRouter()

@router.post("/reembolsos/", response_model=Reembolso)
def create_reembolso(reembolso: Reembolso):
    reembolso_service.add_reembolso(reembolso)
    return reembolso

@router.get("/reembolsos/", response_model=List[Reembolso])
def read_reembolsos():
    return reembolso_service.get_all_reembolsos()

@router.get("/reembolsos/{reembolso_id}", response_model=Reembolso)
def read_reembolso(reembolso_id: int):
    reembolso = reembolso_service.get_reembolso(reembolso_id)
    if reembolso is None:
        raise HTTPException(status_code=404, detail="Reembolso not found")
    return reembolso
