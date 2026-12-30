"""Window Seat | 靠窗. Original 87-second cue. No sample libraries or downloaded sounds.
Synthesis and arrangement at 48 kHz. The locations in seconds also match T01-T22.
"""
from pathlib import Path
import numpy as np,math,sys,random,wave,functools,re,json,time
from math import pi,sin,cos,exp
from scipy.signal import butter,sosfilt,fftconvolve
root=Path(__file__).resolve().parent.parent
out=root/'工作'/'声音';out.mkdir(exist_ok=True,parents=True)
S=48000;N=S*87;tau=2*pi
rng=random.Random(19500317);nd=np.random.default_rng(2147)
un=rng.uniform
mix=np.zeros((2,N),dtype='f');send=mix.copy()
notes=[]
def ft(d):return np.arange(round(d*S),dtype='f')/S
def pitch(q):
 if type(q)==int:return q
 a=re.fullmatch('([A-G])([#b]?)([0-8])',q)
 assert a,q
 s={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
 return 12*(int(a[3])+1)+s[a[1]]+({'#':1,'b':-1,'':0}[a[2]])
def hz(key):return 440*2**((key-69)/12)
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3.-2.*x)
def flt(x,lo=0,hi=0,order=2):
 if hi:return sosfilt(butter(order,[lo,hi] if lo else hi,btype='bandpass' if lo else 'lowpass',fs=S,output='sos'),x).astype('f')
 return sosfilt(butter(order,lo,btype='highpass',fs=S,output='sos'),x).astype('f')
def fuzz(t,lo,hi):return flt(nd.standard_normal(len(t),dtype='f'),lo,hi)
def place(at,buf,vol,pan=0,room=.19):
 index=round(at*S);i=max(0,index);u=min(N,index+len(buf))
 if i>=u:return
 f=buf[i-index:u-index]*vol
 for ch in (0,1):
  k=(np.sqrt(np.clip(1.+(2*ch-1)*pan,.002,2)) if isinstance(pan,np.ndarray)else math.sqrt(max(0,1.+(2*ch-1)*pan)))
  if isinstance(k,np.ndarray):k=k[i-index:u-index]
  a=f*k
  mix[ch,i:u]+=a
  if room:send[ch,i:u]+=a*room
@functools.lru_cache(78)
def strike(key,sound):
 # The higher partials decay faster. A small amount of stretch and unison drift
 # separates the three strings in the piano, and the pairs of picking voices.
 f=hz(key)
 bell=sound=='chime';sustain=sound in ('felt','solo')
 length=5.11 if sustain else 3.35 if bell else 2.25
 t=ft(length);y=np.zeros_like(t)
 wob=.000127*(f/361)**1.4+.000026*(147/f)**1.7
 if bell:
  partials=[(1,.76,1.09),(2.011,.41,.694),(2.686,.192,.48),(3.982,.102,.32),(5.41,.072,.284),(7.82,.014,.227)]
 elif sustain:
  spectrum=[1.,.519,.235,.114,.164,.068,.076,.037,.027,.021,.015,.014,.012,.007,.006,.005,.004,.003]
  partials=[(j*math.sqrt(1+wob*j*j),a,(2.37 if sound=='solo'else 1.756)/(1+.265*(j-1))*(280/f)**.284)for j,a in enumerate(spectrum,1)]
 else:
  partials=[(j*math.sqrt(1+.000018*j*j),x,.84/(1+.25*(j-1)))for j,x in enumerate([1,.415,.226,.13,.053,.075,.026,.03,.018,.019,.011,.008],1)]
 for j,(mul,a,d)in enumerate(partials,1):
  h=f*mul
  if h>S*.425:continue
  body=.93/(1+(h/(3460 if bell else 2450 if sound=='solo'else 1740))**2)
  if not sustain and not bell:body*=1+.35*math.cos(pi*j*.36)
  env=np.exp(-t/d)*(.93+.13*np.exp(-38*t))
  if sustain:
   env=env*(.532+.468*np.cos(tau*(.00091+.00012*j)*h*t))
   if j>1:env*=.55+.56*np.exp(-7*t)
  phase=un(-.09,.11) if j==1 else un(-1.6,1.6)
  stretch=.00085 if not sustain else .00031
  y+=a*body*env*np.sin(tau*h*(t+stretch*.027*(1-np.exp(-t/.027)))+phase)
 y*=1-np.exp(-t/(.0045 if sustain else .00135))
 attack=fuzz(t,116,2680 if sustain else 4270)
 y+=(.118 if sustain else .13)*attack*np.exp(-t/.015)*smooth(t/.003)
 if sustain:
  y+=.038*np.sin(tau*99*t)*np.exp(-t/.048)*smooth(t/.002)
  y+=.023*np.sin(tau*174*t+.3)*np.exp(-t/.07)*smooth(t/.008)
 return y*smooth((length-t)/.21)
