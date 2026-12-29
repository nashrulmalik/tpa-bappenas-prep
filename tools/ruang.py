"""Penalaran keruangan: gambar SVG yang dihitung, sehingga kunci dan pengecohnya dapat diperiksa."""
import math, itertools
from util import *
def svg(w,h,body): return f'<svg viewBox="0 0 {w} {h}" data-w="{w}">{body}</svg>'
n1=lambda x:f"{x:.1f}".rstrip("0").rstrip(".")
def poly(pts,cls=""): return f'<path class="{cls}" d="M'+"L".join(f"{n1(x)} {n1(y)}" for x,y in pts)+'Z"/>'
def G(q,stem,ans,wrong,ex,**k):
    if len({ans,*wrong})<5: raise Retry
    return Q(q,ans,wrong,ex,svg=stem,osvg=1,**k)

# ── bangun petak ──
def norm(c): a=min(x for x,_ in c); b=min(y for _,y in c); return frozenset((x-a,y-b) for x,y in c)
rot=lambda c:norm({(-y,x) for x,y in c}); mir=lambda c:norm({(-x,y) for x,y in c})
def rots(c):
    o=[norm(c)]
    for _ in range(3): o.append(rot(o[-1]))
    return o
def rpoly(r,n):
    c={(0,0)}
    while len(c)<n:
        x,y=r.choice(sorted(c)); d=r.choice([(1,0),(-1,0),(0,1),(0,-1)]); c.add((x+d[0],y+d[1]))
    c=norm(c)
    if max(max(p) for p in c)>3 or len(set(rots(c)))<4 or mir(c) in rots(c): raise Retry
    return c
def dpoly(c,ang=0):
    s=20; w=max(x for x,_ in c)+1; h=max(y for _,y in c)+1; ox,oy=50-w*s/2,50-h*s/2
    b="".join(f'<rect class="f" x="{n1(ox+x*s)}" y="{n1(oy+y*s)}" width="{s}" height="{s}"/>' for x,y in sorted(c))
    return svg(100,100,f'<g transform="rotate({ang} 50 50)">{b}</g>' if ang else b)
def r_putar(r):
    c=rpoly(r,r.choice([5,6])); k=r.randint(1,3); R_=rots(c); M=rots(mir(c)); 
    w=r.sample(M,3); x=set(c); x.remove(r.choice(sorted(x))); 
    for _ in range(50):
        p,q=r.choice(sorted(x)); d=r.choice([(1,0),(-1,0),(0,1),(0,-1)]); y=norm(x|{(p+d[0],q+d[1])})
        if len(y)==len(c) and y not in R_ and y not in M and max(max(p) for p in y)<=4: break
    else: raise Retry
    return G("Gambar manakah yang merupakan hasil putaran bangun berikut (tanpa dibalik)?",dpoly(norm(c)),dpoly(R_[k]),[dpoly(z) for z in w]+[dpoly(y)],f"Bangun yang benar adalah hasil putaran {k*90}° searah jarum jam. Pilihan lain merupakan bayangan cermin atau bentuk yang berbeda letak petaknya.")
def r_bukan_putar(r):
    c=rpoly(r,r.choice([5,6])); R_=rots(c); a=r.choice([0,45]); z=r.choice(rots(mir(c)))
    return G("Empat gambar berikut adalah bangun yang sama dalam posisi berputar. Manakah yang BERBEDA?","",dpoly(z,a),[dpoly(x,a) for x in R_],"Empat gambar dapat saling diperoleh dengan memutar. Gambar yang berbeda hanya dapat diperoleh dengan membalik (mencerminkan) bangunnya.")
def r_putar_bebas(r):
    c=rpoly(r,r.choice([5,6])); R_=rots(c); M=rots(mir(c)); k=r.randrange(4)
    ang=r.choice([45,30,60]); 
    return G("Gambar manakah yang menunjukkan bangun yang sama setelah diputar?",dpoly(norm(c)),dpoly(R_[k],ang),[dpoly(z,ang) for z in M],f"Pilihan yang benar hanya berputar {k*90+ang}° searah jarum jam. Keempat pilihan lain adalah bayangan cerminnya: urutan lekukannya terbalik.")

