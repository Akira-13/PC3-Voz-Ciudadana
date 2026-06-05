from datetime import datetime, timedelta
from fastapi import HTTPException
from app.database import PropuestaBD
from app.patrones.facade import FachadaCierreCriptografico
import app.database as db

class PropuestaProxy:
    """Proxy de protección. Valida vigencia, duplicidad y estados antes de tocar la BD."""
    def __init__(self, propuesta_real: PropuestaBD):
        self._propuesta = propuesta_real
        self._fachada_cierre = FachadaCierreCriptografico()

    def _verificar_vigencia(self):
        # Regla: Máximo 90 días (CP-03.2)
        limite_tiempo = self._propuesta.fecha_creacion + timedelta(days=90)
        if datetime.now() > limite_tiempo:
            self._propuesta.congelada = True
            print(f"[PROXY] Propuesta {self._propuesta.id} ha expirado y se ha congelado automáticamente.")
            raise HTTPException(status_code=400, detail="La propuesta ha expirado por tiempo.")

        # Regla: Si ya está congelada, rechaza mutaciones
        if self._propuesta.congelada:
            print(f"[PROXY] Propuesta {self._propuesta.id} está congelada. No se permiten más firmas o comentarios.")
            raise HTTPException(status_code=400, detail="La iniciativa está congelada. No admite más firmas o comentarios.")

    def registrar_firma(self, ciudadano_id: str):
        self._verificar_vigencia()
        
        # Regla de Unicidad de firmas (CP-02.2)
        if ciudadano_id in self._propuesta.firmas:
            print(f"[PROXY] Firma duplicada detectada para ciudadano: {ciudadano_id}")
            raise HTTPException(status_code=400, detail="El ciudadano ya ha respaldado esta iniciativa.")
        
        # Operación legítima sobre el objeto real
        self._propuesta.firmas.add(ciudadano_id)
        print(f"[PROXY] Firma válida añadida en propuesta {self._propuesta.id}. Total: {len(self._propuesta.firmas)}")

        # Trigger automático de envío al alcanzar el umbral (Modificado a 3 para pruebas rápidas)
        UMBRAL_FIRMAS = 3
        if len(self._propuesta.firmas) >= UMBRAL_FIRMAS:
            self._fachada_cierre.ejecutar_cierre_automatico(self._propuesta)

    def registrar_comentario(self, comentario: str):
        self._verificar_vigencia()
        self._propuesta.comentarios.append(comentario)
        print(f"[PROXY] Comentario añadido en propuesta {self._propuesta.id}. Total: {len(self._propuesta.comentarios)}")
        
    @staticmethod
    def crear_propuesta(titulo: str, texto: str, autor: str, archivos_adjuntos: list) -> db.PropuestaBD:
        """Valida las precondiciones de creación obligatorias (CP-01.2)"""
        if not titulo.strip() or not texto.strip() or not autor.strip():
            raise HTTPException(
                status_code=400, 
                detail="Campos obligatorios vacíos. Título, texto normativo y autor son requeridos."
            )
        
        # Asignar ID autoincremental simulado
        db.LAST_ID += 1
        nueva_propuesta = db.PropuestaBD(id=db.LAST_ID, titulo=titulo, texto=texto, autor=autor)
        
        # Guardar los archivos ya procesados por el Decorador
        nueva_propuesta.recursos_soporte = archivos_adjuntos
        
        # Persistir en la BD simulada
        db.DB_PROPUESTAS[db.LAST_ID] = nueva_propuesta
        print(f"[PROXY] Nueva propuesta ID {db.LAST_ID} creada de forma segura.")
        return nueva_propuesta