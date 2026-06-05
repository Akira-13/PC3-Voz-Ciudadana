# app/patrones/decorator.py (Nuevo archivo)
from fastapi import HTTPException

class ComponenteAlmacenamiento:
    """Componente Base (Interfaz o Clase Abstracta)"""
    def procesar_archivo(self, nombre_archivo: str, contenido_bytes: bytes) -> dict:
        pass

class AlmacenamientoLocal(ComponenteAlmacenamiento):
    """Componente Concreto: Guarda el archivo físicamente o en simulación"""
    def procesar_archivo(self, nombre_archivo: str, contenido_bytes: bytes) -> dict:
        print(f"[STORAGE] Archivo {nombre_archivo} guardado con éxito.")
        return {"nombre": nombre_archivo, "tamano": len(contenido_bytes)}

class ValidadorExtensionDecorator(ComponenteAlmacenamiento):
    """Decorador Concreto: Añade validación de tipo de archivo"""
    def __init__(self, componente_decorado: ComponenteAlmacenamiento):
        self._decorado = componente_decorado
        self._extensiones_permitidas = {".pdf", ".jpg", ".jpeg", ".png"}

    def procesar_archivo(self, nombre_archivo: str, contenido_bytes: bytes) -> dict:
        # Extraemos la extensión
        ext = "." + nombre_archivo.split(".")[-1].lower() if "." in nombre_archivo else ""
        if ext not in self._extensiones_permitidas:
            print(f"[VALIDATOR] Archivo {nombre_archivo} rechazado. Extensión {ext} no permitida.")
            raise HTTPException(
                status_code=400, 
                detail=f"Formato no permitido ({ext}). Solo se admiten PDFs e imágenes."
            )
        # Si pasa la validación, delega al componente real envuelto
        return self._decorado.procesar_archivo(nombre_archivo, contenido_bytes)