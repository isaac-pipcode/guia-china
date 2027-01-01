# -*- coding: utf-8 -*-
"""Seção 'Áudio tour' — três passeios narrados: Cidade Proibida (01/01), Jingshan (31/12), Tiananmen (01/01)."""
import importlib, os, subprocess
from mapa_eixo import svg_mapa

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SLUG0 = {"00": "abertura", "01": "wumen", "02": "taihemen", "03": "taihedian", "04": "zhonghedian",
         "05": "baohedian", "06": "qianqinggong", "07": "jiaotaidian_kunninggong", "08": "zhongbiaoguan",
         "09": "dongliugong", "10": "jiulongbi", "11": "zhenbaoguan", "12": "yuhuayuan",
         "13": "shenwumen", "14": "dianmen", "15": "qianmen", "16": "jinianbei", "17": "jiangqi"}

TOURS = [
    ("audiotour", "atour", SLUG0, "Cidade Proibida e praça Tiananmen",
     "01/01, o caminho inteiro: 午门 (Wumen) até a 降旗 (descida da bandeira)."),
    ("audiotour_jingshan", "jtour", None, "Parque Jingshan",
     "31/12, o morro atrás do palácio: 万岁门 (Wansui Men), 崇祯自缢处, 五亭, 万春亭, 寿皇殿."),
    ("audiotour_tiananmen", "ttour", None, "Praça Tiananmen",
     "01/01 à tarde, da entrada 07 à descida da bandeira: 正阳门, 纪念碑, 大会堂, 国博, 城楼."),
    ("audiotour_laterais", "ltour", None, "Os dois salões laterais",
     "Ao entrar pelo 午门 (Wumen): 武英殿 (Salão Marcial) à direita e 文华殿 (Salão da Literatura) à esquerda."),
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
    blocos = []
    for modname, prefix, slugmap, titulo, sub in TOURS:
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
        blocos.append(f"""<div class="tour" id="tour-{prefix}">
  <h3 class="tour-h">{titulo}<span class="dur">{n} faixas · {tot}</span></h3>
  <p class="fine">{sub}</p>
  <p><button class="play-tudo" type="button" data-src="audio/{prefix}_completo.mp3"
     data-idle="&#9654; Tocar tudo seguido ({tot})">&#9654; Tocar tudo seguido ({tot})</button></p>
  <div class="paradas">{''.join(cards)}</div>
</div>""")
    return """
<section role="tabpanel" id="tab-audiotour">
  <h2>Áudio tour<span class="sub">Três passeios narrados, parada por parada, na ordem em que são feitos.</span></h2>
  <p class="fine">Cada faixa fala do que está à sua frente; a ordem dos cartões é a ordem do caminho. Baixem antes de
  entrar: dentro do palácio e na praça a rede é fraca. O player é o mesmo para todas as faixas — um toca por vez.</p>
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
