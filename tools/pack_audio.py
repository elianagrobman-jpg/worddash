"""wav -> mp3 clips packed back to back; index in js/clips.js"""
import subprocess,sys,os,json,glob
from concurrent.futures import ThreadPoolExecutor
S=sys.argv[1]; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../'); D=json.load(open(S+'/lines.json')); ix={}
def enc(a):
    f,br,ar,ch=a; return subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(ar),'-b:a',br,'-write_xing','0','-id3v2_version','0','-map_metadata','-1','-f','mp3','-'],capture_output=True,check=True).stdout
packs={**{k:[(x[0],f'{S}/wav/{k}/{x[0]}.wav') for x in v] for k,v in D.items()}}; packs['sys']+=[(os.path.basename(f)[:-4],f) for f in sorted(glob.glob(S+'/wav/sfx/*.wav'))]
for k,l in packs.items():
    with ThreadPoolExecutor(4) as p: bs=list(p.map(enc,[(f,'64k' if '/sfx/' in f else '40k',24000,1) for _,f in l]))
    o=0;e={}
    for (n,_),b in zip(l,bs): e[n]=[o,len(b)];o+=len(b)
    open(O+f'audio/{k}.mp3','wb').write(b''.join(bs)); ix[k]={'size':o,'c':e}; print(k,len(l),o//1024,'KB')
import soundfile as sf
mus={}
for f in glob.glob(S+'/wav/mus/*.wav'):
    n=os.path.basename(f)[:-4]; i=sf.info(f); mus[n]=round(i.duration-.4,4); subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','2','-ar','32000','-b:a','80k','-map_metadata','-1',O+f'audio/mus_{n}.mp3'],check=True)
open(O+'js/clips.js','w').write('// made by tools/pack_audio.py: byte ranges of each clip, and loop lengths of the music\nexport const CLIPS='+json.dumps(ix,separators=(',',':'))+';\nexport const MUSIC='+json.dumps(mus)+';\n')
