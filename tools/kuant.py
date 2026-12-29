import math
from util import *
R = lambda r, a, b, s=1: r.randrange(a, b + 1, s)
C = lambda r, *x: r.choice(x)

# ───────────── Hitung menghitung (25 jenis) ─────────────
def h_pecahan(r):
    a,b,c = [F(R(r,1,d-1),d) for d in r.sample([2,3,4,5,6,8,9,10,12],3)]
    v = a+b-c
    if v<=0 or v.denominator<3 or len({a,b,c})<3: raise Retry
    l = math.lcm(a.denominator,b.denominator,c.denominator)
    return Q(f"{frac(a)} + {frac(b)} − {frac(c)} = …", frac(v), near(r,v,[a+b+c,abs(a-b+c),F(a.numerator+b.numerator,a.denominator+b.denominator)],F(1,l),frac),
      f"Samakan penyebut menjadi {l}: {int(a*l)}/{l} + {int(b*l)}/{l} − {int(c*l)}/{l} = {int(v*l)}/{l}" + (f" = {frac(v)}." if v.denominator!=l else "."))
def h_persen(r):
    p=C(r,12.5,15,17.5,22.5,35,37.5,45,62.5,65,87.5); n=R(r,120,960,40); v=F(p)*n/100
    return Q(f"{num(F(p))}% dari {num(n)} adalah …", num(v), near(r,v,[v*2,v/2,n-v],5), f"{num(F(p))}% × {num(n)} = {num(F(p))}/100 × {num(n)} = {num(v)}.")
def h_desimal(r):
    a,b=F(R(r,11,99),100),F(R(r,12,96,4),10); v=a*b
    return Q(f"{num(a)} × {num(b)} = …", num(v), near(r,v,[v*10,v/10,v*100],F(1,50)), f"{int(a*100)} × {int(b*10)} = {num(int(a*100)*int(b*10))}. Ada tiga angka di belakang koma, jadi hasilnya {num(v)}.")
def h_urutan(r):
    a,b,c,d,e=R(r,20,90),R(r,3,12),R(r,4,15),R(r,2,9),R(r,3,12); v=a+b*c-d*e
    return Q(f"{a} + {b} × {c} − {d*e*2} ÷ 2 = …", num(v), near(r,v,[(a+b)*c-d*e, F(a+b*c-d*e*2,2), a+b*c+d*e],positive=False), f"Kali dan bagi didahulukan: {b} × {c} = {b*c} dan {d*e*2} ÷ 2 = {d*e}. Lalu {a} + {b*c} − {d*e} = {num(v)}.")
def h_selisih_kuadrat(r):
    b=R(r,12,88); k=C(r,2,4,5,6,8,10); a=b+k; v=a*a-b*b
    return Q(f"{a}² − {b}² = …", num(v), near(r,v,[k*k,(a+b),v+2*k,v-2*k]), f"a² − b² = (a − b)(a + b) = {k} × {a+b} = {num(v)}.")
def h_akar(r):
    a,b,c=R(r,11,25),R(r,6,19),R(r,2,7); v=a+b*c
    return Q(f"√{a*a} + {c} × √{b*b} = …", num(v), near(r,v,[(a+c)*b,a+b,a*c+b]), f"√{a*a} = {a} dan √{b*b} = {b}. Jadi {a} + {c} × {b} = {v}.")
def h_linear(r):
    x=R(r,3,19); a,c=r.sample(range(2,12),2); 
    if a<c: a,c=c,a
    b=R(r,3,30); d=a*x-b-c*x
    if d<=0: raise Retry
    return Q(f"Jika {a}x − {b} = {c}x + {d}, nilai x adalah …", num(x), near(r,x,[F(b+d,a+c),F(abs(d-b),a-c)]), f"{a}x − {c}x = {d} + {b}, sehingga {a-c}x = {b+d} dan x = {x}.")
def h_berapa_persen(r):
    b=R(r,40,400,20); p=R(r,15,95,5); a=F(b*p,100)
    if a.denominator>1: raise Retry
    return Q(f"{num(a)} adalah berapa persen dari {b}?", f"{p}%", near(r,p,[100-p],5,lambda v:num(v)+"%"), f"{num(a)}/{b} × 100% = {p}%.")
def h_rasio(r):
    m,n=r.sample(range(2,12),2)
    if math.gcd(m,n)>1: raise Retry
    k=R(r,6,18); s=(m+n)*k
    return Q(f"Jika a : b = {m} : {n} dan a + b = {s}, nilai a adalah …", num(m*k), near(r,m*k,[n*k,F(s,m),(m+n)]), f"Satu bagian = {s} ÷ ({m} + {n}) = {k}. Jadi a = {m} × {k} = {m*k}.")
def h_bagi_pecahan(r):
    w=R(r,1,5); a=w+F(R(r,1,4),5) if r.random()<.5 else w+F(R(r,1,3),4); b=F(R(r,1,7),C(r,3,5,7,8,9)); 
    if b>=1: raise Retry
    v=a/b; f=a-w
    return Q(f"{w} {frac(f)} ÷ {frac(b)} = …", frac(v), near(r,v,[a*b,1/v,v+1],None,frac), f"{w} {frac(f)} = {frac(a)}. Membagi sama dengan mengalikan kebalikannya: {frac(a)} × {b.denominator}/{b.numerator} = {frac(v)}.")
