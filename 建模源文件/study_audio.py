"""铅笔列车. Half-minute cue for the study model. Generated from mathematics and notes.
140 bpm. The first model, gate and bell chime occupy beats 8, 20 and 25.
"""
from pathlib import Path
import math,numpy as np,json,subprocess,re
import score as s
from score import S,ft,smooth,place,note,bass,string,brushes,fuzz,flt,pitch,hz,tau,un
out=s.out
s.N=30*S;s.mix=np.zeros((2,s.N),'f');s.send=s.mix.copy()
B=3/7;bar=4*B
def blocks(at,key,v,pan):
 t=ft(1.0);f=hz(pitch(key))
 y=np.zeros_like(t)
 for r,a,d in ((1,1,.236),(3.967,.36,.055),(9.64,.092,.047),(1.006,.43,.36)):
  y+=(np.sin(tau*f*r*(t+.00016*(1-np.exp(-t/.027))))*a*np.exp(-t/d))
 y+=fuzz(t,176,3490)*np.exp(-t/.013)*.403
 place(at,y*smooth(t/.0027)*smooth((1-t)/.169),v,pan,.29)
 s.notes.append([round(at,4),pitch(key),.41,'wood',v])
def writing():
 # Pencil strokes move gently across the sheet. Model the friction and dry tip taps separately.
 for i,(at,dt,pan)in enumerate([(0.034,.265,-.67),(.354,.23,-.62),(.638,.190,-.38),(.91,.312,-.24),
     (1.28,.114,-.066),(1.458,.183,.05),(1.73,.323,.17),(2.117,.206,.43),(2.416,.351,.502),(2.785,.164,.647)]):
  t=ft(dt)
  speed=np.sin(math.pi*t/dt)**.66
  zeta=fuzz(t,8,61)
  env=speed*(.76+.21*np.sin(tau*(7.7+i*.53)*t+i)+.42*zeta)
  grit=1.08*fuzz(t,2135,5825)+.34*fuzz(t,389,776)+.713*fuzz(t,6240,8534)
  place(at,grit*env,.031,pan+(.124 if i%2==0 else -.092)*t/dt,.056)
  if i in (0,3,5,8):
   u=ft(.114)
   tap=(1.35*fuzz(u,141,1686)+.39*np.sin(tau*478*u))*smooth(u/.002)*np.exp(-u/.015)
   place(at-.007,tap,.062,pan,.117)
 # The rise from a floor plan to a board, the train and the final pullback.
 for at,length,lev in [(3.41,1.74,.16),(6.64,1.94,.15),(13.66,1.22,.072),(24.73,3.49,.136)]:
  t=ft(length);env=smooth(t/(length*.39))*smooth((length-t)/(length*.573))
  midt=length*.47
  for pan in [-.53,.53]:
   low=fuzz(t,77,354);high=fuzz(t,789,3101)
   place(at-midt,(low+.207*high)*env,lev,pan+.325*np.tanh(3*(t-midt)),.12)
