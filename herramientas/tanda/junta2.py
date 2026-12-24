import sys,glob,os
from PIL import Image
f=sorted(x for n in sys.argv[2:] for x in glob.glob(f"{os.environ['SC']}/f3/fondo_{n}_*.jpg"))
im=[Image.open(x).convert('RGB') for x in f]; h=960; im=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in im]
o=Image.new('RGB',(sum(i.width+4 for i in im),h)); x=0
for i in im: o.paste(i,(x,0)); x+=i.width+4
o.save(sys.argv[1])
