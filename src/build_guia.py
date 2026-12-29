#!/usr/bin/env python3
"""Gera o guia HTML da viagem: mapa real, abas, sanfona por cidade."""
import base64
import io
import json
import os

from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # raiz do repo
IMG = os.path.join(BASE, "img")
DATA = os.path.join(BASE, "data")
HOTEIS_CIDADES = os.path.join(DATA, "hoteis_cidades.json")


def b64(nome, largura=900, qualidade=70):
    im = Image.open(os.path.join(IMG, nome)).convert("RGB")
    if im.width > largura:
        im = im.resize((largura, int(im.height * largura / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=qualidade, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def gmaps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + q.replace(" ", "+")


CIDADES = [
    dict(id="pequim", nome="Pequim", emoji="🏯", noites=7, datas="30/12 – 06/01 e 25 – 26/01",
         lat=39.9042, lon=116.4074, img="pequim.jpg",
         cap="Cidade Proibida vista do Parque Jingshan",
         resumo="Sete noites no centro do poder: o império na Cidade Proibida e no Templo do Céu, o século XX no "
                "Museu Nacional e na praça, e a cidade de um andar nos hutongs. É aqui que o feriado de Ano Novo "
                "fica resolvido, sem mala e sem trem.",
         atracoes=[
             ("Cidade Proibida", "3-4 h", "¥40 (inverno)",
              "Ter–dom, 8:30–16:30 · fecha às segundas · sem bilheteria no local: ingresso 7 dias antes às 20:00 de Pequim", "forbidden city"),
             ("Grande Muralha (Mutianyu)", "dia inteiro", "¥40 + teleférico ¥140 (+ Mubus ¥80)",
              "Inverno 8:00–17:30 · ônibus do Dongzhimen C (Mubus) · 1h30 do centro", "Mutianyu Great Wall"),
             ("Templo do Céu", "2 h", "¥10 parque / ¥28 combinado (inverno)",
              "Parque 6:30–22:00 · salões 8:00–16:30 · combinado só até o fim da tarde", "Temple of Heaven Beijing"),
             ("Museu Nacional", "2-3 h", "grátis",
              "Fecha às segundas · última entrada 16:00 · reserva obrigatória", "National Museum of China"),
             ("Templo Lama (Yonghegong)", "1h30", "≈ ¥25",
              "8:00–17:00 · chega-se de metrô (linha 2/5, Yonghegong)", "Yonghegong Lama Temple"),
             ("Museu Nacional de Arte da China (NAMOC)", "1h30", "grátis (reserva)",
              "9:00–17:00, última entrada 16:00 · fecha segundas · reserva 1–7 dias, com passaporte", "National Art Museum of China"),
             ("Museu de Ciência e Tecnologia", "3-4 h", "¥30",
              "9:30–17:00, últimos 30 min de entrada 16:30 · fecha segundas · reserva 7 dias antes às 18h · parque olímpico", "China Science and Technology Museum Beijing"),
             ("Museu do Cinema Chinês", "2-3 h", "grátis (reserva)",
              "9:00–17:00 · fecha segundas · reserva 5 dias antes às 19h pelo mini-programa 影博之友 · 4 km do 798", "China National Film Museum Beijing"),
             ("Red Brick Art Museum", "2 h", "≈ ¥120",
              "10:00–17:30 no inverno, última entrada 17:00 · fecha segundas · metrô 15 até Maquanying", "Red Brick Art Museum Beijing"),
             ("Museu da Capital", "2-3 h", "grátis (reserva)",
              "9:00–17:00 · fecha segundas · reserva 1–7 dias · arqueologia e a cidade que existia antes de Pequim", "Capital Museum Beijing"),
             ("798 Art District", "meio dia", "grátis",
              "Galerias ~10:00–18:00, muitas fecham às segundas", "798 Art District Beijing"),
             ("Concerto de Ano Novo (NCPA)", "2 h", "¥180–1080",
              "31/12: 19:30 (¥380+), 22:40 no saguão pequeno (¥180–380), 23:00 com a badalada (¥280–1080) · ingresso nominal", "National Centre for the Performing Arts"),
         ],
         dicas=["Cidade Proibida em 01/01: ingresso abre 25/12 às 20:00 de Pequim (09:00 em Brasília) e a praça tem reserva própria",
                "31/12 à noite: concerto no NCPA — ingresso nominal, comprar antes",
                "Muralha em 04/01: segunda, museus fechados, Mubus das 8:00 do Dongzhimen C",
                "Templo do Céu em 01/01 à tarde: salões fecham 16:30"],
         hoteis=[("Happy Dragon Alley Hotel — reservado", "30/12–06/01 · R$ 5.852,72",
                  "东四九条78号 · 东城区 — Dongsi Jiutiao 78, metrô 张自忠路 (linha 5) saída C, 2 quartos twin, conf. 6094.687.615, não reembolsável"),
                 ("Ascott Raffles City Beijing", "5★ · 4,5 (70)", "Dongzhimen — apartamento com cozinha, piscina"),
                 ("Holiday Inn Express Dongzhimen", "4★ · 4,4 (229)", "Dongzhimen — quartos twin, café da manhã"),
                 ("Shichahai Shadow Art Hotel", "4★ · 4,6 (89)", "Gulou — hutong com teatro de sombras")]),
    dict(id="datong", nome="Datong", emoji="🗿", noites=2, datas="06 – 08/01",
         lat=40.0900, lon=113.3000, img="datong.jpg",
         cap="Grutas de Yungang, séculos V-VI",
         resumo="Onde a arte budista chinesa começa. Duas obras-primas em um dia e o ponto mais frio da viagem "
                "(−13 °C à noite).",
         atracoes=[
             ("Grutas de Yungang", "3 h", "≈ ¥120",
              "8:30–17:00 (inverno fecha mais cedo) · patrimônio UNESCO", "Yungang Grottoes"),
             ("Templo Suspenso (Xuankong Si)", "2 h", "≈ ¥130",
              "8:00–17:30 · 1h15 de carro de Datong · construído em 491 d.C.", "Hanging Temple Datong"),
             ("Templo Huayan", "1 h", "≈ ¥50", "8:00–17:00 · dinastia Liao, século XI", "Huayan Temple Datong"),
             ("Muralha de Datong", "1 h", "grátis (subida paga)", "Abre até ~21:00 · boa ao entardecer", "Datong City Wall"),
         ],
         dicas=["Separar Yungang e Templo Suspenso em períodos diferentes do dia: são 1h15 um do outro",
                "Roupa de frio extremo: é o ponto mais frio do roteiro"],
         hoteis=None),
    dict(id="xian", nome="Xi'an", emoji="🏛️", noites=3, datas="08 – 11/01",
         lat=34.3416, lon=108.9398, img="xian.jpg",
         cap="Exército de Terracota, 210 a.C.",
         resumo="Capital de 13 dinastias e marco zero da China unificada. Um dia para a Terracota, um para a "
                "cidade e um para o Monte Hua.",
         atracoes=[
             ("Exército de Terracota", "meio dia", "≈ ¥120",
              "8:30–17:00 · 1h de ônibus/carro · comprar junto com o Museu do Sítio", "Terracotta Army Xi'an"),
             ("Muralha de Xi'an", "2 h", "≈ ¥54 + aluguel de bike",
              "8:00–22:00 · 14 km de perímetro, dá para pedalar", "Xi'an City Wall"),
             ("Museu de História de Shaanxi", "3 h", "grátis com reserva",
              "Fecha às segundas · reserva com passaporte", "Shaanxi History Museum"),
             ("Monte Hua", "dia inteiro", "≈ ¥160 + teleférico",
              "40 min de trem-bala até Huashan Norte · passarela de tábuas ·",
              "Mount Hua Shaanxi"),
             ("Bairro Muçulmano", "2 h", "grátis",
              "Movimento do fim da tarde à noite · melhor comida de rua da viagem", "Muslim Quarter Xi'an"),
         ],
         dicas=["Monte Hua em dia sem neve prevista: com gelo, a passarela fecha",
                "Muralha ao entardecer, de bicicleta"],
         hoteis=None),
    dict(id="chongqing", nome="Chongqing", emoji="🌉", noites=3, datas="11 – 14/01",
         lat=29.5630, lon=106.5516, img="chongqing.jpg",
         cap="Chongqing sobre o Yangtzé",
         resumo="Capital da China na guerra (1937-46) e a cidade vertical: metrô atravessando prédios, elevador "
                "como transporte público e hotpot na origem.",
         atracoes=[
             ("Museu dos Três Gargantas", "2 h", "grátis com reserva",
              "Fecha às segundas · 9:00–17:00", "Three Gorges Museum Chongqing"),
             ("Hongya Cave", "1h30", "grátis",
              "Melhor à noite, quando acende · 11 andares de palafitas", "Hongya Cave Chongqing"),
             ("Teleférico do Yangtzé", "1 h", "≈ ¥30 (ida)",
              "9:00–22:00 · travessia de 5 min com vista da cidade", "Yangtze River Cableway Chongqing"),
             ("Esculturas de Dazu", "meio dia", "≈ ¥115",
              "1h30 de carro · UNESCO · 50 mil imagens budistas e taoístas", "Dazu Rock Carvings"),
             ("Estação Liziba", "30 min", "grátis (metrô)",
              "Linha 2 · o trem atravessa o 6º ao 8º andar de um prédio", "Liziba Station Chongqing"),
             ("Ciqikou", "2 h", "grátis",
              "Cidade alta de pedra, do século XII · melhor de manhã", "Ciqikou Ancient Town Chongqing"),
             ("Mirante do Nanshan (Yikeshu)", "noite", "≈ ¥20",
              "Subir de teleférico ou carro · a cidade empilhada em frente", "Nanshan Yikeshu Viewing Platform"),
         ],
         dicas=["Hotpot de Chongqing é mais apimentado que o de Sichuan: pedir “menos pimenta” (微辣)",
                "A cidade é vertical: contar com escadarias e ladeiras mesmo em trechos curtos"],
         hoteis=None),
    dict(id="fengjie", nome="Fengjie", emoji="⛰️", noites=1, datas="14 – 15/01",
         lat=31.0434, lon=109.5705, img="fengjie.jpg",
         cap="Garganta de Qutang, vista do Banco de Baidi",
         resumo="Onde o Yangtzé aperta entre paredes de 1.000 m: o Banco de Baidi e a Garganta de Qutang, a "
                "primeira das Três Gargantas — a paisagem da nota de ¥10. Também a cidade de Still Life, "
                "de Jia Zhangke.",
         atracoes=[
             ("Banco de Baidi (白帝城)", "2 h", "≈ ¥60 (nov–fev)",
              "7:40–17:30, última entrada 17:30 · escadaria até o alto · ingresso mais barato no inverno · o templo de Liu Bei e o que resta da cidade que Li Bai deixou de madrugada",
              "Baidicheng Fengjie"),
             ("Garganta de Qutang / Kuimen", "1 h", "incluído",
              "Mirante do outro lado da ponte · o desfiladeiro que está impresso na nota de ¥10",
              "Kuimen Qutang Gorge"),
             ("Margem do Yangtzé e cidade nova", "1 h", "grátis",
              "A cidade velha está debaixo d'água desde 2003 — o que ficou é a escadaria, o cais e o movimento dos barcos",
              "Fengjie Yangtze River"),
         ],
         dicas=["Compra do ingresso com passaporte; o valor cai para ¥60 entre novembro e fevereiro",
                "Neve e gelo na escadaria do Baidicheng: é o mesmo degrau de sempre, só que escorregadio",
                "O G2431 para Zhangjiajie sai 09:10 — dormir perto da estação, não no centro antigo"],
         hoteis=None),
    dict(id="xangai", nome="Xangai", emoji="🏙️", noites=5, datas="20 – 25/01",
         lat=31.2304, lon=121.4737, img="xangai.jpg",
         cap="O Bund",
         resumo="A outra China: cais colonial, Concessão Francesa, arte contemporânea no West Bund — e um dia "
                "inteiro em Suzhou.",
         atracoes=[
             ("O Bund", "2 h", "grátis",
              "Aberto o dia todo · melhor ao entardecer, quando acendem as luzes", "The Bund Shanghai"),
             ("Museu de Xangai", "3 h", "grátis com reserva",
              "Fecha às segundas · bronzes, cerâmica e caligrafia", "Shanghai Museum"),
             ("Concessão Francesa", "meio dia", "grátis",
              "Wukang Road e Tianzifang · cafés e ruas arborizadas", "Former French Concession Shanghai"),
             ("Jardim Yu", "2 h", "≈ ¥40",
              "8:45–16:45 · cidade antiga ao redor", "Yu Garden Shanghai"),
             ("Suzhou (bate-volta)", "dia inteiro", "trem ≈ ¥40 cada way",
              "25 min de trem-bala · jardins UNESCO e canais", "Humble Administrator's Garden Suzhou"),
             ("Tianzifang e Xintiandi", "meio dia", "grátis",
              "Beco de shikumen virou ateliê e café · melhor à tarde", "Tianzifang Shanghai"),
             ("West Bund", "meio dia", "museus ¥0–100",
              "Oiça de arte contemporânea na antiga área dos estaleiros · Long Museum, Tank", "West Bund Shanghai"),
         ],
         dicas=["Reservar museus com passaporte no dia anterior",
                "Suzhou: escolher 2 jardins, não 4 — são parecidos e cansam"],
         hoteis=None),
    dict(id="zhangjiajie", nome="Zhangjiajie", emoji="🌄", noites=3, datas="15 – 18/01",
         lat=29.1170, lon=110.4790, img="zhangjiajie.jpg",
         cap="Zhangjiajie National Forest Park",
         resumo="As montanhas de Avatar: mais de 3 mil pilares de arenito cobertos de pinheiros. O desvio mais "
                "espetacular e o de maior risco climático.",
         atracoes=[
             ("Wulingyuan / Yuanjiajie", "2 dias", "≈ ¥228 (passe de 4 dias)",
              "7:00–18:00 · inclui ônibus internos · teleféricos à parte", "Zhangjiajie National Forest Park"),
             ("Elevador de Bailong", "1 h", "≈ ¥72",
              "326 m de altura · pode fechar por manutenção ou vento", "Bailong Elevator"),
             ("Monte Tianmen", "meio dia", "≈ ¥278",
              "Teleférico de 7,4 km · 999 degraus até o Portão do Céu", "Tianmen Mountain"),
             ("Ponte de vidro do Grand Canyon", "2 h", "≈ ¥140",
              "430 m de extensão a 300 m de altura", "Zhangjiajie Grand Canyon Glass Bridge"),
         ],
         dicas=["Em janeiro, 52% dos dias têm céu encoberto: reservar 3 dias para garantir um dia aberto",
                "Dormir dentro do parque (Wulingyuan) economiza 1h de traslado por dia"],
         hoteis=None),
    dict(id="chengkan", nome="Chengkan", emoji="🏘️", noites=2, datas="18 – 20/01",
         lat=29.9240, lon=118.2797, img="chengkan.jpg",
         cap="Chengkan, a vila em plano de baguá",
         resumo="Vila de 1.200 anos no distrito de Huizhou, desenhada pelos irmãos Luo segundo o baguá: dois "
                "salões Ming, o rio correndo entre as casas e as lanternas de peixe que saem à noite. Base para "
                "duas noites sem pressa, a 25 min da estação de Huangshan Norte.",
         atracoes=[
             ("Vila de Chengkan (呈坎)", "3 h", "≈ ¥107 (¥95–103 online)",
              "7:30–17:30, última entrada 17:00 · o plano das ruas é um octógono, dá para se perder · salões Ming e a ponte Huanxiu",
              "Chengkan Village Anhui"),
             ("Salão de Luo Dongshu (罗东舒祠)", "1 h", "incluído",
              "O maior salão ancestral de Huizhou · teto de caixotões no Baolun Pavilion", "Luo Dongshu Ancestral Hall"),
             ("Xixinan", "2 h", "grátis",
              "Vila vizinha a 10 min da estação · cafés, campo e o rio Fengle · boa para a tarde", "Xixinan Village Anhui"),
         ],
         dicas=["As lanternas de peixe (鱼灯) saem à noite na vila e em Xixinan em datas de festa — confirmar com o hotel no dia",
                "Quem quiser dormir no meio do parque: Chengkan é a vila, não a cidade; os hotéis são pousadas pequenas, reservar cedo",
                "Traslado da estação de Huangshan Norte é carro ou Didi (~40 min, ¥120–150)"],
         hoteis=None),
]

ABAS = [("roteiro", "🗺️ Roteiro"), ("passagens", "✈️ Passagens"), ("hoteis", "🛏️ Hospedagens"),
        ("passeios", "🎟️ Passeios"), ("preparo", "🎒 Preparo")]

CSS = """
:root{--navy:#12263a;--terra:#d94f30;--ink:#23262b;--grey:#6b7280;--line:#e3e6ea;--bg:#f5f6f8}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.55;-webkit-text-size-adjust:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px 64px}
header.hero{color:#fff;padding:44px 0 0;background-image:linear-gradient(100deg,rgba(18,38,58,.95),rgba(18,38,58,.72)),var(--hero);background-size:cover;background-position:center}
.kicker{font-size:11.5px;letter-spacing:2px;text-transform:uppercase;color:#9fc3e0;font-weight:700}
h1{font-size:clamp(25px,4.6vw,38px);margin:8px 0 10px;font-weight:800;line-height:1.1}
.lead{font-size:clamp(14px,1.7vw,17px);color:#d7e5f0;max-width:720px;margin:0 0 18px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px}
.chip{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.2);padding:5px 11px;border-radius:999px;font-size:12.5px}
nav.tabs{display:flex;flex-wrap:wrap;gap:4px;padding:0;background:transparent}
nav.tabs button{flex:0 0 auto;background:rgba(255,255,255,.1);border:none;border-radius:10px 10px 0 0;color:#cfe0ee;padding:11px 16px;font-size:14px;font-weight:600;cursor:pointer;font-family:inherit}
nav.tabs button[aria-selected="true"]{background:var(--bg);color:var(--navy)}
section[role=tabpanel]{display:none;padding-top:22px}
section[role=tabpanel].on{display:block}
h2{font-size:clamp(19px,2.6vw,24px);margin:26px 0 10px;color:var(--navy)}
h2:first-child{margin-top:0}
.sub{display:block;font-size:13.5px;font-weight:400;color:var(--grey);margin-top:3px}
p{margin:0 0 12px}
.note{font-size:12.5px;color:var(--grey)}
#map{height:440px;border-radius:14px;border:1px solid var(--line);z-index:0}
.leaflet-container{font-family:inherit}
details{background:#fff;border:1px solid var(--line);border-radius:14px;margin-bottom:10px;overflow:hidden}
details summary{cursor:pointer;padding:14px 16px;display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;list-style:none}
details summary::-webkit-details-marker{display:none}
details summary .chev{margin-left:auto;color:#9aa1ab;transition:transform .15s;font-size:13px}
details[open] summary .chev{transform:rotate(90deg)}
details summary .when{margin-left:auto;font-size:12.5px;color:var(--grey);font-weight:500}
details .inner{padding:0 16px 16px}
details img{width:100%;height:190px;object-fit:cover;object-position:center 60%;border-radius:10px;display:block}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;border-radius:10px;margin:10px 0}
.tw table{min-width:560px}
table{width:100%;border-collapse:collapse;background:#fff;font-size:13.5px}
th{background:#eef1f5;text-align:left;padding:8px 10px;font-size:12.5px;color:#37414d}
td{padding:8px 10px;border-top:1px solid var(--line);vertical-align:top}
.tag{display:inline-block;font-size:11.5px;background:#f1f3f6;color:#37414d;border-radius:999px;padding:3px 9px;margin:0 4px 4px 0}
a{color:#1c5d80}
a.btn{display:inline-block;background:var(--navy);color:#fff;text-decoration:none;padding:8px 13px;border-radius:9px;font-size:13px;font-weight:600;margin:6px 6px 0 0}
a.btn.ghost{background:#fff;color:var(--navy);border:1px solid var(--line)}
.status{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:10px 0 0}
.st{background:#fff;border:1px solid var(--line);border-radius:11px;padding:12px 14px;font-size:13.5px}
.st b{display:block;font-size:13.5px}
.st span{color:var(--grey);font-size:12.5px}
.fine{font-size:11.5px;color:#9aa1ab}
ul.tight{margin:6px 0 10px;padding-left:20px;font-size:13.5px}
ul.tight li{margin:5px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}
.mini{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:13.5px}
.mini b{display:block;font-size:14px;margin-bottom:2px}
footer{margin-top:36px;font-size:11.5px;color:var(--grey)}
"""


def hoteis_por_cidade():
    dados = {}
    if os.path.exists(HOTEIS_CIDADES):
        dados = json.load(open(HOTEIS_CIDADES, encoding="utf-8"))
    return dados


def top3(lista):
    def val(x):
        try:
            nota = float((x.get("nota") or "0").replace(",", "."))
        except Exception:
            nota = 0
        try:
            aval = int((x.get("avaliacoes") or "0").replace(".", ""))
        except Exception:
            aval = 0
        return nota, aval

    bons = [x for x in lista if val(x)[1] >= 25]
    if len(bons) < 3:
        bons = sorted(lista, key=val, reverse=True)
    return sorted(bons, key=val, reverse=True)[:3]




def svg_schema():
    """Esquema de posições em SVG — funciona sem internet."""
    pts = {c["id"]: (c["lon"], c["lat"], c["nome"]) for c in CIDADES}
    w, h = 760, 500

    def xy(lon, lat):
        return (30 + (lon - 106.0) * 44, 40 + (41.5 - lat) * 26)

    p = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto">',
         '<rect width="100%" height="100%" fill="#fbfcfd"/>']
    for x in range(40, w, 46):
        p.append(f'<line x1="{x}" y1="20" x2="{x}" y2="{h-20}" stroke="#eef1f4"/>')
    for y in range(40, h, 26):
        p.append(f'<line x1="20" y1="{y}" x2="{w-20}" y2="{y}" stroke="#eef1f4"/>')

    anel = ["pequim", "datong", "xian", "chongqing", "fengjie", "zhangjiajie", "chengkan", "xangai", "pequim"]
    d = " ".join(("M" if i == 0 else "L") + "%.0f,%.0f" % xy(pts[n][0], pts[n][1]) for i, n in enumerate(anel))
    p.append(f'<path d="{d}" fill="none" stroke="#12263a" stroke-width="3" stroke-linejoin="round"/>')

    rot = {"pequim": (12, -6, "start"), "datong": (10, -10, "start"),
           "xian": (11, 5, "start"), "chongqing": (10, 26, "start"), "fengjie": (11, -10, "start"),
           "zhangjiajie": (0, 26, "middle"), "chengkan": (-6, -14, "end"), "xangai": (0, 26, "middle")}
    for cid, (lon, lat, nome) in pts.items():
        x, y = xy(lon, lat)
        cor = {"fengjie": "#0e7490", "chengkan": "#a16207"}.get(cid, "#12263a")
        p.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{cor}" stroke-width="3"/>')
        dx, dy, anc = rot[cid]
        p.append(f'<text x="{x+dx}" y="{y+dy}" font-size="13.5" font-weight="600" fill="#23262b" '
                 f'text-anchor="{anc}" font-family="system-ui,sans-serif">{nome}</text>')
    p.append('<rect x="20" y="18" width="186" height="56" rx="10" fill="#fff" stroke="#e3e6ea"/>')
    for i, (cor, dash, txt) in enumerate([("#12263a", "", "trajeto de trem")]):
        y = 42 + i * 22
        da = f' stroke-dasharray="{dash}"' if dash else ""
        p.append(f'<line x1="34" y1="{y}" x2="62" y2="{y}" stroke="{cor}" stroke-width="3"{da}/>')
        p.append(f'<text x="70" y="{y+4.5}" font-size="12.5" fill="#4b5563" font-family="system-ui,sans-serif">{txt}</text>')
    p.append("</svg>")
    return "".join(p)


def main():
    imgs = {c["id"]: b64(c["img"]) for c in CIDADES}
    hero = b64("muralha.jpg", largura=1500, qualidade=72)
    hoteis = hoteis_por_cidade()

    # ---------- sanfona de cidades
    cidades_html = []
    for c in CIDADES:
        atr = "".join(
            f"<tr><td><b>{n}</b><br><span class='fine'>{obs}</span></td><td>{t}</td><td>{p}</td>"
            f"<td><a href='{gmaps(g)}' target='_blank' rel='noopener'>mapa</a></td></tr>"
            for n, t, p, obs, g in c["atracoes"])

        if c["hoteis"]:
            hot = "".join(f"<li><b>{n}</b> — {r} · <span class='fine'>{o}</span></li>" for n, r, o in c["hoteis"])
        else:
            lista = hoteis.get(c["nome"].replace("Guilin / Yangshuo", "Guilin"), [])
            if not lista:
                lista = hoteis.get(c["nome"], [])
            if lista:
                hot = "".join(
                    f"<li><b>{h['nome']}</b> — {h['estrelas']}★ · {h['nota']} ({h['avaliacoes']} avaliações)</li>"
                    for h in top3(lista))
            else:
                hot = "<li class='fine'>Levantar no Booking pelo link abaixo.</li>"

        dicas = "".join(f"<li>{d}</li>" for d in c["dicas"])
        cidades_html.append(f"""
    <details id="city-{c['id']}">
      <summary>{c['emoji']} {c['nome']}<span class="when">{c['noites']} noites · {c['datas']}</span><span class="chev">▶</span></summary>
      <div class="inner">
        <img src="{imgs[c['id']]}" alt="{c['nome']}">
        <div class="cap fine" style="margin:6px 0 10px">{c['cap']} · Wikimedia Commons</div>
        <p>{c['resumo']}</p>
        <h3 style="font-size:14.5px;margin:14px 0 4px">O que fazer</h3>
        <table><thead><tr><th>Atração</th><th>Tempo</th><th>Ingresso (referência)</th><th></th></tr></thead>
        <tbody>{atr}</tbody></table>
        <h3 style="font-size:14.5px;margin:14px 0 4px">Onde dormir</h3>
        <ul class="tight">{hot}</ul>
        <h3 style="font-size:14.5px;margin:14px 0 4px">Programação e dicas</h3>
        <ul class="tight">{dicas}</ul>
        <a class="btn" href="https://www.booking.com/searchresults.pt-br.html?ss={c['nome'].replace(' ', '+')}%2C+China&checkin={DATA_IN[c['id']]}&checkout={DATA_OUT[c['id']]}&group_adults=4&no_rooms=2" target="_blank" rel="noopener">Ver hospedagem</a>
        <a class="btn ghost" href="{gmaps(c['nome'] + ' China')}" target="_blank" rel="noopener">No mapa</a>
      </div>
    </details>""")

    # ---------- tabela consolidada de passeios
    passeios = []
    for c in CIDADES:
        for n, t, p, obs, g in c["atracoes"]:
            passeios.append(f"<tr><td><b>{c['emoji']} {c['nome']}</b></td><td>{n}</td><td>{t}</td>"
                            f"<td>{p}</td><td class='fine'>{obs}</td>"
                            f"<td><a href='{gmaps(g)}' target='_blank' rel='noopener'>mapa</a></td></tr>")

    # ---------- hospedagens consolidadas
    linhas_hotel = []
    for c in CIDADES:
        if c["hoteis"]:
            for n, r, o in c["hoteis"]:
                linhas_hotel.append(f"<tr><td><b>{c['emoji']} {c['nome']}</b></td><td>{n}</td><td>{r}</td><td class='fine'>{o}</td></tr>")
        else:
            lista = hoteis.get("Guilin" if "Guilin" in c["nome"] else c["nome"], [])
            for h in top3(lista):
                linhas_hotel.append(f"<tr><td><b>{c['emoji']} {c['nome']}</b></td><td>{h['nome']}</td>"
                                    f"<td>{h['estrelas']}★ · {h['nota']}</td><td class='fine'>{h['avaliacoes']} avaliações</td></tr>")

    pontos_json = json.dumps([{"id": c["id"], "nome": c["nome"], "lat": c["lat"], "lon": c["lon"],
                               "noites": c["noites"], "datas": c["datas"], "emoji": c["emoji"]} for c in CIDADES],
                             ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guia da viagem · China em 30 dias</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<style>:root{{--hero:url({hero})}}</style>
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  <div class="wrap">
    <div class="kicker">Guia da viagem · versão de trabalho</div>
    <h1>China em 30 dias</h1>
    <p class="lead">Mapa do trajeto, sanfona por cidade, passagens emitidas, hospedagem pesquisada e o que reservar — tudo em abas.</p>
    <div class="chips">
      <span class="chip">30/12/2026 → 27/01/2027</span>
      <span class="chip">27 noites</span>
      <span class="chip">4 viajantes</span>
      <span class="chip">Air China · 5HAJHF</span>
    </div>
    <nav class="tabs" role="tablist">
      {"".join(f'<button role="tab" data-tab="{k}" aria-selected="{"true" if i == 0 else "false"}">{v}</button>' for i, (k, v) in enumerate(ABAS))}
    </nav>
  </div>
</header>

<div class="wrap">

<section role="tabpanel" id="tab-roteiro" class="on">
  <h2>O trajeto<span class="sub">Clique em uma cidade no mapa — ou abra a sanfona abaixo. As linhas pontilhadas são as três variantes de natureza.</span></h2>
  <div id="map"></div>
  <p class="fine">Mapa com dados do OpenStreetMap (precisa de internet). Sem conexão, use o esquema abaixo.</p>

  <details id="esquema-offline">
    <summary>🧭 Esquema de posições (funciona offline)<span class="chev">▶</span></summary>
    <div class="inner">{svg_schema()}</div>
  </details>

  <div class="status">
    <div class="st"><b>✅ Passagens</b><span>Air China 5HAJHF · ida 29/12, volta 27/01 02:45</span></div>
    <div class="st"><b>✅ Visto</b><span>Isento · chegada 30/12, saída 27/01 (28 dias)</span></div>
    <div class="st"><b>🟡 Roteiro</b><span>Três variantes em aberto: 🌄 🛶 ⛰️</span></div>
    <div class="st"><b>⬜ Hospedagem</b><span>Pequim sugerida em Dongzhimen</span></div>
    <div class="st"><b>⬜ Trens</b><span>Venda abre ~15 dias antes de cada trecho</span></div>
  </div>

  <h2>Cidades, uma por uma<span class="sub">Cada bloco tem atrações, onde dormir e a programação sugerida.</span></h2>
  {"".join(cidades_html)}
</section>

<section role="tabpanel" id="tab-passagens">
  <h2>Passagens emitidas<span class="sub">Air China · localizador 5HAJHF · emitido em 13/10/2026</span></h2>
  <table>
    <thead><tr><th>Trecho</th><th>Voo</th><th>Horários</th><th>Duração</th></tr></thead>
    <tbody>
      <tr><td><b>IDA · 29/12</b><br>São Paulo → Pequim</td><td>CA898 · Boeing 787-900</td>
        <td>GRU 08:30 → Madri 22:35<br><span class="tag">conexão 2h05 · T1</span><br>Madri 00:40 → PEK 18:45 (+1 dia)</td><td>23h15</td></tr>
      <tr><td><b>VOLTA · 27/01</b><br>Pequim → São Paulo</td><td>CA875 · A350-900<br>CA7105 (LATAM)</td>
        <td>PEK 02:45 → Paris 07:00<br><span class="tag">conexão 5h05 · T1 → T2A</span><br>Paris 12:05 → GRU 20:00</td><td>28h15</td></tr>
    </tbody>
  </table>
  <div class="grid">
    <div class="mini"><b>Bagagem</b>2 peças na ida, <b>1 peça na volta</b> — o limite para as compras na China.</div>
    <div class="mini"><b>Assentos</b>52A (GRU→PEK) e 54A (PEK→CDG). O trecho Paris→São Paulo ainda sem assento.</div>
    <div class="mini"><b>Saída de Pequim</b>Voo às 02:45: estar no aeroporto por volta de <b>00:45</b> do dia 27.</div>
  </div>
  <h2>Para consultar e comparar</h2>
  <a class="btn" href="https://www.airchina.com.br" target="_blank" rel="noopener">Air China (gestão da reserva)</a>
  <a class="btn ghost" href="https://www.google.com/travel/flights?q=Flights%20from%20GRU%20to%20PEK%20on%202026-12-29%20through%202027-01-27&curr=BRL&hl=pt-BR" target="_blank" rel="noopener">Google Flights · mesma rota</a>
  <a class="btn ghost" href="https://www.trip.com/flights/" target="_blank" rel="noopener">Trip.com</a>
  <h2>Trens internos</h2>
  <table>
    <thead><tr><th>Trecho</th><th>Data</th><th>Duração aprox.</th><th>Venda abre</th></tr></thead>
    <tbody>
      <tr><td>Pequim → Datong</td><td>06/01</td><td>1h45</td><td>~21/12/2026</td></tr>
      <tr><td>Datong → Pingyao</td><td>08/01</td><td>3h</td><td>~24/12/2026</td></tr>
      <tr><td>Pingyao → Xi'an</td><td>10/01</td><td>3h</td><td>~26/12/2026</td></tr>
      <tr><td>Xi'an → Chongqing</td><td>13/01</td><td>5h</td><td>~29/12/2026</td></tr>
      <tr><td>Chongqing → bloco de natureza</td><td>15/01</td><td>4h30</td><td>~01/01/2027</td></tr>
      <tr><td>Nanjing → Pequim</td><td>25/01</td><td>3h30</td><td>~10/01/2027</td></tr>
    </tbody>
  </table>
  <p class="note">Comprar no <a href="https://www.trip.com/trains/" target="_blank" rel="noopener">Trip.com</a> (aceita cartão internacional) ou no <a href="https://www.12306.cn" target="_blank" rel="noopener">12306</a>. Em período de chunyun, comprar no primeiro dia da janela.</p>
</section>

<section role="tabpanel" id="tab-hoteis">
  <h2>Pequim · onde ficar nas 7 noites<span class="sub">Bairro escolhido: Dongzhimen — comida a qualquer hora, hutong a pé, metrô 2/5/13 e saída fácil para o aeroporto.</span></h2>
  <table>
    <thead><tr><th>Opção</th><th>Categoria / nota</th><th>Por que serve para 4</th></tr></thead>
    <tbody>
      <tr><td><b>Ascott Raffles City Beijing</b><br><span class="fine">Dongzhimen</span></td><td>5★ · 4,5 (70)</td>
        <td>Apartamento com cozinha, piscina e academia. Confirmar a categoria de <b>dois dormitórios</b>: a de entrada pode ser estúdio.</td></tr>
      <tr><td><b>Holiday Inn Express Dongzhimen</b><br><span class="fine">Dongzhimen</span></td><td>4★ · 4,4 (229)</td>
        <td>Padrão previsível, quartos twin, café da manhã. Duas reservas (casal + twin) resolvem o grupo.</td></tr>
      <tr><td><b>Shichahai Shadow Art Hotel</b><br><span class="fine">Gulou / Shichahai</span></td><td>4★ · 4,6 (89)</td>
        <td>Alternativa “hutong com charme”, com teatro de sombras. Quartos menores.</td></tr>
    </tbody>
  </table>
  <a class="btn" href="https://www.booking.com/searchresults.pt-br.html?ss=Dongzhimen%2C+Pequim&checkin=2026-12-30&checkout=2027-01-06&group_adults=4&no_rooms=2" target="_blank" rel="noopener">Dongzhimen · preços</a>
  <a class="btn ghost" href="https://www.airbnb.com.br/s/Beijing--China/homes?checkin=2026-12-30&checkout=2027-01-06&adults=4" target="_blank" rel="noopener">Apartamentos inteiros</a>
  <p class="note">Dois critérios eliminam opções ruins em janeiro: aquecimento funcionando e no máximo 10 minutos a pé do metrô.</p>

  <h2>Hospedagem nas outras cidades<span class="sub">Os 3 melhores de cada cidade na pesquisa do Google Hotels (nota e volume de avaliações), sem preço — os preços mudam por data.</span></h2>
  <table>
    <thead><tr><th>Cidade</th><th>Hospedagem</th><th>Nota</th><th>Avaliações</th></tr></thead>
    <tbody>{"".join(linhas_hotel)}</tbody>
  </table>
  <p class="note">Levantamento feito para o grupo; preços e disponibilidade precisam ser conferidos nas datas exatas.</p>
</section>

<section role="tabpanel" id="tab-passeios">
  <h2>Todos os passeios, com ingresso de referência<span class="sub">Valores em yuan (¥) arredondados: são referência para orçamento, não cotação. Confirmar no site ou na bilheteria.</span></h2>
  <table>
    <thead><tr><th>Cidade</th><th>Atração</th><th>Tempo</th><th>Ingresso</th><th>Horário / observação</th><th></th></tr></thead>
    <tbody>{"".join(passeios)}</tbody>
  </table>
  <h2>Reservas que não podem escorregar</h2>
  <ul class="tight">
    <li><b>25/12/2026</b> — Cidade Proibida (visita 02/01), janela de 7 dias, com passaporte</li>
    <li><b>29/12/2026</b> — Museu Nacional (visita 05/01)</li>
    <li><b>~21/12/2026</b> — trem Pequim → Datong (06/01)</li>
    <li><b>~01/01/2027</b> — trem do bloco de natureza</li>
    <li><b>~10/01/2027</b> — trem Nanjing → Pequim (25/01)</li>
  </ul>
  <h2>Ingressos e reservas oficiais</h2>
  <a class="btn" href="https://intl.dpm.org.cn" target="_blank" rel="noopener">Cidade Proibida</a>
  <a class="btn ghost" href="http://en.chnmuseum.cn" target="_blank" rel="noopener">Museu Nacional</a>
  <a class="btn ghost" href="https://www.trip.com/things-to-do/" target="_blank" rel="noopener">Trip.com · ingressos</a>
</section>

<section role="tabpanel" id="tab-preparo">
  <h2>Antes de embarcar</h2>
  <ul class="tight">
    <li>Passaporte válido cobrindo a estada, com página em branco</li>
    <li><b>Alipay</b> e <b>WeChat Pay</b> configurados com cartão internacional, antes de sair do Brasil</li>
    <li><b>VPN</b> instalada e testada: Google, WhatsApp e Instagram são bloqueados na China</li>
    <li><b>eSIM</b> de dados e apps <b>Amap</b> (mapas) e <b>Didi</b> (táxi)</li>
    <li>Roupa de frio de verdade: −8 a −13 °C à noite em Pequim, Datong e Xi'an</li>
    <li>Dinheiro em espécie para mercados e templos; a China é quase toda digital</li>
  </ul>
  <h2>Ordem de grandeza do orçamento local</h2>
  <table>
    <thead><tr><th>Item</th><th>Referência</th></tr></thead>
    <tbody>
      <tr><td>Refeição em restaurante popular</td><td>¥25–50 por pessoa</td></tr>
      <tr><td>Metrô</td><td>¥3–7 por viagem</td></tr>
      <tr><td>Trem-bala (trecho de 3-5 h)</td><td>¥150–450</td></tr>
      <tr><td>Hotel 4★ por quarto/noite</td><td>¥400–800</td></tr>
      <tr><td>Ingressos por dia de museu/templo</td><td>¥50–150</td></tr>
    </tbody>
  </table>
  <p class="note">Valores de referência para planejamento; a cotação do yuan em 05/10/2026 era ¥1 = R$ 0,776.</p>
</section>

<footer>
  Página gerada para o grupo. Fotografias do Wikimedia Commons sob licenças livres (autores nos cartões).
  Mapa: OpenStreetMap. Esquema de posições: ilustrativo, não está em escala.
</footer>
</div>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
const CIDADES = {pontos_json};
const anel = ["pequim","datong","pingyao","xian","chongqing","changsha","xangai","hangzhou","nanjing","pequim"];
const variantes = [
  {{cor:"#2f6b4f", ids:["chongqing","zhangjiajie","changsha"], nome:"A · Zhangjiajie"}},
  {{cor:"#1f6f8b", ids:["changsha","guilin","xangai"], nome:"B · Guilin"}},
  {{cor:"#7a4b2a", ids:["hangzhou","huangshan","nanjing"], nome:"C · Huangshan"}}
];
const byId = Object.fromEntries(CIDADES.map(c => [c.id, c]));
const map = L.map('map', {{scrollWheelZoom:false}}).setView([33.5, 113], 4);
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
  maxZoom: 18, attribution: '&copy; OpenStreetMap'
}}).addTo(map);

