import numpy as np,wave
R=44100;D=21;N=R*D;o=np.zeros(N);g=np.random.default_rng(3)
def add(t,x,v=1):
    i=int(t*R);x=x[:max(0,N-i)];o[i:i+len(x)]+=x*v
def T(d): return np.arange(int(d*R))/R
def tone(fs,d,dec): t=T(d);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*dec*(1+.35*k)) for k,(f,a) in enumerate(fs))*np.minimum(1,t*800)
def lp(x,n): return np.convolve(x,np.ones(n)/n,'same')
def noise(d,n,dec): t=T(d);x=lp(g.normal(size=len(t)),n);return x/np.abs(x).max()*np.exp(-t*dec)
def drum(f=58,d=.7): t=T(d);return np.sin(2*np.pi*(f*t+f*1.1*(1-np.exp(-t*28))/28))*np.exp(-t*6)+.25*noise(d,20,45)
def bell(f): return tone([(f*.5,.5),(f,1),(f*1.19,.6),(f*1.5,.45),(f*2,.5),(f*2.74,.3)],3.2,1.3)
def anvil(): return tone([(1870,1),(2930,.7),(4410,.5),(6120,.3)],.9,7)+.4*noise(.9,3,70)
# drone D + A, swelling
t=np.arange(N)/R;o+=.05*(np.sin(2*np.pi*73.4*t)+.7*np.sin(2*np.pi*73.9*t)+.5*np.sin(2*np.pi*110*t)+.25*np.sin(2*np.pi*146.8*t))*(1+.3*np.sin(t*1.3))*np.minimum(1,t*2)
def pluck(f,v=.16): t=T(1.1);return v*sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*(3+k*1.6)) for k in range(1,7))
mel=[293.7,349.2,440,392,349.2,329.6,293.7,220]
b=2.5;i=0
while b<20:
    if not(11.4<b<12.5 or 14.7<b<15.3): add(b,pluck(mel[i%8]*(1 if i%16<8 else .75)))
    if not 12.4<b<16.4: add(b,drum(58 if i%4 else 46),.5 if i%4 else .8)
    b+=.5;i+=1
for b in(0,.5,1,1.5,2): add(b,drum(50),.7)
for b in(0,1,2): add(b,bell(330),.32)
for b in(5,5.5): add(b,anvil(),.3)
for b in(6,6.5): add(b,noise(.3,14,22),.8);add(b,drum(110,.25),.6)
for b in(7,7.5): add(b,anvil()[:8000]*np.exp(-T(8000/R)*20),.3);add(b,noise(.3,6,30),.5)
t2=T(1.0);add(8.1,noise(1,8,4)*np.sin(np.pi*t2)**.5,.45)
x=noise(1.9,3,0)*np.linspace(0,1,int(1.9*R))**3;add(9.6,x,.18)
add(11.5,noise(2.4,60,2.2),1.5);add(11.5,drum(34,2),1.6)
for k in range(17): add(12.55+k*.08,noise(.06,3,40),.09)
add(14.1,drum(44),.8);add(14.85,drum(40,1),1.5);add(14.85,noise(.2,30,25),.8)
add(16.95,tone([(2350,1),(3720,.6),(5230,.4)],1.6,3),.2);add(17.1,noise(.35,4,14),.8);add(17.1,drum(42,1),1.1);add(19.0,bell(294),.25)
o=np.tanh(o*1.1);o[-R:]*=np.linspace(1,0,R);o/=np.abs(o).max()*1.1
w=wave.open('audio.wav','wb');w.setparams((1,2,R,N,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
