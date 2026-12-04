#!/usr/bin/env python3
"""Gera ceps_paraiso.js a partir da planilha dos Correios.

Fonte: CEP PARAÍSO.xlsx (aba exportarLogradouro), exportação DNE de
30/06/2025 17:28, filtros uf=TO e codigo localidade=9902.
https://docs.google.com/spreadsheets/d/1UVpOFsc-Ns6jukn1XIoHdxvY8JXAAqj3/htmlview

Uso, na raiz do repositório:
    python3 scripts/gerar-ceps.py
"""

import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "data" / "ceps-paraiso-fonte.xlsx"
OUT = ROOT / "ceps_paraiso.js"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def shared_strings(book):
    root = ET.fromstring(book.read("xl/sharedStrings.xml"))
    values = []
    for item in root.findall(f"{NS}si"):
        values.append("".join(node.text or "" for node in item.iter(f"{NS}t")))
    return values


def cell_value(cell, strings):
    node = cell.find(f"{NS}v")
    if node is None or node.text is None:
        return ""
    if cell.get("t") == "s":
        return strings[int(node.text)]
    return node.text


def column(ref):
    return "".join(char for char in ref if char.isalpha())


def load_rows(path):
    with zipfile.ZipFile(path) as book:
        strings = shared_strings(book)
        sheet = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
    rows = []
    for row in sheet.findall(f"{NS}sheetData/{NS}row"):
        if int(row.get("r")) < 3:
            continue
        cells = {}
        for cell in row.findall(f"{NS}c"):
            cells[column(cell.get("r"))] = cell_value(cell, strings)
        logradouro = cells.get("C", "").strip()
        cep = cells.get("G", "").strip()
        bairro = cells.get("H", "").strip()
        if not logradouro and not cep and not bairro:
            continue
        if cells.get("A", "").strip() != "TO" or cells.get("B", "").strip() != "Paraíso do Tocantins":
            raise SystemExit(f"Linha {row.get('r')} não é de Paraíso do Tocantins: {cells!r}")
        if not logradouro or not bairro or len(cep) != 9:
            raise SystemExit(f"Linha {row.get('r')} incompleta: {logradouro!r} {bairro!r} {cep!r}")
        rows.append({"Logradouro": logradouro, "Bairro": bairro, "CEP": cep})
    return rows


def main():
    rows = load_rows(XLSX)
    text = "const cepsData = " + json.dumps(rows, ensure_ascii=False, indent=2) + ";\n"
    OUT.write_text(text, encoding="utf-8")
    print(f"{len(rows)} logradouros escritos em {OUT.name}")


if __name__ == "__main__":
    main()
