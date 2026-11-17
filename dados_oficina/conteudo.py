"""Conteúdo da oficina: três áreas do ensino médio, mesma estrutura de questão e de rubrica.

Cada resposta traz o nível pretendido (N1 a N4) em Conceituação, Distinção, Exemplificação e
Clareza. O nível pretendido serve à revisão pelos professores; não entra no sistema.
"""

CLAREZA = [
    "Texto confuso, difícil de acompanhar.",
    "Ideias compreensíveis, com desorganização evidente.",
    "Texto organizado, com pequenos problemas de clareza.",
    "Texto claro, conciso e bem estruturado.",
]


def rubrica(titulo, questao, conc, dist, exem):
    def criterio(nome, descricao, tipo, descritores):
        rotulos = ["Insuficiente", "Parcial", "Adequado", "Excelente"]
        return {
            "nome": nome,
            "descricao": descricao,
            "peso": "1.00",
            "tipo": tipo,
            "niveis": [
                {"rotulo": r, "pontuacao": f"{i}.00", "descritor": d}
                for i, (r, d) in enumerate(zip(rotulos, descritores))
            ],
        }

    return {
        "versao_formato": 1,
        "titulo": titulo,
        "descricao": f"Questão: {questao} Rubrica analítica com dois critérios objetivos e dois interpretativos (ensino médio).",
        "criterios": [
            criterio(conc[0], conc[1], "OBJETIVO", conc[2]),
            criterio(dist[0], dist[1], "OBJETIVO", dist[2]),
            criterio(exem[0], exem[1], "INTERPRETATIVO", exem[2]),
            criterio("Clareza", "Organização e clareza da redação.", "INTERPRETATIVO", CLAREZA),
        ],
    }


AREAS = {}

