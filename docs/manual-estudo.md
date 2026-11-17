# Manual do estudo com docentes (protocolo A)

Este manual cobre a aplicação do estudo de validação: o que o **pesquisador** prepara e acompanha
e o que o **docente participante** faz. Para rubricas, lotes, pré-avaliação e correção comum, veja
o [manual da docente](manual-docente.md).

## Como o estudo funciona

Todos os participantes corrigem o **mesmo lote** (o *lote comum*), já pré-avaliado. As respostas
são divididas em duas metades, **A** e **B**, e cada participante corrige:

- uma metade **sem apoio**: vê a questão, a resposta e a rubrica, e mais nada. O servidor não
  envia nenhuma informação da pré-avaliação;
- a outra metade **com apoio**: vê as sugestões, os trechos destacados e os estados
  (convergente, divergente…), como na correção comum.

Assim, cada resposta recebe decisões **cegas** de uma parte do grupo e decisões **assistidas** da
outra. Comparar as duas mostra quanto a IA concorda com os docentes, se o apoio puxa a decisão
para a sugestão (ancoragem) e quanto tempo o apoio economiza.

O sorteio é feito pelo sistema ao **iniciar** o estudo:

| O quê | Como |
|---|---|
| Metades A e B | Sorteadas com equilíbrio de dificuldade: as respostas com algum critério não convergente são divididas meio a meio, e as demais também (diferença máxima de 1). |
| Braço | Braço 1: A sem apoio e B com apoio. Braço 2: o inverso. |
| Ordem | *Sem apoio primeiro* ou *com apoio primeiro*. |
| Rodízio | Participantes, na ordem do convite: (1, sem primeiro), (2, com primeiro), (2, sem primeiro), (1, com primeiro), e o ciclo se repete. Os dois primeiros já cobrem os dois braços e as duas ordens. |
| Ordem das respostas | Embaralhada por participante dentro de cada bloco, de forma reprodutível. |

Cada participante é identificado na análise por um código (**P01**, **P02**…) que segue a ordem do
convite. O e-mail só aparece na tela do pesquisador.

## Parte 1 — Pesquisador

### 1.1 Pré-requisitos

- **Conta de pesquisador.** O `createsuperuser` já cria a conta com papel *Pesquisador*. Outras
  contas podem receber o papel no admin (`/admin/` → Usuários → campo *Papel*). O pesquisador não
  pode ser participante do próprio estudo.
- **Envio de e-mail (opcional).** Com `EMAIL_BACKEND` no padrão (console), nenhum e-mail sai e o
  convite é entregue pelo link na tela (seção 1.4). Para enviar de verdade, configure o SMTP
  (`EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend`, `EMAIL_HOST`, `EMAIL_PORT`,
  `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`) e
  `FRONTEND_URL` com o endereço público (incluindo o subcaminho, se houver), porque é ele que
  monta o link do convite.

### 1.2 Prepare o lote comum

O lote comum é um lote seu, com a **rodada 1 concluída**. Uma rodada que terminou com falhas
precisa ser retomada até concluir.

Para a oficina, o material está em `dados_oficina/`, com três áreas do ensino médio (Informática,
Português e Matemática), cada uma com uma questão e 20 respostas fictícias:

| Área | Rubrica (importar em Rubricas) | Lote (importar no lote) |
|---|---|---|
| Informática | `docs/modelos/informatica-ram-armazenamento.json` | `dados_oficina/lote_informatica.xlsx` |
| Português | `docs/modelos/portugues-denotacao-conotacao.json` | `dados_oficina/lote_portugues.xlsx` |
| Matemática | `docs/modelos/matematica-juros.json` | `dados_oficina/lote_matematica.xlsx` |

Passo a passo para cada área:

1. **Rubricas → Importar modelo (JSON)** com o arquivo da área.
2. **Lotes → Novo lote**, com o enunciado da questão (está na planilha de revisão da área) e a
   rubrica importada. Marque **Lote sintético**: as respostas são fictícias.
3. Importe a planilha. Indique **Resposta** como coluna da resposta e marque **Identificador**
   como identificação (é fictícia e será descartada).
