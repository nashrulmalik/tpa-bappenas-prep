"""Rakit 10 paket × 250 soal menjadi data/*.json. Jalankan: python3 tools/build.py"""
import json, os, random, collections
from util import *
import kuant, logika, ruang
D=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(D,"content"); OUT=os.path.join(D,"..","data")
rd=lambda f:[l.rstrip("\n").split("|") for l in open(os.path.join(C,f)) if l.strip()]
R=random.Random(20261229)
def shuf(x): x=list(x); R.shuffle(x); return x
def cap(s): return s[0].upper()+s[1:]
SEEN=set()
def sig(q): return json.dumps([q.get("ctx",""),q["q"],q.get("pq"),q.get("svg"),q["ans"] if q["q"].count("…")<2 and not q.get("osvg") and not q["q"].startswith("Pernyataan") else [q["ans"],sorted(q["wrong"])]],ensure_ascii=False)
def gen(fn,*a):
    for _ in range(20000):
        try: q=fn(R,*a)
        except Retry: continue
        s=sig(q)
        if s in SEEN: continue
        SEEN.add(s); return q
    raise SystemExit("gagal membuat "+getattr(fn,"__name__","?"))
banks={}
# kosakata 13 + 6 + 6
arti=[Q(f"Arti kata “{w[0]}” adalah …",w[1],w[2:6],f"“{cap(w[0])}” berarti {w[1]}. Contoh: {w[6]}") for w in rd("kosakata_arti.txt")]
kal=[Q("Lengkapi kalimat berikut.\n"+w[0],w[1],w[2:6],w[6]) for w in rd("kosakata_kalimat.txt")]
beda=[Q("Manakah kata yang TIDAK sekelompok dengan yang lain?",w[4],w[:4],w[5]+".") for w in rd("kosakata_beda.txt")]
sin=[Q(f"{w[0].upper()} memiliki makna yang paling dekat dengan …",w[1],w[2:6],f"Padanan “{w[0]}” adalah “{w[1]}”.") for w in rd("sinonim.txt")]
ant=[Q(f"Lawan kata {w[0].upper()} adalah …",w[1],w[2:6],f"“{cap(w[0])}” berlawanan makna dengan “{w[1]}”. Hati-hati, pilihan seperti “{w[2]}” justru searah atau tidak berlawanan.") for w in rd("antonim.txt")]
def deal(pools):
    ps=[shuf(p)[:10*n] for p,n in pools]
    for p,(_,n) in zip(ps,pools): assert len(p)==10*n,(len(p),n)
    return [[q for p,(_,n) in zip(ps,pools) for q in p[k*n:k*n+n]] for k in range(10)]
banks["kosakata"]=deal([(arti,13),(kal,6),(beda,6)])
banks["padanan"]=deal([(sin,13),(ant,12)])
# analogi
GRP=["alat fungsi alat_ukur satuan","hasil_profesi hasil_hewan tokoh bahan","bagian anggota jenis kelompok_istilah","sebab perubahan urutan intensitas lawan_kerja","hewan_gerak hewan_suara hewan_napas hasil_hewan","ibu_kota provinsi","studi takut","ruang_simpan pelindung lawan_kerja fungsi bagian","pelanggan arah_ruang tempat_kerja anggota alat","urutan sebab hasil_profesi","jenis sinonim","perubahan bahan urutan","intensitas sinonim","alat hasil_profesi tempat_kerja studi"]
GRP=[set(g.split()) for g in GRP]
rel={}
for t,f,e,p in rd("analogi.txt"): rel[t]=(f if t not in("lawan_kerja","ruang_simpan","hewan_napas") else "N",e,[tuple(x.split(":")) for x in p.split(",")])
clash=lambda a,b:a==b or any(a in g and b in g for g in GRP)
fp=lambda p:f"{p[0]} : {p[1]}"
def analogi():
    combos=[]
    for t,(f,e,ps) in rel.items():
        for rnd in range(2):
            s=shuf(ps); combos+=[(t,s[i],s[i+1]) for i in range(0,len(s)-1,2)]
    uniq={}
    for t,a,b in combos: uniq.setdefault(frozenset((a,b)),(t,a,b))
    byrel=collections.defaultdict(list)
    for v in uniq.values(): byrel[v[0]].append(v)
    out=[]
    order=shuf(byrel)
    while len(out)<250:
        for t in order:
            if byrel[t] and len(out)<250: out.append(byrel[t].pop())
    res=[]
    for i,(t,a,b) in enumerate(out):
        f,e,ps=rel[t]; ex=lambda p:e.format(a=p[0],b=p[1])
        bs=sorted({p[1] for p in ps}-{a[1],b[1]})
        if f=="F" and len(bs)>=4 and i%5<2:
            q=Q(f"{a[0].upper()} : {a[1].upper()} = {b[0].upper()} : …",b[1],R.sample(bs,4),f"{cap(ex(a))}; demikian pula {ex(b)}.")
        else:
            oth=[x for x in rel if not clash(t,x)]; k=0 if f=="S" else 2 if len(ps)>4 else 1
            rv=[(p[1],p[0]) for p in R.sample([p for p in ps if p not in(a,b)],k)] if t!="nada" else [("5","10"),("7","42")]
            lure={"sinonim":["antonim"]*2,"antonim":["sinonim"]*2}.get(t,[])
            w=[R.choice(rel[x][2]) for x in R.sample([x for x in oth if x not in lure],4-len(rv)-len(lure[:1]))]+[fpx for fpx in R.sample(rel[lure[0]][2],1)]+rv if lure else [R.choice(rel[x][2]) for x in R.sample(oth,4-len(rv))]+rv
            q=Q(f"{a[0].upper()} : {a[1].upper()} = …",fp(b),map(fp,w),f"{cap(ex(a))}; demikian pula {ex(b)}."+(" Perhatikan urutannya: pasangan yang dibalik tidak setara." if k else ""))
        res.append((t,q))
    return [q for t,q in sorted(res,key=lambda x:x[0])]
