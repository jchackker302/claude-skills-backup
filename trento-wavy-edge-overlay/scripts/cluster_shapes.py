import re,sys,cv2,numpy as np
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.spatial.distance import squareform
d=sys.argv[1]
svg=open(d+'/pavers.svg').read()
P=[np.array([[float(v) for v in q.split(',')] for q in re.findall(r'[\d.]+,[\d.]+',p)],np.float32) for p in re.findall(r' d="([^"]+)"',svg)]
S=220
def mask(p):
    (cx,cy),(w,h),a=cv2.minAreaRect(p)
    if w<h: a+=90
    R=cv2.getRotationMatrix2D((0,0),0,1); th=np.deg2rad(-a); c,s=np.cos(th),np.sin(th)
    q=(p-[cx,cy])@np.array([[c,-s],[s,c]]).T      # long axis horizontal
    m=np.zeros((S,S),np.uint8); cv2.fillPoly(m,[(q+S/2).astype(np.int32)],1); return m
M=[mask(p) for p in P]; n=len(M)
def iou(a,b): return (a&b).sum()/max((a|b).sum(),1)
D=np.zeros((n,n))
for i in range(n):
    for j in range(i+1,n):
        best=0
        for fl in (None,-1):                            # rotation only: a MIRROR image is a DIFFERENT face (Jayson)
            b=M[j] if fl is None else cv2.flip(M[j],fl)
            best=max(best,iou(M[i],b))
        D[i,j]=D[j,i]=1-best
iu=D[np.triu_indices(n,1)]; print('IoU between ALL pairs: min %.3f median %.3f max %.3f'%(1-iu.max(),1-np.median(iu),1-iu.min()))
Z=linkage(squareform(D),'average')
for t in (0.06,0.08,0.10,0.12):
    c=fcluster(Z,t,'distance'); print('cut',t,'-> clusters',len(set(c)),sorted([int((c==k).sum()) for k in set(c)],reverse=True))
np.save(d+'/shape_D.npy',D)
