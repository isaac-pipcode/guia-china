# -*- coding: utf-8 -*-
"""Caderno de Mandarim — dados das lições por situação (usado pelo site e pelo PDF)."""

CAPITULOS = [
 dict(
  id="pinyin", titulo="Como ler o pinyin", sub="A base de tudo: he o h, e os três pares",
  audio="01_pinyin.mp3", dur="3:57",
  intro="Antes das situações, a pronúncia. É o que resolve metade da dificuldade.",
  itens=[],
  notas="""
<ul class="list">
<li><b>O h do pinyin não é sopro: é língua enrolada.</b> Sem h, a língua vai para a frente, atrás dos dentes de baixo, e o som fica fino.</li>
<li><b>j</b> = “dj” de dia, sem vibrar <span class="zh">鸡 jī</span> · <b>q</b> = “tch” de tchau, com sopro <span class="zh">七 qī</span> · <b>x</b> = “ch” de xícara, mais fino <span class="zh">西 xī</span></li>
<li><b>zh</b> = j enrolado <span class="zh">知 zhī</span> · <b>ch</b> = tch enrolado <span class="zh">吃 chī</span> · <b>sh</b> = “sh” do inglês enrolado <span class="zh">师 shī</span></li>
<li><b>z</b> = “ds” · <b>c</b> = “ts” · <b>s</b> = “s”: <span class="zh">早餐 zǎocān</span> · <span class="zh">套餐 tàocān</span> · <span class="zh">四川 Sìchuān</span></li>
<li>Depois de z, c, s, zh, ch, sh o <b>i</b> é quase mudo (um zumbido): <span class="zh">知 吃 师 字 次 四</span></li>
<li>Depois de j, q, x, y o <b>u</b> soa <b>ü</b>: <span class="zh">去 qù</span> · <span class="zh">旅游 lǚyóu</span> · <span class="zh">需要 xūyào</span> · <span class="zh">女儿 nǚ'ér</span></li>
<li><b>Tons mudam o lugar:</b> 山西 Shānxī ≠ 陕西 Shǎnxī · 西安 Xī'ān · 重庆 Chóngqìng</li>
<li><b>Cidades:</b> <span class="zh">北京 上海 西安 重庆 张家界 成都 长沙 南京</span></li>
<li><b>Rua:</b> <span class="zh">车站 chēzhàn</span> · <span class="zh">火车站 huǒchēzhàn</span> · <span class="zh">北京南站</span> · <span class="zh">地铁站 dìtiězhàn</span> · <span class="zh">机场 jīchǎng</span> · <span class="zh">酒店 jiǔdiàn</span> · <span class="zh">洗手间 xǐshǒujiān</span></li>
</ul>"""),
 dict(
  id="hotel", titulo="No hotel", sub="Check-in, quarto, bagagem, táxi", audio="02_hotel.mp3", dur="",
  intro="Chegada, quarto e saída. O nome do hotel e o número da reserva a gente mostra na tela.",
  itens=[
   ("你好，我预订了房间。", "Nǐ hǎo, wǒ yùdìng le fángjiān.", "Olá, tenho uma reserva."),
   ("两个双床房。", "Liǎng gè shuāngchuáng fáng.", "Dois quartos com duas camas de solteiro."),
   ("可以提前入住吗？", "Kěyǐ tíqián rùzhù ma?", "Posso fazer o check-in mais cedo?"),
   ("可以寄存行李吗？", "Kěyǐ jìcún xíngli ma?", "Posso deixar a bagagem guardada?"),
   ("几点退房？", "Jǐ diǎn tuìfáng?", "A que horas é o check-out?"),
   ("有无线网络吗？密码是多少？", "Yǒu wúxiàn wǎngluò ma? Mìmǎ shì duōshao?", "Tem Wi-Fi? Qual é a senha?"),
   ("还有热水吗？", "Hái yǒu rèshuǐ ma?", "Ainda tem água quente?"),
   ("可以多给一条毛巾吗？", "Kěyǐ duō gěi yī tiáo máojīn ma?", "Pode dar mais uma toalha?"),
   ("空调不工作了。", "Kōngtiáo bù gōngzuò le.", "O ar-condicionado não está funcionando."),
   ("早餐几点开始？", "Zǎocān jǐ diǎn kāishǐ?", "A que horas começa o café da manhã?"),
   ("请帮我叫一辆出租车。", "Qǐng bāng wǒ jiào yī liàng chūzūchē.", "Por favor, chame um táxi para mim."),
  ]),
 dict(
  id="bar", titulo="No bar e no restaurante", sub="Mesa, cardápio, pedido, conta", audio="03_bar.mp3", dur="",
  intro="Do “mesa para quatro” até a conta. As duas palavras que mais salvam: 不要辣 e 打包.",
  itens=[
   ("四位。", "Sì wèi.", "Mesa para quatro."),
   ("有靠窗的座位吗？", "Yǒu kào chuāng de zuòwèi ma?", "Tem mesa junto à janela?"),
   ("请给我菜单。", "Qǐng gěi wǒ càidān.", "O cardápio, por favor."),
   ("有英文菜单吗？", "Yǒu Yīngwén càidān ma?", "Tem cardápio em inglês?"),
   ("你推荐什么？", "Nǐ tuījiàn shénme?", "O que você recomenda?"),
   ("不要辣。", "Bù yào là.", "Sem pimenta."),
   ("我不吃猪肉。", "Wǒ bù chī zhūròu.", "Não como carne de porco."),
   ("两瓶啤酒。", "Liǎng píng píjiǔ.", "Duas garrafas de cerveja."),
   ("一杯热水。", "Yī bēi rèshuǐ.", "Um copo de água quente."),
   ("很好吃！", "Hěn hǎochī!", "Está muito gostoso!"),
   ("买单。", "Mǎidān.", "A conta, por favor."),
   ("可以扫码支付吗？", "Kěyǐ sǎomǎ zhīfù ma?", "Posso pagar pelo QR code?"),
   ("打包。", "Dǎbāo.", "Para viagem (embalar)."),
  ]),
 dict(
  id="compras", titulo="Fazendo compras", sub="Preço, tamanho, pagamento, recibo", audio="04_compras.mp3", dur="",
  intro="Perguntar o preço, pechinchar de leve, provar e pagar.",
  itens=[
   ("多少钱？", "Duōshao qián?", "Quanto custa?"),
   ("太贵了。", "Tài guì le.", "Está caro demais."),
   ("可以便宜一点吗？", "Kěyǐ piányi yīdiǎn ma?", "Pode fazer um pouco mais barato?"),
   ("有大一号吗？", "Yǒu dà yī hào ma?", "Tem um número maior?"),
   ("可以试穿吗？", "Kěyǐ shìchuān ma?", "Posso experimentar?"),
   ("有别的颜色吗？", "Yǒu bié de yánsè ma?", "Tem outra cor?"),
   ("我买了。", "Wǒ mǎi le.", "Vou levar."),
   ("可以刷信用卡吗？", "Kěyǐ shuā xìnyòngkǎ ma?", "Aceita cartão de crédito?"),
   ("有袋子吗？", "Yǒu dàizi ma?", "Tem sacola?"),
   ("我要收据。", "Wǒ yào shōujù.", "Quero o recibo."),
   ("可以在哪里退税？", "Kěyǐ zài nǎlǐ tuìshuì?", "Onde posso pedir a devolução de imposto?"),
  ]),
 dict(
  id="transporte", titulo="Transporte", sub="Metrô, trem, táxi, endereço", audio="05_transporte.mp3", dur="",
  intro="Metrô, trem e táxi. Para o motorista, o essencial é mostrar o endereço e pedir para parar.",
  itens=[
   ("地铁站在哪儿？", "Dìtiězhàn zài nǎr?", "Onde fica a estação de metrô?"),
   ("去天安门怎么走？", "Qù Tiān'ānmén zěnme zǒu?", "Como vou para Tiananmen?"),
   ("坐几号线？", "Zuò jǐ hào xiàn?", "Qual linha eu pego?"),
   ("要换乘吗？", "Yào huànchéng ma?", "Preciso trocar de linha?"),
   ("到那里要多久？", "Dào nàlǐ yào duōjiǔ?", "Quanto tempo leva até lá?"),
   ("一张票多少钱？", "Yī zhāng piào duōshao qián?", "Quanto custa um bilhete?"),
   ("请送我到这个地址。", "Qǐng sòng wǒ dào zhège dìzhǐ.", "Por favor, me leve a este endereço."),
   ("在这里停，谢谢。", "Zài zhèlǐ tíng, xièxie.", "Pare aqui, por favor."),
   ("打表吗？", "Dǎ biǎo ma?", "Usa o taxímetro?"),
   ("我要去机场。", "Wǒ yào qù jīchǎng.", "Quero ir ao aeroporto."),
  ]),
 dict(
  id="ingressos", titulo="Ingressos e passeios", sub="Bilheteria, horário, reserva, saída", audio="06_ingressos.mp3", dur="",
  intro="Na bilheteria e na entrada dos parques. A primeira é a frase que já decoramos.",
  itens=[
   ("你好，我们四个人，请问现在还有票吗？", "Nǐ hǎo, wǒmen sì gè rén, qǐngwèn xiànzài hái yǒu piào ma?", "Olá, somos quatro — com licença, ainda há ingressos."),
   ("四张票。", "Sì zhāng piào.", "Quatro ingressos."),
   ("今天开门吗？", "Jīntiān kāimén ma?", "Abre hoje?"),
   ("几点开门？", "Jǐ diǎn kāimén?", "A que horas abre?"),
   ("要预约吗？", "Yào yùyuē ma?", "Precisa reservar?"),
   ("可以在网上买吗？", "Kěyǐ zài wǎngshàng mǎi ma?", "Dá para comprar online?"),
   ("学生票。", "Xuéshēng piào.", "Ingresso de estudante."),
   ("有英文讲解器吗？", "Yǒu Yīngwén jiǎngjiěqì ma?", "Tem áudio-guia em inglês?"),
   ("出口在哪儿？", "Chūkǒu zài nǎr?", "Onde fica a saída?"),
   ("有寄存处吗？", "Yǒu jìcún chù ma?", "Tem guarda-volumes?"),
  ]),
 dict(
  id="emergencia", titulo="Emergência", sub="Saúde, farmácia, polícia, passaporte", audio="07_emergencia.mp3", dur="",
  intro="Para quando algo dá errado. Frases curtas, para falar devagar ou mostrar na tela.",
  itens=[
   ("帮帮我！", "Bāng bang wǒ!", "Me ajude!"),
   ("我需要看医生。", "Wǒ xūyào kàn yīshēng.", "Preciso ver um médico."),
   ("最近的医院在哪儿？", "Zuìjìn de yīyuàn zài nǎr?", "Onde fica o hospital mais próximo?"),
   ("最近的药店在哪儿？", "Zuìjìn de yàodiàn zài nǎr?", "Onde fica a farmácia mais próxima?"),
   ("我肚子疼。", "Wǒ dùzi téng.", "Estou com dor de barriga."),
   ("我发烧。", "Wǒ fāshāo.", "Estou com febre."),
   ("我对青霉素过敏。", "Wǒ duì qīngméisù guòmǐn.", "Tenho alergia a penicilina."),
   ("我的护照丢了。", "Wǒ de hùzhào diū le.", "Perdi meu passaporte."),
   ("请报警。", "Qǐng bào jǐng.", "Chame a polícia."),
   ("请叫救护车。", "Qǐng jiào jiùhùchē.", "Chame uma ambulância."),
  ]),
]

def total_frases():
    return sum(len(c["itens"]) for c in CAPITULOS)
