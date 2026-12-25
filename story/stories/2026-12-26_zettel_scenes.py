from lib import *
import math
R=np.random.default_rng
out=lambda s:arr(s)[...,:3]
def add(c,f):
    c.save(); c.set_operator(cairo.OPERATOR_ADD); f(); c.restore()
def line(c,pts,w,h,a=1):
    rgb(c,h,a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
def ell(c,x,y,rx,ry,h,a=1): rgb(c,h,a); c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
# ---------- Personen mit Gesicht ----------
WHO={'krause':dict(skin='E0A98A',hair='3A2A22',top='7A1F2E',tie='D9B25A',brow=1),'falk':dict(skin='E6BC9C',hair='E9ECEF',top='4F6B52',glass=1,old=1),'suit':dict(skin='E6BC9C',hair='E9ECEF',top='23304F',glass=1,old=1,tie='C6FF3D'),'ich':dict(skin='D9A27E',hair='2B1F1A',top='3E6FA8'),'sohn':dict(skin='E0A98A',hair='8A5A34',top='D9822B'),'anw':dict(skin='B87A55',hair='1E1614',top='2B2F3E',long=1),'frau':dict(skin='E6BC9C',hair='A8542E',top='8E4A7E',long=1),'kind':dict(skin='D9A27E',hair='2B1F1A',top='E3B93A'),'tuer':dict(skin='A86B48',hair='15110F',top='101218',tie='101218')}
def bust(c,x,y,s,who,mood='n',look=0,tear=False):
    """Oberkoerper; x,y = Gesichtsmitte, Kopfhoehe ~230*s"""
    w=WHO[who]; c.save(); c.translate(x,y); c.scale(s,s)
    if w.get('long'): rgb(c,w['hair']); rr(c,-112,-120,224,300,90); c.fill()
    rgb(c,w['skin']); c.rectangle(-36,80,72,90); c.fill(); rgb(c,'000000',.18); c.rectangle(-36,100,72,26); c.fill()
    lin(c,0,140,0,560,(0,w['top'],1),(1,'0A0D16',1)); c.move_to(-60,140); c.curve_to(-190,160,-225,220,-235,330); c.line_to(-250,700); c.line_to(250,700); c.line_to(235,330); c.curve_to(225,220,190,160,60,140); c.curve_to(30,176,-30,176,-60,140); c.fill()
    if w.get('tie'):
        rgb(c,'EEF1F6'); c.move_to(-56,142); c.line_to(56,142); c.line_to(0,330); c.close_path(); c.fill(); rgb(c,w['tie']); c.move_to(-16,165); c.line_to(16,165); c.line_to(24,300); c.line_to(0,340); c.line_to(-24,300); c.close_path(); c.fill()
        rgb(c,w['top']); 
        for q in(-1,1): c.move_to(q*58,138); c.line_to(q*110,170); c.line_to(q*4,360); c.close_path(); c.fill()
    for q in(-1,1): ell(c,q*98,8,18,28,w['skin'])
    ell(c,0,0,98,118,w['skin'])
    rgb(c,w['hair'])
    if w.get('old'):
        for q in(-1,1): ell(c,q*92,-34,22,44,w['hair'])
        c.move_to(-70,-88); c.curve_to(-30,-128,40,-126,72,-86); c.curve_to(30,-104,-30,-104,-70,-88); c.fill()
    else: c.move_to(-104,-10); c.curve_to(-128,-160,120,-172,104,-10); c.curve_to(92,-52,60,-74,20,-70); c.curve_to(-30,-66,-80,-60,-104,-10); c.fill()
    lx=look*9
    for q in(-1,1):
        ell(c,q*38,-4,17,12 if mood!='a' else 9,'FFFFFF'); ell(c,q*38+lx,-3,8,9,'1A1512')
        d={'s':(10,6),'a':(10,-8),'n':(0,0),'h':(3,1) if who not in('krause',) else (-9,-6),'o':(9,-3)}[mood]; line(c,[(q*18,-32-d[0]*1.0+(8 if mood=='a' else 0)),(q*60,-32+d[1])],9,w['hair'] if not w.get('old') else 'C9CED6')
    line(c,[(0,6),(9,34),(-4,37)],5,'000000',.25)
    rgb(c,'7A2E2A'); c.set_line_width(8); c.set_line_cap(1)
    if mood=='s': c.arc(0,84,28,pi*1.15,pi*1.85); c.stroke()
    elif mood=='n': c.move_to(-24,66); c.line_to(24,66); c.stroke()
    elif mood=='o': ell(c,0,70,15,20,'5A1F1C')
    elif mood=='h': c.move_to(-38,54); c.curve_to(-24,96,24,96,38,54); c.close_path(); c.fill(); rgb(c,'FFFFFF'); c.rectangle(-28,56,56,9); c.fill()
    else: c.move_to(-28,72); c.curve_to(0,80,20,70,36,54); c.stroke()
    if w.get('glass'):
        rgb(c,'2A2D33'); c.set_line_width(6)
        for q in(-1,1): c.arc(q*38,-3,28,0,2*pi); c.stroke()
        c.move_to(-10,-5); c.line_to(10,-5); c.stroke()
    if tear:
        for q in(-1,1): ell(c,q*44,30,7,12,'9AD4FF',.95); ell(c,q*48,56,5,9,'9AD4FF',.8)
    c.restore()
def full(c,x,y,s,who,arm=0):
    w=WHO[who]; ell(c,x,y,80*s,12*s,'000000',.4); c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1): line(c,[(q*15,-135),(q*18,-14)],27,'1B2233'); 
    for a in(-26,8): rgb(c,'0C0E15'); rr(c,a-6,-14,32,14,6); c.fill()
    if w.get('long'): rgb(c,w['hair']); rr(c,-28,-300,56,80,24); c.fill()
    rgb(c,w['top']); c.move_to(-36,-232); c.curve_to(-20,-246,20,-246,36,-232); c.line_to(38,-120); c.line_to(-38,-120); c.close_path(); c.fill()
    line(c,[(-35,-222),(-46,-165),(-42,-128)],22,w['top']); ell(c,-42,-116,10,10,w['skin'])
    if arm: q=1 if arm>0 else -1; line(c,[(q*35,-222),(q*62,-190),(q*104,-196)],22,w['top']); ell(c,q*118,-196,11,11,w['skin'])
    if arm<=0: 
        if arm<0: line(c,[(35,-222),(46,-165),(42,-128)],22,w['top'])
        else: line(c,[(35,-222),(46,-165),(42,-128)],22,w['top']); ell(c,42,-116,10,10,w['skin'])
    if w.get('tie'): rgb(c,'EEF1F6'); c.move_to(-14,-240); c.line_to(14,-240); c.line_to(0,-190); c.fill(); line(c,[(0,-232),(0,-180)],7,w['tie'])
    rgb(c,w['skin']); c.rectangle(-8,-252,16,18); c.fill(); ell(c,0,-272,22,26,w['skin'])
    rgb(c,w['hair'])
    if w.get('old'): ell(c,-20,-280,6,12,w['hair']); ell(c,20,-280,6,12,w['hair']); c.arc(0,-284,18,pi*1.15,pi*1.85); c.fill()
    else: c.arc(0,-278,25,pi*.98,pi*2.02); c.fill()
    for q in(-1,1): ell(c,q*8,-270,2.6,3.2,'1A1512')
    line(c,[(-6,-258),(6,-258)],2.5,'7A2E2A'); c.restore()
