from fastapi import APIRouter, HTTPException
from typing import List
from ..models.seguro import SeguroAuto, SeguroResidencial, SeguroVida, SeguroEmpresarial
from ..services import seguro_service

router = APIRouter()

@router.post("/seguros/auto/", response_model=SeguroAuto)
def create_seguro_auto(seguro_auto: SeguroAuto):
    seguro_service.add_seguro_auto(seguro_auto)
    return seguro_auto

@router.get("/seguros/auto/", response_model=List[SeguroAuto])
def read_seguros_auto():
    return seguro_service.get_all_seguros_auto()

@router.get("/seguros/auto/{seguro_auto_id}", response_model=SeguroAuto)
def read_seguro_auto(seguro_auto_id: int):
    seguro_auto = seguro_service.get_seguro_auto(seguro_auto_id)
    if seguro_auto is None:
        raise HTTPException(status_code=404, detail="SeguroAuto not found")
    return seguro_auto

@router.post("/seguros/residencial/", response_model=SeguroResidencial)
def create_seguro_residencial(seguro_residencial: SeguroResidencial):
    seguro_service.add_seguro_residencial(seguro_residencial)
    return seguro_residencial

@router.get("/seguros/residencial/", response_model=List[SeguroResidencial])
def read_seguros_residencial():
    return seguro_service.get_all_seguros_residencial()

@router.get("/seguros/residencial/{seguro_residencial_id}", response_model=SeguroResidencial)
def read_seguro_residencial(seguro_residencial_id: int):
    seguro_residencial = seguro_service.get_seguro_residencial(seguro_residencial_id)
    if seguro_residencial is None:
        raise HTTPException(status_code=404, detail="SeguroResidencial not found")
    return seguro_residencial

@router.post("/seguros/vida/", response_model=SeguroVida)
def create_seguro_vida(seguro_vida: SeguroVida):
    seguro_service.add_seguro_vida(seguro_vida)
    return seguro_vida

@router.get("/seguros/vida/", response_model=List[SeguroVida])
def read_seguros_vida():
    return seguro_service.get_all_seguros_vida()

@router.get("/seguros/vida/{seguro_vida_id}", response_model=SeguroVida)
def read_seguro_vida(seguro_vida_id: int):
    seguro_vida = seguro_service.get_seguro_vida(seguro_vida_id)
    if seguro_vida is None:
        raise HTTPException(status_code=404, detail="SeguroVida not found")
    return seguro_vida

@router.post("/seguros/empresarial/", response_model=SeguroEmpresarial)
def create_seguro_empresarial(seguro_empresarial: SeguroEmpresarial):
    seguro_service.add_seguro_empresarial(seguro_empresarial)
    return seguro_empresarial

@router.get("/seguros/empresarial/", response_model=List[SeguroEmpresarial])
def read_seguros_empresarial():
    return seguro_service.get_all_seguros_empresarial()

@router.get("/seguros/empresarial/{seguro_empresarial_id}", response_model=SeguroEmpresarial)
def read_seguro_empresarial(seguro_empresarial_id: int):
    seguro_empresarial = seguro_service.get_seguro_empresarial(seguro_empresarial_id)
    if seguro_empresarial is None:
        raise HTTPException(status_code=404, detail="SeguroEmpresarial not found")
    return seguro_empresarial
