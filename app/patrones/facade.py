from datetime import datetime
from app.database import PropuestaBD
from app.patrones.adapter import CongresoAdapter

class FachadaCierreCriptografico:
    """Orquesta el congelamiento, hasheo y envío externo en un solo paso."""
    def __init__(self):
        self._adaptador_congreso = CongresoAdapter()

    def ejecutar_cierre_automatico(self, propuesta: PropuestaBD):
        print(f"\n[FACHADA] Iniciando cierre automatizado para propuesta: {propuesta.id}")
        
        # 1. Bloqueo inmediato del estado
        propuesta.congelada = True
        
        # 2. Generación criptográfica (RF-03)
        # Simulada para simplificar implementacion inicial
        hash_simulado = f"SHA256-{hash(propuesta.titulo + str(datetime.now()))}"
        print(f"[FACHADA] Expediente congelado criptográficamente. Hash: {hash_simulado}")
        
        # 3. Envío adaptado
        self._adaptador_congreso.enviar_propuesta(propuesta, hash_simulado)