# ---------- Kulissen ----------
def hall(c,dark=False):
    a,b=('2A3350','1A2036') if not dark else ('121726','0A0D18'); lin(c,0,0,0,1350,(0,a,1),(1,b,1)); c.rectangle(0,0,W,1350); c.fill(); lin(c,0,1350,0,H,(0,'3A2D26' if not dark else '15110F',1),(1,'0E0B0C',1)); c.rectangle(0,1350,W,570); c.fill(); rgb(c,'000000',.25); c.rectangle(0,1330,W,22); c.fill()
def door(c,x,y,w,h,col='6B4630'):
    rgb(c,'1B1410'); c.rectangle(x-16,y-16,w+32,h+16); c.fill(); lin(c,x,0,x+w,0,(0,col,1),(1,'3C261A',1)); c.rectangle(x,y,w,h); c.fill(); rgb(c,'000000',.18)
    for a,b in((.1,.06),(.1,.54)): rr(c,x+w*a,y+h*b,w*.8,h*.4,8); c.fill()
    ell(c,x+w*.9,y+h*.52,w*.035,w*.035,'E0B860')
def paper(c,x,y,w,h,rot=0,lines=0,big=None):
    c.save(); c.translate(x+w/2,y+h/2); c.rotate(rot); rgb(c,'000000',.35); c.rectangle(-w/2+8,-h/2+10,w,h); c.fill(); rgb(c,'F4EFE2'); c.rectangle(-w/2,-h/2,w,h); c.fill()
    for i in range(lines): rgb(c,'39435F',.7); c.rectangle(-w*.38,-h*.34+i*h*.68/lines,w*(.76 if i%3 else .6),max(2,h*.022)); c.fill()
    c.restore()