def note(at,q,v=.13,len_s=1.3,pan=.0,sound='felt',space=.264):
 key=pitch(q);base=strike(key,sound)
 tail=.91 if sound in ('felt','solo')else .376
 size=min(len(base),round((len_s+tail)*S))
 f=base[:size].copy()
 t=ft(size/S);f*=np.exp(-np.maximum(0,t-len_s)/(tail*.24))*smooth((t[-1]-t)/.043)
 vol=v*un(.927,1.048)
 p=pan+max(-.27,min(.27,(key-62)*.009))
 place(at,f,vol,p,space)
 notes.append([round(at,4),key,round(len_s,4),sound,round(v,4)])
def string(at,q,dur,v,pan=0,slow=1.):
 k=pitch(q);f=hz(k);attack=.52*slow;length=dur+1.24
 t=ft(length)
 swell=smooth(t/attack)*smooth((length-t)/1.47)*(.942-.083*np.cos(2*pi*t/max(.8,dur)))
 for j in (-1,1):
  delta=un(.00075,.0028)*j
  pitchline=t*(1+delta)+.00008*np.sin(tau*un(4.12,5.3)*t+un(0,tau))*smooth(t/.75)+.00031*np.sin(tau*.496*t+un(0,tau))
  y=np.zeros_like(t)
  arc=un(.12,2.6)
  for r,a in enumerate([1,.63,.422,.267,.183,.156,.091,.075,.055,.037,.031,.026,.02,.016,.012,.009],1):
   if r*f>=6700:break
   y+=a/(1+(r*f/1540)**2)*np.sin((tau*f*r)*pitchline+arc*r+un(-.3,.3))
  y+=fuzz(t,1000,5200)*.028
  place(at+un(-.08,.025),y*swell,v*.56,pan+j*.28,.485)
 notes.append([at,k,dur,'bow',v])
def bass(at,key,dur,v=.088):
 f=hz(pitch(key));t=ft(dur+.353)
 def sine(r):return np.sin(tau*r*f*t+(.036*r)*(1-np.exp(-t/.034)))
 y=(sine(1)+.406*sine(2)+.171*sine(3)+.079*sine(4)+.040*sine(5))*smooth(t/.052)*smooth((dur+.32-t)/.492)*(.51+.59*np.exp(-2.3*t))
 place(at,y,v,.0,.061)
 notes.append([at,pitch(key),dur,'bass',v])
def brushes(at,v,style='kick',pan=0):
 if style=='kick':
  t=ft(.438)
  y=np.sin(tau*(50*t+1.68*(1-np.exp(-51*t))))*np.exp(-t/.112)
  y+=.114*fuzz(t,60,1000)*np.exp(-t/.01)
  y*=smooth(t/.003)*smooth((.426-t)/.09)
 elif style=='rim':
  t=ft(.172);y=(np.sin(tau*384*t)+.52*np.sin(tau*781*t)+.23*np.sin(tau*1207*t))*np.exp(-t/.021)
  y+=fuzz(t,487,5401)*2.05*np.exp(-t/.032);y*=smooth(t/.0012)
 elif style=='brush':
  t=ft(.277);y=(fuzz(t,2570,10611)+.322*fuzz(t,1667,7283))*np.exp(-t/.064)*smooth(t/.023)
 else:
  t=ft(.267);y=(fuzz(t,5600,12221)+.56*fuzz(t,2370,5169))*np.exp(-t/.038)*smooth(t/.011)
 place(at,y,v,pan,.146)

