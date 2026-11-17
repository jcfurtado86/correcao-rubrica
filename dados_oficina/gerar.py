"""Gera, a partir de conteudo.py: rubricas (JSON de importação), lotes (XLSX) e planilhas de revisão."""

import json
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from conteudo import AREAS

AQUI = Path(__file__).parent
MODELOS = AQUI.parent / "docs" / "modelos"
CRITERIOS = ["Conceituação", "Distinção", "Exemplificação", "Clareza"]
CABECALHO = Font(bold=True, color="FFFFFF")
FUNDO = PatternFill("solid", fgColor="1F3A5F")
QUEBRA = Alignment(wrap_text=True, vertical="top")


def titulo_linha(ws, linha=1):
    for c in ws[linha]:
        c.font, c.fill, c.alignment = CABECALHO, FUNDO, Alignment(wrap_text=True, vertical="center")


def lote(area, chave):
    """Planilha de importação: só a coluna da resposta, em ordem embaralhada."""
    respostas = [t for t, _ in area["respostas"]]
    random.Random(f"oficina-{chave}").shuffle(respostas)
    wb = Workbook()
    ws = wb.active
    ws.title = "Respostas"
    # A ferramenta exige uma coluna de identificação para anonimizar; esta é fictícia e é descartada.
    ws.append(["Identificador", "Resposta"])
    for i, t in enumerate(respostas, start=1):
        ws.append([f"aluno-{i:02d}", t])
    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 120
    wb.save(AQUI / f"lote_{chave}.xlsx")


def revisao(area, chave):
    wb = Workbook()
    ws = wb.active
    ws.title = "Instruções"
    linhas = [
        f"Revisão do material da oficina – {area['nome']}",
        "",
        f"Questão: {area['questao']}",
        "",
        "As 20 respostas são fictícias, escritas como alunos do ensino médio escreveriam, com níveis de desempenho variados de propósito.",
        "Na aba Rubrica estão os critérios e os descritores de cada nível. Na aba Respostas, cada resposta traz o nível que ela pretende ter em cada critério.",
        "",
        "O que pedimos:",
        "1. Leia a rubrica e diga, na própria aba, se algum descritor está ambíguo ou errado para o conteúdo do ensino médio.",
        "2. Para cada resposta, marque na coluna \"Concorda?\" se ela de fato está no nível pretendido. Se não, diga em \"Sugestão\" o nível que você daria ou como reescreveria a resposta.",
        "3. Aponte qualquer erro de conteúdo que não seja intencional. Algumas respostas erram de propósito (estão marcadas com N1 ou N2).",
        "",
        "Alguns casos são limítrofes de propósito, porque o estudo também mede onde corretores (humanos e IA) divergem.",
    ]
    for t in linhas:
        ws.append([t])
    ws["A1"].font = Font(bold=True, size=13)
    ws.column_dimensions["A"].width = 130
    for row in ws.iter_rows():
        row[0].alignment = QUEBRA

    wr = wb.create_sheet("Rubrica")
    wr.append(["Critério", "Tipo", "N1 Insuficiente (0)", "N2 Parcial (1)", "N3 Adequado (2)", "N4 Excelente (3)", "Comentário do revisor"])
    for c in area["rubrica"]["criterios"]:
        wr.append([f"{c['nome']}: {c['descricao']}", "objetivo" if c["tipo"] == "OBJETIVO" else "interpretativo",
                   *[n["descritor"] for n in c["niveis"]], ""])
    titulo_linha(wr)
    for col, w in zip("ABCDEFG", [26, 13, 32, 32, 32, 38, 36]):
        wr.column_dimensions[col].width = w
    for row in wr.iter_rows(min_row=2):
        for c in row:
            c.alignment = QUEBRA
    wr.freeze_panes = "C2"

    wp = wb.create_sheet("Respostas")
    wp.append(["Nº", "Resposta", *[f"{c} (pretendido)" for c in CRITERIOS], "Concorda?", "Sugestão"])
    for i, (texto, niveis) in enumerate(area["respostas"], start=1):
        wp.append([i, texto, *[f"N{n}" for n in niveis], "", ""])
    titulo_linha(wp)
    for col, w in zip("ABCDEFGH", [5, 80, 14, 14, 16, 12, 12, 40]):
        wp.column_dimensions[col].width = w
    for row in wp.iter_rows(min_row=2):
        for c in row:
            c.alignment = QUEBRA
    dv = DataValidation(type="list", formula1='"Sim,Não"', allow_blank=True)
    wp.add_data_validation(dv)
    dv.add(f"G2:G{len(area['respostas']) + 1}")
    wp.freeze_panes = "C2"
    wb.active = 0
    wb.save(AQUI / f"revisao_{chave}.xlsx")


if __name__ == "__main__":
    nomes = {"informatica": "informatica-ram-armazenamento", "portugues": "portugues-denotacao-conotacao", "matematica": "matematica-juros"}
    for chave, area in AREAS.items():
        (MODELOS / f"{nomes[chave]}.json").write_text(json.dumps(area["rubrica"], ensure_ascii=False, indent=2) + "\n")
        lote(area, chave)
        revisao(area, chave)
        print("ok", chave)