def text(im,items):
    i=Image.fromarray(im); d=ImageDraw.Draw(i)
    for x,y,t,sz,w,col,an in items: d.text((x,y),t,font=F(sz,w),fill=col,anchor=an)
    return np.asarray(i).copy()
def tape(c,x,y,r): c.save(); c.translate(x,y); c.rotate(r); rgb(c,'E8D9A0',.75); c.rectangle(-46,-15,92,30); c.fill(); c.restore()
def door_note():
    s,c=surf(W,H); hall(c); glow(c,540,250,800,'FFD9A0',.45); door(c,270,330,540,1020); paper(c,420,560,240,310,-.05,5); tape(c,540,562,-.05); return out(s)
def note_txt(l1,l2,l3,sig):
    s,c=surf(W,H); lin(c,0,0,W,0,(0,'6B4630',1),(1,'3C261A',1)); c.paint(); rgb(c,'000000',.15); rr(c,60,1330,960,560,20); c.fill(); paper(c,140,370,800,860); tape(c,540,372,.04); im=out(s)
    return text(im,[(540,560,l1,86,'Black',DK,'mm'),(540,730,l2,62,'Bold',(170,30,40),'mm'),(540,820,l3,62,'Bold',(170,30,40),'mm'),(860,1100,sig,58,'BoldItalic',(40,60,130),'rm')])
def note_close(): return note_txt('Sie ziehen aus.','Bis zum 31. Dezember,','Mitternacht.','Krause')
def note_end(): return note_txt('Sie ziehen aus.','Pech gehabt.','','Das Haus')
def portrait(who,mood,bg='10172B',g='FFC070',tear=False,look=0,s=1.75):
    S,c=base(bg,'070A14'); glow(c,540,700,820,g,.4); bust(c,540,700,s,who,mood,look,tear); return out(S)
def krause(): return portrait('krause','a','2A0F18','FF6A5A')
def krause_h(): return portrait('krause','h','2A0F18','FF6A5A')
def krause_o(): return portrait('krause','o','2A0F18','FF6A5A')
def falk_cry(): return portrait('falk','s','101B2B','9AB8FF',True)
def falk(): return portrait('falk','n','1A2420','FFC070')
def falk_o(): return portrait('falk','o','1A2420','FFD890')
def falk_joy(): return portrait('falk','h','2B2412','FFD060',True)
def falk_suit(): return portrait('suit','h','14203A','FFC070')
def falk_suit_n(): return portrait('suit','n','0C1428','8FA8E0',look=1)
def ich_o(): return portrait('ich','o','0C1428','8FA8E0')
def ich_n(): return portrait('ich','n','101B2B','FFC070')
def sohn_o(): return portrait('sohn','o','101B2B','FFC070')
def sohn_n(): return portrait('sohn','n','101B2B','FFC070',look=-1)
def anw(): return portrait('anw','n','2A2018','FFD9A0')
def falk_note():
    s,c=base('101B2B','070A14'); glow(c,540,700,820,'9AB8FF',.4); bust(c,540,640,1.6,'falk','s',0,True); paper(c,390,1000,300,330,.06,5); ell(c,398,1190,40,30,'E6BC9C'); ell(c,690,1200,40,30,'E6BC9C'); return out(s)
def talk(a,ma,b,mb,bg='10172B',g='FFC070'):
    s,c=base(bg,'070A14'); glow(c,540,600,800,g,.35); bust(c,290,760,1.25,a,ma,1); bust(c,800,760,1.25,b,mb,-1); return out(s)
def falk_ich(): return talk('falk','n','ich','o')
def ich_krause(): return talk('suit','n','krause','a','1A0F20','FF8A6A')
def ich_krause2(): return talk('ich','a','krause','h','1A0F20','FF8A6A')
def sohn_krause(): return talk('sohn','o','krause','o','1A0F20','FF8A6A')
def ich_sohn(): return talk('ich','n','sohn','n')
def corridor():
    s,c=surf(W,H); hall(c); 
    for i,x in enumerate((40,390,740)): door(c,x,520,300,830); paper(c,x+85,700,130,170,(-1)**i*.05,4); tape(c,x+150,702,0); glow(c,x+150,430,260,'FFD9A0',.5)
    return out(s)
