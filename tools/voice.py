import json,sys,os,subprocess,numpy as np,soundfile as sf
S=sys.argv[1]; keys=sys.argv[2].split(',')
import onnxruntime as ort
o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get('TH','2'))
from kokoro_onnx import Kokoro
k=Kokoro.from_session(ort.InferenceSession(S+'/tts/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),S+'/tts/voices-v1.0.bin')
D=json.load(open(S+'/lines.json'))
for key in keys:
    os.makedirs(f'{S}/wav/{key}',exist_ok=True)
    for id,t,v,sp in D[key]:
        f=f'{S}/wav/{key}/{id}.wav'
        tf=f+'.txt'
        if os.path.exists(f) and os.path.exists(tf) and open(tf).read()==t+v: continue
        a,sr=k.create(t,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us')
        e=np.abs(a); i=np.where(e>.012)[0]
        if len(i): a=a[max(0,i[0]-int(.03*sr)):i[-1]+int(.09*sr)]
        r=np.sqrt(np.mean(a[np.abs(a)>.02]**2)); a=np.clip(a*min(.13/r,.97/np.abs(a).max()*1.25),-.98,.98); sf.write(f,a,sr); open(tf,'w').write(t+v)
    print(key,'done',flush=True)