# ---------------------------------------------------------------- Informática básica
AREAS["informatica"] = {
    "nome": "Informática básica",
    "questao": "Explique a diferença entre memória RAM e armazenamento (HD ou SSD) e dê um exemplo de uso de cada um.",
    "rubrica": rubrica(
        "Informática básica: memória RAM e armazenamento",
        "Explique a diferença entre memória RAM e armazenamento (HD ou SSD) e dê um exemplo de uso de cada um.",
        ("Conceituação", "Define corretamente memória RAM e armazenamento.", [
            "Não define os conceitos ou os define de forma errada (por exemplo, troca um pelo outro).",
            "Define só um dos conceitos corretamente.",
            "Define os dois conceitos corretamente, com imprecisões menores.",
            "Define os dois com precisão (RAM: memória de trabalho, temporária, com o que está em uso; armazenamento: guarda dados e programas de forma permanente, mesmo desligado).",
        ]),
        ("Distinção", "Deixa clara a diferença entre os dois.", [
            "Trata os dois como a mesma coisa ou aponta uma diferença errada.",
            "Aponta diferença vaga ou parcialmente correta (por exemplo, só o tamanho ou o preço).",
            "Distingue pela função (usar agora × guardar).",
            "Distingue pela função e pelas características (volátil × permanente; mais rápida e menor × mais lento e maior).",
        ]),
        ("Exemplificação", "Apresenta exemplos de uso pertinentes de cada um.", [
            "Não apresenta exemplos, ou os exemplos não correspondem aos conceitos.",
            "Exemplo para só um dos conceitos, ou exemplos genéricos sem relação clara.",
            "Exemplos para os dois, ao menos um superficial ou parcialmente correto.",
            "Exemplos corretos, específicos e bem relacionados a cada conceito.",
        ]),
    ),
    "respostas": [
        ("A memória RAM é a memória de trabalho do computador: ela guarda temporariamente os programas e arquivos que estão sendo usados naquele momento e perde tudo quando o computador é desligado. O armazenamento (HD ou SSD) guarda os dados de forma permanente, mesmo com a máquina desligada. A diferença é que a RAM é muito mais rápida, porém menor e volátil, enquanto o armazenamento é maior, mais lento e não volátil. Exemplo de RAM: quando abro várias abas no navegador, elas ficam carregadas na RAM. Exemplo de armazenamento: as fotos e trabalhos que salvo no SSD continuam lá no dia seguinte.", (4, 4, 4, 4)),
        ("RAM é a memória temporária onde ficam os programas abertos para o processador acessar rápido, e ela se apaga quando desliga. O HD ou SSD é o armazenamento permanente, onde ficam o sistema, os programas instalados e os arquivos. Então a RAM é rápida e volátil e o armazenamento é mais lento mas não perde os dados. Exemplo de uso da RAM: jogar um jogo. Exemplo de armazenamento: guardar um arquivo do Word.", (4, 4, 3, 4)),
        ("A memória RAM serve para guardar por pouco tempo o que o computador está usando agora, tipo os programas abertos, e quando desliga ela é apagada. Já o HD ou SSD guarda as coisas para sempre, até você apagar. A diferença principal é para que cada uma serve, uma é para usar na hora e a outra para guardar. Por exemplo, se eu estou editando um vídeo, o projeto aberto fica na RAM, e quando eu clico em salvar ele vai para o SSD. Se faltar luz antes de salvar eu perco o que não salvei porque estava só na RAM.", (4, 3, 4, 3)),
        ("A RAM é uma memória que o computador usa enquanto está ligado, para rodar os programas. O armazenamento é onde ficam guardados os arquivos, como no HD. A diferença é que a RAM é usada para os programas funcionarem e o HD é para guardar. Exemplo: a RAM é usada quando o computador está ligado e o HD quando baixamos uma música. Computadores com pouca RAM ficam lentos.", (3, 3, 3, 3)),
        ("Memória RAM é onde o computador coloca os programas que estão abertos para funcionar. Armazenamento é o lugar onde os arquivos ficam salvos, como HD ou SSD. Uma é para usar e a outra é para guardar. Exemplos: o celular tem 4 GB de RAM e 128 GB de armazenamento.", (3, 3, 2, 3)),
        ("A RAM guarda os dados dos programas que estão abertos e o armazenamento guarda os arquivos no computador. A diferença é que a RAM é menor, normalmente 8 GB, e o SSD é maior, tipo 512 GB. Exemplo: quando abro o Excel ele usa a RAM, e a planilha que eu salvo fica no SSD.", (3, 2, 3, 3)),
        ("então a RAM é a memória que o pc usa pra rodar os programas que tão abertos e quando desliga apaga, e o armazenamento que é o HD ou SSD é onde fica tudo salvo tipo fotos e programas instalados, a diferença é que uma é pra usar na hora e a outra pra guardar, exemplo quando eu abro o jogo ele vai pra RAM e o jogo instalado fica no SSD", (3, 3, 3, 2)),
        ("A memória RAM é uma memória do computador que ajuda ele a ficar mais rápido. O armazenamento é onde ficam os arquivos. As duas são importantes, mas o armazenamento costuma ser maior. Um exemplo é que celular com mais RAM trava menos e com mais armazenamento cabe mais fotos.", (2, 2, 2, 3)),
        ("O armazenamento é a parte do computador onde os arquivos ficam guardados mesmo quando ele está desligado, como o HD ou o SSD. A memória RAM também é uma memória, só que diferente, ela é mais rápida. Hoje em dia os SSDs estão substituindo os HDs porque são mais rápidos.", (2, 2, 1, 3)),
        ("A RAM é a memória que guarda temporariamente o que está em uso e apaga quando desliga o computador e o armazenamento guarda os arquivos para sempre. A RAM é mais cara. Eu acho que todo computador precisa das duas porque sem RAM não roda nada e sem HD não tem onde guardar, então são duas coisas importantes e que as pessoas confundem muito quando vão comprar um celular.", (3, 2, 1, 2)),
        ("RAM e armazenamento é tudo memória do computador, a RAM é a memória que vem no computador e o armazenamento é o HD. Quanto mais memória melhor. Exemplo: o meu computador tem 8 de RAM e 1 tera de HD e cabe muita coisa.", (2, 1, 2, 2)),
        ("A memória RAM guarda os arquivos de forma permanente, como as fotos e os documentos, e o HD é a memória temporária, que apaga quando o computador é desligado. Por isso a RAM é mais importante. Por exemplo, as fotos do celular ficam na RAM e os programas abertos ficam no HD.", (1, 1, 1, 3)),
        ("A memória RAM é onde ficam guardadas as fotos, músicas e vídeos do celular, e o armazenamento também, só que o armazenamento é na nuvem. Então as duas servem para guardar arquivos, a diferença é só o lugar. Exemplo: quando a memória do celular enche, a gente pode mandar as fotos para o Google Drive.", (1, 1, 2, 3)),
        ("Os programas abertos, isso é a RAM que quando desliga não fica e no SSD fica, tipo a foto que a RAM não guarda, a RAM é pra quando abre o navegador mas guardar mesmo é o HD ou SSD por isso a diferença é usar e guardar e a RAM é temporária.", (3, 3, 3, 1)),
        ("Bom, existem vários tipos de memória no computador. A RAM é uma delas e guarda o que está aberto. Tem também a memória cache e a ROM, que o professor falou. O armazenamento é o HD ou SSD e guarda arquivos. Elas são diferentes porque uma é maior. Por exemplo, um programa aberto usa RAM, e um PDF baixado fica no SSD. Também tem pendrive que é armazenamento.", (3, 2, 3, 2)),
        ("RAM deixa o computador rápido e armazenamento é para guardar. São diferentes. Ex: jogos e fotos.", (2, 2, 2, 2)),
        ("A diferença é que a memória RAM é volátil, ou seja, os dados se perdem sem energia, e o armazenamento é não volátil. Por isso a RAM é usada durante a execução dos programas e o armazenamento para guardar a longo prazo. A RAM é tipo um armazenamento mais rápido.", (3, 3, 1, 3)),
        ("RAM (memória de acesso aleatório) é a memória principal, volátil, que armazena temporariamente os dados e instruções dos programas em execução. O armazenamento secundário, como HD e SSD, guarda os dados de forma permanente. Ou seja, a RAM é usada durante o uso e o armazenamento para guardar. Exemplo: o sistema operacional.", (4, 3, 2, 3)),
        ("memoria ram e armazenamento serve pra o celular nao travar e ter espaço, eu sempre apago os aplicativo quando fica lento ai melhora mas as vezes nao melhora ai tem que formatar", (1, 1, 1, 1)),
        ("A RAM e o armazenamento guardam dados, mas de jeitos diferentes. A RAM é volátil, muito rápida e de menor capacidade, por isso guarda só o que está em uso; o SSD é não volátil, mais lento e bem maior, por isso guarda tudo de forma permanente. Exemplo: ao abrir o Word, o programa é copiado do SSD para a RAM; o documento só fica guardado no SSD depois que eu salvo.", (3, 4, 4, 3)),
    ],
}

