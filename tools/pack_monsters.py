"""Cuts the clips that Monster Run needs out of the Monsterish voice files, and encodes its two new tunes.
python pack_monsters.py <monsterish checkout> <folder with mon.json and wav/mus>"""
import json,sys,os,subprocess
M,S=sys.argv[1:3]; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../monsters/'); D=json.load(open(S+'/mon.json')); V=open(M+'/voice.mp3','rb').read(); H=open(M+'/he.mp3','rb').read(); W=dict(D['words'])
WORLD={'candy':['slime','food'],'jungle':['dark','ghosts'],'toys':['arcade','factory'],'haunt':['haunted','feelings'],'space':['disco','party']}
HE={'find':'הַקְשִׁיבוּ וְלִחְצוּ עַל הַתְּמוּנָה הַנְּכוֹנָה.','boss':'עֲנוּ נָכוֹן וְזִרְקוּ סְלַיְים עַל הַבּוֹס!','egg':'לִחְצוּ עַל הַבֵּיצָה!','again':'כִּמְעַט! הַקְשִׁיבוּ וְנַסּוּ שׁוּב.','home':'לְאָן הוֹלְכִים?','bravo':'שָׁמַעְתִּי אֶתְכֶם! כָּל הַכָּבוֹד!','gift':'קִבַּלְתֶּם מַתָּנָה!'}
ix={}
def pack(name,items):
    o=0;e={};b=b''
    for id,data in items: e[id]=[o,len(data)]; b+=data; o+=len(data)
    open(O+f'audio/{name}.mp3','wb').write(b); ix[name]={'size':o,'c':e}; print(name,len(items),o//1024,'KB')
cut=lambda k:V[D['V'][k][0]:sum(D['V'][k])]
for w,t in WORLD.items(): pack(w,[(p+'_'+x['id'],cut(p+'_'+x['id'])) for k in t for x in W[k] for p in 'wmqb'])
L=[k for k in D['V'] if k.startswith('L_') or (k[0]=='M' and k[2:] in 'gloop chompa fluff creak king blink drip shadow sparkle'.split()) or k in 'p0 p1 p2 p3 p4 p5 p6 p7 p8 p9 n0 n2 go egg newm bosshit0 bosshit1 bosshit2 bosshit3 bossin bossout done yum tickle bedtime a_partyhat a_tophat a_propeller a_crown'.split()]
pack('lines',[(k if k[:2] in('L_','M_') or k in('egg','newm') else 'x_'+k,cut(k)) for k in L]+[('he_'+k,H[D['H'][t][0]:sum(D['H'][t])]) for k,t in HE.items()])
import soundfile as sf
mus={}
for n in('candy','toys'): f=f'{S}/wav/mus/{n}.wav'; mus[n]=round(sf.info(f).duration-.4,4); subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','2','-ar','32000','-b:a','80k','-map_metadata','-1',O+f'audio/mus_{n}.mp3'],check=True)
open(O+'js/clips.js','w').write('// made by tools/pack_monsters.py: byte ranges of each clip, and loop lengths of the music\nexport const CLIPS='+json.dumps(ix,separators=(',',':'))+';\nexport const MUSIC='+json.dumps(mus)+';\n')
