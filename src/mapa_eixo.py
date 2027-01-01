# -*- coding: utf-8 -*-
"""Mapa do eixo: paradas dos três áudio tours (Cidade Proibida, Jingshan, Tiananmen).

Coordenadas reais (OSM/Overpass) projetadas em x,y — norte para cima.
O desenho usa a projeção real e afasta apenas os rótulos.
"""
LAT0, LON0 = 39.9110, 116.3915
SCALE = 0.195

PONTOS = [
 ("P01", 39.91212, 116.39159, "午门 Wumen", "p", "1"),
 ("P02", 39.91397, 116.39089, "太和门 Taihemen", "p", "2"),
 ("P03", 39.91590, 116.39081, "太和殿 Taihedian", "p", "3"),
 ("P04", 39.91648, 116.39079, "中和殿", "p", "4"),
 ("P05", 39.91700, 116.39077, "保和殿", "p", "5"),
 ("P06", 39.91875, 116.39067, "乾清宫 Qianqinggong", "p", "6"),
 ("P07", 39.91908, 116.39065, "交泰殿", "p", "7"),
 ("P08", 39.91851, 116.39282, "钟表馆 Zhongbiaoguan", "p", "8"),
 ("P09", 39.91824, 116.39283, "东六宫 Dong Liugong", "p", "9"),
 ("P10", 39.91710, 116.39419, "九龙壁 Jiulongbi", "p", "10"),
 ("P11", 39.91858, 116.39412, "珍宝馆 Zhenbaoguan", "p", "11"),
 ("P12", 39.92014, 116.39061, "御花园 Yuhuayuan", "p", "12"),
 ("P13", 39.92094, 116.39057, "神武门 Shenwumen", "p", "13"),
 ("J01", 39.92310, 116.39720, "万岁门 Wansui Men", "j", "1"),
 ("J02", 39.92450, 116.39630, "崇祯 Chongzhen", "j", "2"),
 ("J03", 39.92440, 116.39440, "五亭 Wuting", "j", "3"),
 ("J04", 39.92500, 116.39350, "万春亭 Wanchun Ting", "j", "4"),
 ("J05", 39.92640, 116.39620, "寿皇殿 Shouhuangdian", "j", "5"),
 ("T01", 39.89921, 116.39162, "正阳门 Zhengyangmen", "t", "1"),
 ("T02", 39.90111, 116.39154, "纪念堂 Jiniantang", "t", "2"),
 ("T03", 39.90319, 116.39142, "纪念碑 Jinianbei", "t", "3"),
 ("T04", 39.90375, 116.39539, "国家博物馆 Guobo", "t", "4"),
 ("T05", 39.90346, 116.38715, "人民大会堂", "t", "5"),
 ("T06", 39.90520, 116.39130, "旗杆 Qigan", "t", "6"),
 ("T07", 39.90590, 116.39120, "华表 Huabiao", "t", "7"),
 ("T08", 39.90736, 116.39126, "天安门城楼 Tiananmen", "t", "8"),
 ("T09", 39.90890, 116.39100, "长安街 Chang'an", "t", "9"),
]

ROTA_P = [p[0] for p in PONTOS[:13]]
ROTA_J = [p[0] for p in PONTOS[13:18]]
ROTA_T = ["T01", "T02", "T03", "T06", "T07", "T08"]

# deslocamento do rótulo em relação ao ponto (dx, dy, anchor)
POS = {
 "P01": (0, 28, "middle"), "P02": (-16, 4, "end"), "P03": (-16, 8, "end"), "P04": (-44, 4, "end"),
 "P05": (-16, 8, "end"), "P06": (-16, 4, "end"), "P07": (-16, -6, "end"), "P08": (14, -20, "start"),
 "P09": (30, 10, "start"), "P10": (18, 16, "start"), "P11": (14, -34, "start"), "P12": (-16, -6, "end"),
 "P13": (-16, -14, "end"),
 "J01": (0, 26, "middle"), "J02": (16, 8, "start"), "J03": (-16, 6, "end"), "J04": (-16, -8, "end"),
 "J05": (16, -6, "start"),
 "T01": (0, 26, "middle"), "T02": (-16, -4, "end"), "T03": (-14, -8, "end"), "T04": (18, -4, "start"),
 "T05": (-16, 2, "end"), "T06": (18, 6, "start"), "T07": (18, -2, "start"), "T08": (18, 4, "start"),
 "T09": (18, 4, "start"),
}
COR = {"p": "#8a2c1a", "j": "#1b6b4a", "t": "#1f4e79"}
W, H = 660, 950
CX, CY = 330, 720


def xy(lat, lon):
    px = CX + (lon - LON0) * 85000.0 * SCALE
    py = CY - (lat - LAT0) * 111320.0 * SCALE
    return px, py


