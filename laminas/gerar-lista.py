#!/usr/bin/env python3
"""Gera laminas/laminas.json a partir dos arquivos em laminas/arquivos/.

Organização: uma subpasta por tema dentro de arquivos/ (ex.: arquivos/gestacao/).
O nome da subpasta vira o tema e o nome do arquivo vira o título.
Títulos e descrições escritos à mão em laminas.json são mantidos.
Uso: python3 laminas/gerar-lista.py
"""
import json, pathlib, shutil, subprocess

BASE = pathlib.Path(__file__).resolve().parent
PASTA = BASE / "arquivos"
LISTA = BASE / "laminas.json"
EXT = {".pdf", ".png", ".jpg", ".jpeg", ".webp"}

def bonito(txt):
    t = txt.replace("-", " ").replace("_", " ").strip()
    return t[:1].upper() + t[1:]

antigo = {}
if LISTA.exists():
    for item in json.loads(LISTA.read_text(encoding="utf-8")).get("laminas", []):
        antigo[item["arquivo"]] = item

itens = []
for f in sorted(PASTA.rglob("*")):
    if f.suffix.lower() not in EXT or not f.is_file():
        continue
    rel = f.relative_to(BASE).as_posix()
    tema = bonito(f.parent.name) if f.parent != PASTA else "Geral"
    novo = {"arquivo": rel, "titulo": bonito(f.stem), "tema": tema, "descricao": "",
            "tipo": "pdf" if f.suffix.lower() == ".pdf" else "imagem"}
    velho = antigo.get(rel, {})
    capa = BASE / "capas" / (f.stem + ".jpg")
    if f.suffix.lower() == ".pdf" and not capa.exists() and shutil.which("pdftoppm"):
        capa.parent.mkdir(exist_ok=True)
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=78", "-f", "1", "-l", "1",
                        "-scale-to", "640", "-singlefile", str(f), str(capa.with_suffix(""))])
    if capa.exists():
        novo["capa"] = capa.relative_to(BASE).as_posix()
    for k in ("titulo", "tema", "descricao"):
        if velho.get(k):
            novo[k] = velho[k]
    itens.append(novo)

ordem = []
for item in list(antigo.values()) + itens:
    if item["tema"] not in ordem:
        ordem.append(item["tema"])
itens.sort(key=lambda i: (ordem.index(i["tema"]), i["titulo"].lower()))
LISTA.write_text(json.dumps({"laminas": itens}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(itens)} lâmina(s) em {LISTA.name}")