4. Pré-avalie e espere a rodada concluir.

As planilhas `revisao_*.xlsx` servem para professores revisarem a rubrica e as respostas
**antes** da oficina. Elas trazem o nível que cada resposta pretende ter, que não entra no
sistema. Depois de ajustar `dados_oficina/conteudo.py`, regenere tudo com
`python dados_oficina/gerar.py`.

Respostas com aviso (por exemplo, mais de 15.000 caracteres) ficam **fora** do estudo.

### 1.3 Crie o estudo

**Estudos → Novo estudo (protocolo A)**: título e lote comum. O estudo usa a rodada 1 do lote e
começa *em preparação*.

### 1.4 Convide os participantes

Na página do estudo, em **Adicionar docentes**, informe os e-mails (separados por vírgula, espaço
ou ponto e vírgula) e clique em **Convidar**. Quem ainda não tem conta ganha uma, com papel
*Docente*.

O link para definir a senha aparece **na linha do participante**, com o botão **Copiar**. Envie por
WhatsApp ou mostre na tela. Sobre o link:

- ele vale **uma única vez** e expira em **3 dias**;
- **novo link de senha** gera outro, para quem perdeu o link ou esqueceu a senha. Gerar o link não
  muda a senha atual: ela só muda quando o link é usado;
- quem já tem senha não recebe link nem e-mail ao ser convidado (use *novo link de senha* se
  precisar).

A ordem do convite define o código (P01, P02…) e a posição no rodízio. Convide na ordem em que
quer preencher as células.

### 1.5 Inicie

**Iniciar estudo (aloca metades e braços)** sorteia as metades e atribui braço e ordem a todos os
convidados. A tela mostra quantas respostas ficaram em cada metade. **O início não pode ser
desfeito**: confira o lote e a lista antes.

Quem for convidado **depois** do início recebe a próxima célula do rodízio, a mesma que receberia
se tivesse sido convidado antes. É possível incluir um retardatário durante a oficina.

### 1.6 Acompanhe

A tabela **Participantes** mostra, para cada um: acesso (senha definida ou não), braço, ordem,
progresso em cada bloco (✓ quando concluiu), aceite do TCLE (e se autorizou imagem), questionário
e o tempo mediano por resposta em cada condição.

Os indicadores no alto da página (atualize a página para ver os números novos):

- **concordância IA × docentes sem apoio** e **com apoio**: exata e κ ponderado quadrático (QWK),
  comparando a decisão do docente com o nível modal da rodada;
- **efeito de ancoragem**: concordância com apoio menos concordância sem apoio, em pontos
  percentuais;
- **α de Krippendorff entre docentes sem apoio**: a concordância entre humanos, que serve de
  referência para a da IA;
- **tempo mediano por resposta**, sem e com apoio, e a diferença pareada por docente.

A tabela **Concordância por condição** separa ainda a concordância nos itens convergentes e nos
não convergentes. O quadro **Questionários** traz o SUS médio e a média de cada afirmação sobre o
apoio.

### 1.7 Encerre

Não há botão de encerrar na tela. Use o admin (`/admin/` → Estudos → *Status* = Encerrado) ou a
API (`POST /api/estudos/<id>/encerrar/`). Com o estudo encerrado, ninguém mais abre respostas, não
entram novos participantes e o estudo deixa de aparecer para os participantes.

### 1.8 Exporte os dados

**Exportar dados (ZIP)** gera `exportacao-estudo<id>.zip`, sem e-mails, com os participantes
identificados por P01, P02…:

| Arquivo | Conteúdo |
|---|---|
| `metadados.json` | Lote, rubrica, modelo e parâmetros da rodada |
| `respostas.csv` | Respostas por código, com a metade (A/B) |
| `execucoes.csv`, `consolidados.csv` | Execuções do modelo e estado consolidado por resposta e critério |
| `decisoes.csv` | Decisões dos participantes, com a condição |
| `sessoes.csv` | Sessões de correção e tempo ativo |
| `alocacao.csv` | Braço, ordem, data do TCLE e autorização de imagem por participante |
| `questionarios.csv` | Perfil, afirmações sobre o apoio, respostas abertas, itens do SUS e escore SUS |
| `metricas_estudo.json` | Os números da página do estudo |

