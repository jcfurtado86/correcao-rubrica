"""Converte o .tex dos instrumentos (gerado por instrumentos_tex.py) em blocos JSON para o gerador de Word."""

import json
import re
import sys
from pathlib import Path


def limpa(s: str) -> str:
    s = s.replace("``", "“").replace("''", "”").replace("\\%", "%").replace("\\&", "&")
    s = s.replace("\\marca{}", "( )").replace("\\marca", "( )").replace("\\quad", "   ")
    s = re.sub(r"\\dado\{([^}]*)\}", r"[DADO: \1]", s)
    s = re.sub(r"\\campo\{([\d.]+)cm\}", lambda m: "_" * max(10, int(float(m.group(1)) * 4.6)), s)
    s = s.replace("\\noindent", "").replace("\\\\", "").strip()
    return s


def runs(s: str):
    """Texto com \\textbf{...} vira lista de trechos [texto, negrito]."""
    partes, pos = [], 0
    for m in re.finditer(r"\\textbf\{([^}]*)\}", s):
        if m.start() > pos:
            partes.append([limpa(s[pos:m.start()]), False])
        partes.append([limpa(m.group(1)), True])
        pos = m.end()
    if pos < len(s):
        partes.append([limpa(s[pos:]), False])
    return [p for p in partes if p[0]]


def blocos(tex: str):
    corpo = tex.split("\\end{center}", 1)[1].split("\\end{document}", 1)[0]
    saida = []
    i = 0
    linhas = corpo.splitlines()
    while i < len(linhas):
        l = linhas[i].strip()
        if not l or l.startswith("\\vspace") or l in ("\\begin{singlespace}", "\\end{singlespace}"):
            i += 1
            continue
        if l == "\\newpage":
            saida.append({"t": "quebra"})
        elif l.startswith("\\section*"):
            saida.append({"t": "secao", "texto": re.search(r"\{(.*)\}", l).group(1)})
        elif l.startswith("\\begin{itemize}"):
            itens = []
            i += 1
            while not linhas[i].strip().startswith("\\end{itemize}"):
                itens.append(runs(linhas[i].strip()[len("\\item "):]))
                i += 1
            saida.append({"t": "lista", "itens": itens})
        elif l.startswith("\\begin{quote}"):
            paras = []
            i += 1
            while not linhas[i].strip().startswith("\\end{quote}"):
                if linhas[i].strip():
                    paras.append(runs(linhas[i].strip()))
                i += 1
            saida.append({"t": "citacao", "paras": paras})
        elif l.startswith("\\begin{table}"):
            bloco = []
            while not linhas[i].strip().startswith("\\end{table}"):
                bloco.append(linhas[i])
                i += 1
            txt = "\n".join(bloco)
            legenda = re.search(r"\\caption\{(.*)\}", txt)
            miolo = txt.split("\\toprule", 1)[1].split("\\bottomrule", 1)[0]
            cab, resto = miolo.split("\\midrule", 1)
            def celulas(linha):
                return [limpa(c) for c in linha.strip().rstrip("\\").split(" & ")]
            linhas_t = [celulas(x) for x in resto.strip().split("\\\\\n") if x.strip()]
            nota = re.search(r"\{\\small (Escala:[^}]*)\}", txt)
            saida.append({
                "t": "tabela",
                "legenda": legenda.group(1) if legenda else None,
                "cabecalho": celulas(cab),
                "linhas": [[c.rstrip("\\").strip() for c in ln] for ln in linhas_t],
                "fonte": "\\fonte" in txt,
                "nota": nota.group(1) if nota else None,
                "likert": "ccccc" in txt,
            })
        else:
            saida.append({"t": "par", "runs": runs(l), "recuo": not l.startswith("\\noindent")})
        i += 1
    return saida


if __name__ == "__main__":
    print(json.dumps(blocos(Path(sys.argv[1]).read_text()), ensure_ascii=False, indent=1))
