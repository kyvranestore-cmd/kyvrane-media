from lib import *
def _stn(): return station(True)
def person_station(): return station(True)
def empty_station(): return station(False)
def window_street():
    f=street_img(0).copy(); blend(f,winframe(),0,0); return f
def street_wave(): return street_img(1)
def hallway():
    s,c=base('0B0F1C','05070E'); lin(c,0,0,0,1300,(0,'1C2236',1),(1,'141929',1)); c.rectangle(0,0,W,1300); c.fill(); lin(c,0,1300,0,H,(0,'20263A',1),(1,'090B14',1)); c.rectangle(0,1300,W,620); c.fill()
    rgb(c,'2D3550'); c.rectangle(330,440,420,860); c.fill(); lin(c,0,480,0,1300,(0,'2B3A66',1),(1,'16203C',1)); c.rectangle(362,476,356,824); c.fill()
    glow(c,540,900,420,'FFE0A0',.8); lin(c,362,0,718,0,(0,'39476E',1),(1,'222C4A',1)); c.move_to(362,476); c.line_to(560,520); c.line_to(560,1370); c.line_to(362,1300); c.close_path(); c.fill(); rgb(c,'C6FF3D'); rr(c,520,900,20,80,8); c.fill()
    c.save(); c.set_operator(cairo.OPERATOR_ADD); lin(c,0,1300,0,1800,(0,'FFE0A0',.45),(1,'FFE0A0',0)); c.move_to(560,1300); c.line_to(718,1300); c.line_to(960,1800); c.line_to(520,1800); c.close_path(); c.fill(); c.restore()
    for i in range(5): rgb(c,'2A324C'); rr(c,70+0*i,620+i*92,190,74,8); c.fill(); rgb(c,'0C101C'); c.rectangle(100,640+i*92,130,8); c.fill()
    return arr(s)[...,:3]
def _narr(c,x,y,s):
    # Erzaehler: ohne Kapuze, dunkles Shirt von hinten beleuchtet
    person(c,x,y,s,False)
def two_street():
    s,c=street(True)
    for x in(330,150): rgb(c,'000000',.45); c.save(); c.translate(x+(560 if x==150 else 0),1190); c.scale(1,.15); c.arc(0,0,100,0,2*pi); c.restore(); c.fill()
    person(c,330,1190,1.6,True); person(c,710,1190,1.6,False); return arr(s)[...,:3]
def key():
    s,c=base('10172B','070A14'); glow(c,540,800,760,'FFC070',.5); c.set_line_cap(1); c.set_line_join(1)
    c.save(); c.translate(600,640); c.rotate(.5); lin(c,-120,0,120,0,(0,'B9802E',1),(.5,'FFE09A',1),(1,'A86F22',1)); c.set_line_width(46); c.arc(0,0,105,0,2*pi); c.stroke(); c.rectangle(-24,120,48,430); c.fill(); c.rectangle(20,430,80,44); c.fill(); c.rectangle(20,500,56,44); c.fill(); c.restore()
    c.save(); c.translate(330,830); c.rotate(-.16); rgb(c,'D8DCE4'); c.set_line_width(6); c.move_to(120,-60); c.line_to(250,-190); c.stroke(); rgb(c,'000000',.4); rr(c,-190,-62,380,230,20); c.fill(); rgb(c,'F2EBD8'); rr(c,-200,-78,380,230,20); c.fill(); rgb(c,'10172B'); c.arc(140,-46,13,0,2*pi); c.fill()
    rgb(c,'39435F'); c.set_line_width(9)
    import math as m
    for r,(y,w) in enumerate(((0,270),(50,230),(100,150))):
        c.move_to(-160,y)
        for k in range(1,w//15): c.line_to(-160+k*15,y+(-1)**k*(7+(k*7+r)%6))
        c.stroke()
    c.restore(); return arr(s)[...,:3]
def _dark(im,a=.42):
    g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); m=cv2.addWeighted(im,.35,g,.65,0); return cv2.merge([cv2.convertScaleAbs(m[...,0],alpha=a),cv2.convertScaleAbs(m[...,1],alpha=a*1.1),cv2.convertScaleAbs(m[...,2],alpha=a*1.55)])
def closed_station(): return _dark(station(False))
def shop():
    s,c=base('3A2A1C','1A130E'); lin(c,0,0,0,1300,(0,'6B4D2E',1),(1,'8C6638',1)); c.rectangle(0,0,W,1300); c.fill(); lin(c,0,1300,0,H,(0,'4A3524',1),(1,'17100B',1)); c.rectangle(0,1300,W,620); c.fill()
    for x in(180,540,900): rgb(c,'20160E'); c.rectangle(x-2,0,4,150); c.fill(); rgb(c,'FFF3CF'); c.arc(x,170,30,0,2*pi); c.fill(); glow(c,x,175,430,'FFD48A',.6)
    for row,y in enumerate((330,720,1110)):
        rgb(c,'2A1C12'); c.rectangle(0,y-10,W,14); c.fill()
        for k in range(5): x=90+k*225; rgb(c,'D8DCE4'); c.set_line_width(5); c.move_to(x,y); c.line_to(x,y+34); c.stroke(); hoodie(c,x,y+145,.5)
    return arr(s)[...,:3]
def shop_note():
    im=flatlay().copy(); blend(im,note(),330,800); return im
def shop_dark(): return _dark(shop(),.22)
def shop_two():
    im=shop(); im=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA),(0,0),2.2),(W,H)); im=cv2.convertScaleAbs(im,alpha=.75); s,c=surf(W,H)
    for x in(330,740): rgb(c,'000000',.4); c.save(); c.translate(x,1300); c.scale(1,.14); c.arc(0,0,130,0,2*pi); c.restore(); c.fill()
    person(c,330,1300,2.3,True); person(c,740,1300,2.3,False); blend(im,spr(pil(s)),0,0); return im
