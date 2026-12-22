"""Export frozen choices. Read only row IDs from the held-out archive."""
import sys,json,csv,hashlib,numpy as np
from pathlib import Path
D,out=map(Path,sys.argv[1:])
read=lambda p:json.loads(p.read_text())
meta=read(D/'meta.json');keys=read(D/'keys.json');frozen=read(D/'frozen.json')
assert len(frozen['lam'])==21 and meta['track']=='cost'
ms=meta['models'];n=0
with out.open('x',newline='') as dest:
    writer=csv.writer(dest)
    writer.writerow(['seed','dataset','index','model','split','config'])
    for s in meta['seeds']:
        file=D/f'fixed{s}.npz'
        assert hashlib.sha256(file.read_bytes()).hexdigest()==frozen['files'][file.name]
        seq=np.load(file)['k320'];ids=np.load(D/f'truth{s}.npz')['id']
        mask=np.load(D/f'query{s}.npz')['eligible']
        assert seq.shape==(21,3738) and len(ids)==3738
        lookup={(*keys[i][:3],ms[j]):k for k,i in enumerate(ids) for j in np.flatnonzero(mask[k])}
        assert len(lookup)==int(mask.sum())
        for h,lam in enumerate(frozen['lam']):
            config='quality' if lam==0 else 'lambda-'+format(lam,'g')
            for k,(i,j) in enumerate(zip(ids,seq[h])):
                d,split,num,_=keys[i]
                assert lookup[(d,split,num,ms[j])]==k
                writer.writerow([s,d,num,ms[j],split,config]);n+=1
assert n==392490
print('exported',n)
