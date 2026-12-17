[Volver al perfil](README.md) · [Abrir la demo](actas/)

# Automatización inteligente de gestión documental

**Rol** — Líder del proyecto, responsable del diseño, desarrollo e implementación.  
**Estado** — En desarrollo desde mayo de 2026. Los resultados del piloto están pendientes de validación.

## Problema

Cuando los acuerdos de una reunión quedan únicamente en una grabación, localizar una decisión obliga a revisar la sesión o buscar entre mensajes. Elaborar actas manuales también consume tiempo y puede llevar a que alguien copie información sensible en una herramienta de IA sin autorización.

El objetivo es transformar transcripciones de reuniones, sesiones técnicas y webinars en documentos consultables, manteniendo las plantillas existentes y controlando qué información se procesa.

## Flujo propuesto

1. **Entrada.** Una biblioteca de SharePoint recibe la transcripción WebVTT. El alcance inicial se limita al texto.
2. **Orquestación.** Power Automate detecta el archivo e identifica el tipo de documento requerido.
3. **Control previo.** El diseño contempla validar la información y retirar datos sensibles antes de realizar una solicitud externa. Si la política no permite el envío, el caso debe pasar a revisión.
4. **Síntesis.** La integración prevista con la API de Claude genera contenido estructurado según el tipo de sesión.
5. **Documento.** El flujo completa los campos de una plantilla Word y guarda el resultado en SharePoint.

## Qué quiero comprobar en el piloto

| Riesgo | Prueba propuesta | Evidencia esperada |
| --- | --- | --- |
| Exposición de información | Incluir un identificador ficticio restringido | El dato se excluye del envío o se detiene el flujo |
| Acceso excesivo | Probar con un usuario sin autorización | No puede leer la transcripción ni el documento |
| Atribución incorrecta | Incluir una propuesta sin responsable confirmado | El documento deja la asignación pendiente |
| Transcripción incompleta | Entregar un VTT sin contenido útil | El flujo indica que hace falta revisión |
| Cambio de formato | Comparar la salida con la plantilla | Se conservan estilos y secciones obligatorias |

## Cómo medir el impacto

La meta es reducir entre un 70 % y un 80 % el tiempo de procesamiento documental. Para comprobarlo propongo comparar el mismo conjunto de sesiones con el método manual y el flujo asistido, incluyendo revisión, correcciones y aprobación en ambos casos.

**Reducción (%) = 100 × (tiempo manual − tiempo asistido) / tiempo manual.**

También mediría las decisiones omitidas, los compromisos mal atribuidos y los documentos que requieren correcciones. Un ahorro de tiempo pierde valor si aumenta el número de errores.

## Qué se puede probar aquí

La [demostración independiente](actas/) lee un archivo ficticio y genera Markdown mediante reglas locales. Permite revisar el origen de cada punto sin conexión a servicios externos. Las integraciones corporativas, el código interno y las transcripciones reales quedan fuera de este repositorio.