A=analogi(); banks["analogi"]=[shuf(A[k::10]) for k in range(10)]
# pemahaman
P=[]; 
for l in open(os.path.join(C,"bacaan1.txt")).read().splitlines()+open(os.path.join(C,"bacaan2.txt")).read().splitlines()+open(os.path.join(C,"bacaan3.txt")).read().splitlines():
    if l.startswith("# "): ctx=l[2:]; P.append([])
    else: w=l.split("|"); P[-1].append(Q(w[0],w[1],w[2:6],w[6],ctx=ctx))
banks["pemahaman"]=[P[k]+P[k+10]+P[k+20] for k in range(10)]
# kuantitatif
for name,G in (("hitung",kuant.HITUNG),("deret",kuant.DERET),("komparasi",kuant.KOMP),("cerita",kuant.CERITA),("formal",logika.FORMAL),("ruang",ruang.RUANG)):
    assert len(G)==(15 if name in("cerita","formal","ruang") else 25)
    banks[name]=[[gen(g) for g in (G if name=="ruang" else shuf(G))] for _ in range(10)]
# analitis
banks["analitis"]=[]
for k in range(10):
    s=[]
    for g in logika.ANALITIS:
        for _ in range(200):
            try: ctx,qs=g(R,k); break
            except Retry: pass
        for q in qs: q["ctx"]=ctx; s.append(q)
    banks["analitis"].append(s)
# logis: 10 argumen + 15 terhitung
SO=["Pernyataan (1) adalah sebab dan (2) adalah akibatnya","Pernyataan (2) adalah sebab dan (1) adalah akibatnya","Keduanya adalah sebab yang tidak saling berhubungan","Keduanya adalah akibat dari sebab yang tidak saling berhubungan","Keduanya adalah akibat dari satu sebab yang sama"]
seb=[Q(f"(1) {w[1]}\n(2) {w[2]}\nHubungan kedua pernyataan itu adalah …",SO["ABCDE".index(w[0])],[o for o in SO if o!=SO["ABCDE".index(w[0])]],w[3],fixed=SO) for w in rd("sebab.txt")]
T={"S":"Simpulan yang paling tepat adalah …","W":"Pernyataan yang paling MELEMAHKAN argumen itu adalah …","K":"Pernyataan yang paling MENDUKUNG hal itu adalah …","A":"Asumsi yang mendasari pernyataan itu adalah …"}
arg=[Q(w[1]+"\n"+T[w[0]],w[2],w[3:7],w[7]) for w in rd("argumen.txt")]
argk=sorted(shuf(arg),key=lambda q:q["q"].rsplit("\n")[-1]); seb=shuf(seb)
banks["logis"]=[shuf(argk[k::10]+seb[k::10]+[gen(g) for g in logika.LOGIS]) for k in range(10)]
# ── keluaran ──
NEED=dict(kosakata=25,padanan=25,analogi=25,pemahaman=15,hitung=25,deret=25,komparasi=25,cerita=15,formal=15,analitis=15,ruang=15,logis=25)
os.makedirs(OUT,exist_ok=True); total=0; allsig=collections.Counter(); posn=collections.Counter()
for g,n in NEED.items():
    pk=[]
    for k in range(10):
        qs=banks[g][k]; assert len(qs)==n,(g,k,len(qs)); o=[]
        for q in qs:
            allsig[json.dumps([q.get("ctx"),q["q"],q.get("pq"),q.get("svg"),sorted([q["ans"],*q["wrong"]])],ensure_ascii=False)]+=1
            opts=q.get("fixed") or shuf([q["ans"],*q["wrong"]])
            norm=[str(x).strip().lower() for x in opts]
            assert len(set(norm))==len(norm)==(4 if g=="komparasi" else 5),(g,q)
            assert q["ans"] in opts and q["ex"]
            e={"q":q["q"],"o":opts if q.get("osvg") else [cap(x) if g not in("analogi",) else x for x in opts],"a":opts.index(q["ans"]),"e":q["ex"]}
            for f in ("ctx","pq","svg","osvg","grid"):
                if q.get(f): e[f]=q[f]
            posn[g,e["a"]]+=1; o.append(e); total+=1
        pk.append(o)
    json.dump(pk,open(os.path.join(OUT,g+".json"),"w"),ensure_ascii=False,separators=(",",":"))
dup=[k for k,v in allsig.items() if v>1]
print("total",total,"unik",len(allsig)); [print("DUP",d[:200]) for d in dup]
for g in NEED: print(g,[posn[g,i] for i in range(5)])
assert total==2500 and not dup
