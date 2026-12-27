from kit import *
WHO.update(ich=dict(skin='E3B08C',hair='B5612E',top='2BA59A'),nico=dict(skin='C98F68',hair='1B1512',top='23262F'),brandt=dict(skin='EBC4A6',hair='AEB6C2',top='4B5A78',old=1,tie='D8232F'),bote=dict(skin='D9A27E',hair='3A2A22',top='F2B51E'),exp=dict(skin='B87A55',hair='241612',top='1F8A5B',long=1,glass=1))
GO='F6C445'; ROT='D8232F'; TUR='2BA59A'
def tx(s,*it): return text(out(s),list(it))
def poly(c,h,*p,a=1): rgb(c,h,a); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.fill()
def box(c,x,y,w,h,col,r=0,a=1): rgb(c,col,a); (rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h)); c.fill()
_bust=bust
def bust(c,x,y,s,who,mood='n',look=0,tear=False): box(c,x-250*s,y+690*s,500*s,H,'0A0D16'); _bust(c,x,y,s,who,mood,look,tear)
# ---------- Gegenstaende ----------
def crown(c,x,y,s,rot=0,half=0,plast=False):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if half: c.rectangle(-140 if half<0 else 0,-170,140,300); c.clip()
    g='F6C445' if not plast else 'FFD93B'; d='C98A1B' if not plast else 'E0A800'
    poly(c,g,(-110,60),(-125,-70),(-62,-5),(-45,-110),(0,-20),(45,-110),(62,-5),(125,-70),(110,60)); box(c,-112,40,224,40,d,10)
    for px,py,h in((-125,-76,'E8304A'),(-45,-116,'3FA7F0'),(45,-116,'3FA7F0'),(125,-76,'E8304A')): ell(c,px,py,15,15,h); ell(c,px-4,py-5,4,4,'FFFFFF',.8)
    for k,h in((-70,'3FA7F0'),(0,'E8304A'),(70,'3FA7F0')): ell(c,k,60,14,12,h)
    line(c,[(-98,25),(-108,-40)],7,'FFFFFF',.55); c.restore()
def cap_(c,x,y,s,h=ROT): rgb(c,h); c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,-50,104,pi,2*pi); c.close_path(); c.fill(); rr(c,-20,-62,170,26,12); c.fill(); c.restore()
def mask(c,x,y,s): rgb(c,'15171D'); c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,-48,107,pi*.98,pi*2.02); c.close_path(); c.fill(); rr(c,-110,-72,220,36,14); c.fill(); c.restore()
def headset(c,x,y,s):
    rgb(c,'20242E'); c.set_line_width(16*s); c.arc(x,y-10*s,122*s,pi*1.02,pi*1.98); c.stroke()
    for q in(-1,1): box(c,x+q*112*s-20*s,y-28*s,40*s,72*s,'20242E',16*s)
    line(c,[(x-108*s,y+40*s),(x-80*s,y+96*s),(x-34*s,y+92*s)],8*s,'20242E'); ell(c,x-32*s,y+92*s,12*s,10*s,GO)
def ruck(c,x,y,s,kr=True):
    if kr: crown(c,x,y-150*s,.95*s,.12)
    box(c,x-110*s,y-120*s,220*s,300*s,'3E6B3C',40*s); box(c,x-80*s,y+20*s,160*s,120*s,'2F522E',20*s); line(c,[(x-90*s,y-80*s),(x+90*s,y-80*s)],9*s,GO)
def kof(c,x,y,s,h='C4CBD6'): box(c,x-150*s,y-100*s,300*s,210*s,h,22*s); box(c,x-150*s,y-6*s,300*s,8*s,'7D8798'); line(c,[(x-46*s,y-104*s),(x-46*s,y-145*s),(x+46*s,y-145*s),(x+46*s,y-104*s)],16*s,'3A4150'); [box(c,x+q*80*s-16*s,y-20*s,32*s,34*s,GO,5) for q in(-1,1)]
def pzb(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); box(c,-210,-60,420,70,'E9D8B4',8); box(c,-210,-60,420,20,'D8C294',8); box(c,-70,-34,140,30,ROT,6); c.restore()
def slice_(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,'F7C95A',(-90,-60),(90,-60),(0,150)); line(c,[(-92,-62),(92,-62)],34,'C98A4B')
    for a,b in((-30,-15),(30,0),(0,55)): ell(c,a,b,20,18,'C8372D')
    c.restore()
