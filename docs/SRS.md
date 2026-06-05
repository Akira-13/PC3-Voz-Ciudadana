# SRS Voz del Ciudadano

## Requerimientos Funcionales (RF)

* **RF-01: Creación de Propuestas Normativas**
* **Descripción:** El sistema debe permitir a los colectivos civiles registrados crear una propuesta legislativa, incluyendo título, descripción, texto normativo y la carga de recursos de soporte (documentos PDF, imágenes o enlaces externos).

* **RF-02: Gestión de Firmas y Comentarios**
* **Descripción:** El sistema debe permitir a los ciudadanos autenticados emitir una única firma digital de apoyo por propuesta, así como registrar comentarios y sugerencias de modificación en un foro público asociado a la iniciativa.

* **RF-03: Cierre Criptográfico Automático**
* **Descripción:** Al alcanzar exactamente 25,000 firmas válidas dentro del plazo de 90 días, el sistema debe bloquear nuevas firmas/comentarios, generar un hash criptográfico (congelado) del expediente completo y enviarlo automáticamente al sistema de la Oficina del Congreso.

## 2. Requerimientos de Usabilidad (RNF-U)

* **RNF-U-01: Accesibilidad y Diseño Responsivo**
* **Descripción:** La plataforma debe cumplir con pautas de seguridad estándar y ser completamente responsiva, permitiendo que un ciudadano pueda firmar digitalmente desde cualquier dispositivo móvil o de escritorio en menos de 3 clics desde la pantalla de inicio.

* **RNF-U-02: Claridad en el Estado de la Propuesta**
* **Descripción:** Cada iniciativa debe mostrar un panel visual e intuitivo (barra de progreso) que indique claramente los días restantes del plazo de 90 días y el porcentaje de firmas recolectadas hasta el momento.

## 3. Requerimientos de Rendimiento (RNF-P)

* **RNF-P-01: Tiempo de Respuesta de Firmas**
* **Descripción:** El proceso de registro y validación de una firma digital no debe demorar más de 2 segundos bajo condiciones normales de operación.

* **RNF-P-02: Soporte de Carga Concurrente**
* **Descripción:** El sistema debe ser capaz de procesar al menos 500 firmas concurrentes por segundo sin degradar el tiempo de respuesta, previendo picos de alta participación ciudadana.