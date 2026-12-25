import sys,io,os,fitz
sys.path.insert(0,sys.argv[1]); from focos import CX
from PIL import Image
pdf,out=sys.argv[2:4]; os.makedirs(out+'/r',exist_ok=True)
def orig(n):
    d=fitz.open(f'{pdf}/L{n.replace("-","_")}.pdf'); return Image.open(io.BytesIO(d.extract_image(d[0].get_images(full=True)[0][0])['image'])).convert('RGB')
for k,(n,b) in CX.items():
    a=orig(n); w,h=a.size; c=a.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h))); c.thumbnail((1500,1500),Image.LANCZOS); c.save(f'{out}/r/{k}.jpg',quality=84,optimize=True); print(k,c.size,os.path.getsize(f'{out}/r/{k}.jpg')//1024,'KB')
