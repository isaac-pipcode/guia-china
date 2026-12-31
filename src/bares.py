# -*- coding: utf-8 -*-
"""Seção 'Bares e festas' — opções da virada de 31/12 e bares/livehouses."""

CARDS = [
 dict(
  nome="Distrito de Arte 798", zh="798艺术区", tipo="Festival em galpões industriais",
  end="朝阳区酒仙桥路4号 (Rua Jiuxianqiao 4, Chaoyang)", metro="linha 14, 将台 (Jiangtai) + 10 min a pé — ou Didi de 20 min do hotel",
  preco="entrada livre; shows ¥118–188", ingresso="每笔订单限购1张 — um ingresso por conta (cada um compra o seu)",
  texto="Três palcos dentro de galpões — indie, eletrônico e até “khoomei eletrônico” — com três contagens regressivas simultâneas à meia-noite, bares e cafés espalhados pelo distrito. É a opção que mais parece festa de rua com gente jovem. Tem também um show gratuito com reserva: 功夫跨年演唱会, 22:00–00:15, na 动力广场."),
 dict(
  nome="Complexo Huaxi LIVE Wukesong", zh="华熙LIVE·五棵松", tipo="Palco externo + bares",
  end="海淀区复兴路69号 (Rua Fuxing 69, Haidian)", metro="linha 1, 五棵松 (Wukesong) — metrô com serviço estendido até 1:00 hoje",
  preco="área comum grátis", ingresso="sem ingresso para a área externa",
  texto="Palco ao ar livre com contagem à meia-noite, luzes e uma área de bares e livehouses no mesmo quarteirão. Fácil de ir e de voltar de metrô."),
 dict(
  nome="OMNI SPACE do Tiantqiao", zh="疆进酒·OMNI SPACE", tipo="Casa de shows (rock e indie)",
  end="西城区天桥南大街9号, 天桥艺术中心 下沉广场 B103 (Centro de Arte do Tiantqiao)", metro="linha 8, 天桥 (Tianqiao)",
  preco="¥128–480", ingresso="大麦 ou 秀动",
  texto="Duas horas de show com contagem regressiva; salão de 500–800 pessoas, dois andares."),
 dict(
  nome="MAO Livehouse (Donglang)", zh="MAO Livehouse 东郎店", tipo="Casa de shows (indie)",
  end="朝阳区 东郎电影创意园 (Parque Donglang)", metro="Didi de 20 min",
  preco="¥128–580", ingresso="大麦 ou 秀动",
  texto="A casa clássica do indie chinês, hoje com o réveillon “美好的时光”."),
 dict(
  nome="Yue Space", zh="乐空间", tipo="Casa de shows pequena",
  end="东城区 北新桥 板桥南巷 人美大厦 B1 (Banqiao Nanxiang, Beixinqiao)", metro="linha 5, 北新桥 (Beixinqiao) — 1,5 km do Tambor",
  preco="entrada barata, ingresso nominal", ingresso="nombre real — passaporte na compra (大麦/秀动)",
  texto="Covers ao vivo: sessão às 19:30 (60 min) e sessão de virada com contagem (~60 min)."),
 dict(
  nome="Blue Note Beijing", zh="蓝调北京", tipo="Jazz e soul, sentado",
  end="东城区 前门东大街23号, B1 (Rua Qianmen Dongdajie 23)", metro="linha 2/8, 前门 (Qianmen) — 5 min do jantar",
  preco="¥280 (20:00) · ¥320 (23:00)", ingresso="大麦, 秀动, 猫眼",
  texto="A cantora 王霓娜 (Nina Wang) com banda: jazz, folk e musical, duas sessões por noite."),
 dict(
  nome="Bares do Tambor", zh="鼓楼", tipo="Bar-hopping na rua, sem ingresso",
  end="东城区 鼓楼东大街, 宝钞胡同, 方家胡同 (Gulou Dongdajie, Baochao, Fangjia)", metro="linha 2, 鼓楼大街 (Gulou Dajie) — ou Didi de 10 min do hotel",
  preco="drinks ¥30–60", ingresso="sem ingresso, sem fila",
  texto="Bares pequenos um ao lado do outro, público jovem e local. Não há programação oficial nem contagem organizada — é a opção mais espontânea, e combina com o Yue Space (1,5 km). O Lago do Tambor (什刹海, Shichahai), a 10 min a pé, é mais turístico e mais caro."),
 dict(
  nome="Parque de Diversões Shijingshan", zh="石景山游乐园", tipo="Parque temático com contagem",
  end="石景山区 石景山路25号 (Rua Shijingshan 25)", metro="linha 1, 八角游乐园 (Bajiao Amusement Park)",
  preco="¥139 (14:00–24:00); casal ¥229", ingresso="微信 北京石景山游乐园",
  texto="Roda-gigante com contagem, luzes no castelo, show de ferro incandescente (铁花), desfile e chuva de neve artificial."),
]

OUTROS = [
 ("Sanlitun", "三里屯", "Bares e clubes em rua; linha 10, 团结湖 (Tuanjiehu). O bairro mais jovem fora da virada."),
 ("Houhai", "后海", "Bares à beira do lago ao norte do Tambor; mais turístico, mais caro."),
 ("CRAVE · AURORA森", "CRAVE · Aurora Sen", "Clubes de techno em Chaoyang; programação de hoje só sai no local."),
]


def html_bares():
    cards = []
    for c in CARDS:
        cards.append(f"""<article class="aula bar">
  <h3>{c['nome']} <span class="zh">{c['zh']}</span></h3>
  <p class="aulasub">{c['tipo']}</p>
  <p class="aulaintro">{c['texto']}</p>
  <p class="bmeta"><b>Onde:</b> {c['end']}</p>
  <p class="bmeta"><b>Como ir:</b> {c['metro']}</p>
  <p class="bmeta"><b>Quanto:</b> {c['preco']} · <b>Ingresso:</b> {c['ingresso']}</p>
</article>""")
    outros = "".join(
        f'<li><b>{pt} <span class="zh">{zh}</span></b> — {txt}</li>' for pt, zh, txt in OUTROS)
    return """
<section role="tabpanel" id="tab-bares">
  <h2>Bares e festas<span class="sub">A virada de 31/12 sem o concerto, e onde beber nas outras noites.</span></h2>
  <p class="fine">O concerto no NCPA saiu do roteiro. O que está abaixo foi checado em 31/12:
  horários e preços anunciados, endereços em chinês para colar no Didi. Ingressos no 大麦 (Damai) ou 秀动 (ShowStart);
  os dois pedem telefone chinês — o hotel consegue comprar.</p>
  <div id="bares">""" + "".join(cards) + """</div>
  <h3 class="sep2">Fora da virada</h3>
  <ul class="list">""" + outros + """</ul>
</section>"""
