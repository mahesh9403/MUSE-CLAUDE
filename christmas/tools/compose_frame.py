import sys, cv2, numpy as np
R="./"  # folder holding Background-2.png + Santa3.png; run: python3 compose_frame.py 0.72 0.785 350 0.09  (width, runner line, sky lift, left x)
bg=cv2.imread(R+"Background-2.png"); H,W=bg.shape[:2]
# 1. watermark: the sparkle mark sits at about (1405,2600) in the 1530x2720 frame
mask=np.zeros((H,W),np.uint8); cv2.circle(mask,(1405,2600),34,255,-1)
bg=cv2.inpaint(bg,mask,15,cv2.INPAINT_TELEA); cv2.imwrite("bg-clean.png",bg)
# 1b. lift the village: cut S rows of empty sky under the moon, stretch the snow field to refill
S=int(sys.argv[3]); FA,FB=1950,2300           # field band between the village and the front fence
field=cv2.resize(bg[FA:FB],(W,FB-FA+S),interpolation=cv2.INTER_CUBIC)
B=260   # cross-fade the two sky pieces over B rows so the sky gradient has no seam
t=np.linspace(0,1,B)[:,None,None]
mix=bg[650-B//2:650+B//2].astype(np.float32)*(1-t)+bg[650+S-B//2:650+S+B//2].astype(np.float32)*t
bg=np.vstack([bg[0:650-B//2],mix.astype(np.uint8),bg[650+S+B//2:FA],field,bg[FB:]]); assert bg.shape[0]==H
cv2.imwrite("bg-lifted.png",bg)
# 2. cut-out: every near-white region larger than 1500 px is background (outer + enclosed gaps)
s=cv2.imread(R+"Santa3.png"); gs=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)
hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
white=((gs>238)&(hsv[...,1]<18)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(white,connectivity=4)
bgm=np.isin(lab,[i for i in range(1,n) if st[i,4]>1500]).astype(np.uint8)
alpha=(1-bgm)*255; alpha=cv2.erode(alpha.astype(np.uint8),np.ones((3,3)),1); alpha=cv2.GaussianBlur(alpha,(3,3),0)
ys,xs=np.where(alpha>0); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
s=s[y0:y1+1,x0:x1+1].astype(np.float32); a=alpha[y0:y1+1,x0:x1+1].astype(np.float32)/255
# 3. night grade
s=s*np.array([1.05,0.86,0.80])*0.80+np.array([10,0,0])   # BGR: cooler, darker
cv2.imwrite("santa-cut.png",np.dstack([np.clip(s,0,255),a*255]).astype(np.uint8))
# 4. place + soft contact shadow
tw=int(W*float(sys.argv[1])); sc=tw/s.shape[1]; th=int(s.shape[0]*sc)
s=cv2.resize(s,(tw,th),interpolation=cv2.INTER_LANCZOS4); a=cv2.resize(a,(tw,th))[...,None]
bottom=int(H*float(sys.argv[2])); X=int(W*float(sys.argv[4])) if len(sys.argv)>4 else (W-tw)//2; Y=bottom-th
out=bg.astype(np.float32)
sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(X+tw//2,bottom-4),(int(tw*0.45),22),0,0,360,1,-1)
sh=cv2.GaussianBlur(sh,(0,0),18)[...,None]*0.35; out=out*(1-sh)
out[Y:bottom,X:X+tw]=out[Y:bottom,X:X+tw]*(1-a)+s*a
cv2.imwrite("frame0.png",np.clip(out,0,255).astype(np.uint8)); print(W,H,tw,th,X,Y)
