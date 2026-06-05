# Casos de prueba

## 1. Casos de Prueba para Requerimientos Funcionales (RF)

### **RF-01: Creación de Propuestas Normativas**

* **CP-01.1:** Validar que un colectivo civil registrado e identificado pueda completar el formulario con título, descripción, cuerpo normativo, adjuntar un PDF de soporte y publicar con éxito la iniciativa.
* **CP-01.2:** Intentar publicar una propuesta omitiendo campos obligatorios (ej. sin texto normativo). El sistema debe impedir la publicación y mostrar alertas específicas.
* **CP-01.3:** Intentar subir un archivo de soporte con un formato no permitido (ej. un ejecutable `.exe` o un script). El sistema debe bloquear la carga y emitir un mensaje de error de formato.

### **RF-02: Gestión de Firmas y Comentarios**

* **CP-02.1:** Validar que un ciudadano autenticado pueda firmar una propuesta activa y dejar un comentario en el foro asociado.
* **CP-02.2:** Intentar registrar una segunda firma con la misma cuenta/identidad ciudadana en la misma propuesta. El sistema debe bloquear la acción informando que ya ha firmado.
* **CP-02.3:** Verificar que un ciudadano pueda firmar diferentes propuestas sin que una restrinja a la otra.

### **RF-03: Cierre Criptográfico Automático**

* **CP-03.1:** Simular la recepción de la firma número 25,000 dentro del día 89 del plazo. Verificar que inmediatamente el sistema bloquee el botón de firma, congele el hilo de comentarios, genere el hash del expediente y se registre el envío exitoso hacia la Oficina del Congreso.
* **CP-03.2:** Simular que una propuesta llega al día 91 con solo 15,000 firmas. Validar que el sistema cambie automáticamente el estado a "Expirado", bloquee la recolección de firmas y no realice el envío al Congreso.