def svg_mapa():
    d = {i[0]: i for i in PONTOS}
    p = [f'<svg class="mapa-eixo" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Mapa do eixo: Cidade Proibida, Jingshan e Tiananmen" '
         f'font-family="system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif">']
    p.append("""<defs>
<marker id="seta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M0 0 L10 5 L0 10 z" fill="#8a2c1a"/></marker>
<marker id="seta-j" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M0 0 L10 5 L0 10 z" fill="#1b6b4a"/></marker>
<marker id="seta-t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M0 0 L10 5 L0 10 z" fill="#1f4e79"/></marker>
</defs>""")
    p.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fdfaf4" rx="14"/>')

    def box(lat1, lon1, lat2, lon2, fill, stroke):
        x1, y1 = xy(lat2, lon1); x2, y2 = xy(lat1, lon2)
        p.append(f'<rect x="{min(x1,x2):.0f}" y="{min(y1,y2):.0f}" width="{abs(x2-x1):.0f}" height="{abs(y2-y1):.0f}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="1.4" rx="8" opacity=".85"/>')
    box(39.9114, 116.3883, 39.9217, 116.3957, "#f6ecdf", "#c9a37a")
    box(39.9227, 116.3918, 39.9269, 116.3980, "#e6f1e6", "#1b6b4a")
    box(39.8980, 116.3859, 39.9096, 116.3959, "#e7eef6", "#1f4e79")

    def lab(x, y, txt, fill, size=12, anchor="start"):
        p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" font-weight="700" fill="{fill}" '
                 f'text-anchor="{anchor}">{txt}</text>')
    lab(30, 640, "故宫 · Cidade Proibida", "#8a5a2b")
    lab(30, 350, "景山公园 · Jingshan", "#1b6b4a")
    lab(24, 800, "天安门广场 · Praça", "#1f4e79")

    x0, y0 = xy(39.9258, LON0); _, y1 = xy(39.8982, LON0)
    p.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x0:.0f}" y2="{y1:.0f}" stroke="#ead9c3" '
             f'stroke-width="3" stroke-dasharray="6 7"/>')

    def rota(ids, color, marker):
        pts = [xy(d[k][1], d[k][2]) for k in ids]
        for a, b in zip(pts, pts[1:]):
            p.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
                     f'stroke="{color}" stroke-width="2.4" marker-end="url(#{marker})" opacity=".85"/>')
    rota(ROTA_P, "#8a2c1a", "seta")
    rota(ROTA_J, "#1b6b4a", "seta-j")
    rota(ROTA_T, "#1f4e79", "seta-t")

    for pid, lat, lon, rot, g, n in PONTOS:
        x, y = xy(lat, lon)
        dx, dy, anch = POS[pid]
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9.5" fill="{COR[g]}" stroke="#fff" stroke-width="1.8"/>')
        p.append(f'<text x="{x:.1f}" y="{y+3.6:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">{n}</text>')
        p.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anch}" font-size="11.5" fill="#221c18">{rot}</text>')

    xa, ya = xy(39.9213, 116.3906)
    p.append(f'<text x="{xa-18:.0f}" y="{ya+30:.0f}" text-anchor="end" font-size="10.5" fill="#6b5d52">↳ almoço 地安门 (Di\'anmen), 1,2 km</text>')
    xb, yb = xy(39.8989, 116.3925)
    p.append(f'<text x="{xb+18:.0f}" y="{yb+30:.0f}" text-anchor="start" font-size="10.5" fill="#6b5d52">↳ 14:00 linha 8: 什刹海 (Shichahai) → 前门 (Qianmen)</text>')
    p.append(f'<text x="{xb+18:.0f}" y="{yb+44:.0f}" text-anchor="start" font-size="10.5" fill="#6b5d52">entrada portão 07 (sul, oeste)</text>')

    leg = [("p", "Cidade Proibida (01)"), ("j", "Parque Jingshan (31/12)"), ("t", "Praça Tiananmen (01)")]
    lx, ly = 18, 26
    for g, t in leg:
        p.append(f'<circle cx="{lx+8}" cy="{ly}" r="8" fill="{COR[g]}"/>')
        p.append(f'<text x="{lx+22}" y="{ly+4}" font-size="11" font-weight="600" fill="#221c18">{t}</text>')
        lx += 22 + 6.4 * len(t) + 14
    p.append(f'<text x="{W-16}" y="30" text-anchor="end" font-size="12" font-weight="700" fill="#6b5d52">N ↑</text>')
    p.append(f'<line x1="{W-30-300*SCALE:.0f}" y1="{H-30}" x2="{W-30}" y2="{H-30}" stroke="#6b5d52" stroke-width="1.5"/>')
    p.append(f'<text x="{W-30-150*SCALE:.0f}" y="{H-36}" text-anchor="middle" font-size="10" fill="#6b5d52">300 m</text>')
    p.append(f'<text x="20" y="{H-14}" font-size="10" fill="#a9906b">中轴线 — eixo central, linha pontilhada</text>')
    p.append("</svg>")
    return "\n".join(p)


if __name__ == "__main__":
    open("mapa.html", "w", encoding="utf-8").write(
        "<html><body style='margin:0;background:#fff'>" + svg_mapa() + "</body></html>")
    print("ok", len(PONTOS))
