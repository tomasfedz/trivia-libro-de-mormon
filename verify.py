#!/usr/bin/env python3
"""Verifica el banco de preguntas y el JS del index.html."""
import collections, json, pathlib, re, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).parent
qs = json.loads((ROOT / "questions.json").read_text(encoding="utf-8"))
html = (ROOT / "index.html").read_text(encoding="utf-8")
errors = []

if len(qs) != 150:
    errors.append(f"cantidad != 150: {len(qs)}")
seen = set()
for q in qs:
    if len(q["opciones"]) != 4:
        errors.append(f"id {q['id']}: {len(q['opciones'])} opciones")
    if not (isinstance(q["respuesta"], int) and 0 <= q["respuesta"] < 4):
        errors.append(f"id {q['id']}: respuesta inválida {q['respuesta']}")
    if len(set(q["opciones"])) != 4:
        errors.append(f"id {q['id']}: opciones repetidas")
    if not q["referencia"].strip() or ":" not in q["referencia"]:
        errors.append(f"id {q['id']}: referencia faltante")
    if not q["dato"].strip() or not q["pregunta"].strip():
        errors.append(f"id {q['id']}: pregunta/dato vacío")
    key = q["pregunta"].strip().lower()
    if key in seen:
        errors.append(f"pregunta duplicada: {q['pregunta']}")
    seen.add(key)

# La data embebida en el HTML debe coincidir con questions.json
m = re.search(r"const QUESTIONS = (\[.*?\]);\n", html, re.S)
if not m:
    errors.append("no se encontró la data embebida en index.html")
elif json.loads(m.group(1)) != qs:
    errors.append("la data del index.html NO coincide con questions.json")

# Ejemplos pedidos por Tomi
blob = json.dumps(qs, ensure_ascii=False)
for needle in ["no tuvo hijos", "Omni 1:30", "Tres: el profeta", "1 Nefi 18:25",
               "2 Nefi 33:3", "Abinadom", "Quemis", "Hagoth"]:
    if needle not in blob:
        errors.append(f"falta ejemplo pedido: {needle}")

# node --check sobre el JS extraído
js = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as f:
    f.write(js); tmp = f.name
r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
if r.returncode != 0:
    errors.append("node --check falló:\n" + r.stderr)

print(f"Preguntas: {len(qs)}")
print("Por categoría:", dict(sorted(collections.Counter(q['categoria'] for q in qs).items())))
print("Por dificultad:", dict(sorted(collections.Counter(q['dificultad'] for q in qs).items())))
print("Posición de la respuesta correcta:", dict(sorted(collections.Counter(q['respuesta'] for q in qs).items())))
print("node --check:", "OK" if r.returncode == 0 else "FALLÓ")
if errors:
    print("ERRORES:"); [print(" -", e) for e in errors]; sys.exit(1)
print("VERIFICACIÓN OK: 150 preguntas, 4 opciones c/u, respuestas válidas, sin duplicadas, referencias presentes, HTML == JSON.")
