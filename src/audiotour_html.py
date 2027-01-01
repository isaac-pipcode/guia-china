# -*- coding: utf-8 -*-
"""Seção 'Áudio tour' — Cidade Proibida e praça Tiananmen, 01/01."""
import os, subprocess
from audiotour import PARADAS

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = {"00": "abertura", "01": "wumen", "02": "taihemen", "03": "taihedian", "04": "zhonghedian",
        "05": "baohedian", "06": "qianqinggong", "07": "jiaotaidian_kunninggong", "08": "zhongbiaoguan",
        "09": "dongliugong", "10": "jiulongbi", "11": "zhenbaoguan", "12": "yuhuayuan",
        "13": "shenwumen", "14": "dianmen", "15": "qianmen", "16": "jinianbei", "17": "jiangqi"}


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
    cards = []
    for p in PARADAS:
        fn = f"atour_{p['id']}_{SLUG[p['id']]}.mp3"
        d = _dur(fn)
        cards.append(f"""<article class="aula atour">
  <h3><span class="num">{p['id'].lstrip('0') or '0'}</span>{p['titulo']}<span class="dur">{d}</span></h3>
  <button class="bplay" type="button" data-src="audio/{fn}" data-dur="{d}">&#9654; Ouvir</button>
  <details><summary>Ler o texto</summary><p class="aulaintro">{p['texto']}</p></details>
</article>""")
    total = _dur("atour_completo.mp3")
    return """
<section role="tabpanel" id="tab-audiotour">
  <h2>Áudio tour<span class="sub">01/01: Cidade Proibida e praça Tiananmen, parada por parada — 18 faixas, 14:44.</span></h2>
  <p class="fine">Siga a ordem das faixas na medida em que caminha: cada uma fala do que está à sua frente, do
  午门 (Wumen) ao 神武门 (Shenwumen), depois o almoço em 地安门 (Di'anmen), a praça e a 降旗 (descida da bandeira).
  Baixe antes de entrar no palácio — lá dentro a rede é ruim.</p>
  <p><button class="play-tudo" type="button" data-src="audio/atour_completo.mp3">&#9654; Tocar tudo seguido (""" + total + """)</button></p>
  <div id="paradas">""" + "".join(cards) + """</div>
  <script>
  (function(){
    var pl = new Audio(); pl.preload = 'none';
    function limpar(){ document.querySelectorAll('#tab-audiotour .bplay, #tab-audiotour .play-tudo').forEach(function(o){ o.classList.remove('on'); o.innerHTML = o.classList.contains('play-tudo') ? '&#9654; Tocar tudo seguido (""" + total + """)' : '&#9654; Ouvir'; }); }
    document.querySelectorAll('#tab-audiotour .bplay, #tab-audiotour .play-tudo').forEach(function(b){
      b.addEventListener('click', function(){
        if (pl.src.indexOf(b.dataset.src) > -1 && !pl.paused) { pl.pause(); limpar(); return; }
        limpar(); pl.src = b.dataset.src; pl.play();
        b.classList.add('on');
        b.innerHTML = b.classList.contains('play-tudo') ? '&#10074;&#10074; Pausar' : '&#10074;&#10074; Pausar';
      });
    });
    pl.addEventListener('ended', limpar);
  })();
  </script>
</section>"""