# ---------- Kulissen ----------
def cabin(num,top='D7E3EA',bot='8FA5B5',dn=True,red=False):
    s,c=base(top,bot)
    if red: s,c=base('E5646A','7A1F2E')
    w='FFFFFF'; box(c,110,430,860,890,'B9CBD6' if not red else 'C2454F'); poly(c,'9DB2C0' if not red else '9E303C',(0,300),(110,430),(110,1320),(0,1500)); poly(c,'9DB2C0' if not red else '9E303C',(1080,300),(970,430),(970,1320),(1080,1500)); poly(c,'5C6B78' if not red else '4A1420',(0,1500),(110,1320),(970,1320),(1080,1500),(1080,1920),(0,1920))
    for x in(325,540,755): line(c,[(x,430),(x,1320)],4,'000000',.13)
    line(c,[(130,1120),(950,1120)],22,'EEF3F6' if not red else 'F0B0B0'); glow(c,540,300,620,'FFF6D8',.35)
    box(c,390,444,300,130,'14171F',18)
    return s,c,(540,510,num+(' ↓' if dn else ''),84 if len(num)<4 else 46,'Black',(255,176,46),'mm')
def cab(num,f,dn=True,red=False):
    s,c,t=cabin(num,dn=dn,red=red); f(c); return tx(s,t)
def nico(c,x,y,s,m='n',l=0,r=True):
    if r: ruck(c,x+205*s,y+230*s,.9*s)
    bust(c,x,y,s,'nico',m,l); mask(c,x,y,s)
def office(top='3E8E8A',bot='1E4A55'):
    s,c=base(top,bot)
    for y,h in((300,'D98A3D'),(360,'C4CBD6')): line(c,[(0,y),(W,y)],34,h); line(c,[(0,y-9),(W,y-9)],7,'FFFFFF',.4)
    for x in range(0,W,180): line(c,[(x,420),(x,1300)],3,'000000',.12)
    for y in range(480,1300,110): line(c,[(0,y),(W,y)],3,'000000',.12)
    return s,c
def desk(c,y=1220): box(c,0,y,W,H-y,'B57840'); box(c,0,y,W,26,'D99A58')
def P1(who,mood,top,bot,g,x=540,y=740,s=1.7,look=0,extra=None):
    S,c=base(top,bot); glow(c,540,640,820,g,.45); bust(c,x,y,s,who,mood,look)
    if who=='ich': headset(c,x,y,s)
    if who=='bote': cap_(c,x,y,s)
    if extra: extra(c)
    return out(S)
ich_h=lambda:P1('ich','h','F2A93B','9A4A1E','FFE9A0'); ich_n=lambda:P1('ich','n','4F8FC4','1C3A5E','CFEAFF'); ich_o=lambda:P1('ich','o','8E5BB5','3A1F5C','E8CFFF')
def _nico(m,num='5',red=False): return cab(num,lambda c:nico(c,480,860,1.45,m),False,red)
nico_h=lambda:_nico('h'); nico_n=lambda:_nico('n'); nico_o=lambda:_nico('o','4',True)
def krone_ruck():
    s,c=base('F2A93B','A8481E'); glow(c,540,700,800,'FFF0B0',.6); ruck(c,540,1080,1.9); return out(s)
def cam_nico():
    s,c,t=cabin('5',dn=False); nico(c,470,900,1.35,'o'); line(c,[(210,1330),(150,1120),(190,960)],84,'23262F'); ell(c,196,930,44,50,'C98F68')
    for k in(-1,0,1): line(c,[(196+k*24,905),(196+k*34,850)],19,'C98F68')
    for y in range(0,H,12): box(c,0,y,W,3,'000000',a=.09)
    for a,b,q,z in((50,440,1,1),(1030,440,-1,1),(50,1300,1,-1),(1030,1300,-1,-1)): line(c,[(a,b+70*z),(a,b),(a+70*q,b)],10,'FFFFFF')
    ell(c,110,1250,17,17,ROT); return tx(s,t,(145,1250,'KAMERA 1',46,'Black','white','lm'))
