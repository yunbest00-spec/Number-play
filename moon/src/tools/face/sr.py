"""enlarges a picture four times with the Real-ESRGAN anime model (BSD-3), run through onnxruntime. python3 -I sr.py model.pth in.png out.png"""
import sys,zipfile,pickle,numpy as np,onnx,onnxruntime as ort,cv2
from onnx import helper as h,TensorProto as TP,numpy_helper as nh
pth,src,dst=sys.argv[1:4]
z=zipfile.ZipFile(pth);root=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
class St: 
    def __init__(s,k,n): s.k,s.n=k,n
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if (m,n)==('torch._utils','_rebuild_tensor_v2'): return lambda st,off,size,stride,*a:(st,off,size,stride)
        if (m,n)==('collections','OrderedDict'): import collections;return collections.OrderedDict
        if m=='torch' and n.endswith('Storage'): return n
        raise ValueError((m,n))
    def persistent_load(s,p): return St(p[2],p[4])
d=U(z.open(root+'data.pkl')).load();d=d.get('params_ema',d.get('params',d))
W={}
for k,(st,off,size,stride) in d.items():
    a=np.frombuffer(z.read(root+'data/'+st.k),np.float32);n=int(np.prod(size));W[k]=a[off:off+n].reshape(size).copy()
nb=len({k.split('.')[1] for k in W if k.startswith('body.')});print('blocks',nb,'params',sum(v.size for v in W.values()))
N=[];I=[];c=[0]
def t(p='t'): c[0]+=1;return f'{p}{c[0]}'
def conv(x,k):
    for s in('weight','bias'):
        if k+'.'+s not in[i.name for i in I]: I.append(nh.from_array(W[k+'.'+s],k+'.'+s))
    o=t();N.append(h.make_node('Conv',[x,k+'.weight',k+'.bias'],[o],kernel_shape=[3,3],pads=[1,1,1,1]));return o
def lr(x): o=t();N.append(h.make_node('LeakyRelu',[x],[o],alpha=.2));return o
def op(n,*x,**a): o=t();N.append(h.make_node(n,list(x),[o],**a));return o
I.append(nh.from_array(np.array(.2,np.float32),'k'));I.append(nh.from_array(np.array([1,1,2,2],np.float32),'sc'))
f=conv('in','conv_first');b=f
for i in range(nb):
    r=b
    for j in(1,2,3):
        q=r;xs=[r]
        for m in range(1,6):
            y=conv(op('Concat',*xs,axis=1) if len(xs)>1 else xs[0],f'body.{i}.rdb{j}.conv{m}')
            if m<5: xs.append(lr(y))
        r=op('Add',op('Mul',y,'k'),q)
    b=op('Add',op('Mul',r,'k'),b)
b=op('Add',conv(b,'conv_body'),f)
for u in('conv_up1','conv_up2'): b=lr(conv(op('Resize',b,'','sc',mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),u))
b=conv(lr(conv(b,'conv_hr')),'conv_last');N.append(h.make_node('Identity',[b],['out']))
g=h.make_graph(N,'g',[h.make_tensor_value_info('in',TP.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('out',TP.FLOAT,[1,3,None,None])],I)
m=h.make_model(g,opset_imports=[h.make_opsetid('',17)]);m.ir_version=9
s=ort.InferenceSession(m.SerializeToString(),providers=['CPUExecutionProvider'])
im=cv2.imread(src)[...,::-1].astype(np.float32)/255;H,Wd=im.shape[:2];T=192;P=12;out=np.zeros((H*4,Wd*4,3),np.float32)
pad=np.pad(im,((P,P),(P,P),(0,0)),'reflect')
for y in range(0,H,T):
    for x in range(0,Wd,T):
        a=pad[y:min(y+T,H)+2*P,x:min(x+T,Wd)+2*P];o=s.run(None,{'in':a.transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0);hh,ww=min(T,H-y)*4,min(T,Wd-x)*4;out[y*4:y*4+hh,x*4:x*4+ww]=o[P*4:P*4+hh,P*4:P*4+ww]
    print('row',y,flush=True)
cv2.imwrite(dst,(np.clip(out,0,1)*255+.5).astype(np.uint8)[...,::-1])