def house(mode='n'):
    ruin=mode=='ruin'; s,c=base({'gold':'1B2550'}.get(mode,'0A1022') if not ruin else '4A5568',{'gold':'5A3B4A'}.get(mode,'1A2340') if not ruin else 'A8957C')
    r=R(4)
    if not ruin:
        for _ in range(70): ell(c,r.uniform(0,W),r.uniform(0,700),2,2,'FFFFFF',r.uniform(.2,.8))
    for x,w,h in((-40,240,640),(880,260,720)): rgb(c,'0C1224' if not ruin else '6E6A66'); c.rectangle(x,1240-h,w,h); c.fill()
    if mode=='gold': glow(c,540,800,900,'FFC850',.55)
    lin(c,200,0,880,0,(0,'7E4A3A' if not ruin else '8C7B6C',1),(1,'56302A' if not ruin else '6A5C52',1)); c.rectangle(210,430,660,810); c.fill()
    if not ruin: rgb(c,'2E2430'); c.move_to(170,430); c.line_to(300,290); c.line_to(780,290); c.line_to(910,430); c.close_path(); c.fill()
    else: rgb(c,'4A5568'); c.move_to(210,425); [c.line_to(210+i*66,425+[0,90,30,130,60,20,110,40,150,50,0][i]) for i in range(11)]; c.close_path(); c.fill()
    for k in range(4):
        for j,x in enumerate((270,620)):
            y=490+k*170; lit=mode in('n','notes','gold') and not(mode=='n' and (k+j)%3==0); rgb(c,'2A1B18'); c.rectangle(x-10,y-10,210,130); c.fill()
            rgb(c,('FFD27A' if lit else '141B30') if not ruin else '2B2A2E'); c.rectangle(x,y,190,110); c.fill()
            if not ruin: rgb(c,'2A1B18'); c.rectangle(x+91,y,8,110); c.fill()
            if lit: glow(c,x+95,y+55,170,'FFC060',.28)
            if mode=='notes': paper(c,x+60,y+8,70,94,(-1)**(k+j)*.08,3)
            if mode=='kerze': ell(c,x+45,y+76,9,16,'FFD27A'); glow(c,x+45,y+76,90,'FFB040',.7)
    rgb(c,'1B1410'); c.rectangle(485,1080,110,160); c.fill(); rgb(c,'10162A' if not ruin else '6B5F50'); c.rectangle(0,1240,W,680); c.fill()
    if ruin:
        for i in range(40): x=r.uniform(100,980); rgb(c,['7E6A58','9A8672','5E5248'][i%3]); c.rectangle(x,1240-r.uniform(0,50),r.uniform(30,80),r.uniform(20,46)); c.fill()
    if mode in('dark','kerze'):
        lin(c,0,1240,0,1420,(0,'C8D6EE',.75),(1,'5A6A90',.4)); c.rectangle(0,1240,W,680); c.fill(); rgb(c,'E4ECF8'); c.move_to(165,434); c.line_to(298,276); c.line_to(782,276); c.line_to(915,434); c.line_to(880,440); c.line_to(770,310); c.line_to(310,310); c.line_to(200,440); c.fill()
        for _ in range(150): ell(c,r.uniform(0,W),r.uniform(0,H),*[r.uniform(2,6)]*2,'FFFFFF',r.uniform(.3,.9))
    return out(s)
for m in('n','notes','dark','gold','ruin','kerze'): globals()['house_'+m]=(lambda m:lambda:house(m))(m)
def stairs(dark=False,cellar=False):
    s,c=surf(W,H); hall(c,dark or cellar)
    for i in range(9):
        y=1350-i*95; x=180+i*72; lin(c,0,y-95,0,y,(0,'5A4A44' if not(dark or cellar) else '262330',1),(1,'332926' if not(dark or cellar) else '14131C',1)); c.rectangle(x,y-95,W-x,95); c.fill(); rgb(c,'8A766A' if not(dark or cellar) else '3A3648'); c.rectangle(x-12,y-95,W-x+12,14); c.fill()
    for i in range(9): line(c,[(215+i*72,1255-i*95),(215+i*72,1055-i*95)],8,'0E1018')
    line(c,[(205,1060),(860,195)],20,'8A5A34' if not(dark or cellar) else '2E2420')
    if not dark: glow(c,300,330,700,'FFD9A0' if not cellar else 'FFB050',.55)
    if cellar: line(c,[(300,0),(300,240)],5,'050608'); ell(c,300,270,26,32,'FFF0C0')
    return out(s)
