from PIL import Image, ImageChops
im=Image.open('src/logo-original.jpg').convert('RGB')
def clear(img):
    r,g,b=img.split()
    m=ImageChops.darker(ImageChops.darker(r,g),b)
    a=m.point(lambda v:0 if v>=240 else (255 if v<=215 else int((240-v)*255/25)))
    out=img.convert('RGBA'); out.putalpha(a); return out.crop(a.getbbox())
W=im.width/1932
def crop(box): return im.crop(tuple(int(v*W) for v in box))
full=clear(crop((330,225,1600,1710))); full.thumbnail((640,760)); full.save('src/full.png',optimize=True)
mark=clear(crop((375,230,1520,1285))); mark.thumbnail((360,360)); mark.save('src/mark.png',optimize=True)