def screen(c,x,y,w,h,col): box(c,x-16,y-16,w+32,h+32,'20242E',18); box(c,x,y,w,h,col,8); box(c,x+w/2-26,y+h+16,52,50,'20242E')
def buero():
    s,c=office(); desk(c,1130); 
    screen(c,90,560,400,300,'9FD8F0'); screen(c,590,560,400,300,'F6C445'); [box(c,130+k*90,600,60,220,'5C7F95',6) for k in range(4)]; [box(c,630+k*90,600,60,220,'A8701E',6) for k in range(4)]; box(c,250,866,80,270,'20242E'); box(c,750,866,80,270,'20242E')
    ell(c,540,960,130,150,'B5612E'); box(c,400,1080,280,330,TUR,90); headset(c,540,960,1.15); box(c,360,1260,360,300,'39435F',50); return tx(s,(540,470,'AUFZUG-NOTRUF',64,'Black','white','mm'))
def _pult(red=False):
    s,c=base('4F8FC4' if not red else 'E5646A','1C3A5E' if not red else '5A1420'); box(c,70,450,940,880,'D5DCE4',50); box(c,100,480,880,820,'AEB9C6',40); it=[]
    for i,(t,h) in enumerate((('LICHT','F6C445'),('TÜREN','2E9E5B'),('MUSIK','3FA7F0'),('ANZEIGE','E8304A'))):
        x,y=310+i%2*460,680+i//2*400; ell(c,x,y+16,148,148,'5C6878'); ell(c,x,y,148,148,h); ell(c,x-30,y-50,70,36,'FFFFFF',.3); it.append((x,y+192,t,52,'Black',DK,'mm'))
    return tx(s,*it)
pult=lambda:_pult(); pult_rot=lambda:_pult(True)
def anzeige(num,sub=None,bg=('2BA59A','12454A')):
    s,c=base(*bg); glow(c,540,760,800,'FFB02E',.4); box(c,110,440,860,680,'C4CBD6',50); box(c,160,490,760,580,'14171F',36)
    return tx(s,(540,610,'STOCK',80,'Black',(255,176,46),'mm'),(540,860,num,330,'Black',(255,176,46),'mm'),*([(540,1210,sub,64,'Black','white','mm')] if sub else []))
d99=lambda:anzeige('99'); d6=lambda:anzeige('6','WIRKLICH: STOCK 9',('E5646A','7A1F2E'))
def saal(c):
    lin(c,0,250,0,1000,(0,'B3202C',1),(1,'7A1420',1)); c.rectangle(0,0,W,1000); c.fill()
    for x in range(0,W,120): poly(c,'8E1826',(x,0),(x+50,0),(x+60,1000),(x+10,1000))
    box(c,0,980,W,940,'D9A24A'); box(c,0,980,W,30,'F6D27A'); glow(c,540,600,700,'FFE9A0',.55)
def vit(c,x,y,s,kr=True):
    box(c,x-130*s,y,260*s,300*s,'F4EFE2',10); box(c,x-150*s,y-20*s,300*s,40*s,'D8C9A0',8)
    if kr: crown(c,x,y-110*s,s)
    box(c,x-140*s,y-300*s,280*s,282*s,'CDEBFA',10,.28); rgb(c,'FFFFFF',.8); c.set_line_width(6); rr(c,x-140*s,y-300*s,280*s,282*s,10); c.stroke(); line(c,[(x-105*s,y-260*s),(x-60*s,y-180*s)],9*s,'FFFFFF',.8)
def gaeste(c,y=1230):
    r=R(4); hs=['23304F','8E4A7E','1F8A5B','2B2F3E','A8542E','3E6FA8']
    for j in range(2):
        for k in range(7): x=k*175+(j*85)-20; yy=y+j*130+r.uniform(-20,20); box(c,x-75,yy+45,150,400,hs[int(r.integers(0,6))],60); ell(c,x,yy,52,62,['3A2A22','B5612E','E9ECEF','17120F'][int(r.integers(0,4))])
def gala():
    s,c=base('B3202C','7A1420'); saal(c); vit(c,540,850,1.05)
    gaeste(c,1200); return out(s)
def vitrine():
    s,c=base('B3202C','7A1420'); saal(c); vit(c,540,1030,1.75); return out(s)
def zwei():
    s,c=base('B3202C','7A1420'); glow(c,540,560,520,'FFE9A0',.5); vit(c,540,730,.85); box(c,0,850,W,1070,'2BA59A'); box(c,0,840,W,20,'FFFFFF'); ruck(c,540,1190,.95); return tx(s,(200,600,'OBEN',60,'Black','white','mm'),(200,1100,'UNTEN',60,'Black','white','mm'))