def stairs_l(): return stairs()
def stairs_d(): return stairs(True)
def cellar_stairs(): return stairs(False,True)
def cellar_door():
    s,c=surf(W,H); hall(c,True); door(c,300,420,480,930,'3E4A5A'); glow(c,540,300,560,'FFB050',.4); im=out(s); return text(im,[(540,370,'KELLER',58,'Black',GR,'mm')])
def brick(c):
    lin(c,0,0,0,H,(0,'3B2A28',1),(1,'140E10',1)); c.paint(); rgb(c,'000000',.28)
    for r_ in range(30):
        c.rectangle(0,r_*64,W,6); c.fill()
        for k in range(9): c.rectangle(k*130+(65 if r_%2 else 0),r_*64,6,64); c.fill()
def cabinet():
    s,c=surf(W,H); brick(c); rgb(c,'120C0C'); c.rectangle(0,1380,W,540); c.fill(); glow(c,300,300,800,'FFB050',.5); door(c,430,470,260,910,'5A3A26'); door(c,692,470,260,910,'5A3A26'); rgb(c,'2A1A12'); c.rectangle(405,430,575,44); c.fill(); full(c,250,1420,2.2,'ich',1); return out(s)
def niche():
    s,c=surf(W,H); brick(c); rgb(c,'050406'); rr(c,220,520,640,640,30); c.fill(); glow(c,540,820,620,'FFC060',.6); lin(c,0,800,0,1100,(0,'8FA0B4',1),(1,'4A5666',1)); rr(c,320,820,440,280,18); c.fill(); lin(c,0,740,0,840,(0,'B4C2D2',1),(1,'7A889A',1)); rr(c,300,760,480,90,18); c.fill(); rgb(c,'E0B860'); rr(c,505,830,70,80,10); c.fill(); rgb(c,'2A1A12'); c.arc(540,862,10,0,2*pi); c.fill()
    for x in(350,700): ell(c,x,1060,8,8,'3A4452')
    return out(s)
def photo():
    s,c=base('2A1C14','0E0908'); glow(c,540,800,800,'FFC070',.4); c.save(); c.translate(540,800); c.rotate(-.04); rgb(c,'000000',.4); c.rectangle(-440,-370,900,780); c.fill(); rgb(c,'EFE6CF'); c.rectangle(-450,-390,900,780); c.fill(); c.rectangle(-410,-350,820,620); c.clip(); lin(c,0,-350,0,270,(0,'C9B48C',1),(1,'8A7350',1)); c.paint()
    rgb(c,'6E5A3E'); c.rectangle(-330,-270,660,440); c.fill(); rgb(c,'4A3B28')
    for a in range(4):
        for b in range(2): c.rectangle(-280+a*155,-220+b*160,90,100); c.fill()
    for x in(-380,-190,0,190,380): line(c,[(x,-330),(x,200)],7,'3E3020')
    for y in(-240,-80): line(c,[(-400,y),(400,y)],9,'3E3020')
    r=R(2)
    for i in range(8): x=-340+i*97; h=r.uniform(.72,.95); full(c,x,262,h,['ich','frau','kind','sohn','frau','ich','sohn','kind'][i])
    rgb(c,'B0905A',.38); c.paint(); c.restore(); im=out(s); return text(im,[(560,1130,'Sommer 1974',56,'BoldItalic',(70,50,30),'mm')])
def contract(hl=None,lupe=False):
    s,c=base('2A1C14','0E0908'); glow(c,540,700,800,'FFC070',.35); paper(c,120,300,840,1040,.0); rgb(c,'39435F',.55)
    for i in range(6): c.rectangle(200,480+i*42,[680,620,680,560,660,400][i],10); c.fill()
    if hl: rgb(c,'C6FF3D',.8); rr(c,170,765,740,60+72*len(hl),16); c.fill()
    else: [ (c.rectangle(200,790+i*42,[660,680,520,640,300][i],10),c.fill()) for i in range(5)]
    ell(c,800,1230,74,74,'A3262E'); ell(c,800,1230,54,54,'C23A42'); it=[(540,390,'VERTRAG',80,'Black',DK,'mm'),(220,1240,'Krause',70,'BoldItalic',(40,60,130),'lm')]
    if hl: it+=[(540,830+72*i,t,54,'Black',DK,'mm') for i,t in enumerate(hl)]
    im=text(out(s),it)
    if lupe:
        S,c=surf(W,H); rgb(c,'BFE0FF',.18); c.arc(560,1080,190,0,2*pi); c.fill(); rgb(c,'D8DCE4'); c.set_line_width(26); c.arc(560,1080,190,0,2*pi); c.stroke(); line(c,[(700,1215),(860,1400)],46,'5A3A26'); blend(im,spr(pil(S)),0,0)
    return im