def cue():
 voicing=[
  'G2 D3 B3 D4 A4','D2 A3 C4 E4 A4',
  'G2 D3 B3 D4 A4','B1 G3 B3 D4 F#4',
  'C2 G3 C4 E4 B4','D2 A3 D4 F#4 A4',
  'E2 G3 B3 E4 F#4','C2 G3 C4 E4 G4',
  'G2 B3 D4 G4 A4','F#2 A3 C4 D4 A4',
  'E2 G3 B3 D4 G4','B1 F#3 B3 D4 A4',
  'C2 G3 C4 E4 G4','D2 A3 C4 E4 F#4',
  'C2 G3 C4 E4 B4','D2 A3 C4 D4 F#4',
  'G2 D3 B3 D4 G4']
 motif=[
  '0:G4 2:D5 3:B4','0:A4 2:E5 3:D5',
  '0:B4 1:D5 1.5:E5 2:G5 3:D5','0:B4 1.5:A4 2:G4 3:D5',
  '0:E5 1:G5 2:E5 2.5:D5 3:C5','0:A4 1.5:D5 2:F#5 3:A5',
  '0:G5 1:F#5 1.5:E5 2:D5 3:B4','0:C5 1:B4 2:G4 3:A4',
  '0:B4 1:D5 1.5:E5 2:G5 3:B5','0:A5 1:F#5 2:D5 3:A4',
  '0:B4 1:E5 2:G5 2.5:F#5 3:E5','0:D5 1.5:B4 2:A4 3:F#4',
  '0:G4 1:C5 1.5:E5 2:G5 3:E5','0:F#5 1.5:E5 2:D5 3:A4',
  '0:B4 1:C5 2:E5 3:G5','0:A5 1:F#5 2:E5 3:D5',
  '0:G5 .5:D5 1:B4 1.5:G4']
 for i,(h,tune)in enumerate(zip(voicing,motif)):
  at=i*bar;ks=[pitch(k) for k in h.split()]
  dyn=.51 if i<2 else 1 if i<6 or 8<=i<11 else .83
  if i>=2:bass(at,ks[0],bar-.08,.095*dyn)
  note(at+.01,ks[0]+12,.089*dyn,bar-.065,-.21,'felt',.19)
  if 2<=i<=15:
   for j,k in enumerate([1,3,2,4,1,3,2,4]):
    if j==5 and i%2==1 or j==3 and i%2==0:continue
    note(at+j*.5*B+(.019 if j%2 else .008),ks[k],(.042 if not j%2 else .026)*dyn,.39,-.36 if j%2==0 else .23,'pluck',.275)
   for j in range(4):
    if j==0 or (j==2 and i%2==0):brushes(at+j*B,.104*dyn,'kick',0)
    if j%2==1:brushes(at+j*B+.017,.027*dyn,'rim',-.19)
    if i not in (6,7,11):
     brushes(at+(j+.51)*B,.034*dyn,'brush',.46)
  if i==0 or i>=4:
   for j,k in enumerate([1,2,3]):
    string(at-.165,ks[k],bar-.073,[.0165,.0155,.0113][j]*dyn,[-.25,.06,.264][j],1.08)
  parts=[p.split(':')for p in tune.split()]
  for j,(beat,k) in enumerate(parts):
   x=at+float(beat)*B+(.106 if not i and not j else .009)
   length=bar if i==16 else B*(float(parts[j+1][0])-float(beat)if j+1<len(parts)else 4.-float(beat))
   vol=(.102 if i<2 else .122)*(.84 if float(beat)%1 else 1.)
   if i<2 or i in (3,4,7,11,12):blocks(x,k,vol*.95,un(-.24,.24))
   else:note(x,k,vol,length*.96,.071,'solo',.309)
   if i in (2,5,8,10,14,15,16)and j==0:blocks(x+.004,k,.054,.238)
  if i==16:
   for j,k in enumerate(ks[1:]):note(at+j*.064,k,.063,1.96,un(-.39,.25),'felt',.35)
 for at,k,v in [(3.43,'G5',.047),(8.593,'D6',.032),(10.814,'E6',.049),(14.092,'B5',.052),(17.182,'G5',.043),(21.65,'D6',.038),(25.716,'A5',.033),(27.47,'G5',.071)]:
  note(at,k,v,1.4,.093,'chime',.478)
def master():
 writing();cue();s.strike.cache_clear();s.room()
 for ch in range(2):
  dry=flt(s.mix[ch],39,14365)
  dry-=.087*flt(dry,184,559,1)
  s.mix[ch]=dry
 s.mix[:,:S]*=smooth(ft(1.)/.082)
 s.mix[:,-2*S:]*=smooth((1.958-ft(2.))/1.34)
 rms=float(np.sqrt(np.mean(s.mix**2)))
 mix=.881*np.tanh(s.mix*.121/rms/.881)
 tmp=out/'铅笔列车.f32';tmp.write_bytes(mix.T.astype('<f4').tobytes())
 raw=['ffmpeg','-y','-hide_banner','-nostdin','-f','f32le','-ar','48000','-ac','2','-i',str(tmp)]
 log=subprocess.run(raw+['-af','loudnorm=I=-17:TP=-1.8:LRA=9:print_format=json','-f','null','-'],capture_output=True,check=True)
 stats=json.loads(re.findall(rb'\{[^{}]*\}',log.stderr)[-1])
 gain=min(-17.-float(stats['input_i']),-1.85-float(stats['input_tp']))
 print('LUFS, TP before',stats['input_i'],stats['input_tp'],'static gain dB',round(gain,3),flush=True)
 subprocess.run(raw+['-v','error','-af','volume=%.4fdB'%gain,'-c:a','pcm_s24le',str(out/'铅笔列车.wav')],check=True)
 (out/'铅笔列车.json').write_text(json.dumps(sorted(s.notes),ensure_ascii=False,indent=1),'utf8')
 print('written',len(s.notes),'notes',flush=True)
if __name__=='__main__':master()
