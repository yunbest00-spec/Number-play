import sherpa_onnx as s,numpy as np,sys,json
D='/home/claude/tts/m/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=2,provider='cpu'))
T=s.OfflineTts(c)
def say(text,sid=0,speed=1.,steps=12):
    g=s.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':'ko'};a=T.generate(text,g);return np.array(a.samples,np.float32),a.sample_rate
def f0(x,sr):
    # median pitch by autocorrelation
    n=int(sr*.04);o=[]
    for i in range(0,len(x)-n,n//2):
        w=x[i:i+n]*np.hanning(n)
        if np.sqrt((w**2).mean())<.02: continue
        r=np.correlate(w,w,'full')[n-1:];a,b=int(sr/500),int(sr/70);k=a+np.argmax(r[a:b])
        if r[k]>.45*r[0]: o.append(sr/k)
    return float(np.median(o)) if o else 0
if __name__=='__main__':
    print('speakers',T.num_speakers,'rate',T.sample_rate)
    import time
    for i in range(T.num_speakers):
        t=time.time();x,sr=say('재밌겠다. 빨리 해 보자!',i,1.);print(i,'len',round(len(x)/sr,2),'f0',round(f0(x,sr)),'peak',round(float(np.abs(x).max()),2),'took',round(time.time()-t,2))
