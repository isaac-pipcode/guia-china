# -*- coding: utf-8 -*-
"""Roteiro narrado do dia 01/01: Cidade Proibida e praça Tiananmen, na ordem em que será feito."""

PARADAS = [
 dict(id="00", titulo="Abertura", dur="1:10", texto=(
  "Bom dia. É primeiro de janeiro de dois mil e vinte e sete, e vocês estão entrando pela porta do norte, o 午门, Wumen, "
  "o Portão da Meridiana. Esta é a entrada única da Cidade Proibida, e o passeio todo vai ser para o norte, sem volta. "
  "São dezoito faixas curtas: uma para cada parada. Ouçam no ritmo de vocês, parem quando quiserem, e apertem o play na próxima "
  "quando chegarem ao ponto. O caminho: os três grandes salões, o 乾清宫, a sala dos relógios, o muro dos nove dragões, a galeria dos "
  "tesouros, o jardim imperial, e a saída pelo 神武门, Shenwumen. Depois do almoço, às três da tarde, a praça 天安门 e a descida da "
  "bandeira, às dezesseis e cinquenta e nove. Dois avisos práticos: o passaporte é o ingresso de vocês; e o chão de pedra está gelado, "
  "então andem devagar nos degraus. Vamos começar.")),
 dict(id="01", titulo="午门 (Wumen)", dur="1:20", texto=(
  "Vocês estão diante do 午门, Wumen. Esta porta foi construída em mil quatrocentos e vinte, no mesmo ano em que a cidade foi terminada, "
  "e tem a forma de um U: ao centro, o corpo da porta, com três passagens; dos lados, duas alas compridas que sobem para o norte, as "
  "alas chamadas de 雁翅楼, os pavilhões das asas de ganso. Vistas de cima, as cinco torres parecem um pássaro abrindo as asas. "
  "Aqui se celebravam as vitórias militares e se apresentavam os prisioneiros ao trono; e, do lado de fora, era onde se aplicavam as "
  "varas nos funcionários que o imperador mandava punir. Passem a catraca com o passaporte e olhem para cima: cinco torres coroam a "
  "porta, três no corpo central e duas nas alas. Do outro lado há uma "
  "ponte de mármore branco, a 金水河, o rio do ouro, com cinco pontes: a do meio era só do imperador.")),
 dict(id="02", titulo="太和门 (Taihemen)", dur="1:10", texto=(
  "Vocês passaram a ponte e estão no 太和门, Taihemen, o Portão da Harmonia Suprema. Repare nos dois leões de bronze à frente: "
  "o da direita, com a pata sobre uma bola, é o macho; o da esquerda, com a pata num filhote, é a fêmea. Os leões guardam a passagem "
  "e, em tempos, marcavam a hierarquia de quem podia entrar por qual porta. Este portão foi destruído por um incêndio em mil oitocentos "
  "e oitenta e nove e reconstruído no ano seguinte; a estrutura é a mesma. Daqui se vê, ao fundo, o terraço de mármore dos três "
  "grandes salões, subindo em três níveis — é o 丹陛, o pavimento imperial. Antes de subir, levantem os olhos: a linha do telhado "
  "dourado de 太和殿 contra o céu seco de janeiro é o cartão-postal do lugar. Subam devagar, e não pare no meio da escada: o fluxo "
  "de hoje é grande.")),
 dict(id="03", titulo="太和殿 (Taihedian)", dur="1:30", texto=(
  "O 太和殿, Taihedian, a Sala da Harmonia Suprema. Os números: sessenta e quatro metros de largura por trinta e sete de profundidade, "
  "vinte e seis metros e noventa de altura, e trinta e cinco metros no total, contando o terraço de mármore de oito metros. Setenta e "
  "dois pilares sustentam o teto; seis deles são dragões dourados. É a maior construção de madeira da China, e o atual edifício é o "
  "quinto: o primeiro era de mil quatrocentos e vinte, e este, o que vocês estão vendo, foi erguido em mil seiscentos e noventa e sete, "
  "depois do quinto incêndio. Olhem para a beira do telhado: há dez animalzinhos alinhados no canto. Nenhum outro prédio da China tem "
  "dez; é o privilégio máximo, um deles é o 行什, Xingshi, uma criatura com cara de macaco e asas. Lá dentro, no centro, o trono do "
  "dragão sob um dossel redondo, e o piso de tijolos cinzentos que os manuais chamam de tijolo de ouro: é o 金砖, Jīnzhuān, um tijolo "
  "liso e escuro, que ressoa. Aqui tomavam posse os imperadores, e aqui vinham os banquetes de ano novo dos vassalos.")),
 dict(id="04", titulo="中和殿 (Zhonghedian)", dur="0:55", texto=(
  "Atrás do 太和殿, este é o 中和殿, Zhonghedian, a Sala da Harmonia Central. É a menor das três, quadrada, com vinte e um metros "
  "de lado e teto em forma de pirâmide. O imperador parava aqui antes de cada cerimônia: vestia o manto, descansava alguns minutos, "
  "e recebia os relatórios. Também era aqui que se lia o 玉牒, o registro dos príncipes da casa imperial, e que se examinavam os "
  "instrumentos de medida, o 嘉量 e o 日晷, que vocês viram na esplanada: a régua padrão e o relógio de sol. Passe rápido, mas "
  "olhe para cima: o piso é polido como espelho, e o nome, harmonia central, é a ideia de que o imperador é o eixo em torno do qual "
  "tudo se equilibra.")),
 dict(id="05", titulo="保和殿 (Baohedian)", dur="1:15", texto=(
  "O 保和殿, Baohedian, a Sala da Harmonia Preservada. Fecha o conjunto dos três salões. Nos tempos Ming, aqui se faziam os "
  "banquetes; nos Qing, virou a sala dos exames: durante três dias, milhares de candidatos disputavam, neste pátio e sob estas "
  "janelas, as vagas de alto funcionário. A prova terminava e o imperador dava a lista. Mas o que vocês devem olhar agora está "
  "quase encostado no muro, atrás de vocês: a 云龙石雕, a pedra dos dragões e nuvens, rampa de mármore de dezesseis metros e meio "
  "por três, com mais de duzentas toneladas. Ela veio inteira, num trenó de madeira e gelo, puxada por milhares de homens, e é a "
  "maior pedra esculpida de um só bloco do palácio. O caminho de vocês continua pelo 乾清门, o portão da purificação celeste, "
  "que fica ao norte: passem pela direita.")),
 dict(id="06", titulo="乾清宫 (Qianqinggong)", dur="1:25", texto=(
  "Este é o 乾清宫, Qianqinggong, o Palácio da Pureza Celeste, onde o imperador morava e despachava. O teto é o mais alto do "
  "conjunto interno, e a placa acima do trono diz 正大光明, 'seja justo e transparente'. Foi atrás dessa placa que, a partir de "
  "mil setecentos e vinte e dois, os imperadores Qing esconderam o nome do sucessor: escrito em duas cópias, uma guardada por "
  "eles, outra atrás da placa. Só depois da morte do imperador o trono era aberto, e os dois papéis comparados. Foi a solução de "
  "Yongzheng para nunca mais haver guerra entre irmãos. Reinou aqui, do século quinze ao século dezoito, a maior parte dos "
  "imperadores Ming; os Qing preferiram trabalhar no 养心殿, um palácio menor a oeste. As alas laterais que vocês veem em volta "
  "eram os apartamentos das imperatrizes e concubinas. Não é sala de museu, é quarto de família: se apressem, o resto do "
  "itinerário hoje é grande.")),
 dict(id="07", titulo="交泰殿 (Jiaotaidian) e 坤宁宫 (Kunninggong)", dur="1:05", texto=(
  "Depois do 乾清宫 vêm dois salões pequenos, na mesma linha. O primeiro, 交泰殿, Jiaotaidian, a Sala da União, guardava os vinte e "
  "cinco selos do império, e tem dois relógios enormes: uma clepsidra de bronze e um relógio mecânico de mil setecentos e noventa e "
  "oito. O segundo, 坤宁宫, Kunninggong, Palácio da Tranquilidade Terrena: foi o quarto nupcial dos Ming, e os Qing o reformaram à "
  "moda manchu, com a alcova de casamento e um forno para o sacrifício. As imperatrizes Qing dormiam aqui na noite de núpcias, e "
  "depois se mudavam. Saída para o norte, pelo 御花园; se quiserem o 钟表馆, sigam primeiro para leste: é só o que vem agora.")),
 dict(id="08", titulo="钟表馆 (Zhongbiaoguan)", dur="1:20", texto=(
  "Vocês estão na Sala dos Relógios, 钟表馆, Zhongbiaoguan. Aviso: ela mudou de lugar em dois mil e dezenove e hoje ocupa as casas "
  "ao sul do 奉先门, Fengxianmen, o portão da sala dos ancestrais; o 奉先殿 propriamente dita voltou a ser exibida vazia, como era. "
  "São oitenta e dois relógios, vinte e um feitos na China, sessenta e um na Europa. O que impressiona é a automação: relógios de "
  "mil e setecentos e cinquenta com figuras que escrevem caligrafia chinesa a pincel, ou que tocam flauta, ou puxam um carro com "
  "elefantes. O 铜镀金写字人钟, o relógio do escrevente de bronze dourado, é o mais famoso: um autômato sentado redige, sozinho, um "
  "poema de ano novo em caracteres de tamanho grosso. A oficina imperial e as casas de Cantão competiam com Londres por essas "
  "maravilhas mecânicas. Pare alguns minutos diante dos vidros: o mecanismo gira, as figuras andam.")),
 dict(id="09", titulo="东六宫 (Dong Liugong)", dur="0:50", texto=(
  "Agora, a caminho do canto nordeste, vocês atravessam os 东六宫, Dong Liugong, os Seis Palácios do Leste: seis pátios iguais, "
  "um ao lado do outro, onde moravam as imperatrizes e concubinas. O 景仁宫, Jingren Gong, é o primeiro; o 延禧宫, Yanxi Gong, "
  "famoso por um pavilhão de vidro que nunca ficou pronto, está fechado desde o fim de dois mil e vinte e seis, para obras. Entre "
  "um pátio e outro, reparem nas árvores e nas janelas de papel: são os quartos domésticos da corte, sem cerimônia e sem luxo. "
  "Saídas por trás levam ao 九龙壁, adiante.")),
 dict(id="10", titulo="九龙壁 (Jiulongbi)", dur="1:05", texto=(
  "Aqui está o 九龙壁, Jiulongbi, o Muro dos Nove Dragões. Foi feito em mil setecentos e setenta e dois, quando Qianlong "
  "reformou este canto do palácio como sua aposentadoria — é um muro de proteção, o 影壁, Yingbi, que fecha a entrada do complexo "
  "宁寿宫, Ningshougong. Mede vinte e nove metros e quatrocentos de comprimento, três metros e meio de altura, e é feito de "
  "duzentas e setenta peças de cerâmica vidrada, cada dragão montado nuvem por nuvem. Agora um segredo: procurem, contando do "
  "leste, o terceiro dragão branco. A barriga dele é de madeira, não de cerâmica — o boato diz que a peça quebrou na fornada e o "
  "artesão a substituiu às pressas, escondida sob tinta branca. O muro faz trio com os de Datong e de Beihai, os três mais famosos da China; vocês vão ver o de Datong numa semana.")),
 dict(id="11", titulo="珍宝馆 (Zhenbaoguan) e 宁寿宫 (Ningshougong)", dur="1:35", texto=(
  "Vocês entraram na Galeria dos Tesouros, 珍宝馆, Zhenbaoguan, que ocupa o complexo 宁寿宫, Ningshougong, a aposentadoria que "
  "Qianlong construiu para si entre mil setecentos e setenta e dois e setenta e sete. É uma Cidade Proibida em miniatura: 皇极殿, "
  "o Salão da Supremacia Imperial, imita o 太和殿; o 乐寿堂, Leshoutang, é o antigo dormitório. E é aqui, no 乐寿堂, que está a "
  "peça mais impossível do lugar: a 大禹治水图玉山, Zài Yǔ Zhì Shuǐ Tú Yùshān, a montanha de jade com a lenda do Grande Yu "
  "controlando as águas. Dois metros e vinte e quatro de altura, cinco toneladas, todas de um único bloco de jade extraído em "
  "Xinjiang, a três mil quilômetros daqui, e esculpida em Yangzhou entre mil setecentos e oitenta e um e oitenta e sete. Foram "
  "seis anos de trabalho, com centenas de trabalhadores. Olhem também o 畅音阁, Changyinge, o teatro de três andares de cujas "
  "trapas se suspendiam os atores; e, na saída, o 珍妃井, o poço onde teriam empurrado a preferida do imperador em mil novecentos. "
  "Calma: aqui não se corre.")),
 dict(id="12", titulo="御花园 (Yuhuayuan)", dur="1:05", texto=(
  "Vocês saíram para o 御花园, Yuhuayuan, o Jardim Imperial: doze mil metros quadrados entre os aposentos e o portão norte. É o "
  "último respiro antes da saída e foi feito para um homem só. O pavilhão 钦安殿, no eixo, guarda o templo taoísta dos imperadores "
  "Ming, e atrás dele a colina artificial 堆秀山, 'a montanha que mostra a beleza', com uma gruta e uma torre de vigilância. Mas "
  "o que todos param para ver é o casal de ciprestes entrelaçados, o 连理柏, que se acredita datar da dinastia Ming e simboliza o "
  "amor eterno entre duas árvores. A pedra do chão é o 花街铺石: seixos coloridos formados em desenhos de cavalos, dragões e "
  "pavões. Cuidado com o gelo nas bordas.")),
 dict(id="13", titulo="神武门 (Shenwumen)", dur="1:00", texto=(
  "Aqui é o 神武门, Shenwumen, o Portão da Divina Pujança: a saída do palácio para o norte. Em mil novecentos e vinte e cinco, no "
  "dia dez de outubro, foi aqui que se abriu o 故宫博物院, o Museu do Palácio, depois que o último imperador, Puyi, deixou estas "
  "salas em dois mil e vinte e quatro. O museu tem cerca de um milhão de objetos no acervo, dos selos de jade aos relógios que "
  "vocês acabaram de ver. Olhem para trás antes de sair: o nome 神武 significa 'espírito do norte', e o portão fecha a linha do "
  "eixo. Vocês agora vão a pé até o 地安门, Di'anmen, para almoçar: é o quarteirão do 河沿肉饼... — não. O almoço é no 姚记炒肝, "
  "Yaoji Chaogan, na 鼓楼东大街. Vamos.")),
 dict(id="14", titulo="地安门 (Di'anmen) — almoço", dur="0:50", texto=(
  "Em sete minutos a pé vocês chegam ao 地安门, Di'anmen. Este nome era de um portão da cidade imperial que foi demolido em mil "
  "novecentos e cinquenta e quatro; hoje é o nome do bairro, entre o palácio e o 鼓楼, o Tambor. O almoço é no 姚记炒肝, Yaoji "
  "Chaogan: 炒肝, chaogan, literalmente 'fígado frito', é uma tigela de fígado e intestino de porco em caldo espesso com amido, "
  "comido com 包子, pãozinho no vapor. É comida de trabalhador, custa uns trinta e cinco yuan, e não tem nenhuma cerimônia. "
  "Depois de comer, desçam a pé até a estação 什刹海, Shichahai, e peguem a linha oito: cinco paradas até 前门, Qianmen. Mais "
  "tarde, voltamos ao áudio para a praça.")),
 dict(id="15", titulo="前门 (Qianmen) e a praça", dur="1:20", texto=(
  "Vocês chegaram ao 前门, Qianmen, o portão da frente, também chamado 正阳门. Aqui foi o portão sul do muro interno; hoje é o "
  "acesso à praça. A praça 天安门, Tiananmen, mede oitocentos e oitenta metros de norte a sul e quinhentos de leste a oeste — "
  "quarenta e quatro hectares, o tamanho de sessenta campos de futebol. É o centro do país desde primeiro de outubro de mil "
  "novecentos e quarenta e nove, quando aqui se realizou a fundação da República Popular. À frente, no eixo, o mastro da bandeira: "
  "trinta e dois metros e seis totais, erguido no lugar do primeiro, feito de tubos de água em mil novecentos e quarenta e nove. "
  "À direita, oeste, o 人民大会堂: construído em dez meses, em mil novecentos e cinquenta e nove, com o auditório de dez mil "
  "lugares; à esquerda, leste, o 国家博物馆, com mais de um milhão e quatrocentos mil objetos. Hoje é dia de festa: a praça estará "
  "cheia. Andem com o passaporte à mão.")),
 dict(id="16", titulo="人民英雄纪念碑 (Monumento aos Heróis do Povo)", dur="1:05", texto=(
  "No meio da praça, este obelisco é o 人民英雄纪念碑, Renmin Yingxiong Jinianbei, o Monumento aos Heróis do Povo. Trinta e sete "
  "metros e noventa e quatro de altura, dezessete mil blocos de granito e mármore branco, desenhado por Liang Sicheng e Lin Huiyin "
  "e construído entre mil novecentos e cinquenta e dois e cinquenta e oito. A inscrição em dourado, da mão de Mao Tsé-tung, diz: "
  "'Heróis do povo, imortais'. Na base, dez relevos de mármore contam a história do século dezenove e vinte: a destruição do ópio "
  "em 1839, o levante de Taiping, a revolta dos Boxers, o movimento de 1919, a Longa Marcha. Nas laterais, as chamas eternas. "
  "Olhem os relevos de baixo para cima: é o melhor museu de escultura ao ar livre da cidade, e é grátis.")),
 dict(id="17", titulo="A descida da bandeira, 16:59", dur="1:10", texto=(
  "Agora a parte que vocês vieram ver às dezesseis e cinquenta e nove: a 降旗, Jiangqi, a descida da bandeira. Hoje o sol se põe "
  "às dezesseis e cinquenta e nove, e a cerimônia é sempre no minuto exato do pôr do sol. A guarda imperial sai do 天安门, o "
  "portão dourado ao norte, em coluna: a bandeira é levada por um oficial, os soldados fazem o percurso até o mastro, em passo "
  "cadenciado, e a bandeira desce devagar, dobrada em três conforme o protocolo: primeiro o canto, depois as dobras, e o pavilhão "
  "é entregue ao comandante. Ficam dois minutos em silêncio, e o public para de falar. Não tentem filmar por cima das cabeças: a "
  "área é estreita e há uma linha de isolamento. Estejam na frente desde as dezesseis e quarenta. Depois, a praça esvazia rápido: "
  "sigam para a 前门大街, Qianmen Dajie, para jantar. Fim do passeio. Bom ano novo.")),
]
