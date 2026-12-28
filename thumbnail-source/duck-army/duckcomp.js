BD.farm='farm';BD.nb1='nb1';BD.nb2='nb2';
// a duck standing at (x,y) with a little shadow; s=1 is hero size
const dk=(q,x,y,s,fl=1,r=0)=>{at();g.save();g.fillStyle='rgba(40,16,50,.34)';g.beginPath();g.ellipse(x+34*s,y+4*s,150*s,26*s,0,0,7);g.fill();g.restore();spr(q,x,y-236*s,s,r,fl)};
const ranks=(o={})=>{const L=[];for(let r=0;r<7;r++)for(let c=0;c<3;c++){const z=1/(1+(6-r)*.24),x=600+(c-0)*205*z+ (6-r)*-6,y=1000+590*(z-.41)/.59;L.push([x+(1-z)*170,y,.62*z,r,c])}L.forEach(([x,y,s,r,c])=>{const tiny=r==6&&c==0;if(!tiny)dk((r*3+c)%5==1?'q_ducks':'q_ducks',x,y,s)})};
