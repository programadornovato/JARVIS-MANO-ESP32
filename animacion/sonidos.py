# Sonidos de Jarvis con la mano. Cada efecto va en el mismo segundo que en escenas.js
from efectos import *
DUR={'1':10,'3':13,'4':9,'5':12,'7':11,'intro':15}
def tacha(s,t,p=0): s.golpe(t+.2,.55,p);s.tono(t+.18,190,140,.35,.16,p)
def gesto(s,a,p0=-.6,p1=0,p2=.6):   # presiona ACTIVAR, gira la mano y la ventana se mueve
    s.clic(a-.4,.45,p0);s.aire(a-.05,.4,.24,p0,p0);s.camp(a+.2,1760,.5,.12,p0,8);s.aire(a+.25,.5,.3,p1,p2);s.golpe(a+.7,.3,p2);s.clic(a+.7,.2,p0)
def energia(s,t,p=0): s.tono(t,140,520,.7,.14,p);s.camp(t+.5,1046,1.1,.13,p,4)
def par(s,t,p=0): s.camp(t,988,.7,.2,p,6);s.camp(t+.14,1318.5,.9,.2,p,5)
def e1(s):
    s.pop(.05,.3);s.pop(.3,-.6,480);s.pop(1,-.6,560);gesto(s,2,-.6,0,.6);s.bien(3.1,.15,.2);s.pop(4.9,0,440);s.pop(5.1,.5,500);tacha(s,5.7,.5);tacha(s,6.7,0)
def e2(s):
    energia(s,.1);s.pop(.6,0,520);s.pop(2.1,-.6);habla(s,2.3,.9,-.6);tacha(s,3.1,-.6);s.pop(4.7,.6,480);s.clic(5,.45,.6);s.aire(5.35,.4,.26,.6,.6);s.camp(5.6,1760,.6,.14,.6,7);s.bien(6,.18,.5)
def e3(s):
    for i,(t,p) in enumerate(((.1,-.8),(.3,-.2),(.5,.2),(.7,.7))):s.pop(t+.03,p,420+50*i,.2)
    s.pop(1.5,-.8,520);s.clic(1.8,.45,-.8);s.aire(2.15,.45,.28,-.8,-.8);viaje(s,3.6,.7,-.8,-.2);s.pop(4.6,-.2,480)
    for i in range(5):s.tono(4.8+i*.12,700+90*(i*3%5),700+90*(i*3%5),.07,.09,-.2)
    s.camp(5.4,1318.5,.8,.2,-.2,6);viaje(s,7.3,.5,-.2,.2);par(s,7.85,.2);viaje(s,8.8,.4,.2,.6);s.aire(9.25,.5,.3,.5,.9);s.golpe(9.75,.35,.8);s.bien(9.95,.17,.5)
def e4(s):
    s.pop(.1,-.5);s.tono(.4,300,520,1.7,.05,-.5);tacha(s,2.2,-.5);s.golpe(3.05,.7,-.5);s.camp(3.05,784,1,.16,-.5);s.pop(4,.1);s.pop(5,.3,520)
    s.pop(5.4,.5,440)
    for i in range(6):s.tecla(5.5+i*.07,.5)
    s.pop(5.8,.5,600);s.aire(6.55,.5,.25,1,.4);par(s,7,.4)
def e5(s):
    s.pop(.08,.3);s.pop(.15,-.6,480);gesto(s,.9,-.6,.6,0);gesto(s,2.9,-.6,0,.6);s.aire(4.7,.3,.12,-.6,-.6)
    s.clic(5.3,.45,-.6);s.aire(5.65,.4,.24,-.6,-.6);s.tono(5.95,400,1200,.45,.13,.6);s.golpe(6.4,.5,.6);s.camp(6.4,1568,.8,.14,.6)
    s.clic(8,.45,-.6);s.aire(8.35,.4,.24,-.6,-.6);s.tono(8.65,1200,400,.45,.13,.6);s.pop(9.1,.6,380);s.bien(9.6,.13)
def e6(s):
    for i in range(4):
        a=.3+i*1.35;p=-.7+.46*i;s.aire(a-.05,.4,.16,p,p);s.golpe(a+.27,.55,p);s.golpe(a+.55,.2,p);s.pop(a+.55,p,430+60*i,.2)
    s.clic(3.9,.6,.2);s.clic(4.2,.35,.2);s.bien(5.3,.16)
def e7(s):
    s.pop(.1,-.5);s.clic(2,.6,-.6);s.camp(2.02,1318.5,.6,.13,-.6,7);s.aire(2.45,.4,.24,-.3,-.3);s.aire(2.75,.5,.3,-.7,-.2);s.golpe(3.2,.3,-.3);s.bien(3.4,.16,-.5);s.clic(3.5,.35,-.6);s.pop(5,.5,460)
    for i in range(17):s.ruido(5.7+i*.185,.1,1500,5000,.11,.4,.02,.05)
    s.pop(7,.5,360);s.tono(7.1,260,190,.35,.12,.5)
def e8(s):
    s.pop(.12,-.5)
    for i in range(12):s.tecla(.4+i*.1,-.5)
    tacha(s,1.6,-.5);s.pop(2,-.5);s.aire(2.65,.65,.3,.9,.4);s.golpe(3.2,.25,.4);s.pop(3.45,.2,480);s.pop(3.85,.6,540);s.clic(4.3,.6,.4)
    for i in range(16):s.tono(4.6+i*.105,500+55*i,500+55*i,.055,.08,.4)
    s.bien(6.4,.22,.4)
def e9(s):
    for i,a in enumerate((.4,1.7,3.1,4.8)):s.aire(a-.1,.3,.14,-.75+.5*i,-.75+.5*i);s.pop(a+.03,-.75+.5*i,400+60*i,.34)
    s.tono(.7,300,1100,.9,.06,-.75)
    for t in(2.1,2.3,2.5,2.7):s.clic(t,.45,-.25)
    par(s,3.9,.25);gesto(s,5.5,.75,.6,.9);s.bien(6.5,.16)
def e10(s):
    s.aire(.05,.4,.2);energia(s,.2);s.pop(.5,0);s.pop(.7,-.6,480);s.pop(.85,.6,540);s.clic(.8,.4);s.aire(1.15,.4,.24);s.aire(1.75,.45,.3);s.golpe(2.18,.95);s.bien(2.3,.22);s.camp(2.2,392,1.8,.18);s.camp(2.2,196,2.2,.14)
def eintro(s):  # beneficios, sin circuito
    energia(s,.05,.5);s.pop(.2,.6);gesto(s,1.1,.6,-.7,-.1);s.pop(1.8,-.3,520);s.clic(3.1,.45,.6);s.aire(3.45,.4,.24,.6,.6);s.tono(3.75,400,1200,.45,.13,-.1);s.golpe(4.2,.5,-.1);s.camp(4.2,1568,.8,.14,-.1)
    s.clic(5.1,.45,.6);s.aire(5.45,.4,.24,.6,.6);s.tono(5.75,1200,400,.45,.13,-.1);s.pop(6.15,-.1,400);s.aire(7.05,.6,.3,0,-.9)
    for i,a in enumerate((7.7,8.7,9.7,10.7)):s.pop(a+.05,-.4,420+70*i,.34);s.camp(a+.08,784*[1,1.122,1.26,1.5][i],.8,.13,-.4,6)
    s.aire(11.85,.6,.32);s.clic(12.2,.4);s.aire(12.55,.4,.24);s.golpe(13.3,.95);s.bien(13.4,.22);s.camp(13.32,392,1.5,.18);s.pop(13.65,0,520)
