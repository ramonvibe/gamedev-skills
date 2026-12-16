import math
def peak(hz, mode, h=3., t=.4):
    v, g, dt, y, m = 2*h/t, 2*h/t/t, 1/hz, 0., 0.
    while True:
        if mode=='semi': v -= g*dt; y += v*dt
        elif mode=='exp': y += v*dt; v -= g*dt
        else: y += v*dt - .5*g*dt*dt; v -= g*dt
        m = max(m, y)
        if y <= 0: return round(m,3)
for m in ('semi','exp','exato'): print('pico', m, [peak(h,m) for h in (30,60,120,240)])
k=2; print('k=2: queda/subida', round(1/math.sqrt(k),3), 'reducao total', round(1-(1+1/math.sqrt(k))/2,4))
# hang simetrico conferido com integracao fina
def hang(v0,g,va,m,dt=1e-5):
    y=v=0.; v=v0; t=0.; top=0.
    while y>=0:
        a = -g*m if abs(v)<va else -g
        y += v*dt+.5*a*dt*dt; v += a*dt; t += dt; top=max(top,y)
    return top,t
v0,g,va,m=15.,37.5,4.,.5; top,t=hang(v0,g,va,m)
print('hang num', round(top,4), round(t,4), '| formula', round(v0*v0/2/g+va*va/2/g*(1/m-1),4), round(2*v0/g+2*va/g*(1/m-1),4))
print('hang Celeste px:', round(40*40/(2*900)*(1/.5-1),3))
print('corte:', end=' ')
tc,c=.1,.5; yc=v0*tc-.5*g*tc*tc; vc=v0-g*tc; print(round(yc+(c*vc)**2/(2*g),4))
print('coyote g=37.5: queda 0.1/0.2 s', .5*37.5*.01, .5*37.5*.04)
print('canabalt 8px ms @100/400/800:', [8/v*1000 for v in (100,400,800)])
print('inversao SMB/Mario:', round(18/70+18/35,3), round(6/30+6/13.125,3), '| skid', round(18**2/140,2), round(36/60,2))
print('celeste acel chao/ar:', 90/1000, round(90/650,3), 'parada px', 90**2/2000, 'dash px', 240*.15)
print('lerp .1 restante apos .5 s 30/60/120:', [round(.9**(f*.5)*100,2) for f in (30,60,120)], 'half-life', round(math.log(.5)/math.log(.9)/60,3))
print('normal .7 ->', round(math.degrees(math.acos(.7)),1), 'graus')
G=196.2
for n,v in (('JumpHeight 7.2',math.sqrt(2*G*7.2)),('JumpPower 50 (se v0)',50)): print(n, 'v',round(v,2),'h',round(v*v/2/G,2),'up',round(v/G,3),'ar',round(2*v/G,3))