# Voicings are written low to high. The middle register keeps the camera transitions connected.
harmony={
 'D':'D2 A3 D4 E4 F#4 A4','D6':'D2 F#3 A3 B3 E4 F#4','F':'F#2 A3 D4 F#4 A4 D5',
 'G':'G2 G3 B3 D4 F#4 A4','G6':'G2 B3 D4 E4 A4 B4','B':'B1 F#3 A3 B3 D4 F#4',
 'A':'A2 A3 C#4 E4 A4 B4','A4':'A2 G3 A3 D4 E4 B4','C':'C#2 E3 A3 C#4 E4 B4',
 'FA':'F#2 A3 C#4 E4 F#4 A4','E':'E2 G3 B3 D4 F#4 G4','EG':'G2 G3 B3 D4 E4 B4',
 'BD':'B1 F#3 B3 D4 E4 A4','DA':'A2 F#3 A3 D4 E4 F#4','GF':'G2 B3 D4 F#4 A4 D5',
 'GA':'A2 G3 B3 D4 F#4 A4','GM':'G2 A#3 D4 G4 A4 D5'
}
progress=[
 (0,'D6'),(2,'G'),(4,'A4'),
 (6,'D'),(8,'C'),(10,'B'),(12,'G'),
 (14,'D'),(16,'F'),(18,'G6'),(20,'GA'),(21,'A'),
 (22,'B'),(24,'F'),(26,'G'),(28,'A4'),(29,'D'),(31,'A'),
 (33,'E'),(35,'FA'),(37,'G6'),(39,'GA'),(40,'A'),
 (41,'D'),(43,'C'),(45,'B'),(47,'G'),
 (49,'F'),(51,'G6'),(53,'D'),(55,'A'),
 (57,'BD'),(59,'F'),(61,'E'),(62,'GA'),
 (63,'G'),(65,'F'),(67,'E'),(69,'A4'),(70,'B'),(72,'G6'),
 (74,'D'),(76,'FA'),(78,'G'),(80,'A4'),
 (81,'G'),(82.5,'GA'),(83.5,'D'),(87,None)]
# Aligned to the 22 cuts. The descending answer is varied on the walk through the gardens.
tune=[
 (0.0,'0:F#4~1.53 1.51:A4 2:B4~1.25 3.51:A4 4:E5~1.17 5.49:D5'),
 (6,'0:D5~.93 1:A4 1.5:F#4 2:E4~.94 3:A4 3.47:C#5 4:D5~1.28 5.48:F#5 6:E5~.82 7:B4~.96'),
 (14,'0:A4~.77 .95:F#4 1.48:E4 2:D4~.64 2.75:E4 3:F#4~.81 4:B4~.95 4.99:A4 5.5:F#4 6:E4~.91 7:C#4~.7'),
 (22,'0:D4~.91 1:F#4 1.52:A4 2:D5~.92 3:A4 3.5:F#4 4:G4~.88 5:A4 5.52:B4 6:E5~.84'),
 (29,'0:F#5~.96 1:E5 1.51:D5 2:C#5~.59 2.75:B4 3:A4~.9'),
 (33,'0:G4~.91 1:D5 1.5:B4 2:A4~.88 3:F#4 3.49:E4 4:D4~1.23 5.5:E4 6:G4~.74 7:A4 7.52:C#5'),
 (41,'0:D5~1.12 1.5:F#5 2:E5~.94 3:C#5 3.5:A4 4:B4~.93 5:D5 5.5:E5 6:F#5~.85 7:A5~.83'),
 (49,'0:F#5~.65 .8:E5 1:D5~.91 2:B4~1.22 3.52:D5 4:E5~.96 5:F#5 5.52:D5 6:C#5~.7 6.75:B4 7:A4~.86'),
 (57,'0:F#4~.82 1:A4 1.51:B4 2:D5~.96 3:E5 3.48:C#5 4:B4~.56 4.75:G4 5:A4~.89'),
 (63,'0:D5~1.29 1.51:B4 2:A4~.94 3:F#4 3.51:A4 4:B4~.62 4.78:A4 5:G4~.53 5.54:F#4 6:E4~.88'),
 (70,'0:F#4~.92 1:A4 1.48:D5 2:B4~.9 2.99:D5 3.5:E5'),
 (74,'0:F#5~.93 1:E5 1.5:D5 2:C#5~.56 2.75:B4 3:A4~.81 4:G4~.74 5:B4 5.51:D5 6:E5~.86'),
 (81,'0:B4~.98 1:D5 1.5:E5~.90 2.5:D5~2.75')]
