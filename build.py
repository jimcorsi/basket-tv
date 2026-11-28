#!/usr/bin/env python3
"""Genera www/index.html da src/app.html (usato anche dai workflow)."""
app = open('src/app.html', encoding='utf-8').read()
head = '<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
open('www/index.html', 'w', encoding='utf-8').write(head + app)
