# arma los textos de publicación de todos los videos nuevos desde t21/caps.json: caps.py  -> cap21x.json
import json,os
S=os.environ['SC']; c=json.load(open(S+'/t21/caps.json')); out={}
CTA=("Seguí @mundoguitarrab y aprendé algo nuevo de guitarra todos los días 🎸",
     "Mandáselo a ese amigo que toca la guitarra 🎸 Más curiosidades en @mundoguitarrab",
     "Guardalo para contarlo en la próxima juntada 🎸 Seguí @mundoguitarrab para más")
for n,x in c.items():
    q=x['q'].strip(); assert x['tit'] and x['desc'] and q and x['tags'].startswith('#'),n
    out[n]=dict(titulo=x['tit'],caption=f"{x['tit']}\n\n{x['desc']}\n\n{q} 👇\n\n{CTA[int(n)%3]}\n\n{x['tags']}")
    assert len(out[n]['caption'])<2200 and x['tags'].count('#')<=6,(n,x['tags'])
json.dump(out,open(S+'/cap21x.json','w'),ensure_ascii=False,indent=1); print(len(out),'textos')
