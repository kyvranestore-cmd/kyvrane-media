"""Fertige Bausteine fuer Szenen: from kit import *  (enthaelt auch alles aus lib.py)
Personen: WHO um neue Figuren ergaenzen, dann bust(c,x,y,s,who,mood) [n neutral, s traurig, a boese, h froh, o ueberrascht], full(c,x,y,s,who,arm)
Kulissen: hall, door, paper, text(im,[(x,y,txt,groesse,'Black',farbe,'mm')])  Ausgabe: return out(s)
"""
from lib import *
import math
R=np.random.default_rng
class Z: t=0.0  # Uhr der Szene in Sekunden (setzt die Engine). Mit ANIM=True in der Szenendatei wird jedes Bild 15x pro Sekunde neu gezeichnet
def kl(a,b,f=ease): return f((Z.t-a)/(b-a))            # laeuft von 0 auf 1 zwischen Sekunde a und b
def wob(hz,amp,ph=0): return amp*math.sin(2*pi*hz*Z.t+ph)  # Schaukeln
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
        if Z.t and (Z.t+len(who)*.7)%2.7<.14: line(c,[(q*38-16,-2),(q*38+16,-2)],6,'1A1512')
        else: ell(c,q*38,-4,17,12 if mood!='a' else 9,'FFFFFF'); ell(c,q*38+lx,-3,8,9,'1A1512')
        d={'s':(10,6),'a':(10,-8),'n':(0,0),'h':(3,1) if who not in('krause',) else (-9,-6),'o':(9,-3)}[mood]; line(c,[(q*18,-32-d[0]*1.0+(8 if mood=='a' else 0)),(q*60,-32+d[1])],9,w['hair'] if not w.get('old') else 'C9CED6')
    line(c,[(0,6),(9,34),(-4,37)],5,'000000',.25)
    rgb(c,'7A2E2A'); c.set_line_width(8); c.set_line_cap(1)
    if Z.t and mood in 'hoa': m_=.72+.28*abs(math.sin(Z.t*8)+math.sin(Z.t*13.7))/2; c.translate(0,66*(1-m_)); c.scale(1,m_)
    if mood=='s': c.arc(0,84,28,pi*1.15,pi*1.85); c.stroke()
    elif mood=='n': c.move_to(-24,66); c.line_to(24,66); c.stroke()
    elif mood=='o': ell(c,0,70,15,20,'5A1F1C')
    elif mood=='h': c.move_to(-38,54); c.curve_to(-24,96,24,96,38,54); c.close_path(); c.fill(); rgb(c,'FFFFFF'); c.rectangle(-28,56,56,9); c.fill()
    else: c.move_to(-28,72); c.curve_to(0,80,20,70,36,54); c.stroke()
    if Z.t and mood in 'hoa': c.scale(1,1/m_); c.translate(0,-66*(1-m_))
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
def portrait(who,mood,bg='10172B',g='FFC070',tear=False,look=0,s=1.75):
    S,c=base(bg,'070A14'); glow(c,540,700,820,g,.4); bust(c,540,700,s,who,mood,look,tear); return out(S)
def talk(a,ma,b,mb,bg='10172B',g='FFC070'):
    s,c=base(bg,'070A14'); glow(c,540,600,800,g,.35); bust(c,290,760,1.25,a,ma,1); bust(c,800,760,1.25,b,mb,-1); return out(s)
def clock(t,red=False):
    s,c=base('0A0D18','05060C'); glow(c,540,760,760,'FF5A4A' if red else 'FFC070',.45); h,m=map(int,t.split(':')); rgb(c,'EDEFF4'); c.arc(540,720,310,0,2*pi); c.fill(); rgb(c,'1B2233'); c.set_line_width(26); c.arc(540,720,310,0,2*pi); c.stroke()
    for k in range(12): a=k*pi/6; line(c,[(540+math.sin(a)*262,720-math.cos(a)*262),(540+math.sin(a)*(222 if k%3==0 else 242),720-math.cos(a)*(222 if k%3==0 else 242))],12,'1B2233')
    a=(h%12+m/60)*pi/6; line(c,[(540,720),(540+math.sin(a)*150,720-math.cos(a)*150)],24,'1B2233'); a=m*pi/30; line(c,[(540,720),(540+math.sin(a)*225,720-math.cos(a)*225)],15,'C23A42'); ell(c,540,720,22,22,'C23A42')
    return text(out(s),[(540,1160,t,150,'Black',(255,90,74) if red else GR,'mm')])
def calendar(monat='DEZEMBER',tag='31'):
    s,c=base('10172B','070A14'); glow(c,540,760,800,'FF6A5A',.4); rgb(c,'000000',.4); rr(c,232,462,640,720,36); c.fill(); rgb(c,'F4F2EC'); rr(c,220,440,640,720,36); c.fill(); rgb(c,'C23A42'); rr(c,220,440,640,170,36); c.fill(); c.rectangle(220,560,640,50); c.fill()
    for x in(360,720): rgb(c,'39435F'); rr(c,x-14,400,28,90,12); c.fill()
    return text(out(s),[(540,528,monat,84,'Black','white','mm'),(540,880,tag,380,'Black',DK,'mm')])
