# Actas seguras · De WebVTT a Markdown

¿Cómo dejar constancia de una decisión sin enviar la transcripción a un servicio externo? Esta demo local organiza intervenciones etiquetadas y conserva el instante de origen para que una persona pueda verificar cada punto.

[Ver transcripción ficticia](ejemplo.vtt) · [Leer el borrador generado](ejemplo-acta.md)

## Ejemplo

A los cinco segundos de una reunión puede surgir una propuesta que nadie ha aprobado. Por eso el programa solo clasifica frases marcadas explícitamente como **Acuerdo**, **Tarea** o **Pendiente**. Si Luis dice «Tarea: Revisar permisos», el borrador registra que Luis lo dijo. El responsable queda por confirmar.

## Ejecución local

Con Python 3.10 o posterior, desde la carpeta `actas` y sin instalar dependencias adicionales, ejecuta lo siguiente.

```sh
python actas.py ejemplo.vtt borrador.md
python -m unittest -v
```

El programa crea un archivo nuevo. Si el destino existe, elige otro nombre para evitar sobrescribirlo.

## Qué revisar antes de compartir

- Comparar cada punto con su marca de tiempo. Revisar también los bloques sin clasificar.
- Confirmar responsables y fechas con los participantes.
- Limitar el acceso al origen y al borrador. El procesamiento local genera texto sin cifrar y no anonimiza los datos.
- Usar solo ejemplos ficticios en este repositorio. El archivo .gitignore reduce inclusiones accidentales, pero no detecta secretos.

## Alcance

Esta demo independiente usa reglas en Python y datos simulados. Admite un subconjunto de WebVTT con una intervención por bloque. No interpreta lenguaje libre, etiquetas de voz ni formatos complejos. Las cinco pruebas cubren marcas de tiempo, frases ambiguas, cabeceras, contenido HTML y saltos de línea de Windows.

[Ver el diseño del proyecto y los criterios de evaluación](../proyecto.md)

Juan Camilo Riaza Soto · [LinkedIn](https://www.linkedin.com/in/camilo-riaza1997/) · [GitHub](https://github.com/CamiloRiaza)

La demostración educativa fue preparada con asistencia de IA para ilustrar el caso de estudio. No representa el código ni el flujo de producción de la empresa.