def expertin():
    s,c=base('B3202C','7A1420'); saal(c); bust(c,370,860,1.35,'exp','n',1); vit(c,850,1030,.95); rgb(c,'20242E'); c.set_line_width(20); c.arc(700,900,60,0,2*pi); c.stroke(); line(c,[(660,945),(590,1040)],26,'20242E'); return out(s)
def hoerer():
    s,c=office('F2A93B','8A4A1E'); desk(c,1080); box(c,250,900,580,240,ROT,40); [ell(c,450+k*90,970+j*60,28,20,'FFFFFF') for k in range(3) for j in range(3)]
    c.save(); c.translate(560,690); c.rotate(-.25); box(c,-260,-45,520,90,'A3141F',44); box(c,-280,-20,130,130,'A3141F',34); box(c,150,-20,130,130,'A3141F',34); c.restore(); line(c,[(600,790),(740,900),(900,1330)],100,TUR); ell(c,570,740,74,58,'E3B08C'); return tx(s,(540,480,'110?',130,'Black','white','mm'))
def telefon2():
    s,c=office('8E5BB5','3A1F5C'); desk(c,1120); glow(c,540,820,620,'FFD0F0',.5); box(c,340,540,400,680,'14171F',50); box(c,362,566,356,628,'3E6FA8',34); ell(c,540,740,84,84,'FFFFFF',.25)
    for q in(-1,1): 
        for k in(1,2): rgb(c,'FFFFFF',.8); c.set_line_width(14); c.arc(540,860,250+k*60,(0 if q>0 else pi)-.35,(0 if q>0 else pi)+.35); c.stroke()
    ell(c,450,1090,48,48,ROT); ell(c,630,1090,48,48,'2E9E5B'); return tx(s,(540,740,'?',120,'Black','white','mm'),(540,900,'LEITUNG 2',54,'Black','white','mm'))
def split():
    s,c=base('2BA59A','12454A'); poly(c,'4B6FA8',(600,0),(W,0),(W,H),(480,H)); poly(c,'FFFFFF',(592,0),(608,0),(488,H),(472,H)); ruck(c,120,1130,.7); bust(c,270,860,1.15,'nico','n',1); mask(c,270,860,1.15); bust(c,820,860,1.15,'brandt','n',-1); return tx(s,(260,560,'NICO',74,'Black','white','mm'),(820,560,'BRANDT',74,'Black','white','mm'))
def turm(l1,l2=None,b=None,k='N',lab=None):
    """Schnitt durchs Hochhaus: Stock 0..24 -> y"""
    s,c=base('F59A62','6B4B9A'); ell(c,900,520,90,90,'FFE9A0'); Y=lambda f:1190-f*31
    box(c,190,425,700,785,'E9EEF4'); box(c,170,410,740,22,'5C6878')
    for f in range(0,25):
        y=Y(f)-12; h=GO if f==9 else '6F93B8'
        for x in(215,275,335,655,715,775,835): box(c,x,y,42,20,h)
    box(c,0,1210,W,710,'6B4630'); box(c,0,1205,W,14,'5E9B5A'); box(c,300,1225,480,125,'F2C27A',8); box(c,440,430,70,790,'20242E'); box(c,560,430,70,790,'20242E')
    def li(x,f,h,t): line(c,[(x,430),(x,Y(f)-30)],4,'AEB9C6'); box(c,x-42,Y(f)-34,84,56,h,8); return (x,Y(f)-6,t,42,'Black','white','mm')
    it=[li(475,l1,TUR,'N')]
    if l2 is not None: it.append(li(595,l2,ROT,'B'))
    if b is not None: ell(c,680,1140,18,18,'EBC4A6'); box(c,658,1158,44,46,'4B5A78',10); 
    it+=[(1050,Y(9),'GALA',44,'Black','white','rm'),(540,1290,'MEIN BÜRO',52,'Black',DK,'mm')]
    if b is not None: it.append((1055,1120,'BRANDT',38,'Black','white','rm'))
    return tx(s,*it)