# ── cermin ──
def cell(g,line=""):
    n=len(g); s=80/n; b=""
    for y in range(n):
        for x in range(n):
            v=g[y][x]; cx,cy=10+(x+.5)*s,10+(y+.5)*s
            if v==1: b+=f'<rect class="f" x="{n1(cx-s/2)}" y="{n1(cy-s/2)}" width="{n1(s)}" height="{n1(s)}"/>'
            if v==2: b+=f'<circle class="o" cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(s*.28)}"/>'
            if v==3: b+=f'<path class="f" d="M{n1(cx-s/2)} {n1(cy+s/2)}h{n1(s)}v{n1(-s)}Z"/>'
            if v==4: b+=f'<path class="f" d="M{n1(cx-s/2)} {n1(cy-s/2)}v{n1(s)}h{n1(s)}Z"/>'
            if v==5: b+=f'<path class="f" d="M{n1(cx-s/2)} {n1(cy-s/2)}h{n1(s)}v{n1(s)}Z"/>'
            if v==6: b+=f'<path class="f" d="M{n1(cx+s/2)} {n1(cy-s/2)}h{n1(-s)}v{n1(s)}Z"/>'
    return svg(100,100,f'<rect class="o" x="10" y="10" width="80" height="80"/>'+b+line)
# sudut siku: 3 kanan-bawah, 4 kiri-bawah, 5 kanan-atas, 6 kiri-atas
H={0:0,1:1,2:2,3:4,4:3,5:6,6:5}; V={0:0,1:1,2:2,3:5,5:3,4:6,6:4}
fh=lambda g:tuple(tuple(H[v] for v in row[::-1]) for row in g); fv=lambda g:tuple(tuple(V[v] for v in row) for row in g[::-1])
def rgrid(r):
    n=r.choice([3,4]); g=tuple(tuple(r.choice([0,0,1,2,3,4,5,6]) for _ in range(n)) for _ in range(n))
    if len({g,fh(g),fv(g),fh(fv(g))})<4: raise Retry
    return g
def alter(r,g):
    n=len(g); y,x=r.randrange(n),r.randrange(n); v=r.choice([v for v in range(7) if v!=g[y][x]]); return tuple(tuple(v if (i,j)==(y,x) else g[i][j] for j in range(n)) for i in range(n))
def r_cermin_tegak(r):
    g=rgrid(r); a=fh(g)
    return G("Garis putus-putus adalah cermin tegak di sebelah kanan gambar. Bayangan yang tepat adalah …",cell(g,'<path class="d" d="M97 2V98"/>'),cell(a),[cell(z) for z in (g,fv(g),fh(fv(g)),alter(r,a))],"Pada cermin tegak, kiri dan kanan bertukar, sedangkan atas dan bawah tetap. Kolom paling kanan menjadi kolom paling kiri.")
def r_cermin_datar(r):
    g=rgrid(r); a=fv(g)
    return G("Garis putus-putus adalah permukaan air di bawah gambar. Pantulan yang tepat adalah …",cell(g,'<path class="d" d="M2 97H98"/>'),cell(a),[cell(z) for z in (g,fh(g),fh(fv(g)),alter(r,a))],"Pada pantulan air, atas dan bawah bertukar, sedangkan kiri dan kanan tetap. Baris paling bawah menjadi baris paling atas.")