const coord = id => [byId[id].lat, byId[id].lon];
L.polyline(anel.map(coord), {{color:"#12263a", weight:3, opacity:.9}}).addTo(map);
variantes.forEach(v => L.polyline(v.ids.map(coord), {{color:v.cor, weight:2.5, dashArray:"7 6"}}).addTo(map));

CIDADES.forEach(c => {{
  const cor = c.id === "zhangjiajie" ? "#2f6b4f" : c.id === "guilin" ? "#1f6f8b" : c.id === "huangshan" ? "#7a4b2a" : "#12263a";
  const m = L.circleMarker([c.lat, c.lon], {{radius:8, color:cor, weight:3, fillColor:"#fff", fillOpacity:1}}).addTo(map);
  m.bindPopup(`<b>${{c.emoji}} ${{c.nome}}</b><br>${{c.noites}} noites · ${{c.datas}}<br>
    <a href="#" onclick="abrirCidade('${{c.id}}');return false;">ver detalhes →</a>`);
}});

function abrirCidade(id) {{
  document.querySelectorAll('nav.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.tab === 'roteiro' ? 'true' : 'false'));
  document.querySelectorAll('section[role=tabpanel]').forEach(s => s.classList.toggle('on', s.id === 'tab-roteiro'));
  const d = document.getElementById('city-' + id);
  if (d) {{ d.open = true; d.scrollIntoView({{behavior:'smooth', block:'start'}}); }}
  map.closePopup();
}}

document.querySelectorAll('nav.tabs button').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('nav.tabs button').forEach(b => b.setAttribute('aria-selected', 'false'));
    btn.setAttribute('aria-selected', 'true');
    document.querySelectorAll('section[role=tabpanel]').forEach(s => s.classList.toggle('on', s.id === 'tab-' + btn.dataset.tab));
    if (btn.dataset.tab === 'roteiro') setTimeout(() => map.invalidateSize(), 60);
    window.scrollTo({{top: 0, behavior: 'smooth'}});
  }});
}});
</script>
</body>
</html>"""

    html = html.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    out = os.path.join(BASE, "china_guia.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("salvo:", out, round(os.path.getsize(out) / 1024 / 1024, 2), "MB")


DATA_IN = {"pequim": "2026-12-30", "datong": "2027-01-06", "xian": "2027-01-08",
           "chongqing": "2027-01-11", "fengjie": "2027-01-14", "zhangjiajie": "2027-01-15",
           "chengkan": "2027-01-18", "xangai": "2027-01-20"}
DATA_OUT = {"pequim": "2027-01-06", "datong": "2027-01-08", "xian": "2027-01-11",
            "chongqing": "2027-01-14", "fengjie": "2027-01-15", "zhangjiajie": "2027-01-18",
            "chengkan": "2027-01-20", "xangai": "2027-01-25"}

if __name__ == "__main__":
    main()
