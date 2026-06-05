from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import DB_PROPUESTAS
from app.patrones.proxy import PropuestaProxy
from fastapi import UploadFile, File, Form
from app.patrones.decorator import AlmacenamientoLocal, ValidadorExtensionDecorator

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
    
@app.post("/propuestas/crear")
async def crear_iniciativa(
    titulo: str = Form(...),
    texto: str = Form(...),
    autor: str = Form(...),
    archivo: UploadFile = File(None) # El recurso de soporte es opcional en la firma del método
):
    recursos_procesados = []
    
    # Si el usuario subió un archivo de soporte (US-01)
    if archivo:
        contenido = await archivo.read()
        
        # Configurar la tubería de almacenamiento usando el Patrón Decorator
        manejador_base = AlmacenamientoLocal()
        manejador_validado = ValidadorExtensionDecorator(manejador_base)
        
        # El decorador interceptará y lanzará HTTP 400 si es un .exe o script (CP-01.3)
        meta_archivo = manejador_validado.procesar_archivo(archivo.filename, contenido)
        recursos_procesados.append(meta_archivo)
        
    # Delegar la creación final al Proxy para aplicar reglas de negocio generales (CP-01.2)
    nueva_propuesta = PropuestaProxy.crear_propuesta(
        titulo=titulo, 
        texto=texto, 
        autor=autor, 
        archivos_adjuntos=recursos_procesados
    )
    
    return {
        "status": "Propuesta publicada con éxito e inicio de periodo de 90 días",
        "propuesta_id": nueva_propuesta.id
    }