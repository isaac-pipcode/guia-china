# -*- coding: utf-8 -*-
"""Seção 'Áudio tour' — passeios narrados por espaço, com índice no topo."""
import importlib, os, subprocess
from mapa_eixo import svg_mapa

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SLUG0 = {"00": "abertura", "01": "wumen", "02": "taihemen", "03": "taihedian", "04": "zhonghedian",
         "05": "baohedian", "06": "qianqinggong", "07": "jiaotaidian_kunninggong", "08": "zhongbiaoguan",
         "09": "dongliugong", "10": "jiulongbi", "11": "zhenbaoguan", "12": "yuhuayuan",
         "13": "shenwumen", "14": "dianmen", "15": "qianmen", "16": "jinianbei", "17": "jiangqi"}

# (módulo, prefixo, slugmap, título, quando, descrição)
TOURS = [
    ("audiotour_yiheyuan", "ytour", None, "Palácio de Verão", "02/01 · 东宫门 → 北宫门",
     "Treze paradas do 东宫门 ao 北宫门: 仁寿殿 (governo), 德和园 (teatro), 玉澜堂 (a prisão de Guangxu), "
     "乐寿堂, 长廊, 排云殿, 佛香阁, 智慧海, 石舫 e 苏州街."),
    ("audiotour", "atour", SLUG0, "Cidade Proibida e praça Tiananmen", "01/01 · 午门 → 降旗",
     "O caminho inteiro, do 午门 (Wumen) à descida da bandeira: 太和殿, 乾清宫, 钟表馆, 珍宝馆, 御花园."),
    ("audiotour_jingshan", "jtour", None, "Parque Jingshan", "31/12 · 万岁门 → 寿皇殿",
     "O morro atrás do palácio: 万岁门 (Wansui Men), 崇祯自缢处, 五亭, 万春亭, 寿皇殿."),
    ("audiotour_tiananmen", "ttour", None, "Praça Tiananmen", "01/01 · entrada 07 → 16:59",
     "Da entrada 07 à descida da bandeira: 正阳门, 毛主席纪念堂, 纪念碑, 国博, 大会堂, 城楼."),
    ("audiotour_laterais", "ltour", None, "Os dois salões laterais", "01/01 · dentro do 午门",
     "武英殿 (Salão Marcial), à direita, e 文华殿 (Salão da Literatura), à esquerda."),
]


def _dur(fn):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=nw=1:nk=1", os.path.join(BASE, "audio", fn)],
                             capture_output=True, text=True).stdout.strip()
        s = int(float(out))
        return f"{s // 60}:{s % 60:02d}"
    except Exception:
        return ""


def html_audiotour():
    blocos, itens = [], []
    for i, (modname, prefix, slugmap, titulo, quando, sub) in enumerate(TOURS, 1):
        mod = importlib.import_module(modname)
        cards = []
        for p in mod.PARADAS:
            slug = p.get("slug") or slugmap[p["id"]]
            fn = f"{prefix}_{p['id']}_{slug}.mp3"
            d = _dur(fn)
            num = p["id"].lstrip("0") or "0"
            cards.append(f"""<article class="aula atour">
  <h3><span class="num">{num}</span>{p['titulo']}<span class="dur">{d}</span></h3>
  <button class="bplay" type="button" data-src="audio/{fn}">&#9654; Ouvir</button>
  <details><summary>Ler o texto</summary><p class="aulaintro">{p['texto']}</p></details>
</article>""")
        tot = _dur(f"{prefix}_completo.mp3")
        n = len(mod.PARADAS)
        itens.append(f"""<a class="amitem" href="#tour-{prefix}">
  <span class="amnum">{i:02d}</span>
  <span class="amtt">{titulo}</span>
  <span class="ammeta">{n} faixas · {tot}</span>
  <span class="amsub">{quando}</span>
</a>""")
        blocos.append(f"""<div class="tour" id="tour-{prefix}">
  <h3 class="tour-h">{titulo}<span class="dur">{n} faixas · {tot}</span><a class="up" href="#atour-menu">&#8593; índice</a></h3>
  <p class="fine">{sub}</p>
  <p><button class="play-tudo" type="button" data-src="audio/{prefix}_completo.mp3"
     data-idle="&#9654; Tocar tudo seguido ({tot})">&#9654; Tocar tudo seguido ({tot})</button></p>
  <div class="paradas">{''.join(cards)}</div>
</div>""")
    return """
<section role="tabpanel" id="tab-audiotour">
  <h2>Áudio tour<span class="sub">Cinco passeios narrados por espaço, parada por parada, na ordem em que são feitos.</span></h2>
  <p class="fine">Cada faixa fala do que está à sua frente; a ordem dos cartões é a ordem do caminho. Baixem antes de
  entrar: dentro do palácio, da praça e do parque a rede é fraca. O player é o mesmo para todas as faixas — um toca por vez.</p>
  <nav class="atour-menu" id="atour-menu" aria-label="Índice dos passeios">
    """ + "".join(itens) + """
  </nav>
  <div class="mapa-wrap">
    <h3 class="tour-h">Mapa das paradas<span class="dur">números = faixas · setas = caminho</span></h3>
    """ + svg_mapa() + """
    <p class="fine">Círculos com número = parada do áudio. Cor vermelha: Cidade Proibida (01/01). Verde: Parque Jingshan
    (31/12). Azul: praça Tiananmen (01/01). A linha pontilhada é o 中轴线 (eixo central).</p>
  </div>
  """ + "".join(blocos) + """
  <script>
  (function(){
    var pl = new Audio(); pl.preload = 'none';
    var btns = document.querySelectorAll('#tab-audiotour .bplay, #tab-audiotour .play-tudo');
    function limpar(){ btns.forEach(function(o){ o.classList.remove('on'); o.innerHTML = o.dataset.idle; }); }
    btns.forEach(function(b){
      if (!b.dataset.idle) b.dataset.idle = '&#9654; Ouvir';
      b.addEventListener('click', function(){
        if (pl.src.indexOf(b.dataset.src) > -1 && !pl.paused) { pl.pause(); limpar(); return; }
        limpar(); pl.src = b.dataset.src; pl.play();
        b.classList.add('on'); b.innerHTML = '&#10074;&#10074; Pausar';
      });
    });
    pl.addEventListener('ended', limpar);
  })();
  </script>
</section>"""
