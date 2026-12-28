import json
M=[(['nineteen','eighty','six'],'1986'),(['nineteen','thirty','three'],'1933'),(['twenty','eleven'],'2011')]
for n in('bird2','rock2'):
    f=f'../vo_{n}/t.json';d=json.load(open(f));W=d['words'];o=[];i=0
    while i<len(W):
        for k,r in M:
            if [w[0].strip(',.').lower() for w in W[i:i+len(k)]]==k: o.append([r+W[i+len(k)-1][0][len(k[-1]):],W[i][1]]);i+=len(k);break
        else: o.append(W[i]);i+=1
    d['words']=o;json.dump(d,open(f,'w'));print(n,d['dur']);print(' '.join(f'{a}@{b:.2f}' for a,b in o))
