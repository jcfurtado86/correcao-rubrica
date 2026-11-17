"""Gera instrumentos_validacao_correcao.tex com as rubricas de conteudo.py (fonte única)."""

import sys

from conteudo import AREAS


def tex(s: str) -> str:
    s = s.replace("\\", "\\textbackslash{}").replace("%", "\\%").replace("&", "\\&").replace("$", "\\$").replace("#", "\\#")
    # aspas retas viram aspas tipográficas
    partes = s.split('"')
    return "".join(p if i % 2 == 0 else f"``{p}''" for i, p in enumerate(partes))


def tabela_rubrica(area, numero):
    linhas = []
    for c in area["rubrica"]["criterios"]:
        tipo = "objetivo" if c["tipo"] == "OBJETIVO" else "interpretativo"
        rotulo = f"{c['nome']} ({tipo}): {c['descricao'][0].lower()}{c['descricao'][1:].rstrip('.')}"
        celulas = [tex(rotulo)] + [tex(n["descritor"].rstrip(".")) for n in c["niveis"]]
        linhas.append(" & ".join(celulas) + r" \\")
    corpo = "\n".join(linhas)
    return rf"""
\noindent\textbf{{{tex(area['nome'])}.}} {tex(area['questao'])}

\begin{{table}}[H]
\centering
\caption{{Rubrica da questão de {tex(area['nome'])}}}
\footnotesize
\begin{{singlespace}}
\begin{{tabularx}}{{\textwidth}}{{>{{\raggedright\arraybackslash}}p{{2.6cm}}>{{\raggedright\arraybackslash}}X>{{\raggedright\arraybackslash}}X>{{\raggedright\arraybackslash}}X>{{\raggedright\arraybackslash}}X}}
\toprule
Critério & N1 Insuficiente (0) & N2 Parcial (1) & N3 Adequado (2) & N4 Excelente (3) \\
\midrule
{corpo}
\bottomrule
\end{{tabularx}}
\end{{singlespace}}
\fonte
\end{{table}}
"""


RUBRICAS = "\n\\newpage\n".join(tabela_rubrica(a, i) for i, a in enumerate(AREAS.values(), start=2))

LIKERT = lambda itens: "\n".join(
    rf"{i}. {t} & \marca & \marca & \marca & \marca & \marca \\" for i, t in enumerate(itens, start=1)
)

from pathlib import Path  # noqa: E402

FRONT = Path(__file__).parents[1] / "frontend" / "src" / "estudo" / "instrumentos.ts"
_ts = FRONT.read_text()


def _lista(nome):
    bloco = _ts.split(f"export const {nome} = [", 1)[1].split("];", 1)[0]
    return [linha.strip().strip(",").strip('"') for linha in bloco.strip().splitlines()]


ITENS_APOIO = _lista("ITENS_APOIO")
ITENS_SUS = _lista("ITENS_SUS")

