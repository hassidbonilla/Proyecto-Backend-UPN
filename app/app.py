from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import contabilidad, rrhh, usuarios, tecnicos, tickets, clientes

app = FastAPI(title="CallCenter P_III", version="1.0.0")

# Configurar CORS para permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://10.108.110.243:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["root"])
def root():
    return {"message": "API de tickets lista. Visita /docs para probar."}


# Incluir routers (tickets primero en la documentación)
app.include_router(tickets.router)
app.include_router(contabilidad.router)
app.include_router(rrhh.router)
app.include_router(usuarios.router)
app.include_router(tecnicos.router)
app.include_router(clientes.router)
