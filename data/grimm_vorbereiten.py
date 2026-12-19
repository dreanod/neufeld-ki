"""Bereitet den Grimm-Korpus für ex3.ipynb vor.

Quelle: Projekt Gutenberg Nr. 77905, «Deutsche Märchen gesammelt durch die
Brüder Grimm» (hg. M. Thilo-Luyken, 1921), gemeinfrei.

Aufruf:  python data/grimm_vorbereiten.py pg77905.txt data/grimm.txt
"""
import re
import sys

roh = open(sys.argv[1], encoding="utf-8").read()

# Nur den Buchtext: vom ersten Märchen («Marienkind») bis vor das Inhaltsverzeichnis
start = re.search(r"^\s*Marienkind\s*$", roh, flags=re.M).start()
ende = re.search(r"^\s*Inhalt\s*$", roh, flags=re.M).start()
text = roh[start:ende]

text = re.sub(r"^\s*\[Illustration[^\]]*\]\s*$", "", text, flags=re.M)  # Bildhinweise
text = text.replace("~", "")              # Sperrsatz-Markierung
text = text.replace("·", " ")             # Mittelpunkte in Titeln
text = "\n".join(zeile.strip() for zeile in text.splitlines())  # zentrierte Titel
text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"

open(sys.argv[2], "w", encoding="utf-8").write(text)
print(f"{len(text):,} Zeichen, {len(set(text))} verschiedene Zeichen → {sys.argv[2]}")