O botão exporta **sem** o texto das respostas e **sem** os motivos digitados. Para incluí-los,
chame `GET /api/estudos/<id>/exportacao.zip?incluir_texto=1&incluir_motivos=1` com a sessão de
pesquisador aberta.

O script `analysis/reproduzir_metricas.py` confere o ZIP **do lote** (usa `metricas.json`). Ele
não recalcula as métricas do estudo.

## Parte 2 — Participante

O fluxo do participante leva cerca de 70 minutos.

### 2.1 Acesso

1. Abra o link recebido, crie uma senha (mínimo de 6 caracteres, pode ser só números) e confirme.
2. Entre com o e-mail e a senha. Quem participa de um só estudo em andamento vai direto para ele.

Se o estudo ainda não começou, a tela avisa. Basta voltar depois que o pesquisador iniciar.

### 2.2 Termo de consentimento

Antes da primeira resposta aparece o **TCLE** (Instrumento 2). É preciso marcar *Li as
informações acima e aceito participar*. A autorização de uso de fotografias é opcional. Depois,
clique em **Confirmar e começar**. Sem o aceite, nenhuma resposta abre.

### 2.3 Os dois blocos

Uma faixa no alto mostra o bloco e a condição, por exemplo **Bloco 1 de 2: sem apoio · 3 de 10
respostas**. Cada tela traz a questão, a resposta e um cartão por critério.

**Sem apoio.** Os cartões mostram só o critério e os níveis (o descritor aparece ao passar o mouse
sobre o nível). Não há sugestão, trecho destacado nem estado.

**Com apoio.** Os cartões mostram o estado e a sugestão, e o texto destaca os trechos que a
sustentam, como descrito no [manual da docente](manual-docente.md#3-pré-avalie). Nos critérios
convergentes, **Confirmar** (ou Enter) aceita a sugestão.

Nas duas condições:

- **↑ / ↓** mudam o critério e **1–9** escolhem o nível;
- o **motivo** é opcional;
- dá para mudar um nível enquanto se está na resposta: vale a última escolha;
- **Próxima resposta** só aparece depois que **todos** os critérios foram decididos, e uma resposta
  finalizada não volta para a fila;
- o tempo conta só com a aba visível e pausa após 60 s sem uso do teclado ou do mouse. Fechar o
  navegador não perde nada: ao entrar de novo, o participante continua da resposta em que parou.

Quando o primeiro bloco termina, o segundo começa sozinho, na outra condição.

### 2.4 Questionário final

Depois dos dois blocos aparece o **Questionário final**:

- **Parte A – Perfil** (Instrumento 4): nível em que leciona, tempo de docência e uso de IA para
  corrigir;
- **Parte B – O apoio da ferramenta** (Instrumento 4): cinco afirmações de 1 a 5 e duas perguntas
  abertas, opcionais;
- **SUS** (Instrumento 5): as dez afirmações da escala de usabilidade, de 1 a 5.

Todas as perguntas de múltipla escolha são obrigatórias, e o questionário é enviado **uma única
vez**. A tela de **Obrigado!** marca o fim, e o participante pode avisar a equipe.

## Problemas comuns

| Situação | O que fazer |
|---|---|
| O link de senha não funciona | Ele expirou ou já foi usado. Gere um **novo link de senha** na linha do participante. |
| O participante esqueceu a senha | O mesmo: novo link de senha. |
| "O estudo ainda não começou" | Inicie o estudo (1.5). |
| "Aceite o termo de consentimento antes de começar" | O participante precisa confirmar o TCLE (2.2). |
| Não consigo criar o estudo com o lote | A rodada 1 do lote precisa estar concluída, e o lote precisa ser seu. |
| Um participante chegou atrasado | Convide normalmente: ele entra na próxima célula do rodízio. |
| Os números da página não mudaram | Atualize a página. |
