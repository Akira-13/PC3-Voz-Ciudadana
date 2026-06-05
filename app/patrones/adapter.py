from app.database import PropuestaBD

class SistemaCongresoLegacy:
    """Sistema heredado (externo) que solo entiende formatos específicos."""
    def recibir_expediente_xml(self, xml_data: str) -> bool:
        print(f"\n[CONGRESO LEGACY] Recibiendo payload XML...\n{xml_data}")
        # Simplificado, siempre devuelve éxito.
        return True

class CongresoAdapter:
    """Adapta nuestra clase interna al formato estricto que exige el Congreso.
        Asumiendo que el congreso solo acepta XML, este adaptador se encarga de la traduccion."""
    def __init__(self):
        self._sistema_externo = SistemaCongresoLegacy()

    def enviar_propuesta(self, propuesta: PropuestaBD, hash_cripto: str) -> bool:
        # Traducimos el objeto de Python a un string estructurado en XML
        xml_legacy = f"""<expediente>
            <id_propuesta>{propuesta.id}</id_propuesta>
            <titulo>{propuesta.titulo}</titulo>
            <total_firmas>{len(propuesta.firmas)}</total_firmas>
            <hash_seguridad>{hash_cripto}</hash_seguridad>
            <estado>CONGELADO_Y_VALIDADO</estado>
        </expediente>"""
        return self._sistema_externo.recibir_expediente_xml(xml_legacy)