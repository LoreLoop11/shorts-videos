import sys,struct,os
import numpy as np
sys.argv=['x','none','20']
_e=__file__; __file__=_e.rsplit('/',1)[0]+'/bw11.py'; exec(open(_e.rsplit('/',1)[0]+'/pre3.py').read())
OUT=_e.rsplit('/',1)[0]+'/../w3/a/'; os.makedirs(OUT,exist_ok=True)
def clear():
    for o in list(S.objects): bpy.data.objects.remove(o)
def srgb(c): return [int(255*max(0,min(1,(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)))+.5) for x in c[:3]]
def minfo(m):
    if m is None or not m.use_nodes: return (200,200,200),0,.6,1
    b=m.node_tree.nodes.get('Principled BSDF')
    if not b: return (30,18,25),0,.9,1
    c=list(b.inputs['Base Color'].default_value)
    if b.inputs['Base Color'].is_linked and m.name.startswith('#'): c=lin(m.name[:7])
    elif b.inputs['Base Color'].is_linked:
        r=[n for n in m.node_tree.nodes if n.type=='VALTORGB']; c=list(r[0].color_ramp.elements[len(r[0].color_ramp.elements)//2].color) if r else c
    e=b.inputs['Emission Strength'].default_value if sum(list(b.inputs['Emission Color'].default_value)[:3])>.01 and m.name.startswith('gl') else 0
    return srgb(c),e,b.inputs['Roughness'].default_value,b.inputs['Alpha'].default_value
def export(name,skip=lambda o:False):
    bpy.context.view_layer.update(); W_={}
    for o in S.objects:
        W_[o]=0
        for md in list(getattr(o,'modifiers',[])):
            if md.type=='SOLIDIFY': W_[o]=md.thickness; o.modifiers.remove(md)
            elif md.type=='BEVEL': md.segments=2
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); P,N_,C,X=[],[],[],[]
    for o in S.objects:
        if o.type not in('MESH','FONT') or o.hide_render or skip(o): continue
        ev=o.evaluated_get(dg); me=ev.to_mesh(); me.calc_loop_triangles(); nt=len(me.loop_triangles)
        if not nt: continue
        vi=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',vi); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        li=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('loops',li); cn=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)
        mi=np.empty(nt,np.int32); me.loop_triangles.foreach_get('material_index',mi)
        M4=np.array(o.matrix_world); R3=M4[:3,:3]; NM=np.linalg.inv(R3).T; p=co[vi]@R3.T+M4[:3,3]; n=cn[li]@NM.T; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        if np.linalg.det(R3)<0: p=p.reshape(-1,3,3)[:,::-1].reshape(-1,3); n=n.reshape(-1,3,3)[:,::-1].reshape(-1,3)
        # smooth hull normal per vertex for the ink outline
        vn=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('normal',vn); vn=(vn.reshape(-1,3)@NM.T); vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9; h=vn[vi]
        if np.linalg.det(R3)<0: h=h.reshape(-1,3,3)[:,::-1].reshape(-1,3)
        sc=abs(np.linalg.det(R3))**(1/3); ms=[minfo(m) for m in o.data.materials] or [((200,200,200),0,.6,1)]
        mi=np.minimum(mi,len(ms)-1); mi[:]=0 if len(ms)<2 else mi; a=np.array([[*c,min(255,int(e*10)),int(r*255),int(al*255)] for c,e,r,al in ms],np.uint8)[np.repeat(mi,3)]
        P.append(p); N_.append(n); C.append(a); X.append(np.c_[h*W_[o]*sc].astype(np.float32)); ev.to_mesh_clear()
    P,N_,C,X=[np.concatenate(q) for q in(P,N_,C,X)]
    op=C[:,5]>250; order=np.argsort(~op.reshape(-1,3)[:,0],kind='stable'); ix=(order[:,None]*3+np.arange(3)).reshape(-1); P,N_,C,X=P[ix],N_[ix],C[ix],X[ix]; no=int(op.sum())
    with open(OUT+name+'.bin','wb') as f: f.write(struct.pack('<II',len(P),no)); f.write(P.astype('<f4').tobytes()); f.write((N_*127).astype(np.int8).tobytes()); f.write(C.tobytes()); f.write(X.astype('<f4').tobytes())
    print('ASSET',name,len(P)//3,'tris',P.min(0).round(2),P.max(0).round(2),flush=True); clear()
def big(o): return max(o.dimensions)>240
J={}
def A(f): J[f.__name__]=f
_ty=tyre
@A
def carb():
    global tyre
    tyre=lambda *a,**k:None
    try: racer2(helm=0)
    finally: tyre=_ty
    export('carb')
@A
def tyf(): tyre(0,0,.38,.33); [o.location.__setitem__(2,o.location.z-.38) for o in S.objects]; export('tyf')
@A
def tyr(): tyre(0,0,.39,.42); [o.location.__setitem__(2,o.location.z-.39) for o in S.objects]; export('tyr')
@A
def jet1(): jet2(1,1,0,0); export('jet1')
@A
def jet0(): jet2(0,1,0,0); export('jet0')
@A
def shipa(): ship2('day',0); export('ship',lambda o:max(o.dimensions)>240 or o.location.z<-14 or o.name.startswith(('dk',)))
@A
def pita(): pit2(0,0,1,1); export('pit',lambda o:max(o.dimensions)>185 and o.dimensions.z<1 or o.location.y>200 or o.location.y<-200 or o.name.startswith(('rb',)))
@A
def pitl(): pit2(0,0,1,1); export('pitl',lambda o:not o.name.startswith('rb'))
@A
def stat(): station(0,0,0); export('stat')
@A
def brd(): board(0,0,2.70,0,.92); export('brd')
@A
def cop(): patrol(); export('cop')

@A
def podm():
    B((0,6.4,3.0),(8.6,.3,5.0),'#1e2a52',w=.016); [rod((s*4.4,6.4,0),(s*4.4,6.4,6.4),.12,'#8a8e98',w=.012) for s in(-1,1)]; rod((-4.6,6.2,6.3),(4.6,6.2,6.3),.10,'#8a8e98',w=.012); [text(t,(x,6.22,z),.62,c) for t,x,z,c in(('GARY GP',0,4.6,YE),('ZOOM',-2.7,3.4,WT),('TURBO',2.7,3.4,WT),('GARY GP',-2.7,2.0,YE),('ZOOM',2.7,2.0,WT))]
    for k in range(6): B((-3.5+k*1.4,5.9,6.0),(.5,.3,.4),'#26262a',w=.012); setm(cyl((-3.5+k*1.4,5.72,5.95),.17,.06,'#ffffff',(H,0,0),w=0),glow('#fff0c8',22 if _N else 4))
    for x,h,n,c in((0,1.5,'1',YE),(-2.1,.95,'2','#c8ccd4'),(2.1,.6,'3','#d88a4a')): B((x,3.6,h/2),(2.05,1.8,h),'#efece4',w=.016,bev=.04); B((x,2.68,h/2),(1.7,.04,h*.72),c,w=.010); text(n,(x,2.64,h/2),h*.55,'#1e2a52')
    export('podm')
@A
def arch():
    [B((-4.4+i*.6,-.9+j*.6,.012),(.6,.6,.012),'#f2efe8' if (i+j)%2 else '#1c1b1f',w=0,bev=0) for i in range(16) for j in range(3)]
    rod((-4.4,3.4,0),(-4.4,3.4,6.0),.13,'#5a5e68',w=.014); rod((5.2,3.4,0),(5.2,3.4,6.0),.13,'#5a5e68',w=.014); B((.4,3.4,5.6),(10.0,.3,1.1),'#1c1d22',w=.014); text('FINISH',(.4,3.22,5.6),.85,WT); [setm(cyl((-3.4+k*.42,3.22,4.95),.10,.05,'#ffffff',(H,0,0),w=0),glow('#ffb02e',7)) for k in range(18)]
    export('arch')
@A
def hero():
    y=1.2; x=-4.9
    B((x-1.2,y+2.35,.62),(1.5,1.1,1.24),RC,w=.014,bev=.05); [B((x-.44,y+1.98+j*.0,.24+j*.30),(.03,.9,.25),'#efece4',w=.008) for j in range(4)]; B((x-1.2,y+2.35,1.27),(1.6,1.2,.07),'#3a3d46',w=.012); cyl((x-.9,y+2.1,1.42),.09,.24,'#2f6fd0',w=.010); tor((x-.9,y+1.98,1.42),.06,.018,'#2f6fd0',(0,H,0),w=.006); [cyl((x-1.4+k*.2,y+2.5,1.40),.06,.2,(YE,'#e8e4dc','#3a9a4a')[k],w=.008) for k in range(3)]
    B((x-5.45,y,2.35),(.1,5.4,2.0),'#5a5e68',w=.012); [rod((x-5.36,y-2.2+k*.42,1.8+.35*(k%3)),(x-5.36,y-2.2+k*.42,2.3+.35*(k%3)),.045,('#c8ccd4',RC,YE)[k%3],w=.008) for k in range(11)]
    for k in range(3): B((x-3.6,y-2.2+k*.75,2.15),(.10,.66,.46),'#22252e',w=.012,rot=(0,0,.25)); setm(B((x-3.54,y-2.2+k*.75,2.15),(.02,.56,.36),'#ffffff',w=0,rot=(0,0,.25)),glow(('#2a7aa8','#c88a2a','#2a9a5a')[k],1.3)); [setm(rod((x-3.52,y-2.42+k*.75+j*.1,2.08+.05*math.sin(j*2+k)),(x-3.52,y-2.32+k*.75+j*.1,2.08+.05*math.sin(j*2+2+k)),.008,'#ffffff',w=0),glow('#ffffff',2)) for j in range(4)]
    rod((x-3.65,y-2.5,.1),(x-3.65,y-2.5,2.6),.05,'#5a5e68',w=.01); rod((x-.2,y-3.2,3.0),(x-.2,y+3.2,3.0),.05,'#8a8e98',w=.008); [ (rod((x-.2,y-2+k*1.6,3.0),(x-.1,y-2+k*1.6,1.9-.2*k),.022,(RC,YE,'#2f6fd0')[k],w=.006)) for k in range(3)]
    for q in range(3):
        for k in range(4): cyl((x-2.6,y-1.9,.18+k*.34) if q<1 else (x-4.6,y-1.0+q*.95,.18+k*.34),.42,.32,'#26262a',w=.012,bev=.07,v=40,noise=3)
    export('hero')
@A
def hud():
    def ckp():
        dk='#2a2d36'; B((0,1.5,-.62),(1.5,.9,.7),dk,bev=.12,w=.010); [(B((x,1.03,-.40),(.42,.03,.32),'#14161c',bev=.03,w=.006),setm(B((x,1.01,-.40),(.35,.01,.25),'#ffffff',w=0),glow(c,.9))) for x,c in((-.48,'#1f6a5a'),(0,'#1a4a80'),(.48,'#7a4a12'))]; [setm(rod((-.62+k*.06,1.0,-.42+.05*math.sin(k)),(-.56+k*.06,1.0,-.42+.05*math.sin(k+1)),.006,'#ffffff',w=0),glow('#7affc0',3)) for k in range(5)]; [setm(rod((.36+k*.06,1.0,-.40+.04*math.cos(k*2)),(.42+k*.06,1.0,-.40+.04*math.cos(k*2+2)),.006,'#ffffff',w=0),glow('#ffc86a',3)) for k in range(4)]
        [B((-.66+k*.11,1.05,-.66),(.07,.02,.05),'#6a707c',w=.003) for k in range(13)]; [rod((s*.22,1.2,-.28),(s*.20,1.1,.12),.018,'#4a4f5a',w=.006) for s in(-1,1)]; rod((-.20,1.1,.12),(.20,1.1,.12),.014,'#4a4f5a',w=.004)
        gg=glow('#7affc0',4); [setm(rod(a,b,.0032,'#ffffff',w=0),gg) for a,b in(((-.13,1.1,-.02),(-.05,1.1,-.02)),((.05,1.1,-.02),(.13,1.1,-.02)),((-.16,1.1,.06),(-.16,1.1,-.13)),((.16,1.1,.06),(.16,1.1,-.13)))]
        L=[(1.02*math.cos(a),1.35-.25*math.sin(a),-.35+1.12*math.sin(a)) for a in [i*math.pi/16 for i in range(17)]]; [rod(a,b,.055,'#4a4f5a',w=.012) for a,b in zip(L,L[1:])]; [B((s*1.05,.6,-.45),(.30,2.4,.30),dk,bev=.08,w=.010) for s in(-1,1)]
    ckp(); export('hud')
@A
def jetc():
    e=grp(lambda:jet2(1,1,0),(0,0,0),0,1.0); bpy.context.view_layer.update()
    for o in kids(e):
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('#2a4a78'): o.hide_render=True
        elif o.type=='MESH' and (lambda c:c.z>.45 and 1.9<c.y<3.6 and abs(c.x)<.5)(ctr(o)) and max(o.dimensions)<.4: o.hide_render=True
    T=0; m0=snap()
    m1=snap()
    B((0,3.66,T+.86),(.56,.16,.92),'#6a4a36',bev=.07,w=.012); B((0,3.54,T+1.18),(.40,.12,.26),'#8a5a3a',bev=.06,w=.010); B((0,3.9,T+.7),(.95,.3,.5),'#3a3d46',bev=.05,w=.01); [rod((s*.18,3.56,T+.5),(s*.14,3.56,T+1.1),.03,'#d8b050',w=.006) for s in(-1,1)]; [B((s*.46,3.2,T+.52),(.14,.9,.16),'#3a3d46',bev=.03,w=.008) for s in(-1,1)]
    m1=snap(); prism([(1.72,T+.32),(1.80,T+.50),(2.15,T+.70),(2.45,T+.70),(2.45,T+.32)],-.44,.44,'#2a2d36',bev=.05,w=.014); setm(B((-.0,2.47,T+.62),(.56,.02,.12),'#ffffff',w=0),glow('#ffb84a',2)); [prism([(2.1,T+.38),(2.1,T+.60),(3.8,T+.68),(3.8,T+.38)],s*.45,s*.60,'#8a94a8',bev=.04,w=.014) for s in(-1,1)]; cyl((.30,2.35,T+.78),.055,.15,'#2f6fd0',w=.008)
    text('VIPER 07',(-.02,1.28,T+.40),.16,'#f4efe4',(.18,0,0)); [B((s*.30,1.35,T+.30),(.04,.5,.02),RC,w=0,rot=(.2,s*.6,0)) for s in(-1,1)]
    L=[(.66*math.cos(a),3.42+.10*math.sin(a),T+.62+1.05*math.sin(a)) for a in [i*math.pi/18 for i in range(19)]]; [rod(a,b,.045,'#8a94a8',w=.014) for a,b in zip(L,L[1:])]; L=[(.62*math.cos(a),4.4,T+.55+.95*math.sin(a)) for a in [i*math.pi/18 for i in range(19)]]; [rod(a,b,.04,'#8a94a8',w=.012) for a,b in zip(L,L[1:])]; rod((0,3.5,T+1.67),(0,4.4,T+1.5),.04,'#8a94a8',w=.012)
    export('jetc')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J): 
    clear(); random.seed(21)
    J[n]()