def con(): return contract()
def con_rate(): return contract(['Jede Miete','ist eine Rate.'])
def con_last(): return contract(['Letzte Rate bezahlt:','Haus gehört den Mietern.'])
def con_lupe(): return contract(None,True)
def con_bar(): return contract(['Barzahlung an Krause','oder seine Familie.'])
def calendar():
    s,c=base('10172B','070A14'); glow(c,540,760,800,'FF6A5A',.4); rgb(c,'000000',.4); rr(c,232,462,640,720,36); c.fill(); rgb(c,'F4F2EC'); rr(c,220,440,640,720,36); c.fill(); rgb(c,'C23A42'); rr(c,220,440,640,170,36); c.fill(); c.rectangle(220,560,640,50); c.fill()
    for x in(360,720): rgb(c,'39435F'); rr(c,x-14,400,28,90,12); c.fill()
    return text(out(s),[(540,528,'DEZEMBER',84,'Black','white','mm'),(540,880,'31',380,'Black',DK,'mm')])
def clock(t,red=False):
    s,c=base('0A0D18','05060C'); glow(c,540,760,760,'FF5A4A' if red else 'FFC070',.45); h,m=map(int,t.split(':')); rgb(c,'EDEFF4'); c.arc(540,720,310,0,2*pi); c.fill(); rgb(c,'1B2233'); c.set_line_width(26); c.arc(540,720,310,0,2*pi); c.stroke()
    for k in range(12): a=k*pi/6; line(c,[(540+math.sin(a)*262,720-math.cos(a)*262),(540+math.sin(a)*(222 if k%3==0 else 242),720-math.cos(a)*(222 if k%3==0 else 242))],12,'1B2233')
    a=(h%12+m/60)*pi/6; line(c,[(540,720),(540+math.sin(a)*150,720-math.cos(a)*150)],24,'1B2233'); a=m*pi/30; line(c,[(540,720),(540+math.sin(a)*225,720-math.cos(a)*225)],15,'C23A42'); ell(c,540,720,22,22,'C23A42')
    return text(out(s),[(540,1160,t,150,'Black',(255,90,74) if red else GR,'mm')])
for t in('20:00','23:10','23:30','23:40','23:55','23:59'): globals()['clock_'+t.replace(':','')]=(lambda t:lambda:clock(t,t>'23:50'))(t)
def lawyer():
    s,c=base('3A2A20','140E0C'); r=R(8)
    for y in(420,640,860):
        rgb(c,'20140E'); c.rectangle(0,y,W,16); c.fill(); x=20
        while x<1060: w=r.uniform(24,46); h=r.uniform(110,170); rgb(c,['7A2E2A','2E4A6B','4F6B52','8A6A34','4A3A5A'][int(r.integers(0,5))]); c.rectangle(x,y-h,w-4,h); c.fill(); x+=w
    glow(c,840,900,520,'FFD890',.6); bust(c,540,830,1.25,'anw','n'); rgb(c,'5A3A26'); c.rectangle(0,1190,W,70); c.fill(); lin(c,0,1260,0,H,(0,'3E281A',1),(1,'140C08',1)); c.rectangle(0,1260,W,660); c.fill(); paper(c,400,1100,280,130,.02,4); return out(s)
def letter():
    s,c=base('10172B','070A14'); glow(c,540,760,800,'9AB8FF',.4); c.save(); c.translate(540,780); c.rotate(-.06); rgb(c,'000000',.4); c.rectangle(-390,-240,800,520); c.fill(); rgb(c,'F2EBD8'); c.rectangle(-400,-260,800,520); c.fill(); line(c,[(-400,-260),(0,40),(400,-260)],6,'B8AD90'); c.restore(); im=out(s)
    t=Image.new('RGBA',(760,190),(0,0,0,0)); d=ImageDraw.Draw(t); d.rounded_rectangle((8,8,752,182),20,outline=(194,40,50,255),width=12); d.text((380,95),'ZURÜCK',font=F(130,'Black'),fill=(194,40,50,255),anchor='mm'); blend(im,spr(t.rotate(12,expand=True,resample=Image.BICUBIC)),150,690); return im
