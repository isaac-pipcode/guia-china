# -*- coding: utf-8 -*-
"""Áudio tour 2 — Parque Jingshan (景山公园), visita de 31/12."""

SLUG = {"00": "abertura", "01": "wansuimen", "02": "chongzhen", "03": "wuting",
        "04": "wanchunting", "05": "zhongzhouzhan", "06": "shouhuangdian", "07": "meishan"}

PARADAS = [
 dict(id="00", slug="abertura", titulo="Abertura — 景山公园 (Jingshan Gongyuan)", dur="1:05", texto=(
  "Trinta e um de dezembro. Vocês estão no 景山公园, Jingshan Gongyuan, o Parque do Monte da Vista, o morro que fica "
  "imediatamente ao norte da Cidade Proibida. Ele tem quarenta e cinco metros e setenta de altura — não é muito, mas é o "
  "ponto mais alto de todo o eixo central de Pequim, e por isso a vista daqui é a mais famosa da cidade. O parque tem vinte e "
  "três hectares, custa dois yuan e abre das seis e meia da manhã às oito da noite. A subida leva quinze minutos e não tem "
  "mistério. Esta é a faixa de abertura: são oito paradas, uma por ponto, e vocês podem ouvir enquanto caminham.")),
 dict(id="01", slug="wansuimen", titulo="万岁门 (Wansui Men) e 绮望楼 (Qiwanglou)", dur="1:05", texto=(
  "Vocês entraram pelo 万岁门, Wansui Men, o Portão dos Dez Mil Anos, na face sul. O nome é o antigo nome do morro, "
  "万岁山, Wansui Shan: em chinês, dez mil anos é o pedido de longevidade que se fazia ao imperador. À esquerda de quem sobe "
  "está o 绮望楼, Qiwanglou, o Pavilhão da Vista Deslumbrante, construído em mil setecentos e cinquenta, um sobrado de dois "
  "andares com terraço de mármore. No século dezoito, este prédio servia de escola: aqui estudavam os filhos das famílias "
  "manchus das oito bandeiras, e o pavilhão era também lugar de culto a Confúcio. Hoje tem exposição. Do terraço se vê o "
  "telhado do portão e, atrás, a linha da Cidade Proibida. Subam pela esquerda.")),
 dict(id="02", slug="chongzhen", titulo="崇祯自缢处 (Chongzhen Ziyichu)", dur="1:20", texto=(
  "Na encosta leste há uma árvore só, cercada por uma plataforma de pedra. É o 崇祯自缢处, Chongzhen Ziyichu, o lugar "
  "onde, segundo a tradição, se enforcou o último imperador Ming. A data: vinte e cinco de abril de mil seiscentos e "
  "quarenta e quatro. Naquele dia as forças de Li Zicheng entraram em Pequim; Zhu Youjian, o imperador Chongzhen, mandou "
  "as mulheres da corte se matarem, tentou fugir e não achou saída, e subiu este morro. A árvore original virou lenda: os "
  "Qing a chamaram de 罪槐, 'a árvore culpada', e a prenderam com correntes, para que os príncipes descessem dos cavalos ao "
  "passar. Aquela árvore morreu; a que está aqui foi replantada em mil novecentos e noventa e seis, mas o lugar e a placa "
  "continuam. É o lado mais trágico de duas mil e catorze anos de império.")),
 dict(id="03", slug="wuting", titulo="五亭 (Wuting) — as cinco pavilhões", dur="1:10", texto=(
  "A encosta é coroada por cinco pavilhões alinhados na crista, os 五亭, Wuting, todos de mil setecentos e cinquenta, ano "
  "em que Qianlong reformou o parque. De leste para oeste: o 周赏亭, Zhoushangting; o 观妙亭, Guanmiaoting; o 万春亭, "
  "Wanchun Ting, no centro; o 辑芳亭, Jifangting; e o 富览亭, Fulanting. Cada um guardava uma estátua de cobre dourado "
  "de um dos cinco budas das cinco direções — e cada um tem uma forma diferente: dois são redondos, dois octogonais, o do "
  "centro é quadrado de três camadas. Em mil novecentos, na Guerra das Oito Nações, tropas estrangeiras subiram o morro e "
  "levaram quatro dos cinco budas; o quinto foi destruído depois. O que vocês veem hoje no 万春亭 foi refundido em mil "
  "novecentos e noventa e oito. Só a vista compensa.")),
 dict(id="04", slug="wanchunting", titulo="万春亭 (Wanchun Ting) — o topo", dur="1:25", texto=(
  "Vocês estão no 万春亭, Wanchun Ting, o Pavilhão das Dez Mil Primaveras, no topo: quarenta e cinco metros e setenta "
  "sobre o nível da cidade, o ponto mais alto do eixo. Aqui está, oficialmente, o centro geográfico de Pequim — e é a "
  "rampa de visão de toda a cidade: para o sul, o oceano de telhados dourados da Cidade Proibida, com o 正阳门, Zhengyangmen, "
  "ao fundo; para o oeste, o lago 北海, Beihai, e a estupa branca; para o norte, a linha reta da 地安门大街, Di'anmen, até o "
  "鼓楼, Gulou, e o 钟楼, Zhonglou, o Tambor e o Sino; para o leste, os torres de vidro de 国贸, Guomao. O pavilhão é "
  "quadrado, de três camadas, com telhado pontiagudo — o único dos cinco nesse formato. Aquele ponto marrom no chão, "
  "agora: é o marco do eixo. Hoje custou dois yuan e trezentos degraus.")),
 dict(id="05", slug="zhongzhouzhan", titulo="中轴线 (Zhong Zhou Xian) — o eixo de Pequim", dur="1:15", texto=(
  "O que vocês estão vendo é o motivo de o 景山 existir onde existe: o 中轴线, eixo central de Pequim. Uma linha de sete "
  "quilômetros e oito, do 钟鼓楼, o tambor e o sino, no norte, até o 永定门, Yongdingmen, no sul, passando pela Cidade "
  "Proibida, a praça 天安门, o 毛主席纪念堂 e o 前门. É a coluna vertebral da cidade desde aproximadamente o século treze, e "
  "foi feita para saber-se que existe um centro do mundo. O 景山 é o ponto mais alto dessa linha — é dezessete metros mais "
  "alto que o terraço da Cidade Proibida. Em julho de dois mil e vinte e quatro, a UNESCO inscreveu a 'Beijing Central "
  "Axis' na lista do patrimônio mundial, e o texto do dossiê cita exatamente este morro. Se vocês quiserem, desçam pelo "
  "lado leste: dá para ver as torres de esquina do palácio e o fosso congelado.")),
 dict(id="06", slug="shouhuangdian", titulo="寿皇殿 (Shouhuangdian) — o salão dos ancestrais", dur="1:15", texto=(
  "Do lado norte, fora do eixo do morro, está o 寿皇殿, Shouhuangdian, o Salão da Longevidade Imperial: um complexo de "
  "templos que Qianlong reconstruiu em mil setecentos e quarenta e nove, exatamente na linha do eixo. É aqui que os Qing "
  "guardavam os retratos e as tábuas dos oito imperadores de Kangxi a Guangxu — as visitas do imperador à cidade passavam "
  "por aqui, e as cerimônias de fim de ano e de aniversário se faziam nesta sala. O edifício é de nove vãos, telhado "
  "duplo de cerâmica amarela, com terraço de mármore. Ficou fechado por décadas, restaurado e reaberto em dois mil e "
  "dezoito; hoje tem uma exposição sobre o eixo central e fecha às segundas. Vale a visita: é o menos frequentado dos "
  "grandes salões da cidade.")),
 dict(id="07", slug="meishan", titulo="煤山 (Meishan) — o monte de carvão", dur="1:00", texto=(
  "Para terminar, a origem do nome mais antigo: 煤山, Meishan, 'monte de carvão'. A tradição diz que esta colina nasceu "
  "das terras escavadas quando se abriram os fossos e os lagos do palácio, no século quinze — e que os mongóis da dinastia "
  "Yuan já guardavam aqui o carvão para o inverno, daí o apelido. O nome 景山, 'montanha da vista', só veio em mil "
  "seiscentos e cinquenta e cinco, com os Qing: 景 em chinês antigo quer dizer 'alto, grandioso', como nos versos do Livro "
  "das Odes. Saída: vocês vão descer pelo portão norte, caminhar cinco minutos até a 地安门, Di'anmen, e comer ali. Se "
  "tiverem tempo, o 什刹海, Shichahai, o lago, fica bem ao lado. Fim do passeio.")),
]
