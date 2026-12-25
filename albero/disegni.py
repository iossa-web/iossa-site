import cv2,numpy as np
R='/home/claude/iossa-site/'
def sketch(src,out,crop=None,w=620,fade=True):
    im=cv2.imread(R+src,cv2.IMREAD_UNCHANGED)[:,:,:3]
    if crop: x0,y0,x1,y1=crop; h,W=im.shape[:2]; im=im[int(y0*h):int(y1*h),int(x0*W):int(x1*W)]
    im=cv2.resize(im,(w,int(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    g=cv2.bilateralFilter(g,9,35,9)
    f=g.astype(np.float32)/255
    a=cv2.GaussianBlur(f,(0,0),0.8); b=cv2.GaussianBlur(f,(0,0),1.6)
    ink=np.clip((np.abs(a-b)-0.012)*11,0,1)          # tratto sottile
    yy,xx=np.indices(f.shape); hatch=(((xx+yy)%5)<2).astype(np.float32)
    shade=np.clip((f-0.22)/0.75,0,1)                 # luci a tratteggio
    alpha=(np.clip(ink*0.95+shade*(0.38+0.32*hatch),0,1)*255).astype(np.uint8)
    if fade:
        h,wd=alpha.shape; yy,xx=np.mgrid[0:h,0:wd].astype(np.float32)
        d=np.sqrt(((xx-wd/2)/(wd*0.55))**2+((yy-h/2)/(h*0.58))**2)
        alpha=(alpha*np.clip((1.05-d)/0.35,0,1)).astype(np.uint8)
    rgba=np.dstack([np.full(g.shape,v,np.uint8) for v in (228,239,243)]+[alpha])
    cv2.imwrite(R+out,rgba,[cv2.IMWRITE_WEBP_QUALITY,80])
sketch('images/bio-d.webp','albero/mic.webp',w=520)
sketch('images/artist-d.webp','albero/platea.webp',w=700)
