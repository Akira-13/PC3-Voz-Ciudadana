# app/database.py (Modificaciones)
from datetime import datetime
from typing import List, Dict

class PropuestaBD:
    def __init__(self, id: int, titulo: str, texto: str, autor: str):
        self.id = id
        self.titulo = titulo
        self.texto = texto
        self.autor = autor  
        self.fecha_creacion = datetime.now()
        self.firmas: set = set()
        self.comentarios: List[str] = []
        self.recursos_soporte: List[dict] = []  # Nuevo: Guardar metadatos de adjuntos
        self.congelada = False

# Simulación de secuencia para IDs autoincrementales
LAST_ID = 2

DB_PROPUESTAS: Dict[int, PropuestaBD] = {
    1: PropuestaBD(1, "Ley de Huertos Urbanos", "Texto normativo...", "Colectivo Alfa"),
    2: PropuestaBD(2, "Reforma de Transporte", "Texto normativo...", "Asociación Civil Beta")
}