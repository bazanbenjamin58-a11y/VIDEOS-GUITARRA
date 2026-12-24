# saca del registro de la sesión la última respuesta de media_upload y la agrega a up16x.tsv: subidas.py num num ...
import json,glob,os,re,sys
S=os.environ['SC']; nums=sys.argv[1:]
cand=glob.glob('/root/.claude/projects/-home-user*/**/*.jsonl',recursive=True)+glob.glob('/root/.claude/projects/-home-user*/**/tool-results/*',recursive=True)
ult=None
for f in sorted(cand,key=os.path.getmtime):
    for l in open(f,errors='ignore'):
        if '"uploads"' not in l and '\\"uploads\\"' not in l: continue
        def busca(o):
            global ult
            if isinstance(o,dict):
                if 'uploads' in o and isinstance(o['uploads'],list) and o['uploads'] and 'upload_url' in o['uploads'][0]:
                    if len(o['uploads'])==len(nums) and all('@mg%s.mp4'%n in u['instructions'] for n,u in zip(nums,o['uploads'])): ult=o['uploads']
                for v in o.values(): busca(v)
            elif isinstance(o,list):
                for v in o: busca(v)
            elif isinstance(o,str) and '"uploads"' in o:
                try: busca(json.loads(o))
                except Exception: pass
        try: busca(json.loads(l))
        except Exception: pass
assert ult,'no encontré la respuesta'
ya=open(S+'/up16x.tsv').read() if os.path.exists(S+'/up16x.tsv') else ''
with open(S+'/up16x.tsv','a') as g:
    for n,u in zip(nums,ult):
        if u['media_id'] in ya: continue
        g.write('\t'.join((n,u['media_id'],u['url'],u['upload_url']))+'\n')
print(' '.join('"%s"'%u['media_id'] for u in ult))