turm55=lambda:turm(5.5,0,1); turm4=lambda:turm(4.6,0,1); turm24=lambda:turm(5.5,24); turm18=lambda:turm(5.5,18)
def lobby(c,op=False):
    lin(c,0,0,0,1300,(0,'F3E7CF',1),(1,'D9C49A',1)); c.rectangle(0,0,W,1300); c.fill(); box(c,0,1290,W,630,'8FA5B5')
    for k in range(5): poly(c,'A9BCC9',(k*260-60,1290),(k*260+60,1290),(k*300-20,1920),(k*300-180,1920))
    for x in(130,570): box(c,x-14,530,408,776,'5C6878'); box(c,x,544,186,762,'C4CBD6'); box(c,x+194,544,186,762,'C4CBD6'); box(c,x+110,450,160,64,'14171F',10)
def halle():
    s,c=base('F3E7CF','8FA5B5'); lobby(c); full(c,330,1370,2.4,'brandt'); return tx(s,(320,482,'5',50,'Black',(255,176,46),'mm'),(760,482,'0',50,'Black',(255,176,46),'mm'))
def halle_stop():
    s,c=base('F3E7CF','8FA5B5'); lobby(c); box(c,130,544,380,762,'20242E'); box(c,130,544,380,250,'FFE9B8'); box(c,130,786,380,26,'5C6878')
    for q in(270,340): line(c,[(q,544),(q,760)],36,'1B2233'); box(c,q-28,752,62,30,'0C0E15',10)
    full(c,330,1370,1.6,'brandt'); return tx(s,(320,482,'– –',50,'Black',(255,90,74),'mm'),(760,482,'– –',50,'Black',(255,90,74),'mm'))
def _br(m,top='7E9CC8',bot='2A3A5E'):
    s,c=base(top,bot); glow(c,540,600,800,'E8F2FF',.4); bust(c,540,760,1.65,'brandt',m); return out(s)
brandt_h=lambda:_br('h'); brandt_n=lambda:_br('n','D9B25A','6B4B1E'); brandt_a=lambda:_br('a','D8434F','4A1020')
def finger(c,x,y,h=TUR,sk='E3B08C'): line(c,[(x+330,y+560),(x+190,y+260)],150,h); ell(c,x+150,y+190,95,85,sk); line(c,[(x+110,y+150),(x+10,y+20)],54,sk)
def _knopf(t,h,top,bot,sl=TUR,sk='E3B08C'):
    s,c=base(top,bot); glow(c,480,760,700,'FFFFFF',.25); box(c,130,430,820,740,'D5DCE4',50); ell(c,480,790,235,235,'5C6878'); ell(c,480,765,225,225,h); ell(c,440,680,110,56,'FFFFFF',.3); i=out(s); s,c=surf(W,H); finger(c,600,860,sl,sk); a=arr(s); i=text(i,[(480,770,t,92 if len(t)<7 else 76,'Black','white','mm')]); al=a[...,3:]/255; return (i*(1-al)+a[...,:3]).astype(np.uint8)
knopf=lambda:_knopf('ABWÄRTS','2E9E5B','4F8FC4','1C3A5E'); knopf_auf=lambda:_knopf('TÜR AUF',GO.replace('F6C445','D98A1B'),'8E5BB5','3A1F5C'); stopp=lambda:_knopf('STOPP',ROT,'AFC3D0','5C6B78','23262F','C98F68'); knopf_br=lambda:_knopf('TÜR ZU','3E6FA8','B3202C','5A1420','4B5A78','EBC4A6')
def tausch():
    s,c=base('4B3A8E','1A1440'); glow(c,540,700,760,'B8A0FF',.5); poly(c,'0E0B22',(320,1500),(360,760),(720,760),(760,1500)); ell(c,540,620,130,160,'0E0B22'); line(c,[(390,820),(240,950),(230,1000)],90,'0E0B22'); line(c,[(690,820),(840,950),(850,1000)],90,'0E0B22'); crown(c,230,990,1.15,-.1); crown(c,850,990,1.15,.1); return tx(s,(230,1150,'ECHT',66,'Black','white','mm'),(850,1150,'FALSCH',66,'Black','white','mm'),(540,620,'?',170,'Black',(246,196,69),'mm'))
def schluessel():
    s,c=base('D9C49A','8A6B3A'); box(c,140,470,520,780,'C4CBD6',30); ell(c,400,820,130,130,'8894A4'); box(c,384,750,32,140,'14171F',10); line(c,[(440,820),(690,820)],36,GO); rgb(c,GO); c.set_line_width(36); c.arc(760,820,74,0,2*pi); c.stroke(); line(c,[(1080,1240),(900,960)],150,'4B5A78'); line(c,[(905,965),(870,915)],110,'FFFFFF'); ell(c,845,880,84,74,'EBC4A6'); return tx(s,(400,1090,'AUFZUG 1',62,'Black',DK,'mm'))
