import json,re,sys,numpy as np,soundfile as sf,onnxruntime as ort
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
S='build';D=json.load(open(S+'/lines.json'));m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
o=ort.SessionOptions();o.intra_op_num_threads=2;k=Kokoro.from_session(ort.InferenceSession(S+'/tts/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),S+'/tts/voices-v1.0.bin')
n=lambda s:re.sub('[^a-z]','',s.lower())
for id in sys.argv[1:]:
    key,line=next((K,l) for K in D for l in D[K] if l[0]==id);t=line[1];ok=None
    for v in ['af_bella','af_heart','af_nova','am_michael','bf_emma']:
        for sp in (.82,.95):
            a,sr=k.create(t,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us');i=np.where(np.abs(a)>.006)[0];a=a[max(0,i[0]-int(.05*sr)):i[-1]+int(.12*sr)]
            r=np.sqrt(np.mean(a[np.abs(a)>.02]**2));a=np.clip(a*min(.13/r,.97/np.abs(a).max()*1.25),-.98,.98);f=S+f'/r_{id}.wav';sf.write(f,a,sr)
            h=' '.join(g.text for g in m.transcribe(f,beam_size=1,language='en')[0])
            if n(h)==n(t): ok=(v,sp);break
        if ok:break
    if ok: sf.write(f'{S}/wav/{key}/{id}.wav',a,sr)
    print(id,t,ok or 'none, last: '+h,flush=True)
