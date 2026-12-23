"""python audio.py <folder with the original mp3 files>: trims, evens out and packs the recordings, one file per world."""
import sys,os,re,subprocess,json,tempfile
from concurrent.futures import ThreadPoolExecutor
src=sys.argv[1]; out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../house/'); tmp=tempfile.mkdtemp()
W=dict(animals='dog cat bird fish lion elephant monkey rabbit',colors='red blue green yellow pink orange purple black',numbers='one two three four five six seven eight nine ten',food='apple banana milk bread egg cake cheese water',toys='ball balloon car train kite teddy-bear',body='eye ear nose mouth hand foot head hair',family='mommy daddy baby sister brother grandma',clothes='shirt dress hat shoes pants socks',home='house door window bed chair key',feelings='happy sad sleepy hungry angry scared',greetings='hello good-morning thank-you please bye-bye i-love-you')
where={w:p for p,l in W.items() for w in l.split()}
def pack(k):
    if k in where: return where[k]
    if k.startswith('he-word-') and k[8:] in where: return where[k[8:]]
    if k.startswith('letter-') or re.match('(he|en)-guide-(abc|trace)',k): return 'abc'
    if re.match('(he|en)-(pos|drag)|(he|en)-guide-(pos|drag)',k) or k in('on','under','next-to','big','small') or re.match('he-word-(on|under|next-to|big|small)$',k): return 'position'
    if re.search('story|para|say-answer|listen-again',k): return 'stories'
    return 'core'
fs=sorted(f for f in os.listdir(src) if f.endswith('.mp3')); keys={re.sub(r'-[A-Za-z0-9_-]{8}\.mp3$','',f):f for f in fs}; assert len(keys)==len(fs)
def conv(k):
    o=os.path.join(tmp,k+'.mp3'); subprocess.run(['ffmpeg','-v','error','-y','-i',os.path.join(src,keys[k]),'-af','silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.09,areverse,highpass=f=70,loudnorm=I=-17:TP=-1.5:LRA=11','-ar','44100','-ac','1','-map_metadata','-1','-write_xing','0','-id3v2_version','0','-b:a','72k',o],check=True); return k,open(o,'rb').read()
P={}
with ThreadPoolExecutor(3) as ex:
    for k,b in ex.map(conv,sorted(keys)): P.setdefault(pack(k),{})[k]=b
ix={}
for p,it in P.items():
    o=0;c={};f=open(out+f'audio/{p}.mp3','wb')
    for k,b in it.items(): c[k]=[o,len(b)]; o+=len(b); f.write(b)
    ix[p]=dict(size=o,c=c); print(p,len(c),o//1024,'KB')
open(out+'js/clips.js','w').write('// made by tools/house/audio.py: byte ranges of each recording\nexport const CLIPS='+json.dumps(ix,separators=(',',':'))+';\n')
