from fastapi import APIRouter, HTTPException
from typing import List
from ..models.usuario import Usuario
from ..services import usuario_service

router = APIRouter()

@router.post("/usuarios/", response_model=Usuario)
def create_usuario(usuario: Usuario):
    usuario_service.add_usuario(usuario)
    return usuario

@router.get("/usuarios/", response_model=List[Usuario])
def read_usuarios():
    return usuario_service.get_all_usuarios()

@router.get("/usuarios/{usuario_id}", response_model=Usuario)
def read_usuario(usuario_id: int):
    usuario = usuario_service.get_usuario(usuario_id)
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario not found")
    return usuario

@router.put("/usuarios/{usuario_id}", response_model=Usuario)
def update_usuario(usuario_id: int, usuario: Usuario):
    usuario.usuario_id = usuario_id
    usuario_service.update_usuario(usuario)
    return usuario

@router.delete("/usuarios/{usuario_id}")
def delete_usuario(usuario_id: int):
    usuario_service.delete_usuario(usuario_id)
    return {"message": "Usuario deleted successfully"}