def office():
    s,c=surf(W,H); hall(c); door(c,290,400,500,950,'39475E'); glow(c,540,250,600,'FFD9A0',.35); rgb(c,'E0B860'); rr(c,390,560,300,110,12); c.fill(); rgb(c,'C23A42'); rr(c,370,860,340,110,14); c.fill(); return text(out(s),[(540,596,'Büro',38,'Bold',DK,'mm'),(540,640,'Krause',46,'Black',DK,'mm'),(540,915,'GESCHLOSSEN',38,'Black','white','mm')])
def office_note():
    s,c=surf(W,H); hall(c); door(c,290,400,500,950,'39475E'); glow(c,540,250,700,'FFD060',.6); rgb(c,'E0B860'); rr(c,390,500,300,110,12); c.fill(); paper(c,410,690,260,330,.05,5); tape(c,540,694,.05); return text(out(s),[(540,536,'Büro',38,'Bold',DK,'mm'),(540,580,'Krause',46,'Black',DK,'mm')])
def boxes():
    s,c=surf(W,H); hall(c,True); glow(c,540,500,700,'9AB8FF',.35)
    for x,y,w,h in((90,1090,330,260),(440,1040,380,310),(150,860,290,230),(500,800,280,240)): lin(c,0,y,0,y+h,(0,'C08A54',1),(1,'7E5630',1)); c.rectangle(x,y,w,h); c.fill(); rgb(c,'E2C79A',.8); c.rectangle(x+w/2-22,y,44,h); c.fill(); line(c,[(x,y+3),(x+w,y+3)],6,'5A3A20')
    full(c,930,1390,1.9,'frau'); return out(s)
def group(tree=False,light=.7):
    s,c=surf(W,H); hall(c,True); glow(c,540,900,900,'FFA040',light)
    if tree:
        for i in range(4): rgb(c,['1F5A3A','246844','1F5A3A','246844'][i]); c.move_to(540,330+i*110); c.line_to(540-130-i*50,570+i*130); c.line_to(540+130+i*50,570+i*130); c.close_path(); c.fill()
        r=R(3)
        for i in range(26): y=r.uniform(480,930); x=540+r.uniform(-1,1)*(y-380)*.42; h=['FFD060','FF6A5A','9AD4FF'][i%3]; ell(c,x,y,9,9,h); glow(c,x,y,46,h,.6)
        ell(c,540,330,24,24,'FFE070'); glow(c,540,330,160,'FFE070',.9)
    for i,(w,x,y,z) in enumerate((('sohn',140,1240,1.6),('frau',330,1230,1.6),('frau',760,1230,1.6),('ich',950,1240,1.65),('kind',240,1370,1.15),('kind',860,1370,1.1),('falk',540,1370,1.95))):
        full(c,x,y,z,w); 
        if w!='kind': rgb(c,'F4EFE2'); c.rectangle(x+42*z-7,y-168*z,14,48*z); c.fill(); ell(c,x+42*z,y-178*z,8,15,'FFE28A'); glow(c,x+42*z,y-176*z,120,'FFB040',.8)
    return out(s)
def group_c(): return group()
def group_x(): return group(True)
def money():
    s,c=base('10172B','070A14'); glow(c,540,800,800,'C6FF3D',.3)
    for i,r_ in enumerate((-.35,-.12,.12,.35)):
        c.save(); c.translate(540,1010); c.rotate(r_); lin(c,-120,0,120,0,(0,['5E8FD0','D9822B','5E8FD0','4F9A6A'][i],1),(1,['9CC3F0','F2B870','9CC3F0','9AD0A8'][i],1)); rr(c,-120,-500,240,440,12); c.fill(); rgb(c,'FFFFFF',.4); rr(c,-100,-480,200,400,8); c.set_line_width(4); c.stroke(); c.arc(0,-290,56,0,2*pi); c.fill(); c.restore()
    rgb(c,'D8CBA8'); rr(c,200,850,680,420,18); c.fill(); rgb(c,'BDAE88'); c.move_to(200,868); c.line_to(540,1080); c.line_to(880,868); c.line_to(880,1262); c.line_to(200,1262); c.close_path(); c.fill(); rgb(c,'E9DFC4'); c.move_to(200,1266); c.line_to(540,1010); c.line_to(880,1266); c.close_path(); c.fill(); return out(s)
