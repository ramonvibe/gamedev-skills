# Corte de altura: formula x integracao fina independente; e cenarios do coyote com Jumping perdido
import math
def cut_sim(v0,g,t,c,dt=1e-6):
    y=0.;v=v0;tt=0.;done=False
    while True:
        if not done and tt>=t: v*=c; done=True
        if v<=0: return y
        y+=v*dt-.5*g*dt*dt; v-=g*dt; tt+=dt
for v0,g,t,c in ((10,20,.1,.5),(53.15,196.2,.06,.5),(8,25,.05,.4)):
    vt=v0-g*t; f=v0*t-.5*g*t*t+(c*vt)**2/(2*g)
    print('corte',(v0,g,t,c),'formula',round(f,4),'integracao',round(cut_sim(v0,g,t,c),4))
def scen(infer,ceil,see,hold=3,hz=60,COY=.10,BUF=.12,REARM=.10,MR=10,v0=53.15,g=196.2):
    """1 toque no chao no passo 5; pulo padrao no passo seguinte. Retorna pulos do script."""
    dt=1/hz; y=v=0.;sup=press=jumped=-1e3;ground=True;prev=None;extra=0;released=5+hold
    for i in range(120):
        now=i*dt; held=5<=i<released
        if i==6 and ground: v=v0;ground=False;just=True
        else: just=False
        state='J' if (just and see) else ('R' if ground else 'F')
        if held and prev is False: press=now
        prev=held
        if state=='J': jumped,sup,press=now,-1e3,-1e3
        elif infer and state=='F' and v>MR and now-sup<=COY: jumped,sup,press=now,-1e3,-1e3
        s=ground and now-jumped>=REARM
        if s: sup=now
        coy=state=='F' and now-sup<=COY and v<=MR
        if now-press<=BUF and (coy or (s and not held)):
            jumped,sup,press=now,-1e3,-1e3;extra+=1;v=v0;ground=False
        if not ground:
            y+=v*dt;v-=g*dt
            if y>=ceil: y=ceil;v=min(v,0)
            if y<=0: y=0;v=0;ground=True
    return extra
for ceil in (99,2,1,.5):
    print('teto',ceil,{(inf,see,h):scen(inf,ceil,see,h) for inf in (False,True) for see in (True,False) for h in (1,3,20)})