def stecker():
    s,c=office('F2A93B','A8481E'); box(c,90,560,360,460,'EEF1F6',40); ell(c,270,790,130,130,'C4CBD6'); [ell(c,270+q*50,790,18,18,'14171F') for q in(-1,1)]
    line(c,[(1080,1000),(860,830),(700,790)],50,'14171F'); box(c,560,700,190,180,ROT,34); [box(c,480,q,90,26,'C4CBD6',6) for q in(740,814)]; line(c,[(1080,1290),(930,1040),(800,900)],120,TUR); ell(c,740,860,84,74,'E3B08C')
    for a in range(7): x=470+a*7; line(c,[(465,790),(465+math.cos(a)*110,790+math.sin(a)*120)],12,'FFF6A0')
    return out(s)
def gang(c,hell=True):
    lin(c,0,0,0,H,(0,'6FA8A0' if hell else '35585A',1),(1,'2A4A50',1)); c.paint(); box(c,330,560,420,560,'F4E3B0' if hell else '88A098'); poly(c,'4E857F',(0,200),(330,560),(330,1120),(0,1560)); poly(c,'4E857F',(1080,200),(750,560),(750,1120),(1080,1560)); poly(c,'8A7A66',(0,1560),(330,1120),(750,1120),(1080,1560),(1080,1920),(0,1920)); poly(c,'D5DCE4',(0,200),(330,560),(750,560),(1080,200),(1080,0),(0,0))
    for y,w in((330,150),(440,110),(520,80)): box(c,540-w,y,2*w,26,'FFFBE0',10)
    glow(c,540,500,520,'FFF1C0',.45); poly(c,'A33B3B',(90,470),(230,590),(230,1250),(90,1430))
def flur():
    s,c=base('6FA8A0','2A4A50'); gang(c); full(c,560,1130,1.3,'brandt'); poly(c,'000000',(520,1130),(600,1130),(760,1420),(420,1420),a=.35); return tx(s,(160,800,'4',100,'Black','white','mm'))
def flur_b():
    s,c=base('6FA8A0','2A4A50'); gang(c); full(c,540,1130,1.2,'brandt'); bust(c,300,1000,1.1,'bote','o',1); cap_(c,300,1000,1.1); pzb(c,320,1330,.9); return out(s)
def klinke():
    s,c=base('A33B3B','4A1420'); box(c,120,0,840,H,'C24A42'); box(c,190,260,700,520,'A33B3B',16); box(c,560,820,150,420,'C4CBD6',24); line(c,[(635,930),(380,985)],54,'EEF3F6'); ell(c,635,930,44,44,'8894A4'); ell(c,635,1120,24,24,'14171F'); box(c,626,1120,18,60,'14171F')
    rgb(c,'FFFFFF',.8); c.set_line_width(12); c.arc(635,930,330,pi*.9,pi*1.02); c.stroke(); c.arc(635,930,390,pi*.92,pi*1.0); c.stroke(); return out(s)
def lochr(c,x,y,s,r=0): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); box(c,-150,40,300,50,'20242E',14); poly(c,ROT,(-140,40),(-120,-50),(150,-90),(140,40)); box(c,-90,10,40,40,'C4CBD6'); box(c,50,10,40,40,'C4CBD6'); c.restore()
def locher():
    s,c=office('8E5BB5','3A1F5C'); bust(c,430,880,1.4,'ich','o',1); headset(c,430,880,1.4); line(c,[(720,1360),(880,1200),(850,960)],110,TUR); ell(c,840,900,70,70,'E3B08C'); lochr(c,820,800,1.1,-.2); return out(s)
def wurf():
    s,c=office('F2A93B','A8481E'); box(c,560,480,400,860,'14171F'); poly(c,'FFF1C0',(600,480),(960,480),(960,1340),(600,1340)); poly(c,'C24A42',(560,480),(470,430),(470,1400),(560,1340)); 
    for y in(700,800,900): line(c,[(60,y+90),(300,y)],14,'FFFFFF',.8)
    lochr(c,440,800,1.35,-.5); full(c,790,1340,2.1,'bote'); cap_(c,790,1340-2.1*270,.5); return out(s)
