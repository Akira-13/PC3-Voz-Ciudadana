# Patrones implementados

## 1. Proxy (Intermediario entre interfaz y base de datos)

### Requisitos y pruebas relacionados
- **RF-02**: Los ciudadanos deben emitir una única firma digital.
- **CP-02.2**: Bloquear firmas duplicadas.

### Detalles de la Implementación
El archivo `app/patrones/proxy.py` encapsula la instancia real de la propuesta:
- **Intercepción de Firmas:** El método `registrar_firma(ciudadano_id)` valida primero la vigencia temporal y el estado de bloqueo. Luego, comprueba si el `ciudadano_id` ya pertenece al conjunto (`set()`) interno. Si pasa los controles, delega la inserción real en la base de datos simulada.
- **Trigger Automático:** Al finalizar una firma exitosa, evalúa de manera autónoma si se ha cumplido el umbral necesario para invocar el cierre del expediente (Inicialmente, el umbral es de solo 3 firmas).

## 2. Patrón Facade (Fachada de Cierre Criptográfico)

### Requisitos y pruebas relacionados
- **RF-03**: Al alcanzar 25,000 firmas, se congela el sistema y se envía la propuesta junto a un hash de seguridad.

### Detalles de la Implementación
Ubicado en `app/patrones/facade.py`:
- **Reducción del acoplamiento**: El código que desencadena la firma (el Proxy) no requiere conocer cómo funciona la librería de encriptación ni cómo se envían los datos externamente.
- **Secuenciación**: Modifica la variable de estado del objeto real, procesa la marca de tiempo junto con la cadena de texto para simular la inmutabilidad criptográfica, y coordina el envío delegando la transmisión al módulo adaptador.

## 3. Patrón Adapter (Adaptador del Sistema del Congreso)

### Justificación en el Sistema
Se asume que el sistema del gobierno se basa en datos XML, característico de sistemas antiguos. Sin embargo, nuestro sistema se basa en datos estructurados en JSON. Se requiere del patrón Adapter para lidiar con estas interfaces originalmente incompatibles.
### Detalles de la Implementación
Ubicado en `app/patrones/adapter.py`:
- **Aislamiento:** Si el Congreso decide en el futuro cambiar sus servidores XML por tecnologías REST o gRPC, el impacto se limitará exclusivamente a esta clase adaptadora.
- **Traducción:** El método `enviar_propuesta` toma la entidad de datos sanitizada, extrae sus parámetros esenciales (IDs, contadores de firmas, marcas de hash) y los empaqueta dinámicamente usando plantillas XML legibles por el servicio externo del Estado.

## Resumen del Flujo de Ejecución

Cuando un ciudadano realiza una petición de firma a través del API:
1. **FastAPI (`main.py`)** recibe el HTTP Request y localiza la propuesta, entregándosela directamente al **`PropuestaProxy`**.
2. El **`Proxy`** valida los límites del negocio. Si se alcanza la firma límite, invoca a la **`FachadaCierreCriptografico`**.
3. La **`Fachada`** ejecuta las operaciones de congelamiento y generación de firmas digitales, pasándole inmediatamente el expediente resultante al **`CongresoAdapter`**.
4. El **`Adapter`** realiza el formateo final a XML y gatilla con éxito el almacenamiento inmutable en el **`SistemaCongresoLegacy`**.