def song():
 for j,((a,name),(b,_)) in enumerate(zip(progress,progress[1:])):
  ks=[pitch(q)for q in harmony[name].split()]
  d=b-a;strong=41<=a<63 or 70<=a<81
  quiet=a<6 or 25<=a<33 or 63<=a<70 or a>=81
  ar=(.83 if quiet else 1.01 if strong else .93)
  key=ks[0]
  # Left hand. The low octave decays below the moving violin and plucked parts.
  note(a+.014,key+12,.094*ar,d-.049,-.132,'felt',.224)
  bass(a,key,d,.081*ar if a>0 else .042)
  if d>=1.81:
   note(a+.515,ks[1],.0379*ar,d*.68,-.227,'felt',.284)
   if a>=4 and a<80:
    note(a+1.009,ks[2],.0462*ar,.847,-.092,'felt',.28)
    if not quiet:note(a+1.512,ks[3],.0421,.469,-.061,'felt',.313)
  # Bowed group, smooth handovers above and below the melody.
  if a<81:
   for i,index in enumerate([1,2,3]):
    q=ks[index]-(12 if i==0 else 0)
    string(a-.21+un(-.07,.04),q,d+.14,(.026 if i==0 else .0189)*ar,[-.31,.08,.27][i],1.22 if quiet else .97)
   if 39<=a<=56 or 70<=a<81:string(a-.22,ks[4],d,.0129,.16,.86)
  else:
   for i,index in enumerate([1,2,3]):
    string(a-.126,ks[index]-(12 if i==0 else 0),d+.14,.0146,[-.29,.12,.26][i],1.34)
  # Fingerpicked notes alternate across the stereo field. Silence on some eighth notes.
  if 5.95<=a<81:
   patterns=[[1,3,4,2,5,3,4,2],[1,3,2,4,3,5,4,2],[1,3,5,3,2,4,1,4],[1,3,4,5,2,4,3,2]]
   for z,k in enumerate(patterns[j%4][:round(d*4)]):
    if quiet and z not in (0,2,5,6):continue
    if not strong and not quiet and z in (1 if j%2 else 4,7):continue
    delay=z*.25+(.012 if z%2 else 0)
    volume=[.041,.023,.034,.027,.038,.027,.032,.023][z]*ar
    note(a+delay+un(-.011,.011),ks[k],volume,.48 if z%2==0 else .307,.23 if z%2 else -.357,'pluck',.31)
  if (6<=a<25 or 33<=a<63 or 69<=a<81):
   for beat in range(round(d*2)):
    t=a+beat*.5
    if beat%2==0:brushes(t,.082 if strong else .061)
    elif beat==1 or strong:brushes(t+.017,.035 if strong else .0238,'rim',.17)
    if strong and beat==2 and j%2:brushes(t+.262,.049)
    brushes(t+un(.0,.014),.0375*ar,'brush',-.41)
    brushes(t+.25+un(.009,.022),.054*ar,'hiss',.31)
 # Main felt-piano line
 for offset,seq in tune:
  for el in seq.split():
   u,x=el.split(':');q,sep,length=x.partition('~')
   u=float(u);dur=float(length or .425)
   at=offset+u
   vel=(.118 if dur<.5 else .145)*(.85 if at<6 or at>81 else 1)*(1.07 if 41<=at<57 else 1)
   note(at+un(.001,.018),q,vel,dur,.042,'solo',.358)
   if dur>.77 and at>=41 and at<81:
    note(at+.008,pitch(q)-12,.038,dur*.755,-.12,'felt',.28)
 # Short secondary phrases separated by natural rests.
 for a,key in [(2.,'D6'),(4.,'A5'),(14.,'D6'),(25.,'A5'),(26.5,'D6'),(29.,'A5'),(41.,'D6'),(49.,'F#6'),(52.5,'D6'),(57.,'D6'),(63.,'A5'),(67.,'B5'),(74.,'D6'),(81.,'D6'),(83.5,'A5')]:
  note(a,key,.048 if a>=6 else .031,1.41,.187,'chime',.56)
 for a,index in [(3.25,57),(5.,52),(9.25,52),(13.,55),(20.25,55),(22.75,57),(28.,50),(32.25,57),(36.25,52),(38.25,54),(40.25,57),(48.25,59),(51.33,62),(56.25,61),(58.0,57),(61.25,52),(66.0,57),(73.25,59),(79.,55),(81.,54),(82.5,57)]:
  note(a,index,.045,.75,-.22,'felt',.33)
 for j,k in enumerate([50,57,62,66,69,74]):
  note(83.446+.064*j,k,.054,2.287,.014,'felt',.405)