SUP=str.maketrans("0123456789-","⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def sup(n): return str(n).translate(SUP)
def h_pangkat(r):
    p=C(r,2,3,5); a,b,c=R(r,4,14),R(r,3,12),R(r,5,20); e=a+b-c
    if not 2<=e<=(7 if p==2 else 4): raise Retry
    return Q(f"({p}{sup(a)} × {p}{sup(b)}) ÷ {p}{sup(c)} = …", num(p**e), near(r,p**e,[p**(e+1),p**(e-1),p*e,p**(e+2)]), f"Pangkat dijumlahkan lalu dikurangkan: {a} + {b} − {c} = {e}, sehingga {p}{sup(e)} = {num(p**e)}.")
def h_rata(r):
    x=[R(r,41,95) for _ in range(4)]; m=R(r,55,85); y=5*m-sum(x)
    if not 40<=y<=99: raise Retry
    return Q(f"Rata-rata dari {', '.join(map(str,x))}, dan n adalah {m}. Nilai n adalah …", num(y), near(r,y,[m,F(sum(x),4)]), f"Jumlah lima bilangan = 5 × {m} = {5*m}. Jadi n = {5*m} − {sum(x)} = {y}.")
def h_kubik(r):
    a,b,c=R(r,3,12),R(r,4,15),R(r,2,30); v=a+b*b-c
    return Q(f"∛{num(a**3)} + {b}² − {c} = …", num(v), near(r,v,[a+2*b-c,a*3+b*b-c,a+b*b+c],positive=False), f"∛{num(a**3)} = {a} dan {b}² = {b*b}. Jadi {a} + {b*b} − {c} = {v}.")
def h_persen_silang(r):
    p,q=r.sample([10,15,20,25,30,40,50,60,75],2); n=R(r,40,480,20); v=F(p*n,q)
    if v.denominator>1: raise Retry
    return Q(f"Jika {p}% dari {n} sama dengan {q}% dari y, nilai y adalah …", num(v), near(r,v,[F(q*n,p),F(p*n,100)]), f"y = ({p} × {n}) ÷ {q} = {num(p*n)} ÷ {q} = {num(v)}.")
def h_spldv(r):
    x,y=R(r,2,12),R(r,2,12); a,b,c,d=[R(r,2,7) for _ in range(4)]
    if a*d==b*c or x==y: raise Retry
    return Q(f"Diketahui {a}x + {b}y = {a*x+b*y} dan {c}x − {d}y = {c*x-d*y}. Nilai x + y adalah …".replace("= -","= −"), num(x+y), near(r,x+y,[abs(x-y),x*y]), f"Dengan eliminasi: kalikan persamaan pertama dengan {d} dan kedua dengan {b}, lalu jumlahkan: {a*d+b*c}x = {(a*d+b*c)*x}, jadi x = {x}. Substitusi memberi y = {y}. x + y = {x+y}.")
def h_operasi(r):
    m,n=R(r,2,5),R(r,2,6); a,b=R(r,3,12),R(r,2,12); s=C(r,"∗","⊕","△"); v=a*a-m*b+n
    if v<=0: raise Retry
    return Q(f"Jika a {s} b = a² − {m}b + {n}, nilai {a} {s} {b} adalah …", num(v), near(r,v,[b*b-m*a+n,2*a-m*b+n,a*a+m*b+n]), f"{a}² − {m} × {b} + {n} = {a*a} − {m*b} + {n} = {v}.")
def h_fpb(r):
    g=C(r,6,8,9,12,14,15,16,18,21,24); m,n=r.sample([2,3,4,5,7],2)
    if math.gcd(m,n)>1: raise Retry
    return Q(f"Faktor persekutuan terbesar dari {g*m} dan {g*n} adalah …", num(g), near(r,g,[F(g,2),g*2,F(g,3),g*m*n]), f"{g*m} = {g} × {m} dan {g*n} = {g} × {n}; {m} dan {n} tidak memiliki faktor persekutuan selain 1. FPB = {g}.")
def h_kpk(r):
    a,b,c=r.sample([4,6,8,9,10,12,14,15,16,18,20],3); v=math.lcm(a,b,c)
    if v>720 or v in (a,b,c): raise Retry
    return Q(f"Kelipatan persekutuan terkecil dari {a}, {b}, dan {c} adalah …", num(v), near(r,v,[v*2,F(v,2),math.lcm(a,b)] ,12), f"Ambil faktor prima berpangkat tertinggi dari ketiganya. KPK = {v}; {v} habis dibagi {a}, {b}, dan {c}.")
def h_campuran(r):
    p=C(r,25,50,75,20,40,60); d=C(r,F(1,4),F(3,4),F(1,2),F(5,4),F(3,2)); n=R(r,8,96,4); k=C(r,F(3,5),F(2,5),F(1,8),F(3,8)); v=F(p,100)*n+d/k
    if v.denominator not in (1,2,4,5): raise Retry
    return Q(f"{p}% × {n} + {num(d)} ÷ {frac(k)} = …", num(v), near(r,v,[F(p,100)*n+d*k,(F(p,100)*n+d)/k]) , f"{p}% × {n} = {num(F(p*n,100))}. {num(d)} ÷ {frac(k)} = {num(d/k)}. Jumlahnya {num(v)}.")
def h_surd(r):
    k=C(r,2,3,5,6,7); a,b,c=r.sample(range(2,10),3); v=a+b-c
    if v<2: raise Retry
    f=lambda x: f"{num(x)}√{k}" if x!=1 else f"√{k}"
    return Q(f"√{a*a*k} + √{b*b*k} − √{c*c*k} = …", f(v), near(r,v,[a+b+c,abs(a-b+c),v*2],1,f), f"√{a*a*k} = {a}√{k}, √{b*b*k} = {b}√{k}, √{c*c*k} = {c}√{k}. Jadi ({a} + {b} − {c})√{k} = {f(v)}.")
def h_kuadrat(r):
    p,q=R(r,4,15),R(r,1,12)
    if p==q: raise Retry
    b=q-p; s=("+ " if b>0 else "− ")+(str(abs(b)) if abs(b)>1 else "")
    return Q(f"Jika x² {s}x − {p*q} = 0 dan x > 0, nilai x adalah …", num(p), near(r,p,[q,p+q,abs(p-q)]), f"Faktorkan: (x − {p})(x + {q}) = 0, sehingga x = {p} atau x = −{q}. Karena x > 0, x = {p}.")
def h_terbesar(r):
    s=set()
    while len(s)<5: 
        d=R(r,5,17); s.add(F(R(r,d//2,d-1),d))
    s=sorted(s); big=r.random()<.5; v=s[-1] if big else s[0]
    if s[-1]-s[0]>F(2,5) or min(b-a for a,b in zip(s,s[1:]))<F(1,120): raise Retry
    w=[x for x in s if x!=v]
    return Q(f"Di antara {', '.join(frac(x) for x in r.sample(s,5))}, bilangan yang paling {'besar' if big else 'kecil'} adalah …", frac(v), [frac(x) for x in w], "Ubah ke desimal: "+"; ".join(f"{frac(x)} ≈ {float(x):.3f}".replace(".",",") for x in s)+f". Yang paling {'besar' if big else 'kecil'} adalah {frac(v)}.")
def h_kebalikan(r):
    a,b=r.sample([3,4,5,6,8,9,10,12,15,18,20,24,30,36],2); v=F(a*b,a+b)
    if v.denominator>2: raise Retry
    return Q(f"Jika 1/x = 1/{a} + 1/{b}, nilai x adalah …", num(v), near(r,v,[a+b,F(a+b,a*b)*10,F(a+b,2)]), f"1/x = ({a} + {b})/({a} × {b}) = {a+b}/{a*b}, sehingga x = {a*b}/{a+b} = {num(v)}.")
def h_sisa(r):
    d=R(r,6,13); s=R(r,2,d-1); m=R(r,2,6); v=(s*m)%d
    w=[x for x in range(d) if x!=v]
    return Q(f"Bilangan n bersisa {s} jika dibagi {d}. Sisa pembagian {m}n oleh {d} adalah …", str(v), map(str,r.sample(w,4)), f"{m}n bersisa sama dengan {m} × {s} = {s*m} dibagi {d}. {s*m} = {d} × {s*m//d} + {v}, jadi sisanya {v}.")
def h_naik_turun(r):
    n=R(r,2,16)*100; p,q=C(r,10,20,25,30,40,50),C(r,10,20,25,30,40); v=F(n*(100+p)*(100-q),10000)
    if v.denominator>1 or v==n: raise Retry
    return Q(f"Bilangan {num(n)} dinaikkan {p}%, lalu hasilnya diturunkan {q}%. Hasil akhirnya adalah …", num(v), near(r,v,[n*F(100+p-q,100),n,n*F(100+p,100)]), f"{num(n)} × {num(F(100+p,100))} = {num(F(n*(100+p),100))}. Lalu × {num(F(100-q,100))} = {num(v)}.")
HITUNG=[v for k,v in list(globals().items()) if k.startswith("h_")]

# ───────────── Deretan bilangan (25 jenis) ─────────────
def seq(r, s, ex, show, extra=(), hide=None):
    s=[int(x) if F(x).denominator==1 else x for x in s]
    i=show if hide is None else hide
    t=[num(x) for x in s[:show+(hide is not None)]]
    if hide is not None: t[hide]="…"
    else: t.append("…")
    if max(abs(F(x)) for x in s[:show+1])>9000: raise Retry
    return Q(", ".join(t), num(s[i]), near(r,s[i],extra,positive=min(s)>0), ex)
def d_aritmetika(r):
    a,b=R(r,40,160),-R(r,7,17); s=[a+b*i for i in range(7)]
    return seq(r,s,f"Setiap suku berkurang {-b}. {num(s[5])} − {-b} = {num(s[6])}.",6,[s[5]+b-1])
def d_geometri(r):
    a,q=R(r,2,9),C(r,2,3,4); s=[a*q**i for i in range(6)]
    return seq(r,s,f"Setiap suku dikalikan {q}. {num(s[4])} × {q} = {num(s[5])}.",5,[s[4]*(q+1),s[4]+s[3]])
def d_tingkat2(r):
    a,b,c=R(r,1,20),R(r,2,8),R(r,2,6); s=[a]; 
    for i in range(6): s.append(s[-1]+b+c*i)
    return seq(r,s,f"Selisihnya {', '.join(str(b+c*i) for i in range(6))} (bertambah {c}). {s[5]} + {b+5*c} = {s[6]}.",6,[s[5]+b+4*c,s[6]+c])
def d_dua_aritmetika(r):
    a,b,p,q=R(r,2,20),R(r,40,90),R(r,2,8),-R(r,2,8); s=[]
    for i in range(4): s+= [a+p*i,b+q*i]
    k=C(r,6,7); return seq(r,s,f"Dua deret berselang-seling: suku ganjil bertambah {p}, suku genap berkurang {-q}. Suku berikutnya {s[k-2]} {'+' if k%2==0 else '−'} {p if k%2==0 else -q} = {s[k]}.",k,[s[k-1]+p,s[k-1]+q])
def d_naik_turun(r):
    a,p,q=R(r,10,50),R(r,8,17),R(r,2,7); s=[a]
    for i in range(7): s.append(s[-1]+(p if i%2==0 else -q))
    k=C(r,6,7); return seq(r,s,f"Pola berulang: +{p}, −{q}. {s[k-1]} {'+ '+str(p) if k%2 else '− '+str(q)} = {s[k]}.",k,[s[k-1]+p,s[k-1]-q])
def d_kali_tambah(r):
    a,m,c=R(r,1,7),C(r,2,3),C(r,-3,-2,-1,1,2,3,5); s=[a]
    for i in range(6): s.append(s[-1]*m+c)
    if s[1]<=s[0]: raise Retry
    n=5 if m==3 else 6; sg=f"{'+' if c>0 else '−'} {abs(c)}"
    return seq(r,s,f"Pola: suku sebelumnya × {m} {sg}. {num(s[n-1])} × {m} {sg} = {num(s[n])}.",n,[s[n-1]*m,s[n-1]*m-c])
def d_fibonacci(r):
    s=[R(r,1,9),R(r,2,12)]
    for i in range(6): s.append(s[-1]+s[-2])
    return seq(r,s,f"Setiap suku adalah jumlah dua suku sebelumnya: {s[5]} + {s[6]} = {s[7]}.",7,[s[6]*2,s[6]+s[4]])
def d_kuadrat(r):
    n,c=R(r,1,8),C(r,-5,-3,-2,-1,1,2,3,4,6); s=[(n+i)**2+c for i in range(6)]
    if s[0]<=0: raise Retry
    return seq(r,s,f"Pola n² {'+' if c>0 else '−'} {abs(c)} mulai dari n = {n}. Suku berikutnya {n+5}² {'+' if c>0 else '−'} {abs(c)} = {s[5]}.",5,[(n+5)**2,s[5]-c*2])
def d_kubik(r):
    n,c=R(r,1,4),C(r,-4,-1,1,2,3,5,7); s=[(n+i)**3+c for i in range(6)]
    if s[0]<0: raise Retry
    return seq(r,s,f"Pola n³ {'+' if c>0 else '−'} {abs(c)}. Suku berikutnya {n+5}³ {'+' if c>0 else '−'} {abs(c)} = {num(s[5])}.",5,[(n+5)**3,(n+5)**3-c])
def d_geo_arit(r):
    a,b,q,p=R(r,2,6),R(r,10,60),C(r,2,3),R(r,3,9); s=[]
    for i in range(4): s+=[a*q**i,b+p*i]
    k=C(r,6,7); return seq(r,s,f"Suku ganjil dikalikan {q}; suku genap ditambah {p}. "+(f"{s[4]} × {q}" if k==6 else f"{s[5]} + {p}")+f" = {s[k]}.",k,[s[k-1]*q,s[k-1]+p])
def d_prima(r):
    P=[2,3,5,7,11,13,17,19,23,29,31,37,41,43]; i=R(r,0,6); m=C(r,1,2,3); c=R(r,0,4); 
    if m==1 and c==0: raise Retry
    s=[P[i+j]*m+c for j in range(7)]; rule=(f"dikalikan {m}" if m>1 else "")+(" lalu " if m>1 and c else "")+(f"ditambah {c}" if c else "")
    return seq(r,s,f"Deret bilangan prima {', '.join(map(str,P[i:i+7]))} yang {rule}. Suku berikutnya {s[6]}.",6,[s[6]+2*m,s[5]+m])
def d_tambah_kali(r):
    a,p,m=R(r,1,8),R(r,1,6),C(r,2,3); s=[a]
    for i in range(7): s.append(s[-1]+p if i%2==0 else s[-1]*m)
    n=C(r,5,6); return seq(r,s,f"Pola berulang: +{p}, ×{m}. {s[n-1]} {'+ '+str(p) if n%2 else '× '+str(m)} = {num(s[n])}.",n,[s[n-1]+p,s[n-1]*m])
L=lambda i: chr(65+i)
def lq(r,ix,show,ex,extra=()):
    if max(ix)>25 or min(ix)<0: raise Retry
    a=ix[show]; w=[]
    for x in list(extra)+[a+1,a-1,a+2,a-2,a+3,a-3,a+4,a-4]:
        if 0<=x<26 and x!=a and x not in w: w.append(x)
    return Q(", ".join(map(L,ix[:show]))+", …", L(a), map(L,w[:4]), ex+f" Huruf berikutnya {L(a)}.")
def d_huruf(r):
    a,p,q=R(r,0,25),C(r,1,2,3,-1,-2),C(r,2,3,4,5,-1,-3); s=[a]
    if p==q or p+q==0: raise Retry
    for i in range(7): s.append(s[-1]+(p if i%2==0 else q))
    f=lambda x:f"{'maju' if x>0 else 'mundur'} {abs(x)}"
    return lq(r,s,C(r,6,7),f"Pola berulang: {f(p)}, {f(q)} huruf.")
def d_huruf_selang(r):
    a,b,p,q=R(r,0,8),R(r,16,25),C(r,1,2,3,4),-C(r,1,2,3); s=[]
    for i in range(4): s+=[a+p*i,b+q*i]
    return lq(r,s,C(r,6,7),f"Dua deret huruf berselang-seling: yang pertama maju {p}, yang kedua mundur {-q}.")
def d_hilang(r):
    a,b,c=R(r,3,30),R(r,3,9),R(r,1,5); s=[a]
    for i in range(6): s.append(s[-1]+b+c*i)
    h=C(r,2,3,4); return seq(r,s,f"Selisih antarsuku: {', '.join(str(b+c*i) for i in range(6))}. Jadi {s[h-1]} + {b+c*(h-1)} = {s[h]}.",6,[F(s[h-1]+s[h+1],2)] if (s[h-1]+s[h+1])%2==0 else [],h)
def d_pecahan(r):
    a,b,p,q=R(r,1,6),R(r,7,15),R(r,1,4),R(r,2,6)
    t=[(a+p*i,b+q*i) for i in range(6)]
    f=lambda x:f"{x[0]}/{x[1]}"; z=t[5]
    return Q(", ".join(map(f,t[:5]))+", …", f(z), map(f,[(z[0]+p,z[1]),(z[0],z[1]+q),(z[0]+1,z[1]+1),(z[0],z[1]-1)]), f"Pembilang bertambah {p} dan penyebut bertambah {q}. Suku berikutnya ({t[4][0]} + {p})/({t[4][1]} + {q}) = {f(z)}.")
def d_dua_suku(r):
    a,b,p,m=R(r,3,30),R(r,1,5),R(r,3,9),2; s=[]
    for i in range(5): s+=[a+p*i,b*m**i]
    x,y=s[6],s[7]; f=lambda t:f"{t[0]} dan {t[1]}"
    return Q(", ".join(map(str,s[:6]))+", …, …", f((x,y)), map(f,[(x+p,y),(x,y-b if y-b!=y else y+1),(x-1,y),(x+1,y+2)]), f"Suku ganjil bertambah {p}: {s[4]} + {p} = {x}. Suku genap dikalikan 2: {s[5]} × 2 = {y}.")
def d_tribonacci(r):
    s=[R(r,1,5) for _ in range(3)]
    for i in range(5): s.append(sum(s[-3:]))
    return seq(r,s,f"Setiap suku mulai suku keempat adalah jumlah tiga suku sebelumnya: {s[4]} + {s[5]} + {s[6]} = {s[7]}.",7,[s[5]+s[6],s[6]*2])
def d_selisih_ganda(r):
    a,b=R(r,1,40),C(r,1,2,3,4,5); q=2; s=[a]
    for i in range(6): s.append(s[-1]+b*q**i)
    return seq(r,s,f"Selisihnya berlipat dua: {', '.join(str(b*q**i) for i in range(6))}. {s[5]} + {b*32} = {s[6]}.",6,[s[5]+b*16,s[5]*2])
def d_bagi(r):
    q=C(r,2,3,4); a=R(r,1,9)*q**5//C(r,1,q); s=[F(a,q**i) for i in range(6)]
    if s[4].denominator>1 : raise Retry
    if a>6000: raise Retry
    return Q(", ".join(num(x) for x in s[:5])+", …", num(s[5]), near(r,s[5],[s[4]-1,s[4]/(q+1) if (s[4]/(q+1)).denominator in(1,2,4,5) else 0,s[4]]), f"Setiap suku dibagi {q}. {num(s[4])} ÷ {q} = {num(s[5])}.")
def d_hasil_kali(r):
    n,k=R(r,1,7),R(r,1,4); s=[(n+i)*(n+i+k) for i in range(6)]
    return seq(r,s,f"Pola perkalian: {', '.join(f'{n+i}×{n+i+k}' for i in range(5))}. Suku berikutnya {n+5} × {n+5+k} = {s[5]}.",5,[s[5]+k,(n+5)**2])
def d_tiga_selang(r):
    a=[R(r,1,15),R(r,20,40),R(r,50,90)]; p=r.sample([-5,-4,-3,2,3,4,5,6,7],3); s=[]
    for i in range(3): s+=[a[j]+p[j]*i for j in range(3)]
    if min(s)<1: raise Retry
    s.append(a[0]+p[0]*3); k=C(r,8,9); j=k%3; q=p[j]
    return seq(r,s,f"Tiga deret berselang-seling. Bandingkan setiap suku ketiga: {', '.join(str(s[x]) for x in range(j,k,3))} ({'bertambah' if q>0 else 'berkurang'} {abs(q)}), sehingga berikutnya {s[k]}.",k,[s[k]-2*q])
def d_huruf_naik(r):
    a,c=R(r,0,6),C(r,0,1,2); s=[a]
    for i in range(6): s.append(s[-1]+1+c+i)
    if r.random()<.4: s=[25-x for x in s]; w="mundur"
    else: w="maju"
    k=5 if max(s[:6])<26 and min(s[:6])>=0 else 4
    return lq(r,s[:k+1],k,f"Lompatan {w} bertambah satu setiap kali: {', '.join(str(1+c+i) for i in range(k))}.")
def d_kelompok(r):
    k=C(r,"jumlah","kali"); t=[]
    for i in range(3):
        a,b=R(r,2,12),R(r,2,12); t.append((a,b,a+b if k=="jumlah" else a*b))
    m=R(r,1,5) ; f=(lambda t:(t[0],t[1],t[2]+m))
    t=[f(x) for x in t]; g="; ".join(f"({x}, {y}, {z})" for x,y,z in t[:2])
    x,y,z=t[2]; op="+" if k=="jumlah" else "×"
    if len({t[0][:2],t[1][:2],t[2][:2]})<3: raise Retry
    return Q(f"{g}; ({x}, {y}, …)", str(z), near(r,z,[z-m,x*y,x+y]), f"Dalam setiap kelompok, bilangan ketiga = pertama {op} kedua + {m}. Jadi {x} {op} {y} + {m} = {z}.")
def d_suku_awal(r):
    a,q,c=R(r,1,6),C(r,2,3),R(r,1,9); s=[a*q**i+c for i in range(6)]
    return Q("…, "+", ".join(map(num,s[1:])), num(s[0]), near(r,s[0],[c,a,s[1]-q]), f"Selisih antarsuku dikalikan {q}: {', '.join(num(s[i+1]-s[i]) for i in range(1,5))}. Selisih sebelumnya {num((s[2]-s[1])//q)}, jadi suku pertama {s[1]} − {s[1]-s[0]} = {s[0]}.")
DERET=[v for k,v in list(globals().items()) if k.startswith("d_")]

# ───────────── Komparasi kuantitatif (25 jenis) ─────────────
OPT=["P > Q","P < Q","P = Q","Hubungan P dan Q tidak dapat ditentukan"]
def K(P,Qx,a,b,ex,info="",und=False):
    ans=OPT[3] if und else OPT[0] if a>b else OPT[1] if a<b else OPT[2]
    q=(info+" " if info else "")+"Bandingkan P dan Q."
    return Q(q,ans,[o for o in OPT if o!=ans],ex+(" Jadi, "+(ans if not und else "hubungan P dan Q tidak dapat ditentukan")+"."),pq=[P,Qx],fixed=OPT)
def k_pecahan(r):
    a,b=[F(R(r,3,d-1),d) for d in r.sample(range(7,20),2)]
    if abs(a-b)>F(1,12): raise Retry
    if a==b: raise Retry
    return K(frac(a),frac(b),a,b,f"Kali silang: {a.numerator} × {b.denominator} = {a.numerator*b.denominator} dan {b.numerator} × {a.denominator} = {b.numerator*a.denominator}.")
def k_persen(r):
    a,b=R(r,12,85),R(r,30,240,10); d=C(r,0,0,1,-1)
    return K(f"{a}% dari {b}",f"{b+d*10}% dari {a}",a*b,(b+d*10)*a,f"P = {num(F(a*b,100))} dan Q = {num(F((b+d*10)*a,100))}.")
def k_pangkat(r):
    a,m,b,n=C(r,(2,12,3,8),(2,15,8,5),(4,6,8,4),(9,5,27,3),(3,8,9,4),(2,10,5,4),(4,7,2,15),(25,3,5,6),(16,3,8,4),(2,11,6,4),(3,9,27,3),(4,5,32,2),(6,3,14,2),(2,9,23,2))
    x,y=a**m,b**n
    if r.random()<.5: a,m,b,n,x,y=b,n,a,m,y,x
    return K(f"{a}{sup(m)}",f"{b}{sup(n)}",x,y,f"{a}{sup(m)} = {num(x)} dan {b}{sup(n)} = {num(y)}.")
def k_kuadrat_tanda(r):
    a=R(r,2,15); m=C(r,0,1,2)
    if m==0: return K(f"x²",f"{a*a}",0,0,f"x < {a} mencakup bilangan seperti 0 (x² = 0 < {a*a}) dan −{a+1} (x² = {(a+1)**2} > {a*a}).",f"Diketahui x < {a}.",True)
    if m==1: return K("x²",f"{a*a}",1,0,f"Karena x lebih kecil dari −{a}, nilai mutlaknya lebih besar dari {a} sehingga x² > {a*a}.",f"Diketahui x < −{a}.")
    return K("x²",f"{a*a}",0,1,f"Karena −{a} < x < {a}, x² selalu kurang dari {a*a}.",f"Diketahui −{a} < x < {a}.")
def k_rata(r):
    x=[R(r,11,60) for _ in range(4)]; y=[R(r,11,60) for _ in range(5)]
    d=F(sum(x),4)-F(sum(y),5)
    if abs(d)>3: raise Retry
    return K("Rata-rata "+", ".join(map(str,x)),"Rata-rata "+", ".join(map(str,y)),F(sum(x),4),F(sum(y),5),f"P = {sum(x)} ÷ 4 = {num(F(sum(x),4))} dan Q = {sum(y)} ÷ 5 = {num(F(sum(y),5))}.")
def k_luas(r):
    s=R(r,6,20); d=R(r,1,5); e=C(r,0,0,1)
    p,l=s+d,s-d
    if l<2: raise Retry
    if e: return K("Luas persegi","Luas persegi panjang",s*s,p*l,f"Luas persegi {s*s} cm²; luas persegi panjang {p} × {l} = {p*l} cm². Untuk keliling sama, persegi memiliki luas terbesar.",f"Persegi bersisi {s} cm dan persegi panjang berukuran {p} cm × {l} cm.")
    return K("Keliling persegi","Keliling persegi panjang",4*s,2*(p+l),f"Keduanya 4 × {s} = {4*s} cm dan 2 × ({p} + {l}) = {2*(p+l)} cm.",f"Persegi bersisi {s} cm dan persegi panjang berukuran {p} cm × {l} cm.")
def k_kecepatan(r):
    a,t=R(r,60,300,15),R(r,2,5); b,m=R(r,20,120,10),R(r,20,100,10); x,y=F(a,t),F(b*60,m)
    if abs(x-y)>15: raise Retry
    return K(f"Kecepatan mobil yang menempuh {a} km dalam {t} jam",f"Kecepatan mobil yang menempuh {b} km dalam {m} menit",x,y,f"P = {a}/{t} ≈ {float(x):.1f} km/jam; Q = {b} × 60/{m} ≈ {float(y):.1f} km/jam.".replace(".",",").replace("jam,","jam."))
def k_spl(r):
    x,y=R(r,2,12),R(r,2,12); 
    if abs(x-y)>3: raise Retry
    return K("x","y",x,y,f"Jumlahkan kedua persamaan: 3x = {3*x}, jadi x = {x}. Lalu y = {x+y} − {x} = {y}.",f"Diketahui x + y = {x+y} dan 2x − y = {2*x-y}.".replace("= -","= −"))
def k_akar_ganda(r):
    a=R(r,3,20); m=C(r,0,1)
    if m: return K("x",str(a),0,0,f"x² = {a*a} dipenuhi oleh x = {a} (P = Q) dan x = −{a} (P < Q).",f"Diketahui x² = {a*a}.",True)
    return K("x",str(a),1,1,f"Akar pangkat tiga hanya memiliki satu nilai nyata, yaitu x = {a}.",f"Diketahui x³ = {num(a**3)}.")
def k_prima(r):
    a=R(r,5,60); b=a+R(r,12,30); c=b+R(r,1,20); d=c+R(r,12,30); pr=lambda u,v:[n for n in range(u,v+1) if n>1 and all(n%k for k in range(2,int(n**.5)+1))]
    x,y=pr(a,b),pr(c,d)
    return K(f"Banyak bilangan prima dari {a} sampai {b}",f"Banyak bilangan prima dari {c} sampai {d}",len(x),len(y),f"P: {', '.join(map(str,x))} ({len(x)} bilangan). Q: {', '.join(map(str,y))} ({len(y)} bilangan).")
def k_akar_jumlah(r):
    a,b=r.sample(range(3,13),2); m=C(r,0,1,2)
    if m==0: return K(f"√{a*a} + √{b*b}",f"√{a*a+b*b}",1,0,f"P = {a} + {b} = {a+b}, sedangkan √{a*a+b*b} < √{(a+b)**2} = {a+b}.")
    if m==1: return K(f"√{a*a} × √{b*b}",f"√{a*a*b*b}",1,1,f"√a × √b = √(a × b); keduanya bernilai {a*b}.")
    z=a+b+C(r,-1,1); return K(f"√{a*a} + √{b*b}",f"√{z*z}",a+b,z,f"P = {a} + {b} = {a+b} dan Q = {z}.")
def k_diskon(r):
    a,b=r.sample([10,20,25,30,40,50],2); n=R(r,2,20)*20000; m=C(r,0,1)
    x=F(n*(100-a)*(100-b),10000)
    if m: return K(f"Harga setelah diskon {a}% lalu {b}%",f"Harga setelah diskon {b}% lalu {a}%",1,1,f"Urutan diskon tidak berpengaruh: keduanya {rp(x)}.",f"Harga awal barang {rp(n)}.")
    if a+b>=100: raise Retry
    return K(f"Harga setelah diskon {a}% lalu {b}%",f"Harga setelah diskon sekaligus {a+b}%",x,F(n*(100-a-b),100),f"P = {rp(x)} dan Q = {rp(F(n*(100-a-b),100))}. Diskon kedua dihitung dari harga yang sudah lebih kecil.",f"Harga awal barang {rp(n)}.")
def k_sudut(r):
    a,b=R(r,30,85,5),R(r,30,85,5); c=180-a-b; m=C(r,0,1,2)
    if m==2: return K("Besar sudut B","Besar sudut C",0,0,f"Hanya diketahui B + C = {180-a}°. Nilai masing-masing dapat berbeda-beda.",f"Pada segitiga ABC, sudut A = {a}°.",True)
    return K("Besar sudut C","Besar sudut A" if m else "Besar sudut B",c,a if m else b,f"C = 180° − {a}° − {b}° = {c}°.",f"Pada segitiga ABC, sudut A = {a}° dan sudut B = {b}°.")
def k_lingkaran(r):
    j=C(r,7,14,21,28); k=44*j//7; s=F(k,4)+C(r,-2,-1,0,0,1,2)
    return K(f"Keliling lingkaran berjari-jari {j} cm (π = 22/7)",f"Keliling persegi bersisi {num(s)} cm",k,4*s,f"P = 2 × 22/7 × {j} = {k} cm dan Q = 4 × {num(s)} = {num(4*s)} cm.")
def k_antara_nol_satu(r):
    n=R(r,2,5); m=C(r,0,1,2); 
    if m==0: return K(f"x{sup(n)}",f"x{sup(n+1)}",1,0,"Bilangan antara 0 dan 1 makin kecil jika dipangkatkan makin besar.","Diketahui 0 < x < 1.")
    if m==1: return K(f"x{sup(n)}",f"x{sup(n+1)}",0,1,"Untuk x > 1, pangkat lebih besar memberi nilai lebih besar.","Diketahui x > 1.")
    return K(f"x{sup(n)}",f"x{sup(n+1)}",0,0,f"Untuk x = 2, P < Q; untuk x = 1/2, P > Q.","Diketahui x bilangan positif.",True)
def k_satuan(r):
    a=F(R(r,5,19),4); b=int(a*60)+C(r,-10,-5,0,0,5,10); u=C(r,0,1)
    if u: return K(f"{num(a)} jam",f"{b} menit",a*60,b,f"{num(a)} jam = {num(a)} × 60 = {num(a*60)} menit.")
    c=int(a*1000)+C(r,-50,0,50); return K(f"{num(a)} kg",f"{num(c)} gram",a*1000,c,f"{num(a)} kg = {num(a*1000)} gram.")
def k_rasio(r):
    m,n=r.sample(range(2,9),2); k=R(r,3,9)
    if math.gcd(m,n)>1: raise Retry
    v=C(r,0,1)
    if v: return K("Banyak siswa laki-laki kelas X","Banyak siswa laki-laki kelas Y",0,0,"Yang diketahui hanya perbandingan, bukan jumlah siswa setiap kelas.",f"Perbandingan siswa laki-laki dan perempuan di kelas X adalah {m} : {n}, di kelas Y {n} : {m}.",True)
    t=n*k+C(r,-2,0,2); return K("Banyak siswa perempuan",str(t),n*k,t,f"Satu bagian = {(m+n)*k} ÷ {m+n} = {k}; siswa perempuan {n} × {k} = {n*k}.",f"Perbandingan siswa laki-laki dan perempuan {m} : {n}, jumlah siswa {(m+n)*k}.")
def k_kerja(r):
    a,b=r.sample([6,8,10,12,15,18,20,24,30],2); v=F(a*b,a+b); t=round(v)+C(r,-1,0,1)
    return K("Lama pengerjaan jika A dan B bekerja bersama",f"{t} jam",v,t,f"Waktu bersama = ({a} × {b})/({a} + {b}) = {a*b}/{a+b} ≈ {float(v):.2f} jam.".replace("≈ "+f"{float(v):.2f}","≈ "+f"{float(v):.2f}".replace(".",",")),f"A menyelesaikan pekerjaan dalam {a} jam dan B dalam {b} jam.")
def k_tak_tentu(r):
    a,b=r.sample(range(2,13),2); m=C(r,0,1,2)
    if a<b: a,b=b,a
    if m==0: return K(f"{a}x",f"{b}x",0,0,f"Jika x positif, {a}x > {b}x; jika x negatif, {a}x < {b}x.","x adalah bilangan bulat bukan nol.",True)
    if m==1: return K(f"{a}x",f"{b}x",1,0,f"Karena x positif, pengali lebih besar memberi hasil lebih besar.","x adalah bilangan bulat positif.")
    return K(f"{a}x",f"{b}x",0,1,f"Karena x negatif, pengali lebih besar memberi hasil lebih kecil.","x adalah bilangan bulat negatif.")
def k_desimal(r):
    a=R(r,3,9)*F(1,8) if r.random()<.5 else F(R(r,11,95),100); b=a+C(r,F(-1,100),F(0),F(1,100),F(1,1000))
    if a>=1: raise Retry
    return K(num(a),f"{num(b*100)}%",a,b,f"{num(a)} = {num(a*100)}%, dibandingkan dengan {num(b*100)}%.")
def k_fpb(r):
    a,b=r.sample(range(12,90,2),2); c,d=r.sample(range(12,90,3),2); g,h=math.gcd(a,b),math.gcd(c,d)
    if g<4 or h<4: raise Retry
    return K(f"FPB dari {a} dan {b}",f"FPB dari {c} dan {d}",g,h,f"FPB({a}, {b}) = {g} dan FPB({c}, {d}) = {h}.")
def k_volume(r):
    s=R(r,4,12); p,l=r.sample(range(3,17),2); t=max(1,round(s**3/(p*l))); v=p*l*t
    if abs(v-s**3)>s*s: raise Retry
    return K(f"Volume kubus bersisi {s} cm",f"Volume balok {p} cm × {l} cm × {t} cm",s**3,v,f"P = {s}³ = {num(s**3)} cm³ dan Q = {num(v)} cm³.")
def k_jumlah(r):
    n=R(r,10,40); a=n*(n+1)//2; m=C(r,0,1); k=R(r,6,15)
    if m: b=a+C(r,-n,-5,0,5,n); return K(f"1 + 2 + 3 + … + {n}",num(b),a,b,f"P = {n} × {n+1}/2 = {a}.")
    b=k*k+C(r,-3,0,0,3); return K(f"Jumlah {k} bilangan ganjil positif pertama",str(b),k*k,b,f"Jumlah n bilangan ganjil pertama = n² = {k}² = {k*k}.")
def k_selang(r):
    a=R(r,2,30); b=a+R(r,5,12); m=C(r,0,1,2)
    if m==0: c,d=a+R(r,1,4),b+R(r,1,5); return K("x","y",0,0,f"Selang keduanya bertumpang tindih, sehingga x dapat lebih besar, lebih kecil, atau sama dengan y.",f"Diketahui {a} < x < {b} dan {c} < y < {d}.",True)
    c=b+R(r,0,3); d=c+R(r,4,9)
    if m==1: return K("x","y",0,1,f"x selalu kurang dari {b}, sedangkan y selalu lebih dari {c}.",f"Diketahui {a} < x < {b} dan {c} < y < {d}.")
    return K("x","y",1,0,f"x selalu lebih dari {c}, sedangkan y selalu kurang dari {b}.",f"Diketahui {c} < x < {d} dan {a} < y < {b}.")
def k_ekspresi(r):
    x=C(r,-5,-4,-3,-2,2,3,4,5); a,b,c=R(r,2,5),R(r,1,9),R(r,2,9); P=a*x*x-b; Z=c*x+b*2+C(r,0,10,20,30)
    if abs(P-Z)>25: raise Retry
    e=Z-c*x; return K(f"{a}x² − {b}",f"{c}x + {e}",P,Z,f"P = {a} × {x*x} − {b} = {num(P)}; Q = {c} × ({num(x)}) + {e} = {num(Z)}.",f"Diketahui x = {num(x)}.")
def k_deret(r):
    a,b,n=R(r,2,20),R(r,3,9),R(r,12,30); v=a+(n-1)*b; t=v+C(r,-b,0,b,-1)
    return K(f"Suku ke-{n} deret {a}, {a+b}, {a+2*b}, …",str(t),v,t,f"Suku ke-{n} = {a} + ({n} − 1) × {b} = {v}.")
KOMP=[v for k,v in list(globals().items()) if k.startswith("k_")][:25]

# ───────────── Soal cerita (15 jenis) ─────────────
def nm(r,k=2): return r.sample(NAMES,k)
def c_berpapasan(r):
    a,b=r.sample(range(30,95,5),2); t=F(R(r,2,8),2); d=(a+b)*t; x,y=nm(r)
    return Q(f"Jarak kota A ke kota B {num(d)} km. {x} berangkat dari A dengan kecepatan {a} km/jam dan {y} dari B dengan kecepatan {b} km/jam, pada waktu dan jalan yang sama, saling mendekat. Mereka bertemu setelah …",f"{num(t)} jam",near(r,t,[d/a if (d/a).denominator in(1,2,4,5) else 1,abs(t-1)],F(1,2),lambda v:num(v)+" jam"),f"Kecepatan mendekat = {a} + {b} = {a+b} km/jam. Waktu = {num(d)} ÷ {a+b} = {num(t)} jam.")
def c_bersama(r):
    a,b=r.sample([4,5,6,8,9,10,12,15,18,20,24,28,30,36,40,45],2); v=F(a*b,a+b)
    if v.denominator>1: raise Retry
    x,y=nm(r); j=C(r,"mengecat pagar","merapikan gudang","menyusun laporan","memanen kebun","merakit rak"); 
    return Q(f"{x} dapat {j} dalam {a} hari, sedangkan {y} dalam {b} hari. Jika bekerja bersama, pekerjaan itu selesai dalam …",f"{num(v)} hari",near(r,v,[F(a+b,2),abs(a-b)],1,lambda v:num(v)+" hari"),f"Dalam sehari selesai 1/{a} + 1/{b} = {frac(1/v)} bagian. Jadi waktunya {num(v)} hari.")
def c_umur(r):
    x,y=nm(r); b=R(r,5,16); m=C(r,2,3,4); n=R(r,3,12); a=m*b; s=a+b+2*n
    return Q(f"Umur {x} sekarang {m} kali umur {y}. {n} tahun lagi jumlah umur mereka {s} tahun. Umur {x} sekarang adalah …",f"{a} tahun",near(r,a,[b,a+n,F(s,2)],None,lambda v:num(v)+" tahun"),f"Jumlah umur sekarang {s} − 2 × {n} = {a+b}. Karena perbandingannya {m} : 1, umur {y} = {a+b} ÷ {m+1} = {b} dan umur {x} = {a} tahun.")
def c_bagi_uang(r):
    p=r.sample(range(2,10),3); k=R(r,5,40)*5000; x,y,z=nm(r,3); s=sum(p)*k; d=abs(p[0]-p[2])*k
    if math.gcd(*p)>1: raise Retry
    return Q(f"Uang {rp(s)} dibagikan kepada {x}, {y}, dan {z} dengan perbandingan {p[0]} : {p[1]} : {p[2]}. Selisih uang {x} dan {z} adalah …",rp(d),near(r,d,[abs(p[0]-p[1])*k,abs(p[1]-p[2])*k,k],k//5*2,rp),f"Satu bagian = {rp(s)} ÷ {sum(p)} = {rp(k)}. Selisih {abs(p[0]-p[2])} bagian = {rp(d)}.")
def c_laba(r):
    p=C(r,10,12,15,20,25,30,40); m=R(r,4,60)*10000; n=C(r,10,20,25,40,50); j=F(m*(100+p),100)/n
    if j.denominator>1 or j%50: raise Retry
    b=C(r,"buku tulis","mangkuk","kaus kaki","gelas","pena"); 
    return Q(f"Seorang pedagang membeli {n} {b} seharga {rp(m)} dan menjual semuanya {rp(j)} per buah. Persentase labanya adalah …",f"{p}%",near(r,p,[F(100*p,100+p) if (100*p)%(100+p)==0 else p+5],C(r,2,5),lambda v:num(v)+"%"),f"Penjualan = {n} × {rp(j)} = {rp(j*n)}. Laba = {rp(j*n-m)}, yaitu {rp(j*n-m)}/{rp(m)} × 100% = {p}%.")
def c_diskon(r):
    p=C(r,15,20,25,30,35,40,45); h=R(r,4,80)*10000; b=F(h*(100-p),100); s=C(r,"jaket","tas","sepatu","kipas angin","jam tangan")
    if b.denominator>1: raise Retry
    return Q(f"Setelah mendapat diskon {p}%, sebuah {s} dibayar {rp(b)}. Harga sebelum diskon adalah …",rp(h),near(r,h,[F(b*(100+p),100) if (b*(100+p)/100).denominator==1 else 0,b],10000,rp),f"{100-p}% dari harga awal = {rp(b)}. Harga awal = {rp(b)} ÷ {num(F(100-p,100))} = {rp(h)}.")
def c_rata(r):
    n=R(r,9,39); a=R(r,60,85); d=C(r,1,2,F(1,2),-1); k=1; x=(a+d)*(n+1)-a*n
    if not 30<=x<=100 or x.denominator>1 if isinstance(x,F) else not 30<=x<=100: raise Retry
    return Q(f"Rata-rata nilai {n} siswa adalah {a}. Setelah nilai {nm(r,1)[0]} yang ikut ujian susulan digabungkan, rata-ratanya menjadi {num(a+d)}. Nilai siswa itu adalah …",num(x),near(r,x,[a+d,a]),f"Jumlah baru {n+1} × {num(a+d)} = {num((a+d)*(n+1))}; jumlah lama {n} × {a} = {num(a*n)}. Selisihnya {num(x)}.")
def c_susunan(r):
    m=C(r,0,1,2)
    if m==0:
        n,k=R(r,6,12),C(r,2,3); v=math.comb(n,k); return Q(f"Dari {n} calon akan dipilih {k} orang sebagai {C(r,'perwakilan kelas','anggota tim lomba','petugas piket')} dengan tugas yang sama. Banyaknya cara memilih adalah …",num(v),near(r,v,[math.perm(n,k),n*k,n**k]),f"Urutan tidak diperhatikan, jadi gunakan kombinasi: C({n},{k}) = {num(v)}.")
    if m==1:
        n=R(r,5,12); v=n*(n-1)*(n-2); return Q(f"Dari {n} orang akan dipilih ketua, sekretaris, dan bendahara. Tidak boleh ada rangkap jabatan. Banyaknya susunan pengurus adalah …",num(v),near(r,v,[math.comb(n,3),n**3,3*n]),f"Urutan (jabatan) diperhatikan: {n} × {n-1} × {n-2} = {num(v)}.")
    n=R(r,8,24); v=n*(n-1)//2; return Q(f"Dalam sebuah pertemuan yang dihadiri {n} orang, setiap orang berjabat tangan tepat satu kali dengan setiap orang lain. Banyaknya jabat tangan adalah …",num(v),near(r,v,[n*(n-1),n*n,n*(n+1)//2]),f"{n} × {n-1} ÷ 2 = {v}, karena setiap jabat tangan melibatkan dua orang.")
def c_peluang(r):
    a,b=R(r,3,9),R(r,3,9); t=a+b; m=C(r,0,1)
    if m: v=F(a*(a-1),t*(t-1)); s="keduanya merah"; ex=f"Peluang = {a}/{t} × {a-1}/{t-1} = {frac(v)}."
    else: v=F(2*a*b,t*(t-1)); s="berbeda warna"; ex=f"Merah lalu putih atau putih lalu merah: 2 × {a}/{t} × {b}/{t-1} = {frac(v)}."
    return Q(f"Sebuah kotak berisi {a} bola merah dan {b} bola putih. Dua bola diambil sekaligus secara acak. Peluang terambil bola yang {s} adalah …",frac(v),[frac(x) for x in r.sample(sorted({F(a*a,t*t),F(a*b,t*t),F(a,t),F(b,t),F(a*(a-1),t*t),F(a*b,t*(t-1)),F(1,t)}-{v}),4)],ex)
def c_bunga(r):
    m=R(r,2,40)*500000; p=C(r,4,5,6,8,9,10,12); t=C(r,3,4,6,8,9,15,18); v=F(m*p*t,1200)
    if v.denominator>1: raise Retry
    return Q(f"{nm(r,1)[0]} menabung {rp(m)} dengan bunga tunggal {p}% per tahun. Jumlah tabungannya setelah {t} bulan adalah …",rp(m+v),near(r,m+v,[m+F(m*p,100),m+v*2],int(max(v/4,1)) if (v/4).denominator==1 else 5000,rp),f"Bunga = {rp(m)} × {p}% × {t}/12 = {rp(v)}. Jumlah tabungan {rp(m+v)}.")
def c_skala(r):
    s=C(r,50,100,200,250,400,500,750)*1000; c=F(R(r,5,40),2); km=c*s/100000; v=C(r,40,50,60,80); t=km/v
    if t.denominator not in(1,2,4) or t>8 or km.denominator>1 : raise Retry
    return Q(f"Pada peta berskala 1 : {num(s)}, jarak dua kota {num(c)} cm. Dengan kecepatan rata-rata {v} km/jam, waktu tempuhnya adalah …",f"{num(t)} jam",near(r,t,[t*2,t+1],F(1,4),lambda v:num(v)+" jam"),f"Jarak sebenarnya = {num(c)} × {num(s)} cm = {num(km)} km. Waktu = {num(km)} ÷ {v} = {num(t)} jam.")
def c_belanja(r):
    a,b=R(r,4,30)*500,R(r,4,30)*500; m,n,p,q=R(r,2,5),R(r,1,4),R(r,1,4),R(r,2,5); 
    if m*q==n*p or a==b: raise Retry
    x,y=C(r,("buku","pensil"),("apel","jeruk"),("roti","susu kotak"),("map","spidol"),("piring","sendok")); u=a+b
    return Q(f"Harga {m} {x} dan {n} {y} adalah {rp(m*a+n*b)}. Harga {p} {x} dan {q} {y} adalah {rp(p*a+q*b)}. Harga 1 {x} dan 1 {y} adalah …",rp(u),near(r,u,[a,b,abs(a-b)],500,rp),f"Eliminasi: {abs(m*q-n*p)} {x} = {rp(abs(m*q-n*p)*a)}, jadi satu {x} {rp(a)}. Satu {y} {rp(b)}. Jumlahnya {rp(u)}.")
def c_himpunan(r):
    a,b,i,n=R(r,14,40),R(r,14,40),R(r,4,13),R(r,2,12); t=a+b-i+n; x,y=C(r,("kopi","teh"),("basket","voli"),("melukis","menari"),("sejarah","geografi"),("novel","komik")); m=C(r,0,1)
    if m: return Q(f"Dari {t} siswa, {a} menyukai {x}, {b} menyukai {y}, dan {i} menyukai keduanya. Banyak siswa yang tidak menyukai keduanya adalah …",str(n),near(r,n,[abs(t-a-b),i]),f"Yang menyukai sedikitnya satu: {a} + {b} − {i} = {a+b-i}. Sisanya {t} − {a+b-i} = {n}.")
    return Q(f"Dari {t} siswa, {a} menyukai {x}, {b} menyukai {y}, dan {n} tidak menyukai keduanya. Banyak siswa yang menyukai {x} dan {y} sekaligus adalah …",str(i),near(r,i,[n,a+b-t if a+b>t else n+1]),f"Yang menyukai sedikitnya satu: {t} − {n} = {t-n}. Keduanya = {a} + {b} − {t-n} = {i}.")
def c_pekerja(r):
    w,d=R(r,6,30),R(r,8,40); h=R(r,2,d-4); a=R(r,2,12); v=F(w*(d-h),w+a)
    if v.denominator>1: raise Retry
    p=C(r,"jembatan","gudang","ruang kelas","saluran air")
    return Q(f"Pembangunan {p} direncanakan selesai dalam {d} hari oleh {w} pekerja. Setelah {h} hari, ditambahkan {a} pekerja. Sisa pekerjaan selesai dalam …",f"{num(v)} hari",near(r,v,[d-h,F(w*d,w+a) if w*d%(w+a)==0 else d-h],1,lambda v:num(v)+" hari"),f"Sisa pekerjaan = {w} × ({d} − {h}) = {w*(d-h)} hari-orang. Dikerjakan {w+a} orang: {w*(d-h)} ÷ {w+a} = {num(v)} hari.")
def c_kereta(r):
    v=C(r,36,54,72,90,108); l=R(r,100,300,10); j=R(r,100,700,10); ms=v*5//18; t=F(l+j,ms)
    if t.denominator>1: raise Retry
    f=lambda v:num(v)+" detik"
    return Q(f"Kereta sepanjang {l} m melaju {v} km/jam melintasi jembatan sepanjang {j} m. Waktu sejak ujung depan kereta masuk hingga ujung belakangnya keluar jembatan adalah …",f(t),near(r,t,[F(j,ms) if j%ms==0 else t+5,F(l,ms) if l%ms==0 else t+3],C(r,1,2,5),f),f"{v} km/jam = {ms} m/detik. Jarak tempuh = {l} + {j} = {l+j} m. Waktu = {l+j} ÷ {ms} = {num(t)} detik.")
CERITA=[v for k,v in list(globals().items()) if k.startswith("c_")]
if __name__=="__main__":
    r=random.Random(1)
    for n,G in [("H",HITUNG),("D",DERET),("K",KOMP),("C",CERITA)]:
        print(n,len(G))
        for g in G:
            for _ in range(3000):
                try: x=g(r); break
                except Retry: pass
            else: print("GAGAL",g.__name__); continue
            print(g.__name__,"|",x['q'],x.get('pq',''),"|",x['ans'],"|",x['wrong'],"|",x['ex'])
