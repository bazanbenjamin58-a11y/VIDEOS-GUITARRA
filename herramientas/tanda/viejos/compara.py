import ast,subprocess,sys
def fs(s):
    t=ast.parse(s); L=s.splitlines(True)
    return {n.name:''.join(L[n.lineno-1:n.end_lineno]) for n in t.body if isinstance(n,ast.FunctionDef)}
new=fs(open('/home/user/videos-guitarra/herramientas/fondos3d.py').read())
for c in sys.argv[1:]:
    old=fs(subprocess.run(['git','show',c+':herramientas/fondos3d.py'],capture_output=True,text=True,cwd='/home/user/videos-guitarra').stdout)
    print(c,len(old),len(new),'cambiadas:',[k for k in old if k in new and old[k]!=new[k]],'faltan:',[k for k in old if k not in new])
