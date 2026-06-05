from datetime import datetime
from typing import List, Dict

class PropuestaBD:
    def __init__(self, id: int, titulo: str, texto: str):
        self.id = id
        self.titulo = titulo
        self.texto = texto
        self.fecha_creacion = datetime.now()
        self.firmas: set = set()  # Almacena IDs únicos de ciudadanos
        self.comentarios: List[str] = []
        self.congelada = False

# Base de datos simulada en memoria
DB_PROPUESTAS: Dict[int, PropuestaBD] = {
    1: PropuestaBD(1, "Ley de Huertos Urbanos", "Esta propuesta busca el apoyo de la creación de huertos en espacios urbanos."),
    2: PropuestaBD(2, "Reforma de Transporte", "Esta propuesta busca una reforma del transporte urbano en beneficio de los conductores.")
}