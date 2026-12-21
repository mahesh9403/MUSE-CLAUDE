# shot 1 first frame: the moon from our background, enlarged, with Santa's cut-out as a black silhouette entering it
import cv2, numpy as np
bg=cv2.imread("bg-clean.png"); H,W=bg.shape[:2]
g=cv2.cvtColor(bg[0:900],cv2.COLOR_BGR2GRAY); ys,xs=np.where(g>200)
cx,cy=int(xs.mean()),int(ys.mean()); r=int((xs.max()-xs.min())/2); print("moon",cx,cy,r)
Z=2.0; cw,ch=int(W/Z),int(H/Z)
x0=min(max(cx-cw//2,0),W-cw); y0=0
sky=cv2.resize(bg[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_CUBIC)
# below the moon the crop reaches the village; fade it to plain night sky so only sky + moon remain
mcy=int((cy-y0)*Z); mr=int(r*Z); top=sky[0:40].mean(axis=(0,1))
t=np.clip((np.arange(H)-(mcy+mr+250))/500,0,1)[:,None,None]
sky=(sky*(1-t)+np.array([60,38,22])*t).astype(np.float32)   # deep navy (BGR)
s=cv2.imread("santa-cut.png",cv2.IMREAD_UNCHANGED); a=s[...,3:4].astype(np.float32)/255
tw=int(W*0.62); th=int(s.shape[0]*tw/s.shape[1]); a=cv2.resize(a,(tw,th))[...,None]
X=int(W*0.02); Y=mcy-th//2+60      # reindeer already over the left of the moon, sleigh still in the dark sky
sky[Y:Y+th,X:X+tw]=sky[Y:Y+th,X:X+tw]*(1-a)+np.array([14,9,6])*a
cv2.imwrite("shot1-frame.png",np.clip(sky,0,255).astype(np.uint8)); print("moon centre",int((cx-x0)*Z),mcy,"r",mr)
