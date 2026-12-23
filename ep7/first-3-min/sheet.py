import cv2,glob,numpy as np
D='/mnt/user-data/outputs/e07_keys/';f=sorted(glob.glob(D+'*key_*.png'));W,H,G=1160,652,30
S=np.full((3*H+4*G,2*W+3*G,3),(24,18,15),np.uint8)
for k,x in enumerate(f):
    im=cv2.imread(x);assert im.shape==(1080,1920,3);y=G+(k//2)*(H+G);X=G+(k%2)*(W+G) if k<4 else (S.shape[1]-W)//2;S[y:y+H,X:X+W]=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
cv2.imwrite(D+'E07_contact_sheet.png',S)