# ---------------------------------------------------------------- Português
AREAS["portugues"] = {
    "nome": "Português",
    "questao": "Explique a diferença entre linguagem denotativa e linguagem conotativa e dê um exemplo de frase para cada uma.",
    "rubrica": rubrica(
        "Português: linguagem denotativa e conotativa",
        "Explique a diferença entre linguagem denotativa e linguagem conotativa e dê um exemplo de frase para cada uma.",
        ("Conceituação", "Define corretamente linguagem denotativa e conotativa.", [
            "Não define os conceitos ou os define de forma errada (por exemplo, troca um pelo outro).",
            "Define só um dos conceitos corretamente.",
            "Define os dois conceitos corretamente, com imprecisões menores.",
            "Define os dois com precisão (denotativa: sentido literal, objetivo, de dicionário; conotativa: sentido figurado, subjetivo, que depende do contexto).",
        ]),
        ("Distinção", "Deixa clara a diferença entre as duas.", [
            "Trata as duas como a mesma coisa ou aponta uma diferença errada.",
            "Aponta diferença vaga ou parcialmente correta (por exemplo, \"uma é mais bonita\").",
            "Distingue pelo sentido (literal × figurado).",
            "Distingue pelo sentido e pelo uso (informar com objetividade, como em notícias e textos científicos × expressar e criar efeito, como em literatura e publicidade).",
        ]),
        ("Exemplificação", "Apresenta frases de exemplo pertinentes para cada uma.", [
            "Não apresenta exemplos, ou as frases não correspondem aos conceitos.",
            "Frase para só um dos conceitos, ou exemplos genéricos sem frase.",
            "Frases para os dois, ao menos uma ambígua ou pouco ilustrativa.",
            "Frases corretas e claramente ligadas a cada sentido.",
        ]),
    ),
    "respostas": [
        ("A linguagem denotativa usa as palavras no seu sentido literal, aquele que está no dicionário, de forma objetiva. A linguagem conotativa usa as palavras em sentido figurado, que depende do contexto e expressa sentimentos ou impressões. Por isso a denotativa aparece em notícias, manuais e textos científicos, onde é preciso informar sem ambiguidade, e a conotativa aparece na poesia, na publicidade e nas conversas do dia a dia. Exemplo denotativo: \"O coração bombeia o sangue pelo corpo.\" Exemplo conotativo: \"Ela tem um coração de pedra.\"", (4, 4, 4, 4)),
        ("Denotação é o sentido literal e objetivo da palavra, o do dicionário. Conotação é o sentido figurado, que muda conforme o contexto e dá expressividade ao texto. A denotativa é usada quando se quer informar com precisão, como em notícias, e a conotativa quando se quer emocionar ou chamar atenção, como em poemas e propagandas. Exemplos: \"O gato subiu no telhado\" e \"Ele é um gato\".", (4, 4, 3, 4)),
        ("A linguagem denotativa é quando a palavra tem o significado real dela, o que está no dicionário. Já a conotativa é quando a palavra ganha outro sentido, figurado, dependendo do contexto. A diferença é que uma é literal e a outra não. Por exemplo, em \"Choveu muito ontem\" a palavra chover está no sentido real, e em \"Choveu gente na festa\" ela quer dizer que foi muita gente.", (4, 3, 4, 3)),
        ("Linguagem denotativa é a linguagem normal, com o sentido certo das palavras. Linguagem conotativa é quando a palavra tem um sentido diferente, figurado. A diferença é que uma é real e a outra é figurada. Exemplo: \"A casa é azul\" (denotativa) e \"Ela é fria\" (conotativa).", (3, 3, 3, 3)),
        ("Denotativa é o sentido literal e conotativa é o sentido figurado das palavras. A denotativa é real e a conotativa depende do contexto. Os poemas usam bastante a linguagem conotativa e os jornais a denotativa.", (3, 3, 2, 3)),
        ("A linguagem denotativa é aquela com o sentido do dicionário e a conotativa tem sentido figurado. A diferença é que a conotativa é mais bonita e usada por escritores. Exemplo denotativo: \"Comprei pão na padaria.\" Exemplo conotativo: \"Meu irmão é uma pedra no meu sapato.\"", (3, 2, 3, 3)),
        ("então a denotativa é quando a palavra quer dizer o que ela é mesmo tipo no dicionário e a conotativa é quando quer dizer outra coisa no sentido figurado, a diferença é que uma é literal e outra figurada, exemplo o cachorro latiu é denotativa e aquele cara é um cachorro é conotativa", (3, 3, 3, 2)),
        ("A linguagem conotativa é a que usa figuras de linguagem, como metáfora e comparação. A linguagem denotativa é o contrário da conotativa. Elas são usadas em textos diferentes. Um exemplo de conotativa é uma música romântica.", (2, 2, 2, 3)),
        ("A linguagem denotativa é a que usa o sentido próprio da palavra, o mesmo do dicionário. A conotativa é usada principalmente na literatura. As duas fazem parte da língua portuguesa e todo aluno precisa saber identificar nas provas.", (2, 2, 1, 3)),
        ("Denotação é o sentido real e conotação é o sentido figurado. Eu acho a conotação mais interessante porque deixa o texto mais criativo, e os escritores usam muito para mostrar sentimentos, igual nos livros que a gente lê na escola, que às vezes é difícil de entender por causa disso, e a professora explica.", (3, 2, 1, 2)),
        ("Denotativa e conotativa é a mesma coisa só que com nome diferente, as duas falam do significado da palavra. A conotativa é o significado do dicionário. Exemplo: \"O sol está quente\".", (1, 1, 2, 2)),
        ("A linguagem denotativa é a usada na poesia, com rimas e sentimentos, e a conotativa é a usada nos jornais, com informações. Por exemplo, \"O amor é fogo que arde sem se ver\" é um exemplo de linguagem denotativa.", (1, 1, 1, 3)),
        ("A conotação é quando a pessoa exagera no que está falando, e a denotação é quando ela fala a verdade. Assim, a diferença é que na denotação não tem mentira. Exemplo: \"Já te falei mil vezes\".", (1, 1, 2, 3)),
        ("Sentido do dicionário, denotativa, o literal mesmo, e a outra conotativa que é figurado que muda com o contexto tipo no poema, então a diferença literal e figurado, a casa caiu de verdade é a denotativa e a casa caiu quando a pessoa foi descoberta que é a conotativa que é figurado também.", (3, 3, 3, 1)),
        ("A língua portuguesa tem vários níveis de linguagem, como a formal e a informal, e também a denotativa e a conotativa. A denotativa usa o sentido literal. A conotativa usa sentido figurado. A diferença é que a conotativa é mais usada na fala informal. Exemplos: \"O vidro quebrou\" e \"Meu coração quebrou\". Também existem as figuras de linguagem, como hipérbole e ironia.", (3, 2, 3, 2)),
        ("Denotativa é o normal e conotativa é o figurado. Exemplo: frases da internet.", (2, 2, 2, 2)),
        ("A denotação corresponde ao significado básico e objetivo de uma palavra, enquanto a conotação corresponde aos sentidos que ela ganha em determinado contexto, de forma subjetiva. Por isso a denotação é mais comum em textos informativos e a conotação em textos literários.", (4, 4, 1, 3)),
        ("A linguagem denotativa emprega a palavra em seu sentido literal, objetivo e dicionarizado. A linguagem conotativa emprega a palavra em sentido figurado, subjetivo, que depende do contexto. A diferença está no sentido atribuído à palavra. Exemplo: \"Ele está com a cabeça nas nuvens\".", (4, 3, 2, 3)),
        ("eu nao lembro direito mas acho que denotativa é quando denota alguma coisa e conotativa quando conota, sao parecidas", (1, 1, 1, 1)),
        ("As duas linguagens usam as mesmas palavras, mas com efeitos diferentes. Na denotativa o sentido é objetivo e fica preso ao dicionário, por isso serve para informar sem dar margem a dúvida, como numa bula de remédio. Na conotativa o sentido é figurado e depende do contexto, por isso serve para expressar emoção ou criar impacto, como num anúncio. Exemplo: \"O preço da gasolina subiu\" (denotativa) e \"O preço da gasolina está nas alturas\" (conotativa).", (3, 4, 4, 3)),
    ],
}