def bote():
    s,c=base('FFF1C0','D99A58'); box(c,130,300,820,1620,'6FA8A0'); bust(c,540,760,1.4,'bote','n'); cap_(c,540,760,1.4); pzb(c,540,1180,1.5); lochr(c,650,1070,.7,.5); return out(s)
bote_h=lambda:P1('bote','h','E5646A','7A1F2E','FFE0C0',extra=lambda c:slice_(c,820,980,1.3,.5))
def schrank():
    s,c=office('5FA8C4','23506A'); box(c,470,460,500,860,'14171F'); box(c,490,480,460,840,'C24A42'); box(c,560,560,400,760,'D99A58',10); line(c,[(760,570),(760,1310)],7,'8A5A34'); [ell(c,760+q*26,930,13,13,'14171F') for q in(-1,1)]
    for k in(0,1,2): line(c,[(985+k*20,520+k*90),(1040+k*8,500+k*90)],12,'FFF6A0')
    box(c,0,1320,W,600,'5C6878'); full(c,250,1360,1.9,'ich',1); full(c,420,1385,1.7,'bote',1); cap_(c,420,1385-1.7*270,.41); return out(s)
def neustart():
    s,c=office(); desk(c,1230); screen(c,110,480,860,600,'1C3A6E'); box(c,430,1090,220,150,'20242E'); box(c,190,800,700,80,'0E1E3E',30); box(c,200,810,250,60,GO,26); return tx(s,(540,640,'NEUSTART',118,'Black','white','mm'),(540,960,'NOCH 60 SEKUNDEN',62,'Black',(246,196,69),'mm'))
def pizza():
    s,c=office('F2A93B','A8481E'); bust(c,330,820,1.2,'ich','h',1); headset(c,330,820,1.2); bust(c,790,850,1.15,'bote','n',-1); cap_(c,790,850,1.15); desk(c,1190); box(c,200,1130,680,80,'E9D8B4',8); ell(c,540,1130,300,52,'F7C95A'); [ell(c,360+k*90,1128+(k%2)*14,32,12,'C8372D') for k in range(5)]; slice_(c,560,930,.8); return out(s)
def laut():
    s,c=base('E5646A','5A1420'); glow(c,540,780,760,'FFD08A',.5); c.save(); c.translate(540,750); poly(c,'C4CBD6',(-90,-90),(110,-260),(110,260),(-90,90)); box(c,-190,-90,110,180,'5C6878',16); c.restore()
    for k in range(3):
        rgb(c,'FFFFFF',.9-.2*k); c.set_line_width(24); c.arc(620,750,180+k*95,-.6,.6); c.stroke()
    return tx(s,(540,1085,'DANKE FÜR',90,'Black','white','mm'),(540,1180,'DIE KRONE!',90,'Black',(246,196,69),'mm'))
def renn():
    s,c=base('6FA8A0','2A4A50'); gang(c); r=R(5)
    for k in range(9): y=520+k*85; line(c,[(40+r.uniform(0,150),y),(300+r.uniform(0,120),y)],9,'FFFFFF',.55)
    c.save(); c.translate(610,1300); c.rotate(.2); full(c,0,0,2.7,'brandt',1); c.restore(); return out(s)
def koffer():
    s,c=base('D9B25A','6B4B1E'); box(c,520,430,430,900,'8A5A34'); box(c,550,460,370,870,'2A3A5E'); box(c,0,1320,W,600,'A33B3B'); full(c,440,1390,2.9,'brandt'); kof(c,640,1180,.72); return tx(s,(735,560,'STOCK 24',58,'Black','white','mm'))
def bruch():
    s,c=base('F2A93B','A8481E'); glow(c,540,780,800,'FFF6C0',.7); 
    for q in(-1,1): line(c,[(540+q*470,1360),(540+q*390,1080),(540+q*320,960)],130,'23262F'); 
    crown(c,440,860,2.1,-.25,-1,True); crown(c,640,860,2.1,.25,1,True)
    for q in(-1,1): ell(c,540+q*300,950,84,72,'C98F68')
    for a,b in((500,640),(540,590),(590,650),(530,1090),(570,1130)): ell(c,a,b,13,13,'FFD93B')
    return tx(s,(540,480,'KNACK!',140,'Black','white','mm'))
