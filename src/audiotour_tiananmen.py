# -*- coding: utf-8 -*-
"""Áudio tour 3 — Praça Tiananmen (天安门广场), visita de 01/01 à tarde."""

SLUG = {"00": "abertura", "01": "zhengyangmen", "02": "jiniantang", "03": "jinianbei",
        "04": "guobo", "05": "dahuitang", "06": "qigan", "07": "huabiao", "08": "chenglou",
        "09": "changan", "10": "jiangqi"}

PARADAS = [
 dict(id="00", slug="abertura", titulo="Abertura — 天安门广场 (Tiananmen Guangchang)", dur="1:10", texto=(
  "Boa tarde. É primeiro de janeiro de dois mil e vinte e sete, e vocês acabaram de entrar na praça 天安门广场, Tiananmen "
  "Guangchang, pelo portão de acesso sul, o número sete. A praça mede oitocentos e oitenta metros de norte a sul e "
  "quinhentos de leste a oeste — quarenta e quatro hectares. É o centro simbólico do país e o quilômetro zero do eixo de "
  "Pequim. São onze faixas: o portão do sul, o memorial de Mao, o monumento, o museu, o grande salão, o mastro, as colunas "
  "de mármore, a torre do portão, a avenida e, para fechar, a descida da bandeira às dezesseis e cinquenta e nove. "
  "Andem devagar: aqui só existe o que os olhos alcançam, e a escala é a mensagem.")),
 dict(id="01", slug="zhengyangmen", titulo="正阳门 (Zhengyangmen) — o portão da frente", dur="1:05", texto=(
  "Olhando para o sul, atrás de vocês: aquela torre é o 正阳门, Zhengyangmen, o Portão da Luz do Meio-dia, que todos "
  "chamam de 前门, Qianmen, 'o portão da frente'. É de mil quatrocentos e dezenove, o antigo portão sul do muro interno da "
  "cidade, e a maior das nove portas do muro de Pequim. A torre da frente, a que tem as flechas, o 箭楼, Jianlou, foi "
  "acrescentada em mil quatrocentos e trinta e nove. No morro 景山, ontem, vocês viram o mesmo ponto: essa linha reta entre o "
  "tambor, o palácio, a praça e este portão é o eixo. Hoje, a rua atrás do portão, a 前门大街, Qianmen Dajie, é a rua "
  "restaurada de lojas e restaurantes onde vocês vão jantar.")),
 dict(id="02", slug="jiniantang", titulo="毛主席纪念堂 (Mao Zhuxi Jiniantang)", dur="1:10", texto=(
  "O prédio baixo e quadrado no centro da praça, com colunas de granito, é o 毛主席纪念堂, Mao Zhuxi Jiniantang, o Salão do "
  "Presidente Mao. Construído em dez meses, entre novembro de mil novecentos e setenta e seis e agosto do ano seguinte, "
  "aberto no primeiro aniversário da morte de Mao: trinta e três mil oitocentos e sessenta e sete metros quadrados, "
  "quarenta e quatro colunas e uma esplanada. No interior, o corpo embalsamado de Mao Tsé-tung, num salão de cristal. "
  "A entrada é gratuita, mas só de manhã, e as filas começam antes do amanhecer. A praça à sua frente é o eixo: o "
  "memorial é o último ponto do caminho cerimonial, no lado sul.")),
 dict(id="03", slug="jinianbei", titulo="人民英雄纪念碑 (Renmin Yingxiong Jinianbei)", dur="1:20", texto=(
  "O obelisco de granito claro no centro é o 人民英雄纪念碑, Renmin Yingxiong Jinianbei, o Monumento aos Heróis do Povo. "
  "Trinta e sete metros e noventa e quatro de altura, uma base de sessenta e um por cinquenta metros, dezessete mil "
  "blocos de pedra, desenhado por Liang Sicheng e Lin Huiyin, mulher dele e arquiteta, e terminado em mil novecentos e "
  "cinquenta e oito. Na face norte, em dourado, está escrito 人民英雄永垂不朽: 'os heróis do povo são imortais', na caligrafia "
  "de Mao. Na base, dez relevos contam a história: a destruição do ópio em mil oitocentos e trinta e nove, a revolta "
  "de Taiping, a dos Boxers, o movimento de quatro de maio, a Longa Marcha. É a melhor escultura ao ar livre da China "
  "moderna, feita com a pedra de Qingdao, mais clara que o granito do chão. Rodem a base uma vez, em silêncio.")),
 dict(id="04", slug="guobo", titulo="国家博物馆 (Guojia Bowuguan)", dur="1:05", texto=(
  "Do lado leste, o edifício comprido com uma fachada de colunas é o 国家博物馆, Guojia Bowuguan, o Museu Nacional. Ele "
  "nasceu em dois mil e três da fusão do Museu de História da China com o Museu da Revolução Chinesa; o prédio atual, "
  "inaugurado em dois mil e onze, tem cento e oitenta e oito mil metros quadrados, quarenta e oito salas, e é a maior "
  "construção de um único edifício de museu do mundo. O acervo passa de um milhão e quatrocentos mil objetos: bronzes "
  "rituais, jades, a coleção de moedas, os barcos, os documentos da fundação da República Popular. Se vocês tiverem uma "
  "hora livre em Pequim, é o museu que mais rende — e é grátis. Hoje, com a fila da praça, ficamos só na fachada.")),
 dict(id="05", slug="dahuitang", titulo="人民大会堂 (Renmin Dahuitang)", dur="1:05", texto=(
  "Do lado oeste, o bloco com o grande pórtico e a bandeira é o 人民大会堂, Renmin Dahuitang, o Grande Salão do Povo. Foi "
  "construído em dez meses, entre setembro de mil novecentos e cinquenta e oito e setembro do ano seguinte, um dos dez "
  "grandes edifícios do décimo aniversário da República; tem cento e setenta e um mil e oitocentos metros quadrados e "
  "o auditório principal, o 万人大会堂, com dez mil lugares. Aqui se reúne, todo mês de março, o Congresso Nacional do "
  "Povo, e aqui o primeiro-ministro recebe a imprensa. As salas de províncias e a fachada de doze colunas de mármore "
  "branco foram feitas de propósito para caber a escala da praça. Se quiserem, há visitas guiadas, mas só com reserva e "
  "documento.")),
 dict(id="06", slug="qigan", titulo="旗杆 (Qigan) — o mastro da bandeira", dur="1:10", texto=(
  "Este é o 旗杆, Qigan, o mastro da bandeira, no norte da praça, a trinta metros do portão. Setenta e dois metros e seis "
  "de comprimento, de aço, erguido em mil novecentos e noventa e um — antes dele, o primeiro mastro, o de dezenove de "
  "setembro de mil novecentos e quarenta e nove, era de quatro tubos de água soldados, com vinte e dois metros e meio. "
  "A guarda sai do 天安门 todas as manhãs e hasteia a bandeira, e todas as tardes a desce. Aqui, o número e a data "
  "importam: a cerimônia hoje é às dezesseis e cinquenta e nove, no instante do pôr do sol. Peguem lugar perto deste "
  "ponto de trinta minutos antes; porque logo vão cercar.")),
 dict(id="07", slug="huabiao", titulo="华表 (Huabiao) e 金水桥 (Jinshuiqiao)", dur="1:00", texto=(
  "Diante do portão, um par de colunas de mármore branco, esculpidas com dragões e nuvens, com uma criatura sentada no "
  "topo: são os 华表, Huabiao, colunas ornamentais que já existiam nos palácios desde a Dinastia Han. A criatura é o 望天吼, "
  "'aquele que olha o céu', e dizem que serve para avisar o imperador quando ele se desvia do bom governo. A seguir, as "
  "cinco pontes de mármore, 金水桥, Jinshuiqiao, sobre o rio artificial 金水河, o Rio da Água Dourada: a do meio era "
  "exclusiva do imperador; a dos lados, dos altos funcionários; as outras duas, do povo. Repare nos leões de pedra na "
  "base da ponte central.")),
 dict(id="08", slug="chenglou", titulo="天安门城楼 (Tiananmen Chenglou)", dur="1:20", texto=(
  "Agora olhem para cima: o 天安门城楼, Tiananmen Chenglou, a torre do Portão da Paz Celestial. Começada em mil "
  "quatrocentos e dezessete, terminada em mil quatrocentos e vinte pelo arquiteto 蒯祥, Kuai Xiang, chamava-se 承天门, "
  "'o portão que recebe o céu'; em mil seiscentos e cinquenta e um recebeu o nome atual. O conjunto tem trinta e quatro "
  "metros e setenta de altura, a base é de tijolo vermelho com cinco arcos, o do meio só do imperador; a torre em cima é "
  "de nove vãos de frente e cinco de fundo, o 九五, e é coberta de telhas de cerâmica amarela. A torre que vocês veem hoje não é a original: em mil novecentos e sessenta e nove a estrutura de madeira estava condenada, e "
  "ela foi desmontada e reconstruída em segredo, em quase um ano, e a nova ficou oitenta e três centímetros mais alta. "
  "Na fachada, o retrato de Mao Tsé-tung; nos lados, as duas inscrições: 'viva a República Popular da China' e 'viva a "
  "grande unidade dos povos do mundo'.")),
 dict(id="09", slug="changan", titulo="长安街 (Chang'an Jie) — a avenida", dur="0:55", texto=(
  "A faixa de asfalto atrás de vocês, com carros passando, é a 长安街, Chang'an Jie, a Avenida da Paz Perpétua, que corta "
  "a cidade de leste a oeste. É a rua que cruza o eixo exatamente aqui, e o cruzamento faz o símbolo da cidade: a linha "
  "do poder, norte-sul, contra a linha do comércio e do movimento. Do outro lado da avenida está o 故宫, a Cidade "
  "Proibida; à esquerda fica a 王府井, Wangfujing, a rua comercial onde vocês compraram os casacos; à direita, o 西单, Xidan. "
  "À noite, a avenida é iluminada e o trânsito não para.")),
 dict(id="10", slug="jiangqi", titulo="降旗 (Jiangqi) — a descida da bandeira", dur="1:25", texto=(
  "Dezesseis e cinquenta e nove: 降旗, Jiangqi. A guarda sai do 天安门 em formação, com passo cadenciado, atravessa a "
  "avenida e chega ao mastro; a bandeira desce devagar, é dobrada em três e entregue. Tudo dura uns cinco minutos, e há "
  "um silêncio estranho numa praça de quarenta e quatro hectares. O protocolo é antigo: desde mil novecentos e quarenta e "
  "nove, a bandeira é hasteada ao amanhecer e baixada ao pôr do sol — hoje às dezesseis e cinquenta e nove, em ponto, "
  "seja qual for o dia. Não empurrem, não tentem passar o cordão. Depois de baixada, a praça começa a esvaziar. Sigam "
  "para o sul, para a 前门大街, Qianmen Dajie: jantar. Foi um bom primeiro de janeiro.")),
]
