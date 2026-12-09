#!/usr/bin/env python3
"""Télécharge les photos de l'ancien site Solo dans images/ (lancé par GitHub Actions)."""
import ast, os, sys, urllib.request
racine = sys.argv[1]
src = open(os.path.join(racine, "_outils", "gen.py"), encoding="utf-8").read()
images = ast.literal_eval(src.split("IMAGES = ", 1)[1].split("\n}\n", 1)[0] + "\n}")
cdn = "https://cdn.soloist.ai/1295e659-0a60-41f0-b3bf-bfbbee9780d5/"
grandes = {"hero", "pourquoi", "comptoir", "tour"}
os.makedirs(os.path.join(racine, "images"), exist_ok=True)
for cle, uid in images.items():
    dest = os.path.join(racine, "images", f"{cle}.webp")
    if os.path.exists(dest):
        continue
    taille = "2048x2048" if cle in grandes else "1040x1040"
    url = f"{cdn}{uid}_{taille}.webp"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        f.write(r.read())
    print("ok", cle, os.path.getsize(dest))
