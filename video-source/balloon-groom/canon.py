# captions keep the plain spelling (no shouting capitals)
import json
L=json.load(open('au/v2take/ball_lines.json'))[0];J=json.load(open('vo_ball/t.json'));w=[x for l in L for x in l.split()];assert len(w)==len(J['words'])
J['words']=[[a,t] for a,(_,t) in zip(w,J['words'])];J['lines']=[[a,b,l] for (a,b,_),l in zip(J['lines'],L)];json.dump(J,open('vo_ball/t.json','w'))
