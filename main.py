from fastapi import FastAPI
from api.routers import endereco_router, usuario_router, corretor_router, plano_seguro_router, seguro_router, proposta_seguro_router, apolice_router, reembolso_router

app = FastAPI()

app.include_router(endereco_router.router, prefix="/api")
app.include_router(usuario_router.router, prefix="/api")
app.include_router(corretor_router.router, prefix="/api")
app.include_router(plano_seguro_router.router, prefix="/api")
app.include_router(seguro_router.router, prefix="/api")
app.include_router(proposta_seguro_router.router, prefix="/api")
app.include_router(apolice_router.router, prefix="/api")
app.include_router(reembolso_router.router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Seguros API"}
