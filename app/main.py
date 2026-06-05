from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import DB_PROPUESTAS
from app.patrones.proxy import PropuestaProxy

app = FastAPI(title="Plataforma Voz del Ciudadano - Modular")

class FirmaRequest(BaseModel):
    ciudadano_id: str

class ComentarioRequest(BaseModel):
    texto: str

def obtener_proxy_propuesta(propuesta_id: int) -> PropuestaProxy:
    """Busca la propuesta y la encapsula dentro de su Proxy de control."""
    propuesta_real = DB_PROPUESTAS.get(propuesta_id)
    if not propuesta_real:
        raise HTTPException(status_code=404, detail="Propuesta no encontrada")
    return PropuestaProxy(propuesta_real)


@app.post("/propuestas/{propuesta_id}/firmar")
def firmar_propuesta(propuesta_id: int, payload: FirmaRequest):
    proxy = obtener_proxy_propuesta(propuesta_id)
    proxy.registrar_firma(ciudadano_id=payload.ciudadano_id)
    return {"status": "Firma procesada exitosamente"}


@app.post("/propuestas/{propuesta_id}/comentarios")
def agregar_comentario(propuesta_id: int, payload: ComentarioRequest):
    proxy = obtener_proxy_propuesta(propuesta_id)
    proxy.registrar_comentario(comentario=payload.texto)
    return {"status": "Comentario añadido al foro público"}


@app.get("/propuestas/{propuesta_id}/estado")
def obtener_estado(propuesta_id: int):
    p = DB_PROPUESTAS.get(propuesta_id)
    if not p:
        raise HTTPException(status_code=404, detail="Propuesta no encontrada")
    return {
        "id": p.id,
        "titulo": p.titulo,
        "total_firmas": len(p.firmas),
        "congelada": p.congelada,
        "comentarios": p.comentarios
    }