# ---------------------------------------------------------------- Matemática
AREAS["matematica"] = {
    "nome": "Matemática",
    "questao": "Explique a diferença entre juros simples e juros compostos e dê um exemplo numérico de cada um.",
    "rubrica": rubrica(
        "Matemática: juros simples e juros compostos",
        "Explique a diferença entre juros simples e juros compostos e dê um exemplo numérico de cada um.",
        ("Conceituação", "Define corretamente juros simples e juros compostos.", [
            "Não define os conceitos ou os define de forma errada (por exemplo, troca um pelo outro).",
            "Define só um dos conceitos corretamente.",
            "Define os dois conceitos corretamente, com imprecisões menores.",
            "Define os dois com precisão (simples: juros sempre sobre o capital inicial; compostos: juros sobre o montante acumulado, juros sobre juros).",
        ]),
        ("Distinção", "Deixa clara a diferença entre os dois regimes.", [
            "Trata os dois como a mesma coisa ou aponta uma diferença errada.",
            "Aponta diferença vaga ou parcialmente correta (por exemplo, \"o composto é mais alto\").",
            "Distingue pela base de cálculo (capital inicial × montante).",
            "Distingue pela base de cálculo e pelo crescimento (linear × exponencial, ou progressão aritmética × geométrica).",
        ]),
        ("Exemplificação", "Apresenta exemplos numéricos pertinentes de cada regime.", [
            "Não apresenta exemplos, ou os exemplos estão errados ou não correspondem aos conceitos.",
            "Exemplo para só um dos regimes, ou exemplos sem cálculo numérico.",
            "Exemplos numéricos para os dois, com erro de cálculo ou sem mostrar o cálculo.",
            "Exemplos numéricos corretos para os dois, com o cálculo mostrado.",
        ]),
    ),
    "respostas": [
        ("Nos juros simples, os juros de cada período são calculados sempre sobre o capital inicial, por isso o valor dos juros é o mesmo todo mês (J = C · i · t). Nos juros compostos, os juros de cada período são calculados sobre o montante do período anterior, ou seja, há juros sobre juros (M = C · (1 + i)^t). Por isso os juros simples crescem de forma linear e os compostos de forma exponencial, rendendo mais com o passar do tempo. Exemplo: R$ 1.000 a 10% ao mês por 2 meses. Simples: juros de R$ 100 por mês, montante de R$ 1.200. Compostos: R$ 1.000 · 1,1 = R$ 1.100 no 1º mês e R$ 1.100 · 1,1 = R$ 1.210 no 2º.", (4, 4, 4, 4)),
        ("Juros simples são calculados só em cima do valor inicial, então todo mês rende a mesma coisa. Juros compostos são calculados em cima do valor acumulado, então tem juros sobre juros. Por isso no composto o dinheiro cresce cada vez mais rápido (exponencial) e no simples cresce sempre igual (linear). Exemplo: R$ 500 a 2% ao mês por 3 meses no simples dá R$ 530. No composto dá um pouco mais, uns R$ 531.", (4, 4, 3, 4)),
        ("No juros simples o juro é sempre calculado sobre o capital que foi aplicado no começo. No juros composto o juro é calculado sobre o montante, que vai aumentando, então é juro sobre juro. A diferença é a base do cálculo. Ex: aplicando 200 reais a 10% ao mês por 2 meses: simples = 200 + 20 + 20 = 240 reais; composto = 200 → 220 → 242 reais.", (4, 3, 4, 3)),
        ("Juros simples são juros que incidem só sobre o valor inicial. Juros compostos incidem sobre o valor inicial mais os juros que já foram somados. A diferença é que no composto os juros são calculados em cima de um valor maior a cada mês. Exemplo: 100 reais a 10% por 2 meses: simples dá 120 e composto dá 121.", (3, 3, 3, 3)),
        ("Juros simples: o juro é calculado sempre sobre o capital inicial. Juros compostos: o juro é calculado sobre o montante acumulado. Assim, a diferença está na base do cálculo dos juros. Os bancos usam juros compostos no cartão de crédito e na poupança.", (3, 3, 2, 3)),
        ("Os juros simples são calculados sobre o capital inicial e os juros compostos sobre o montante. A diferença é que os juros compostos são mais altos. Exemplo: 1.000 reais a 5% ao mês por 2 meses: simples: 1.000 + 50 + 50 = 1.100; compostos: 1.000 · 1,05 · 1,05 = 1.102,50.", (3, 2, 4, 3)),
        ("juros simples é quando o juros é sempre em cima do valor que voce colocou no inicio e o composto é em cima do valor que ja tem juros entao é juros em cima de juros, a diferença é essa, exemplo 300 reais 10% 2 meses simples fica 360 e composto fica 363 porque 300 vai pra 330 e depois 363", (3, 3, 3, 2)),
        ("Juros compostos são aqueles em que o juro de um mês é somado ao capital e passa a render juros também. Juros simples são mais simples de calcular. Os compostos geralmente são usados pelos bancos. Exemplo: em uma dívida de cartão os juros compostos fazem a dívida crescer muito.", (2, 2, 2, 3)),
        ("No regime de juros simples, os juros são calculados sempre sobre o capital inicial. Já os juros compostos são diferentes e rendem mais dinheiro. Por isso é melhor investir a juros compostos e pegar empréstimo a juros simples.", (2, 2, 1, 3)),
        ("Juros simples é sobre o valor inicial e juros composto é sobre o valor com os juros. O composto é melhor pra quem investe e pior pra quem deve, meu pai mesmo fez um empréstimo e a dívida foi crescendo muito por causa dos juros que o banco cobra todo mês e no final pagou quase o dobro.", (3, 2, 2, 2)),
        ("Juros simples e compostos são a mesma coisa, a diferença é só a taxa, o composto tem uma taxa maior. Juros simples é a taxa que o banco cobra por mês. Exemplo: 1000 reais a 2% de juros simples são 20 reais por mês.", (2, 1, 2, 2)),
        ("Nos juros simples, o juro é calculado sobre o montante de cada mês, e nos juros compostos, o juro é calculado sempre sobre o capital inicial. Exemplo de juros compostos: 100 reais a 10% por 3 meses dá 130 reais.", (1, 1, 1, 3)),
        ("Juros simples são juros pequenos, de até 5% ao mês, e juros compostos são juros altos, acima disso. Por isso os juros compostos aparecem mais em financiamentos. Exemplo: um empréstimo de 1.000 reais a 10% ao mês.", (1, 1, 2, 3)),
        ("Valor inicial, simples, sempre nele o juro, já composto, juros vai em cima do que já tem juros, montante, então juros sobre juros diferença é essa, 100 reais 10% 2 meses simples 120 composto 121 porque 110 e depois 121 o simples é 10 e 10.", (3, 3, 3, 1)),
        ("Antes de tudo é importante saber que capital é o dinheiro aplicado, taxa é a porcentagem e tempo é o período. Juros simples: calculados sobre o capital. Juros compostos: sobre o montante. Os compostos são usados na poupança e nos financiamentos, e os simples quase não são usados hoje. Diferença: os compostos dão mais dinheiro. Exemplo: 2.000 a 1% por 2 meses: simples 2.040, compostos 2.040,20.", (3, 2, 3, 2)),
        ("Simples é sobre o capital e composto é juros sobre juros. Composto dá mais. Ex.: poupança.", (2, 2, 2, 2)),
        ("No regime de juros simples, a taxa incide apenas sobre o capital inicial em todos os períodos, de modo que os juros formam uma progressão aritmética e o montante cresce linearmente. No regime de juros compostos, a taxa incide sobre o montante do período anterior, de modo que o montante forma uma progressão geométrica e cresce exponencialmente.", (4, 4, 1, 3)),
        ("Juros simples: J = C · i · t, ou seja, os juros dependem só do capital inicial. Juros compostos: M = C · (1 + i)^t, ou seja, os juros de cada período são incorporados ao capital. A diferença está na forma de calcular os juros. Exemplo: C = 1.000, i = 10% a.m., t = 3 meses → M = 1.000 · 1,1³ = 1.331.", (4, 3, 2, 3)),
        ("juros é quando a gente paga a mais, o simples paga pouco e o composto paga muito, minha tia sempre fala pra nao fazer divida", (1, 1, 1, 1)),
        ("Nos dois regimes o dinheiro cresce, mas de jeitos diferentes. No simples o acréscimo é fixo, porque os juros saem sempre do capital inicial, e o crescimento é linear. No composto o acréscimo aumenta a cada período, porque os juros entram no montante e passam a render também, e o crescimento é exponencial. Exemplo com R$ 1.000 a 10% ao mês: em 3 meses, simples = 1.000 + 3 × 100 = R$ 1.300; composto = 1.000 × 1,1³ = R$ 1.331.", (3, 4, 4, 3)),
    ],
}
