import numpy as np,glob,time
from ai_edge_litert.interpreter import Interpreter
m=glob.glob('fontes/model/**/*MData*.tflite',recursive=True)[0]
L=[l.strip().split('_')[0] for l in open(glob.glob('fontes/model/**/*Labels.txt',recursive=True)[0],encoding='utf8')]
I=Interpreter(model_path=m);I.allocate_tensors();i=I.get_input_details()[0]['index'];o=I.get_output_details()[0]['index']
def P(la,lo,w):
    I.set_tensor(i,np.array([[la,lo,w]],np.float32));I.invoke();return I.get_tensor(o)[0].copy()
if __name__=='__main__':
    t=time.time()
    for n,la,lo in(('Itanhaém',-24.18,-46.79),('Manaus',-3.1,-60.0),('Petrópolis',-22.51,-43.18),('Bauru',-22.31,-49.06)):
        p=np.max([P(la,lo,w) for w in range(2,49,4)],0);k=np.argsort(-p)
        print(n,(p>.03).sum(),(p>.1).sum(),[(L[j],round(float(p[j]),2)) for j in k[:6]])
        for s in('Euphonia violacea','Euphonia chlorotica','Spinus magellanicus','Todirostrum cinereum','Ramphastos toco','Eudocimus ruber','Amazona brasiliensis','Lipaugus conditus','Tijuca condita','Formicivora littoralis'):
            if s in L:print('  ',s,round(float(p[L.index(s)]),3))
    print(time.time()-t)
