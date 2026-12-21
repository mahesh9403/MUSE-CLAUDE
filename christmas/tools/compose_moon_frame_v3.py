# shot 1 v2: moon centred, whole silhouette small enough to fit inside the disc, nose-down for a diagonal descent
import cv2, numpy as np, sys
bg=cv2.imread("bg-clean.png"); H,W=bg.shape[:2]
g=cv2.cvtColor(bg[0:1200],cv2.COLOR_BGR2GRAY)
n,lab,st,cen=cv2.connectedComponentsWithStats((g>170).astype(np.uint8))
i=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); cx,cy=cen[i]; r=st[i,cv2.CC_STAT_WIDTH]/2  # moon = biggest bright blob, not stars
D=0.62*W; Z=D/(2*r)                       # moon diameter = 62% of frame width
big=cv2.resize(bg,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
MX,MY=W//2,int(H*0.42)                    # moon centre target
x0=int(cx*Z-MX); y0=int(cy*Z-MY)
canvas=np.zeros((H,W,3),np.float32)+np.array([60,38,22],np.float32)
sx0,sy0=max(x0,0),max(y0,0); sx1,sy1=min(x0+W,big.shape[1]),min(y0+H,big.shape[0])
canvas[sy0-y0:sy1-y0, sx0-x0:sx1-x0]=big[sy0:sy1,sx0:sx1]
if sy0-y0>0: canvas[:sy0-y0]=canvas[sy0-y0].mean(0)   # crop ran out at the top: repeat the first sky row, no hard band
# fade everything below the moon (village) into plain navy, and anything above the crop
t=np.clip((np.arange(H)-(MY+D/2+150))/400,0,1)[:,None,None]
canvas=canvas*(1-t)+np.array([60,38,22])*t
s=cv2.imread("santa-cut.png",cv2.IMREAD_UNCHANGED); a=s[...,3].astype(np.float32)/255
tw=int(0.70*D); th=int(a.shape[0]*tw/a.shape[1]); a=cv2.resize(a,(tw,th))
ang=float(sys.argv[1]) if len(sys.argv)>1 else -12   # nose-down tilt; 0 = level
pad=int(th*0.8); a=cv2.copyMakeBorder(a,pad,pad,0,0,cv2.BORDER_CONSTANT,0)
M=cv2.getRotationMatrix2D((tw/2,a.shape[0]/2),ang,1.0); a=cv2.warpAffine(a,M,(tw,a.shape[0]))
ysil=np.where(a.max(1)>0.05)[0]; a=a[ysil[0]:ysil[-1]+1]; th=a.shape[0]
def place(img,X,Y):
    o=img.copy(); A=a[...,None]; o[Y:Y+th,X:X+tw]=o[Y:Y+th,X:X+tw]*(1-A)+np.array([14,9,6])*A; return o
pos={"start":(int(W*0.03),int(H*float(sys.argv[2])) if len(sys.argv)>2 else int(H*0.17)),"mid":(MX-tw//2,MY-th//2),"exit":(W-tw-int(W*0.02),int(H*float(sys.argv[3])) if len(sys.argv)>3 else int(H*0.60))}
def zones(img):
    o=img.copy(); ov=o.copy()
    cv2.rectangle(ov,(int(W*0.89),int(H*0.45)),(W,int(H*0.88)),(0,0,255),-1)
    cv2.rectangle(ov,(0,int(H*0.80)),(W,H),(0,0,255),-1)
    return cv2.addWeighted(ov,0.35,o,0.65,0)
for k,(X,Y) in pos.items():
    f=place(canvas,X,Y); cv2.imwrite(f"s1v2-{k}.png",np.clip(f,0,255).astype(np.uint8))
    cv2.imwrite(f"s1v2-{k}-ig.jpg",cv2.resize(np.clip(zones(f),0,255).astype(np.uint8),(360,640)))
print("moon D%",D/W,"centre",MX,MY,"group",tw,th,"drop % of H",(pos['exit'][1]-pos['start'][1])/H)
