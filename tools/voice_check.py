import json,re,sys,difflib
from concurrent.futures import ThreadPoolExecutor
from faster_whisper import WhisperModel
S='build';k=sys.argv[1];m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1)
n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
bad=0;L=json.load(open(S+'/lines.json'))[k]
for x in L:
    t=' '.join(g.text for g in m.transcribe(f'{S}/wav/{k}/{x[0]}.wav',beam_size=1,language='en')[0]); r=difflib.SequenceMatcher(None,''.join(n(x[1])),''.join(n(t))).ratio()
    if r<.86: bad+=1;print(x[0],'|',x[1],'|',t.strip(),'|%.2f'%r,flush=True)
print(k,len(L),'suspicious',bad)