def hotel(c,open_=False):
    lin(c,0,0,0,H,(0,'0A1022',1),(1,'1A1A2E',1)); c.paint(); lin(c,0,200,0,1250,(0,'3A3148',1),(1,'5A4238',1)); c.rectangle(90,180,900,1070); c.fill()
    for y in(400,560):
        for k in range(5): rgb(c,'FFD27A' if (k*3+y)%4 else '1A2036'); c.rectangle(150+k*165,y,100,110); c.fill()
    rgb(c,'7A1F2E'); c.move_to(270,800); c.line_to(810,800); c.line_to(870,890); c.line_to(210,890); c.close_path(); c.fill(); rgb(c,'E0B860'); c.rectangle(210,886,660,14); c.fill()
    lin(c,0,900,0,1250,(0,'FFE6A8',1),(1,'FFB860',1)); c.rectangle(370,900,340,350); c.fill(); rgb(c,'2A1A12'); c.rectangle(536,900,8,350); c.fill(); glow(c,540,1050,620,'FFC060',.55); lin(c,0,1250,0,H,(0,'2A2636',1),(1,'0A0A12',1)); c.rectangle(0,1250,W,670); c.fill(); rgb(c,'8A2230'); c.move_to(400,1250); c.line_to(680,1250); c.line_to(860,H); c.line_to(220,H); c.close_path(); c.fill()
def htxt(im): return text(im,[(540,300,'GRAND HOTEL',92,'Black',(255,224,140),'mm')])
def hotel_we(): s,c=surf(W,H); hotel(c); full(c,250,1370,1.9,'ich'); full(c,440,1390,1.85,'suit'); return htxt(out(s))
def hotel_guard(): s,c=surf(W,H); hotel(c); full(c,700,1330,2.15,'tuer'); full(c,240,1380,1.8,'ich'); full(c,420,1390,1.75,'suit'); return htxt(out(s))
def hotel_kr(): s,c=surf(W,H); hotel(c); full(c,720,1360,2.0,'krause'); full(c,220,1390,1.85,'suit'); full(c,410,1380,1.9,'ich',1); env(c,565,1000); return htxt(out(s))
def hotel_sohn(): s,c=surf(W,H); hotel(c); full(c,540,1290,1.75,'sohn'); full(c,850,1370,1.95,'krause'); full(c,200,1390,1.85,'suit'); full(c,350,1400,1.9,'ich'); return htxt(out(s))
def env(c,x,y): rgb(c,'E9DFC4'); rr(c,x,y,130,86,8); c.fill(); line(c,[(x,y+4),(x+65,y+50),(x+130,y+4)],5,'A89A74')
def hand(take=False):
    s,c=base('14203A','070A14'); glow(c,540,800,820,'FFC070',.55); 
    def arm(x0,x1,y,col): line(c,[(x0,y+60),(x1,y)],120,col)
    arm(-60,190,860,WHO['ich']['top']); ell(c,290,840,84,62,WHO['ich']['skin'])
    if take: arm(1140,890,860,WHO['sohn']['top'])
    c.save(); c.translate(540,810); rgb(c,'000000',.4); rr(c,-250,-150,520,330,16); c.fill(); rgb(c,'E9DFC4'); rr(c,-260,-165,520,330,16); c.fill(); line(c,[(-256,-150),(0,40),(256,-150)],8,'A89A74'); c.restore()
    line(c,[(280,800),(345,790)],38,WHO['ich']['skin'])
    if take: ell(c,800,840,84,62,WHO['sohn']['skin']); line(c,[(800,800),(735,790)],38,WHO['sohn']['skin'])
    return text(out(s),[(540,905,'4.200 €',84,'Black',DK,'mm')])
def hand_give(): return hand()
def hand_take(): return hand(True)
def fireworks():
    im=house('gold').copy(); S,c=surf(W,H); r=R(6)
    for x,y,q,h in((230,260,190,'FF6A5A'),(800,220,220,'C6FF3D'),(540,140,170,'9AD4FF'),(930,560,130,'FFD060'),(130,620,140,'FF9AE0')):
        glow(c,x,y,q*1.5,h,.5,False)
        for k in range(22): a=k*pi/11; line(c,[(x+math.cos(a)*q*.35,y+math.sin(a)*q*.35),(x+math.cos(a)*q,y+math.sin(a)*q)],7,h); ell(c,x+math.cos(a)*q*1.12,y+math.sin(a)*q*1.12,7,7,'FFFFFF')
    blend(im,spr(pil(S)),0,0); return im
def sohn_door():
    s,c=surf(W,H); hall(c); door(c,330,430,470,920); glow(c,540,300,700,'FFD9A0',.5); full(c,540,1390,2.4,'sohn'); return out(s)
