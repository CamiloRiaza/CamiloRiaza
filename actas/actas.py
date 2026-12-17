"""Demostración local para un subconjunto de WebVTT. Python 3.10+."""
import argparse
import html
import re
from pathlib import Path

MARCAS = {"acuerdo": "Acuerdos", "tarea": "Tareas", "pendiente": "Pendientes"}
TIEMPO = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
LINEA = re.compile(r"(?:(?P<voz>[^:]{1,60}):\s*)?(?P<tipo>acuerdo|tarea|pendiente):\s*(?P<texto>.+)", re.I)


def literal(texto):
    """Mantiene el contenido de la transcripción como código en Markdown."""
    return "`" + html.escape(texto.replace("`", "’"), quote=False) + "`"


def borrador(vtt):
    bloques = re.split(r"\n[ \t]*\n+", vtt.replace("\r\n", "\n").strip())
    if bloques[0].lstrip("\ufeff").strip() != "WEBVTT":
        raise ValueError("Falta la cabecera WEBVTT o hay metadatos no admitidos.")
    grupos = {titulo: [] for titulo in MARCAS.values()}
    omitidos = 0
    for bloque in bloques[1:]:
        lineas = bloque.splitlines()
        if len(lineas) > 1 and "-->" in lineas[1]:
            lineas.pop(0)
        marca = re.fullmatch(f"({TIEMPO}) +--> +{TIEMPO}", lineas[0])
        frase = LINEA.fullmatch(" ".join(lineas[1:]).strip())
        if not marca or not frase:
            omitidos += 1
            continue
        grupo = grupos[MARCAS[frase["tipo"].lower()]]
        voz = frase["voz"] or "Sin identificar"
        grupo.append(f"- {marca[1]} · {literal(voz)} · {literal(frase['texto'])}")
    resultado = ["# Borrador de acta", "Revisión humana pendiente. La voz indica quién habló, no quién asumió la tarea."]
    for titulo, items in grupos.items():
        resultado.extend(["## " + titulo, "\n".join(items) or "Sin marcas explícitas."])
    resultado.append(f"Bloques sin clasificar para revisión manual — {omitidos}")
    return "\n\n".join(resultado) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entrada", type=Path)
    parser.add_argument("salida", type=Path)
    args = parser.parse_args()
    try:
        contenido = borrador(args.entrada.read_text(encoding="utf-8-sig"))
        with args.salida.open("x", encoding="utf-8") as archivo:
            archivo.write(contenido)
    except (ValueError, OSError) as error:
        parser.error(str(error))