def room():
 # A quiet, diffuse stereo room. The reflections are synthesized, not a recorded IR.
 for ch in (0,1):
  t=ft(2.85)
  h=fuzz(t,145,6940)*np.exp(-t/.417)*smooth((t-.018)/.041)
  h*=.515/(np.sqrt(h@h)+1e-12)
  for i,(x,g)in enumerate([(22,.25),(34,-.112),(51,.22),(66,.129),(109,.202),(151,-.116),(193,.076)]):
   h[int((x+un(-3,3))*S*.001)]+=g
  source=.847*send[ch]+.341*send[1-ch]
  # Process overlapping blocks instead of one large transform.
  for a in range(0,N,5*S):
   u=fftconvolve(source[a:a+5*S],h)
   m=min(len(u),N-a)
   mix[ch,a:a+m]+=u[:m]
def air():
 # Passing-train air flow and rail resonances follow the opening take.
 for k in [-1,1]:
  t=ft(7.22)
  d=t-4.29
  env=smooth(t/1.33)*(1/(1+.224*d**2))*smooth((7.01-t)/1.6)
  pan=.414*np.tanh(.74*d)+k*.293
  tone=0.
  for i,q in enumerate([67.,139.,232.,498.7,853.,1281.]):
   phase=tau*((q+un(-.18,.18))*t-.042*q*np.log(np.cosh(d*1.44))+.00142*q*np.sin(2.43*t+q))
   tone=tone+(.051/(i+1.21))*np.sin(phase+un(-pi,pi))
  rasp=.177*fuzz(t,180,1370)+.049*fuzz(t,1650,4360)+.513*fuzz(t,44,185)
  place(0,(tone+rasp)*env,.292,pan,.07)
 for q in range(8):
  for delta in [0.,.082]:
   a=1.259+q*.692+delta;t=ft(.374)
   y=(1.78*fuzz(t,78,1090)+.16*np.sin(tau*137.72*t))*np.exp(-t/.054)*smooth(t/.008)
   place(a,y,.056,.275*np.tanh(a-3.5),.048)
 # Short plumes of air at the major changes of perspective.
 for at in [6.,14.,22.,33.,41.,52.5,63.,74.,81.]:
  t=ft(1.87);env=smooth(t/1.073)*smooth((1.83-t)/.91)
  for pan in [-.81,.81]:place(at-1.08,fuzz(t,560,5430)*env,.0165,pan,.157)
 # Ambient bird-like trills, at a distance. Only under the garden passages.
 for at,base in [(25.53,1724),(26.063,1968),(34.41,2075),(34.75,2186),(48.169,1899),(63.54,1547),(64.057,1762),(64.435,1809)]:
  d=un(.113,.268);t=ft(d);r=un(.52,.837)
  phase=tau*(base*(t+.28*d*(t/d)**2-.296*d*(t/d)**3)+.302*np.sin(tau*21*t))
  y=(np.sin(phase)+.22*np.sin(2*phase))*np.sin(pi*t/d)**2
  place(at,y,.0069,-r if at<38 else r,.42)
def master():
 global mix
 for ch in range(2):
  dry=flt(mix[ch],34,13500)
  dry+=.15*flt(dry,2700,8970)
  # give additional space to the lower midrange
  dry-=.114*flt(dry,212,461,1)
  mix[ch]=dry
 mix[:,:S]=mix[:,:S]*smooth(ft(1.)/.213)
 mix[:,-S*3:]=mix[:,-S*3:]*smooth((2.959-ft(3.))/2.238)
 peak=float(np.max(np.abs(mix)));rms=float(np.sqrt(np.mean(mix**2)))
 print('mix rms',rms,'peak',peak,'crest',20*math.log10(peak/rms),flush=True)
 # Conservative pre-master before FFmpeg's two-pass integrated loudness normalization.
 gain=.1326/rms
 for ch in (0,1):mix[ch]=.908*np.tanh(mix[ch]*gain/.908)
 with wave.open(str(out/'窗边_预混.wav'),'wb')as wav:
  wav.setnchannels(2);wav.setsampwidth(2);wav.setframerate(S)
  wav.writeframes(np.rint(mix.T*32767).astype('<i2').tobytes())
 (out/'配乐音符.json').write_text(json.dumps(sorted(notes),ensure_ascii=False,indent=1),'utf8')
 print('notes',len(notes),flush=True)
if __name__=='__main__':
 song();strike.cache_clear()
 print('scored',len(notes),flush=True)
 air();room();master()
