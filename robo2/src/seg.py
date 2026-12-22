import cv2,numpy as np,onnxruntime as ort,sys
S=ort.InferenceSession('/home/claude/models/isnet.onnx',providers=['CPUExecutionProvider'])
def mask(im):
    h,w=im.shape[:2];x=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2RGB),(1024,1024)).astype(np.float32)
    x=x/x.max()-0.5
    m=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]
    m=(m-m.min())/(m.max()-m.min());return cv2.resize(m,(w,h))
if __name__=='__main__':
    for n,(x0,y0,x1,y1) in {'police':(0,325,1080,1832),'dual':(90,482,990,1680)}.items():
        im=cv2.imread(f'ref/{n}.jpg')[y0:y1,x0:x1];m=mask(im)
        out=np.dstack([im,(m*255).astype(np.uint8)]);cv2.imwrite(f'cut/{n}.png',out)
        bg=np.full_like(im,(60,200,60));a=m[...,None];cv2.imwrite(f'cut/{n}_chk.jpg',(im*a+bg*(1-a)).astype(np.uint8));print(n,im.shape)