# ── tumpukan kubus ──
def stack(h):
    s=18; cx,sx=s*.866,s*.5; n=len(h); P=lambda x,y,z:(100+(x-y)*cx,70+(x+y)*sx-z*s); b=""
    for x in range(n):
        for y in range(n):
            for z in range(h[x][y]):
                b+=poly([P(x,y,z+1),P(x+1,y,z+1),P(x+1,y+1,z+1),P(x,y+1,z+1)],"t")+poly([P(x,y+1,z),P(x+1,y+1,z),P(x+1,y+1,z+1),P(x,y+1,z+1)],"l")+poly([P(x+1,y,z),P(x+1,y+1,z),P(x+1,y+1,z+1),P(x+1,y,z+1)],"r")
    return svg(200,140,b)
def rstack(r):
    n=r.choice([3,3,4]); m=3; h=[[0]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            hi=min(m,h[x-1][y] if x else m,h[x][y-1] if y else m); h[x][y]=r.randint(max(0,hi-1),hi) if x+y else 3
    t=sum(map(sum,h))
    if t<8: raise Retry
    return n,h,t
def lap(h): return "; ".join(f"lapisan {z+1}: {sum(v>z for row in h for v in row)}" for z in range(3))
def r_kubus(r):
    n,h,t=rstack(r)
    return Q("Kubus-kubus satuan ditumpuk di sudut ruangan tanpa rongga; setiap kubus ditopang kubus di bawahnya. Jumlah seluruh kubus adalah …",str(t),near(r,t,[],1),f"Hitung tiap lapisan dari bawah, termasuk kubus yang tersembunyi—{lap(h)}. Jumlahnya {t}.",svg=stack(h))
def r_kubus_kurang(r):
    n,h,t=rstack(r); f=n*n*3-t
    if f<4: raise Retry
    return Q(f"Kubus-kubus satuan ditumpuk di sudut ruangan tanpa rongga. Agar menjadi balok pejal berukuran {n} × {n} × 3, kubus yang masih harus ditambahkan sebanyak …",str(f),near(r,f,[t],1),f"Balok penuh berisi {n} × {n} × 3 = {n*n*3} kubus. Sudah ada {t} ({lap(h)}). Kekurangannya {n*n*3} − {t} = {f}.",svg=stack(h))

# ── jaring-jaring kubus ──
SYM={"bulat hitam":'<circle class="k" cx="50" cy="50" r="24"/>',"lingkaran":'<circle class="o" cx="50" cy="50" r="24"/>',"persegi hitam":'<rect class="k" x="28" y="28" width="44" height="44"/>',"tanda tambah":'<path class="s" d="M50 22V78M22 50H78"/>',"tanda silang":'<path class="s" d="M28 28L72 72M72 28L28 72"/>',"wajik":'<path class="o" d="M50 18L82 50L50 82L18 50Z"/>'}
def fold(cells):
    neg=lambda v:tuple(-x for x in v); st={cells[0]:((0,0,1),(1,0,0),(0,-1,0))}; q=[cells[0]]
    while q:
        c=q.pop(); n,u,v=st[c]
        for d,f in (((0,1),(u,neg(n),v)),((0,-1),(neg(u),n,v)),((1,0),(v,u,neg(n))),((-1,0),(neg(v),u,n))):
            e=(c[0]+d[0],c[1]+d[1])
            if e in cells and e not in st: st[e]=f; q.append(e)
    return {c:st[c][0] for c in cells}
def all_nets():
    seen=set(); 
    def grow(c):
        if len(c)==6:
            c=norm(c); key=min(tuple(sorted(z)) for m in (c,mir(c)) for z in rots(m))
            if key not in seen and len(set(fold(list(c)).values()))==6: seen.add(key)
            return
        for x,y in list(c):
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                e=(x+d[0],y+d[1])
                if e not in c: grow(c|{e})
    grow(frozenset([(0,0)])); return sorted(seen)
import functools
@functools.lru_cache
def nets(): 
    N=all_nets(); assert len(N)==11; return N
def rnet(r):
    c=r.choice(rots(r.choice(nets()))) if r.random()<.5 else r.choice(rots(mir(r.choice(nets()))))
    c=sorted(c); s=r.sample(list(SYM),6); return c,dict(zip(c,s)),fold(c)
def dnet(c,sy):
    s=32; w=max(y for _,y in c)+1; h=max(x for x,_ in c)+1
    return svg(w*s+8,h*s+8,"".join(f'<g transform="translate({4+y*s} {4+x*s}) scale(.32)"><rect class="n" width="100" height="100"/>{SYM[sy[(x,y)]]}</g>' for x,y in c))
def dcube(T,L,Rr):
    a=.866*40; return svg(100,100,"".join(f'<g transform="matrix({m})"><rect class="{k}" width="100" height="100"/>{SYM[s]}</g>' for s,k,m in ((T,"t",f"{a/100:.3f} .2 {-a/100:.3f} .2 50 10"),(L,"l",f"{a/100:.3f} .2 0 .4 {50-a:.1f} 30"),(Rr,"r",f"{a/100:.3f} -.2 0 .4 50 50"))))
def r_hadap(r):
    c,sy,nm=rnet(r); inv={v:k for k,v in nm.items()}; f=r.choice(c); o=inv[tuple(-x for x in nm[f])]
    ic=lambda s:svg(100,100,SYM[s]); 
    return G(f"Jika jaring-jaring itu dilipat menjadi kubus, sisi bergambar {sy[f]} berhadapan dengan sisi bergambar …",dnet(c,sy),ic(sy[o]),[ic(sy[x]) for x in c if x not in(f,o)],f"Sisi yang berhadapan tidak pernah bersentuhan. Pada jaring lurus, sisi berhadapan terpisah satu petak. Setelah dilipat, {sy[f]} berhadapan dengan {sy[o]}.",key=(tuple(c),tuple(sy.values()),f))
def det(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def r_lipat(r):
    c,sy,nm=rnet(r); T=list(itertools.permutations(c,3)); d=lambda t:det(nm[t[1]],nm[t[2]],nm[t[0]])
    ok=[t for t in T if d(t)==1]; mi=[t for t in T if d(t)==-1]; op=[t for t in T if d(t)==0]
    if r.random()<.5:
        a=r.choice(ok); w=r.sample(mi,2)+r.sample(op,2); q="Kubus yang dapat dibentuk dari jaring-jaring itu adalah … (gambar berada di sisi luar)"; ex=f"Pada jawaban, {sy[a[0]]} di atas, {sy[a[1]]} di kiri, dan {sy[a[2]]} di kanan saling bertemu di satu sudut dengan arah putar yang sesuai. Pilihan lain menampilkan dua sisi yang seharusnya berhadapan atau urutan putarnya terbalik."
    else:
        a=r.choice(op); w=r.sample(ok,4); p=next((x,y) for x,y in itertools.combinations(a,2) if all(i==-j for i,j in zip(nm[x],nm[y]))); q="Kubus yang TIDAK dapat dibentuk dari jaring-jaring itu adalah … (gambar berada di sisi luar)"; ex=f"Sisi {sy[p[0]]} dan {sy[p[1]]} berhadapan pada kubus, jadi tidak mungkin terlihat bersamaan."
    f=lambda t:dcube(*[sy[x] for x in t]); return G(q,dnet(c,sy),f(a),[f(t) for t in w],ex)

# ── deret dan matriks gambar ──
POSN=[(22,22),(50,22),(78,22),(78,50),(78,78),(50,78),(22,78),(22,50)]
def fr1(a,p,q): 
    x,y=POSN[p%8]; u,v=POSN[q%8]
    return svg(100,100,f'<rect class="o" x="5" y="5" width="90" height="90"/><g transform="rotate({a*45%360} 50 50)"><path class="s" d="M50 64V36M42 44L50 35L58 44"/></g><circle class="k" cx="{x}" cy="{y}" r="7"/><rect class="o" x="{u-7}" y="{v-7}" width="14" height="14"/>')
def r_deret1(r):
    a,p,q=r.randrange(8),r.randrange(8),r.randrange(8); da,dp,dq=r.choice([1,2,3,-1,-2,-3]),r.choice([1,2,-1,-2]),r.choice([1,2,3,-1,-3])
    if any((p+dp*i-q-dq*i)%8==0 for i in range(5)): raise Retry
    f=[(a+da*i,p+dp*i,q+dq*i) for i in range(5)]; z=f[4]
    w=[(z[0]+r.choice([1,-1]),z[1],z[2]),(z[0],z[1]+r.choice([1,-1]),z[2]),(z[0],z[1],z[2]+r.choice([1,-1])),(z[0]+4,z[1],z[2])]
    if any((x[1]-x[2])%8==0 for x in w): raise Retry
    ar=lambda d,u:f"{abs(d)*u if u==45 else abs(d)}{'°' if u==45 else ' langkah'} {'searah' if d>0 else 'berlawanan arah'} jarum jam"
    return G("Gambar berikutnya yang tepat untuk melanjutkan rangkaian adalah …",[fr1(*x) for x in f[:4]],fr1(*z),[fr1(*x) for x in w],f"Setiap langkah: panah berputar {ar(da,45)}; bulatan hitam berpindah {ar(dp,1)}; kotak kecil berpindah {ar(dq,1)}.")
def ngon(n,R,fill,rot_=0): 
    if n>8: return f'<circle class="{fill}" cx="50" cy="50" r="{R}"/>'
    return poly([(50+R*math.sin(2*math.pi*i/n+rot_),50-R*math.cos(2*math.pi*i/n+rot_)) for i in range(n)],fill)
def fr2(n,k,f): # n sisi, k titik di luar, isi
    b=ngon(n,24,"k" if f else "o"); 
    for i in range(k): t=2*math.pi*i/8; b+=f'<circle class="k" cx="{n1(50+38*math.sin(t))}" cy="{n1(50-38*math.cos(t))}" r="4.5"/>'
    return svg(100,100,'<rect class="o" x="3" y="3" width="94" height="94"/>'+b)
def r_deret2(r):
    n,k=r.choice([(3,1),(4,1),(7,-1),(8,-1)]); a=r.randint(0,8); d=r.choice([1,2,-1,-2]); f0=r.randrange(2)
    F_=[(n+k*i,a+d*i,(i+f0)%2) for i in range(5)]
    if any(not(3<=x[0]<=8 and 0<=x[1]<=8) for x in F_): raise Retry
    z=F_[4]; w=[(z[0],z[1],1-z[2]),(z[0]-k,z[1],z[2]),(z[0],z[1]-d,z[2]),(z[0]-k,z[1],1-z[2])]
    return G("Gambar berikutnya yang tepat untuk melanjutkan rangkaian adalah …",[fr2(*x) for x in F_[:4]],fr2(*z),[fr2(*x) for x in w],f"Jumlah sisi {'bertambah' if k>0 else 'berkurang'} satu, jumlah titik {'bertambah' if d>0 else 'berkurang'} {abs(d)}, dan isi bangun bergantian hitam–kosong. Jadi: segi {z[0]}, {z[1]} titik, {'hitam' if z[2] else 'kosong'}.")
def fr3(s,fill,k):
    b='<rect class="o" x="3" y="3" width="94" height="94"/>'; xs={1:[50],2:[32,68],3:[22,50,78]}[k]; R={1:26,2:16,3:12}[k]; c=["o","h","k"][fill]
    for x in xs: b+=f'<g transform="translate({x-50} 0)">{ngon(s,R,c,math.pi/4 if s==4 else 0)}</g>'
    return svg(100,100,b)
def r_matriks(r):
    S=r.sample([3,4,5,9],3); Fl=r.sample([0,1,2],3); K_=r.sample([1,2,3],3); m=r.randrange(3)
    g=[]
    for i in range(3):
        for j in range(3): g.append([(S[i],Fl[j],K_[(i+j)%3]),(S[(i+j)%3],Fl[i],K_[j]),(S[j],Fl[(i+2*j)%3],K_[i])][m])
    z=g[8]; al=[(s,f,k) for s in S for f in Fl for k in K_ if (s,f,k)!=z and sum(a!=b for a,b in zip((s,f,k),z))==1]
    ex=["Setiap baris memiliki bentuk yang sama, setiap kolom memiliki isi yang sama, dan jumlah 1–2–3 muncul sekali di tiap baris dan kolom.","Setiap baris memiliki isi yang sama, setiap kolom memiliki jumlah yang sama, dan setiap bentuk muncul sekali di tiap baris dan kolom.","Setiap kolom memiliki bentuk yang sama, setiap baris memiliki jumlah yang sama, dan setiap isi muncul sekali di tiap baris dan kolom."][m]
    return G("Gambar yang tepat untuk mengisi kotak bertanda tanya adalah …",[fr3(*x) for x in g[:8]]+["?"],fr3(*z),[fr3(*x) for x in r.sample(al,4)],ex,grid=3)

# ── lipat kertas ──
def paper(h): return svg(100,100,'<rect class="o" x="10" y="10" width="80" height="80"/>'+"".join(f'<circle class="k" cx="{10+x*10}" cy="{10+y*10}" r="4.5"/>' for x,y in sorted(h)))
def r_kertas(r):
    # petak 8×8; pusat lubang pada koordinat ganjil 1..7
    seqs=[["kiri"],["atas"],["kiri","atas"],["atas","kiri"]]; sq=r.choice(seqs); xs=[5,7] if "kiri" in sq else [1,3,5,7]; ys=[5,7] if "atas" in sq else [1,3,5,7]
    p=set(r.sample([(x,y) for x in xs for y in ys],r.choice([1,2]) if len(sq)==2 else 2)); 
    def unf(p,s):
        o=set(p)
        for f in s: o|={(8-x,y) if f=="kiri" else (x,8-y) for x,y in o}
        return frozenset(o)
    a=unf(p,sq); mv=lambda p:{(r.choice(xs),r.choice(ys)) for _ in p}
    C_={unf(p,["kiri"]),unf(p,["atas"]),frozenset(p),unf(p,["kiri","atas"]),frozenset(p|{(8-x,8-y) for x,y in p}),unf({(y,x) for x,y in p},sq)}
    for _ in range(8): C_.add(unf(mv(p),sq))
    C_=sorted(tuple(sorted(x)) for x in C_ if x!=a)
    if len(C_)<4: raise Retry
    fr=[svg(100,100,'<rect class="o" x="10" y="10" width="80" height="80"/>')]; L_,T_=10,10
    for i,f in enumerate(sq):
        if f=="kiri": L_=50
        else: T_=50
        last=i==len(sq)-1
        fr.append(svg(100,100,f'<rect class="d" x="10" y="10" width="80" height="80"/><rect class="n" x="{L_}" y="{T_}" width="{90-L_}" height="{90-T_}"/>'+("".join(f'<circle class="k" cx="{10+x*10}" cy="{10+y*10}" r="4.5"/>' for x,y in sorted(p)) if last else "")))
    t=" lalu ".join({"kiri":"sisi kiri dilipat ke kanan","atas":"sisi atas dilipat ke bawah"}[f] for f in sq)
    return G(f"Selembar kertas dilipat ({t}), kemudian dilubangi seperti pada gambar terakhir. Bentuk kertas setelah dibuka kembali adalah …",fr,paper(a),[paper(x) for x in r.sample(C_,4)],f"Setiap lipatan menggandakan lubang secara simetris terhadap garis lipat. {len(p)} lubang menjadi {len(a)} lubang setelah {len(sq)} lipatan dibuka.")
RUANG=[r_putar,r_bukan_putar,r_putar_bebas,r_cermin_tegak,r_cermin_datar,r_kubus,r_kubus_kurang,r_hadap,r_hadap,r_lipat,r_lipat,r_deret1,r_deret2,r_matriks,r_kertas]