DOC = rf"""\documentclass[12pt]{{article}}
\input{{preambulo}}

\begin{{document}}

\begin{{center}}
\begin{{singlespace}}
{{\bfseries UNIVERSIDADE FEDERAL DO AMAPÁ\\
PRÓ-REITORIA DE PESQUISA E PÓS-GRADUAÇÃO\\
LABORATÓRIO UNIFAP DIGITAL\\
ESPECIALIZAÇÃO EM PROJETOS EM INTELIGÊNCIA ARTIFICIAL}}

\vspace{{14pt}}
{{\bfseries INSTRUMENTOS DA ATIVIDADE EXTENSIONISTA\\
Correção Assistida por Rubrica com Aferição de Consistência Avaliativa}}
\end{{singlespace}}
\end{{center}}

\section*{{INSTRUMENTO 1 – PROTOCOLO (USO DA EQUIPE)}}

A validação é feita em uma única atividade: uma oficina de cerca de 70 minutos com 12 professores do ensino médio, quatro de cada área (Informática básica, Português e Matemática). Cada área tem uma questão própria, de nível de ensino médio, com a mesma estrutura (explicar a diferença entre dois conceitos e dar um exemplo de cada) e uma rubrica com os mesmos quatro critérios, de modo que as áreas possam ser comparadas.

Para cada área é criado um estudo sobre um lote de 20 respostas fictícias. Cada professor corrige apenas as respostas da própria área, uma única vez cada, divididas em duas metades, A e B, de 10 respostas. A ferramenta distribui os quatro professores da área pelas quatro combinações de metade corrigida sem apoio (A ou B) e de ordem dos blocos (sem apoio primeiro ou com apoio primeiro). Assim, cada resposta é corrigida sem apoio por dois professores e com apoio pelos outros dois.

A comparação entre as condições é feita entre professores, para as mesmas respostas, e não pela repetição da correção. A concordância da IA (RQ1) usa apenas as correções sem apoio, em que o professor não viu a sugestão. O tempo é comparado dentro de cada professor, que tem 10 respostas em cada condição.

As medidas são calculadas por área, no painel de cada estudo, e para o conjunto das três áreas, a partir das exportações. Vale ressaltar que, com dois professores sem apoio por resposta, o alfa de Krippendorff de cada área tende a ter baixa precisão; por isso a referência humana é interpretada principalmente no conjunto.

A ferramenta registra cada decisão e o tempo ativo de correção. O termo de consentimento e os questionários também são respondidos na própria ferramenta, de modo que a oficina não utiliza instrumentos em papel.

\begin{{table}}[H]
\centering
\caption{{O que se mede e onde}}
\small
\begin{{singlespace}}
\begin{{tabularx}}{{\textwidth}}{{>{{\raggedright\arraybackslash}}p{{4.6cm}}>{{\raggedright\arraybackslash}}X>{{\raggedright\arraybackslash}}p{{3.4cm}}}}
\toprule
O que se mede & Como & Fonte \\
\midrule
Concordância da IA com os professores (RQ1) & Concordância exata entre o nível sugerido e a decisão sem apoio, separada entre critérios convergentes e não convergentes & Painel de cada estudo; exportações para o conjunto \\
Tempo e influência do apoio (RQ3) & Tempo mediano por resposta com e sem apoio; diferença de concordância com a IA entre as duas condições & Painel de cada estudo; exportações para o conjunto \\
Referência humana & Concordância entre os professores na condição sem apoio (alfa de Krippendorff) & Exportações, no conjunto das três áreas \\
Estabilidade do julgamento da IA (RQ2) & Concordância entre os níveis da rodada original e de uma reaplicação de cada lote; taxa de divergência nos critérios objetivos e interpretativos. Não envolve os participantes & Painel de cada lote \\
Usabilidade e percepção do apoio & SUS, cinco itens sobre o apoio e duas perguntas abertas & Instrumentos 4 e 5, respondidos na ferramenta \\
\bottomrule
\end{{tabularx}}
\end{{singlespace}}
\fonte
\end{{table}}

\textbf{{Preparação.}} Para cada área, a equipe elabora 20 respostas fictícias à questão, com níveis de desempenho variados e sem nenhum dado pessoal, e um professor da área revisa a rubrica e as respostas. Cada lote é carregado como sintético, pré-avaliado uma vez com o Gemini e reaplicado uma vez para a RQ2. A reaplicação pode ser feita antes ou depois da oficina, porque o estudo usa sempre a rodada original.

Os três estudos são criados antes da oficina, um sobre cada lote. Os professores são convidados no dia, na tabela de participantes do estudo da sua área, e só então cada estudo é iniciado. O link de acesso de cada professor é gerado na mesma tabela e entregue por mensagem ou na tela; quem chegar depois do início entra na combinação seguinte do rodízio.

\textbf{{Requisitos do local.}} Um computador com navegador e acesso à internet por participante, a ferramenta acessível por endereço público e um projetor para a demonstração.

\textbf{{Roteiro da oficina.}} Abertura e apresentação da atividade (10 min); apresentação das rubricas e demonstração da ferramenta em outro lote (10 min); acesso, termo de consentimento e correção no estudo (40 min); questionários na ferramenta (10 min).

\textbf{{Cálculo.}} As medidas são lidas no painel de cada estudo, que também apresenta o escore SUS e as médias dos itens do Instrumento 4, e conferidas pela exportação. Para o conjunto, os arquivos exportados dos três estudos são reunidos. SUS: nos itens ímpares, resposta menos 1; nos pares, 5 menos a resposta; soma multiplicada por 2,5. Itens do Instrumento 4: média e desvio padrão.

\newpage
\section*{{INSTRUMENTO 2 – TERMO DE CONSENTIMENTO E AUTORIZAÇÃO DE IMAGEM}}

O termo é apresentado na ferramenta antes do primeiro bloco. O aceite é registrado com data e hora, junto com a autorização de uso de imagem, que é opcional, e sem ele a correção não é liberada. O texto apresentado é o seguinte.

\begin{{quote}}
Você está sendo convidado(a) a participar da validação de uma ferramenta de correção assistida por rubrica, Trabalho de Conclusão de Curso da Especialização em Projetos em Inteligência Artificial da Universidade Federal do Amapá (UNIFAP). Você vai corrigir no sistema 20 respostas curtas e responder a dois questionários, em cerca de 70 minutos.

As respostas corrigidas são fictícias. O sistema registra os níveis que você escolher e o tempo que levar em cada resposta, mas o que está sendo avaliado é a ferramenta, e não você. A participação é voluntária, você pode desistir a qualquer momento e o risco é mínimo, limitado a cansaço ou desconforto.

Os dados serão analisados sem identificação, com cada participante representado por um código. Contato: Glauco Silva Sousa, \dado{{e-mail e telefone}}; Prof. Dr. Julio Cezar Costa Furtado, furtado@unifap.br.

\marca{{}} Li as informações acima e aceito participar.

\marca{{}} Autorizo o uso de fotografias em que eu apareça, apenas no relatório acadêmico e em publicações do trabalho (opcional).
\end{{quote}}

\newpage
\section*{{INSTRUMENTO 3 – ROTEIRO DO PARTICIPANTE}}

\begin{{itemize}}[leftmargin=1.25cm,itemsep=2pt,topsep=2pt]
\item Abra o link recebido por mensagem ou e-mail, defina a sua senha e entre na ferramenta. O estudo da sua área abre automaticamente.
\item Leia o termo de consentimento e confirme o aceite.
\item Cada resposta aparece uma única vez, em um de dois blocos de 10. Corrija as respostas uma a uma, escolhendo um nível para cada um dos quatro critérios, conforme a rubrica da sua área. Corrija como faria com uma turma sua.
\item A faixa no alto da tela indica o bloco e a condição. No bloco sem apoio, você corrige sozinho. No bloco com apoio, a ferramenta mostra a pré-avaliação: você pode confirmar, alterar ou ignorar a sugestão. Quando as execuções da IA divergem, nenhum nível é sugerido.
\item O tempo é registrado automaticamente. Não é preciso se apressar, e as pausas longas não são contadas.
\item Ao terminar os dois blocos, responda ao questionário final, que aparece na própria ferramenta, e avise a equipe.
\end{{itemize}}
{RUBRICAS}
\newpage
\section*{{INSTRUMENTO 4 – FORMULÁRIO DO PARTICIPANTE}}

Respondido na ferramenta, ao fim do segundo bloco, com o código do participante associado automaticamente. Esta versão registra o conteúdo do formulário e pode ser impressa em caso de falha de acesso.

\vspace{{6pt}}
\noindent Código do participante (informado pela equipe): \campo{{3cm}}

\vspace{{6pt}}
\noindent\textbf{{Parte A – Perfil}}

\noindent A1. Nível em que leciona: \marca{{}} Só educação básica \quad \marca{{}} Educação básica e graduação \quad \marca{{}} Só graduação \quad \marca{{}} Graduação e pós-graduação

\noindent A2. Tempo de docência: \marca{{}} Menos de 5 anos \quad \marca{{}} De 5 a 15 anos \quad \marca{{}} Mais de 15 anos

\noindent A3. Já usou IA para corrigir avaliações? \marca{{}} Nunca \quad \marca{{}} Algumas vezes \quad \marca{{}} Com frequência

\vspace{{6pt}}
\noindent\textbf{{Parte B – O apoio da ferramenta}}

\begin{{table}}[H]
\centering
\small
\begin{{singlespace}}
\begin{{tabularx}}{{\textwidth}}{{>{{\raggedright\arraybackslash}}X ccccc}}
\toprule
Afirmação & 1 & 2 & 3 & 4 & 5 \\
\midrule
{LIKERT(ITENS_APOIO)}
\bottomrule
\end{{tabularx}}
\end{{singlespace}}
\par\vspace{{2pt}}{{\small Escala: 1 – Discordo totalmente; 2 – Discordo; 3 – Nem concordo nem discordo; 4 – Concordo; 5 – Concordo totalmente.}}
\end{{table}}

\noindent B6. O que mais ajudou na correção com apoio?

\noindent\campo{{15.8cm}}

\vspace{{6pt}}
\noindent\campo{{15.8cm}}

\vspace{{8pt}}
\noindent B7. O que você mudaria na ferramenta?

\noindent\campo{{15.8cm}}

\vspace{{6pt}}
\noindent\campo{{15.8cm}}

\newpage
\section*{{INSTRUMENTO 5 – QUESTIONÁRIO DE USABILIDADE (SUS)}}

Respondido na ferramenta, logo após o Instrumento 4. O escore é calculado pela própria ferramenta; esta versão registra o conteúdo do questionário e pode ser impressa em caso de falha de acesso.

\vspace{{6pt}}
\noindent Código do participante: \campo{{3cm}}

\vspace{{4pt}}
Pense no uso que você acabou de fazer da ferramenta e marque, para cada afirmação, o quanto concorda. Responda a todas as afirmações, sem voltar às anteriores. Se não tiver certeza, marque 3.

\begin{{table}}[H]
\centering
\small
\begin{{singlespace}}
\begin{{tabularx}}{{\textwidth}}{{>{{\raggedright\arraybackslash}}X ccccc}}
\toprule
Afirmação & 1 & 2 & 3 & 4 & 5 \\
\midrule
{LIKERT(ITENS_SUS)}
\bottomrule
\end{{tabularx}}
\end{{singlespace}}
\par\vspace{{2pt}}{{\small Escala: 1 – Discordo totalmente; 2 – Discordo; 3 – Nem concordo nem discordo; 4 – Concordo; 5 – Concordo totalmente.}}
\end{{table}}

\noindent\textbf{{Cálculo do escore (uso da equipe).}} Ímpares: resposta menos 1. Pares: 5 menos a resposta. Escore: soma das dez contribuições multiplicada por 2,5, de 0 a 100.

\vspace{{6pt}}
\noindent Soma: \campo{{2cm}} \quad Escore: \campo{{2cm}}

\end{{document}}
"""

if __name__ == "__main__":
    Path(sys.argv[1]).write_text(DOC)
    print("ok", sys.argv[1])
