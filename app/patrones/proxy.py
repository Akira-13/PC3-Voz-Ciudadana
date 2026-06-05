from datetime import datetime, timedelta
from fastapi import HTTPException
from app.database import PropuestaBD
from app.patrones.facade import FachadaCierreCriptografico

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
            raise HTTPException(status_code=400, detail="La propuesta ha expirado por tiempo.")

        # Regla: Si ya está congelada, rechaza mutaciones
        if self._propuesta.congelada:
            raise HTTPException(status_code=400, detail="La iniciativa está congelada. No admite más firmas o comentarios.")

    def registrar_firma(self, ciudadano_id: str):
        self._verificar_vigencia()
        
        # Regla de Unicidad de firmas (CP-02.2)
        if ciudadano_id in self._propuesta.firmas:
            raise HTTPException(status_code=400, detail="El ciudadano ya ha respaldado esta iniciativa.")
        
        # Operación legítima sobre el objeto real
        self._propuesta.firmas.add(ciudadano_id)
        print(f"[PROXY] Firma válida añadida. Total: {len(self._propuesta.firmas)}")

        # Trigger automático de envío al alcanzar el umbral (Modificado a 3 para pruebas rápidas)
        UMBRAL_FIRMAS = 3
        if len(self._propuesta.firmas) >= UMBRAL_FIRMAS:
            self._fachada_cierre.ejecutar_cierre_automatico(self._propuesta)

    def registrar_comentario(self, comentario: str):
        self._verificar_vigencia()
        self._propuesta.comentarios.append(comentario)