def preis():
    s,c=base('2BA59A','12454A'); crown(c,440,760,2.0,-.25,-1,True); crown(c,640,760,2.0,.25,1,True); line(c,[(720,860),(800,960)],8,'FFFFFF'); c.save(); c.translate(660,1130); c.rotate(-.06); box(c,-330,-130,660,260,'FFFFFF',26); c.restore(); return tx(s,(660,1080,'KARNEVALSBEDARF',56,'Black',(90,100,120),'mm'),(660,1180,'9,99 €',130,'Black',(216,35,47),'mm'))
def tresor():
    s,c=base('4B6FA8','1C2A4E'); box(c,130,440,820,860,'8894A4',40); box(c,190,500,700,740,'20242E',20); glow(c,540,900,460,GO,.6); box(c,190,1040,700,20,'5C6878'); crown(c,540,940,1.8); poly(c,'AEB9C6',(890,500),(1080,430),(1080,1320),(890,1240)); ell(c,1010,870,46,70,'5C6878'); return tx(s,(540,1150,'BRANDTS TRESOR',56,'Black','white','mm'))
def foto():
    s,c=base('8E5BB5','3A1F5C'); box(c,230,440,620,880,'14171F',60); box(c,256,470,568,820,'CFE6F0',40); c.save(); rr(c,256,470,568,820,40); c.clip(); nico(c,480,830,1.15,'h'); c.restore(); box(c,256,1190,568,100,'2E9E5B'); return tx(s,(540,1240,'GRUSS VON OBEN :)',48,'Black','white','mm'))
def brandt_tg(): return cab('GARAGE',lambda c:(bust(c,540,880,1.45,'brandt','h'),kof(c,800,1290,.8)),False)
def _bk(c,x,y,s,m): bust(c,x,y,s,'brandt',m); crown(c,x,y-135*s,.95*s)
def brandt_kr(): return cab('GARAGE',lambda c:_bk(c,540,930,1.4,'h'),False)
def brandt_kro():
    s,c=base('F59A62','8E1F2C'); glow(c,540,600,800,'FFF1C0',.5); _bk(c,540,850,1.65,'o'); return out(s)
def enthuellt():
    s,c=base('B3202C','7A1420'); saal(c); box(c,300,420,480,680,'5C6878'); box(c,325,445,430,655,'FFF6E0'); full(c,540,1090,2.0,'brandt'); crown(c,540,1090-2.0*302,.34); kof(c,690,1045,.4)
    for x,y in((120,560),(960,620),(200,900),(900,930)): ell(c,x,y,20,20,'FFFFFF'); glow(c,x,y,170,'FFFFFF',.9)
    gaeste(c,1190); return out(s)
def exp_zeigt():
    s,c=base('B3202C','7A1420'); saal(c); _bk(c,850,860,.95,'o'); bust(c,300,850,1.2,'exp','o',1); line(c,[(500,1330),(570,1130),(600,960)],84,'1F8A5B'); ell(c,605,930,42,42,'B87A55'); line(c,[(612,915),(665,850)],24,'B87A55'); return out(s)
def ausweis():
    s,c=base('4F8FC4','1C3A5E'); c.save(); c.translate(540,830); c.rotate(-.04); box(c,-400,-290,800,580,'FFFFFF',36); box(c,-400,-290,800,120,'2E9E5B',36); c.rectangle(-400,-210,800,40); c.fill(); c.restore(); box(c,190,700,250,320,'CFE6F0',14); c.save(); c.rectangle(190,700,250,320); c.clip(); bust(c,315,850,.8,'nico','h'); c.restore(); line(c,[(1080,1390),(960,1200),(900,1090)],120,'23262F'); ell(c,880,1060,72,64,'C98F68')
    return tx(s,(540,622,'VERSICHERUNG',72,'Black','white','mm'),(480,760,'NICO',80,'Black',DK,'lm'),(480,860,'Abteilung:',46,'Bold',(90,100,120),'lm'),(480,930,'verschwundene',50,'Black',DK,'lm'),(480,990,'Kronen',50,'Black',DK,'lm'))
nico99=lambda:cab('99',lambda c:(bust(c,540,870,1.5,'nico','h')),False)
def ich_kr():
    s,c=office('F2A93B','8A4A1E'); glow(c,540,700,700,'FFF1C0',.5); bust(c,540,830,1.5,'ich','h'); headset(c,540,830,1.5); crown(c,540,640,1.35,0,0,True); line(c,[(540,560),(528,610),(550,650),(540,740)],8,'FFFFFF'); return out(s)
