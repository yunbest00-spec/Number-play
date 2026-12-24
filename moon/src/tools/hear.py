import sherpa_onnx as s,soundfile as sf,sys,glob,numpy as np
from scipy.signal import resample_poly
D=glob.glob('/home/claude/tts/asr/*')[0]+'/'
R=s.OfflineRecognizer.from_sense_voice(model=D+'model.int8.onnx',tokens=D+'tokens.txt',language='ko',use_itn=False,num_threads=2)
def hear(x,sr):
    x=resample_poly(x,16000,sr) if sr!=16000 else x;st=R.create_stream();st.accept_waveform(16000,x.astype(np.float32));R.decode_stream(st);return st.result.text
if __name__=='__main__':
    for f in sys.argv[1:]: x,sr=sf.read(f);print(f,'|',hear(x,sr))
