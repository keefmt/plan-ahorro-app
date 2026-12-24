"""Impide publicar datos personales. Solo usa la biblioteca estándar.

Revisa los archivos que git va a publicar: plantillas a cero, metadatos de Excel
y correos o rutas locales. Si existe ../terminos_privados.txt (fuera del
repositorio), también busca esos términos, uno por línea.
"""
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PERMITIDOS = {"docs/plantillas/plan_ahorro_individual.xlsx", "docs/plantillas/plan_ahorro_conjunto.xlsx"}
PATRONES = {
    "correo electrónico": re.compile(r"[\w.+-]+@(?!users\.noreply)[\w-]+\.[a-z]{2,}", re.I),
    "ruta local": re.compile(r"[a-z]:[\\/]+users[\\/]+\w+", re.I),
}
fallos = []


def revisar_html(nombre, texto):
    m = re.search(r'<script id="datos"[^>]*>(.*?)</script>', texto, re.S)
    if not m:
        return
    d = json.loads(m[1])
    ceros = [d["mes"], d["pre"], d["t"]] + [g[2] for g in d["g"]]
    for campo in ("ing", "aho"):
        ceros += d[campo] if isinstance(d[campo], list) else [d[campo]]
    if any(ceros) or d["s"] or d.get("m") or d.get("r") or d.get("a") or d["nom"] not in ("", ["Persona 1", "Persona 2"]):
        fallos.append(f"{nombre}: la plantilla contiene datos")


def revisar_excel(nombre, ruta):
    if nombre not in PERMITIDOS:
        fallos.append(f"{nombre}: Excel no permitido")
    texto = ""
    with zipfile.ZipFile(ruta) as z:
        for parte in z.namelist():
            if parte.endswith((".xml", ".rels")):
                xml = z.read(parte).decode("utf-8")
                if not parte.startswith("xl/theme/"):  # colores de Office, sin datos
                    texto += xml
                if parte == "docProps/core.xml" and re.search(r"<(dc:creator|cp:lastModifiedBy)>[^<]+<", xml):
                    fallos.append(f"{nombre}: contiene el nombre del autor")
        if "xl/worksheets/sheet3.xml" in z.namelist():
            gastos = z.read("xl/worksheets/sheet3.xml").decode("utf-8")
            if any(float(v) for v in re.findall(r'<c r="C\d+"[^>]*><v>([^<]+)</v>', gastos) if fila_numerica(v, gastos)):
                fallos.append(f"{nombre}: hay importes en Gastos")
    return texto


def fila_numerica(valor, xml):
    return not re.search(r'<c r="C\d+"[^>]*t="s"[^>]*><v>' + re.escape(valor) + "</v>", xml)


lista = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                       cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8").split("\0")
privados = RAIZ.parent / "terminos_privados.txt"
terminos = [t.strip().lower() for t in privados.read_text(encoding="utf-8").splitlines() if t.strip()] if privados.exists() else []
archivos = [n for n in lista if n and (RAIZ / n).is_file()]
for nombre in archivos:
    ruta = RAIZ / nombre
    if ruta.suffix == ".png":
        continue
    texto = revisar_excel(nombre, ruta) if ruta.suffix == ".xlsx" else ruta.read_text(encoding="utf-8")
    if ruta.suffix == ".html":
        revisar_html(nombre, texto)
    for tipo, patron in PATRONES.items():
        if patron.search(texto):
            fallos.append(f"{nombre}: contiene {tipo}")
    if any(t in texto.lower() for t in terminos):
        fallos.append(f"{nombre}: contiene un término privado")

if fallos:
    print("NO PUBLICAR:\n- " + "\n- ".join(fallos))
    sys.exit(1)
print(f"Correcto: {len(archivos)} archivos sin datos personales detectados.")
