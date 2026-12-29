"""Logika formal, penalaran analitis, dan soal logis yang dapat dihitung."""
import itertools
from util import *

# (p, q, bukan p, bukan q) — kalimat tunggal
COND=[x.split("|") for x in """hujan turun semalam|halaman rumah basah pagi ini|hujan tidak turun semalam|halaman rumah tidak basah pagi ini
Rudi lulus ujian|Rudi mendapat sepeda|Rudi tidak lulus ujian|Rudi tidak mendapat sepeda
listrik padam|mesin pabrik berhenti|listrik tidak padam|mesin pabrik tidak berhenti
harga pupuk naik|harga beras naik|harga pupuk tidak naik|harga beras tidak naik
Sari rajin berlatih|Sari terpilih mewakili sekolah|Sari tidak rajin berlatih|Sari tidak terpilih mewakili sekolah
jalan utama ditutup|bus berangkat terlambat|jalan utama tidak ditutup|bus tidak berangkat terlambat
anggaran disetujui|jembatan dibangun|anggaran tidak disetujui|jembatan tidak dibangun
air sungai meluap|sawah terendam|air sungai tidak meluap|sawah tidak terendam
toko memberi diskon|pengunjung toko bertambah|toko tidak memberi diskon|pengunjung toko tidak bertambah
dokter datang tepat waktu|pasien segera dilayani|dokter tidak datang tepat waktu|pasien tidak segera dilayani
Bayu begadang|Bayu mengantuk di kelas|Bayu tidak begadang|Bayu tidak mengantuk di kelas
suhu ruangan turun|pendingin mati otomatis|suhu ruangan tidak turun|pendingin tidak mati otomatis
rapat dibatalkan|peserta diberi tahu|rapat tidak dibatalkan|peserta tidak diberi tahu
kapal tiba di pelabuhan|barang dibongkar|kapal tidak tiba di pelabuhan|barang tidak dibongkar
gempa kuat terjadi|sirene berbunyi|gempa kuat tidak terjadi|sirene tidak berbunyi
Lina mengirim lamaran|Lina dipanggil wawancara|Lina tidak mengirim lamaran|Lina tidak dipanggil wawancara
panen berhasil|petani mengadakan syukuran|panen tidak berhasil|petani tidak mengadakan syukuran
baterai habis|telepon mati|baterai tidak habis|telepon tidak mati
tamu datang|Ibu menyeduh teh|tamu tidak datang|Ibu tidak menyeduh teh
kabut tebal turun|penerbangan ditunda|kabut tebal tidak turun|penerbangan tidak ditunda
museum direnovasi|pameran dipindahkan|museum tidak direnovasi|pameran tidak dipindahkan
Tono memenangkan undian|Tono membeli rumah|Tono tidak memenangkan undian|Tono tidak membeli rumah
pompa rusak|kolam mengering|pompa tidak rusak|kolam tidak mengering
jumlah penonton bertambah|panitia menambah kursi|jumlah penonton tidak bertambah|panitia tidak menambah kursi
Dewi naik jabatan|gaji Dewi bertambah|Dewi tidak naik jabatan|gaji Dewi tidak bertambah
bahan baku langka|produksi berkurang|bahan baku tidak langka|produksi tidak berkurang
alarm berbunyi|satpam memeriksa gedung|alarm tidak berbunyi|satpam tidak memeriksa gedung
guru sakit|kelas belajar mandiri|guru tidak sakit|kelas tidak belajar mandiri
nilai rupiah melemah|barang impor menjadi mahal|nilai rupiah tidak melemah|barang impor tidak menjadi mahal
taman dirawat|bunga bermekaran|taman tidak dirawat|bunga tidak bermekaran""".split("\n")]
# rantai p→q→r: (p,q,r) beserta ingkarannya
CHAIN=[x.split("|") for x in """musim kemarau panjang|debit waduk menurun|pasokan listrik berkurang|musim kemarau tidak panjang|debit waduk tidak menurun|pasokan listrik tidak berkurang
Andi berolahraga teratur|badan Andi bugar|Andi bekerja dengan semangat|Andi tidak berolahraga teratur|badan Andi tidak bugar|Andi tidak bekerja dengan semangat
harga minyak naik|ongkos kirim naik|harga barang naik|harga minyak tidak naik|ongkos kirim tidak naik|harga barang tidak naik
hutan ditebang|tanah longsor|jalan desa terputus|hutan tidak ditebang|tanah tidak longsor|jalan desa tidak terputus
Maya menabung|Maya mempunyai modal|Maya membuka toko|Maya tidak menabung|Maya tidak mempunyai modal|Maya tidak membuka toko
penyakit menyebar|sekolah diliburkan|kantin sekolah tutup|penyakit tidak menyebar|sekolah tidak diliburkan|kantin sekolah tidak tutup
investor masuk|pabrik dibangun|lapangan kerja bertambah|investor tidak masuk|pabrik tidak dibangun|lapangan kerja tidak bertambah
hujan deras turun|jalan tergenang|lalu lintas macet|hujan deras tidak turun|jalan tidak tergenang|lalu lintas tidak macet
Gita menguasai bahasa Inggris|Gita diterima bekerja|Gita pindah ke Surabaya|Gita tidak menguasai bahasa Inggris|Gita tidak diterima bekerja|Gita tidak pindah ke Surabaya
server rusak|situs tidak dapat dibuka|pelanggan mengeluh|server tidak rusak|situs dapat dibuka|pelanggan tidak mengeluh
tim menang|tim lolos ke final|pelatih mendapat bonus|tim tidak menang|tim tidak lolos ke final|pelatih tidak mendapat bonus
pajak diturunkan|harga mobil turun|penjualan mobil naik|pajak tidak diturunkan|harga mobil tidak turun|penjualan mobil tidak naik
angin bertiup kencang|gelombang laut tinggi|nelayan tidak melaut|angin tidak bertiup kencang|gelombang laut tidak tinggi|nelayan melaut
naskah selesai|buku dicetak|peluncuran buku digelar|naskah tidak selesai|buku tidak dicetak|peluncuran buku tidak digelar
populasi tikus naik|panen rusak|persediaan beras menipis|populasi tikus tidak naik|panen tidak rusak|persediaan beras tidak menipis
Hadi terpilih|Hadi memimpin rapat|rapat berjalan cepat|Hadi tidak terpilih|Hadi tidak memimpin rapat|rapat tidak berjalan cepat
kereta terlambat|Nanda tertinggal pesawat|Nanda menginap di bandara|kereta tidak terlambat|Nanda tidak tertinggal pesawat|Nanda tidak menginap di bandara
kebun disiram|tanaman tumbuh|kebun panen sayur|kebun tidak disiram|tanaman tidak tumbuh|kebun tidak panen sayur
izin terbit|proyek dimulai|pekerja direkrut|izin tidak terbit|proyek tidak dimulai|pekerja tidak direkrut
film itu laris|sutradaranya terkenal|film lanjutannya dibuat|film itu tidak laris|sutradaranya tidak terkenal|film lanjutannya tidak dibuat""".split("\n")]
# istilah kategoris: subjek, predikat 1 (golongan), predikat 2 (sifat)
CAT=[x.split("|") for x in """penari|seniman|orang yang peka terhadap irama
anggota paduan suara|siswa kelas XI|orang yang dapat membaca not
pedagang di Pasar Lama|warga Desa Asri|pemilik kartu koperasi
peserta seminar|dosen|penulis jurnal
karyawan bagian gudang|pekerja shift malam|penerima tunjangan makan
atlet panahan|orang yang sabar|orang yang berlatih setiap hari
relawan bencana|orang yang terlatih P3K|pemegang sertifikat medis
penghuni asrama|mahasiswa rantau|penerima beasiswa
anggota klub fotografi|pemilik kamera|orang yang gemar bepergian
pengurus OSIS|siswa berprestasi|anggota perpustakaan
nelayan di Teluk Biru|pemilik perahu|anggota kelompok tani dan nelayan
pemain teater|orang yang percaya diri|orang yang pandai berpidato
petani organik|pengguna kompos|anggota Koperasi Tani Makmur
pengemudi bus|pemegang SIM khusus|orang yang lulus tes kesehatan
pustakawan|pembaca buku|orang yang teliti
insinyur di proyek itu|lulusan teknik|pengguna helm proyek
perenang nasional|orang yang bernapas panjang|orang yang tidak merokok
pegawai loket|petugas berseragam|orang yang datang sebelum pukul tujuh
pemandu wisata|orang yang ramah|penutur dua bahasa
peternak lebah|pecinta alam|penanam bunga
kolektor prangko|orang yang tekun|penggemar sejarah
ahli gizi|tenaga kesehatan|orang yang menghindari minuman manis
pembuat keramik|perajin|peserta pameran
pesepeda komunitas itu|pekerja kantoran|orang yang bangun pagi
juri lomba|orang yang adil|mantan juara
montir di bengkel itu|lulusan SMK|orang yang memahami mesin
penerjemah|orang yang menguasai dua bahasa|penggemar sastra
pemain catur|pemikir strategis|orang yang tenang
pendaki gunung|orang yang berbadan bugar|pembawa peta
penjahit di sanggar itu|orang yang terampil|pemilik mesin jahit""".split("\n")]
TDK="Tidak dapat ditarik kesimpulan yang pasti"
cap=lambda s:s[0].upper()+s[1:]
def prem(*p): return "\n".join(f"{i+1}. {cap(x)}." for i,x in enumerate(p))+"\nKesimpulan yang tepat adalah …"

def l_ponens(r):
    p,q,np,nq=r.choice(COND); a,b,_,_=r.choice(COND)
    if a==p: raise Retry
    m=r.random()<.5
    st=f"jika {p}, maka {q}" if m else f"{q} apabila {p}"
    return Q(prem(st,p),cap(q),[cap(nq),cap(np),f"Mungkin {q}, mungkin juga tidak",TDK],f"Modus ponens: dari “jika p maka q” dan p, dapat disimpulkan q. Karena {p}, maka {q}.")
def l_tollens(r):
    p,q,np,nq=r.choice(COND)
    return Q(prem(f"jika {p}, maka {q}",nq),cap(np),[cap(p),cap(q),f"{cap(np)} tetapi {q}",TDK],f"Modus tollens: dari “jika p maka q” dan bukan q, dapat disimpulkan bukan p, yaitu {np}.")
def l_hipotetik(r):
    p,q,s,np,nq,ns=r.choice(CHAIN)
    return Q(prem(f"jika {p}, maka {q}",f"jika {q}, maka {s}"),f"Jika {p}, maka {s}",[f"Jika {s}, maka {p}",f"Jika {np}, maka {ns}",f"Jika {p}, maka {ns}",f"Jika {q}, maka {p}"],"Silogisme hipotetik: p → q dan q → r menghasilkan p → r.")
def l_kontraposisi(r):
    p,q,np,nq=r.choice(COND)
    return Q(f"Pernyataan yang setara dengan “Jika {p}, maka {q}” adalah …",f"Jika {nq}, maka {np}",[f"Jika {q}, maka {p}",f"Jika {np}, maka {nq}",f"Jika {nq}, maka {p}",f"{cap(p)} dan {nq}"],"p → q setara dengan kontraposisinya, yaitu bukan q → bukan p. Konvers dan inversnya tidak setara.")
def l_ingkar_implikasi(r):
    p,q,np,nq=r.choice(COND)
    return Q(f"Ingkaran dari pernyataan “Jika {p}, maka {q}” adalah …",f"{cap(p)}, tetapi {nq}",[f"Jika {np}, maka {nq}",f"Jika {p}, maka {nq}",f"{cap(np)} dan {nq}",f"Jika {nq}, maka {np}"],"Implikasi p → q hanya salah ketika p benar dan q salah. Jadi ingkarannya adalah “p dan bukan q”.")
def l_ingkar_kuantor(r):
    a,b,c=r.choice(CAT); m=r.randrange(3)
    if m==0: return Q(f"Ingkaran dari “Semua {a} adalah {b}” adalah …",f"Ada {a} yang bukan {b}",[f"Semua {a} bukan {b}",f"Tidak ada {a} yang merupakan {b}",f"Semua {b} adalah {a}",f"Ada {b} yang bukan {a}"],"Ingkaran “semua A adalah B” cukup dengan adanya satu A yang bukan B.")
    if m==1: return Q(f"Ingkaran dari “Ada {a} yang merupakan {c}” adalah …",f"Tidak ada {a} yang merupakan {c}",[f"Ada {a} yang bukan {c}",f"Semua {a} adalah {c}",f"Ada {c} yang bukan {a}",f"Sebagian {a} bukan {c}"],"Ingkaran “ada A yang B” adalah “tidak ada A yang B”.")
    return Q(f"Ingkaran dari “Tidak ada {a} yang merupakan {c}” adalah …",f"Ada {a} yang merupakan {c}",[f"Semua {a} adalah {c}",f"Ada {a} yang bukan {c}",f"Semua {a} bukan {c}",f"Semua {c} adalah {a}"],"Pernyataan “tidak ada” digugurkan oleh sedikitnya satu contoh.")
def l_ingkar_dan(r):
    p,_,np,_=r.choice(COND); q,_,nq,_=r.choice(COND)
    if p==q: raise Retry
    if r.random()<.5: return Q(f"Ingkaran dari “{cap(p)} dan {q}” adalah …",f"{cap(np)} atau {nq}",[f"{cap(np)} dan {nq}",f"{cap(p)} atau {q}",f"{cap(p)} dan {nq}",f"Jika {p}, maka {q}"],"Hukum De Morgan: ingkaran (p dan q) adalah (bukan p atau bukan q).")
    return Q(f"Ingkaran dari “{cap(p)} atau {q}” adalah …",f"{cap(np)} dan {nq}",[f"{cap(np)} atau {nq}",f"{cap(p)} dan {q}",f"{cap(np)} atau {q}",f"Jika {np}, maka {q}"],"Hukum De Morgan: ingkaran (p atau q) adalah (bukan p dan bukan q).")
def l_disjungsi(r):
    p,_,np,_=r.choice(COND); q,_,nq,_=r.choice(COND)
    if p==q: raise Retry
    a,b,na=(p,q,np) if r.random()<.5 else (q,p,nq)
    return Q(prem(f"{p} atau {q}",na),cap(b),[cap(nq if b==q else np),cap(a),f"{cap(p)} dan {q}",TDK],f"Silogisme disjungtif: jika salah satu dari dua pilihan tidak terjadi, pilihan yang lain pasti terjadi, yaitu {b}.")
def l_semua_semua(r):
    a,b,c=r.choice(CAT); n=r.choice(NAMES)
    if r.random()<.5: return Q(prem(f"semua {a} adalah {b}",f"semua {b} adalah {c}"),f"Semua {a} adalah {c}",[f"Semua {c} adalah {a}",f"Semua {b} adalah {a}",f"Sebagian {a} bukan {c}",TDK],f"Himpunan {a} termuat dalam {b}, dan {b} termuat dalam {c}.")
    return Q(prem(f"semua {a} adalah {b}",f"tidak ada {b} yang merupakan {c}",f"{n} adalah {c}"),f"{n} bukan {a}",[f"{n} adalah {a}",f"{n} adalah {b}",f"Sebagian {a} adalah {c}",TDK],f"{n} adalah {c}, jadi bukan {b}. Karena semua {a} adalah {b}, {n} juga bukan {a}.")
def l_semua_sebagian(r):
    a,b,c=r.choice(CAT)
    return Q(prem(f"semua {a} adalah {b}",f"sebagian {a} adalah {c}"),f"Sebagian {b} adalah {c}",[f"Semua {b} adalah {c}",f"Semua {c} adalah {b}",f"Tidak ada {b} yang merupakan {c}",f"Semua {b} adalah {a}"],f"{cap(a)} yang juga {c} pasti merupakan {b}, jadi ada {b} yang merupakan {c}.")
def l_tidak_ada(r):
    a,b,c=r.choice(CAT)
    return Q(prem(f"tidak ada {a} yang merupakan {c}",f"sebagian {b} adalah {a}"),f"Sebagian {b} bukan {c}",[f"Semua {b} bukan {c}",f"Sebagian {b} adalah {c}",f"Semua {c} adalah {b}",f"Tidak ada {c} yang merupakan {b}"],f"{cap(b)} yang juga {a} pasti bukan {c}. Tentang {b} yang lain tidak ada kepastian.")
def l_sesat(r):
    p,q,np,nq=r.choice(COND)
    if r.random()<.5: return Q(prem(f"jika {p}, maka {q}",q),TDK,[cap(p),cap(np),cap(nq),f"{cap(p)} dan {q}"],f"Membenarkan akibat adalah sesat pikir. Fakta bahwa {q} bisa memiliki sebab lain.")
    return Q(prem(f"jika {p}, maka {q}",np),TDK,[cap(nq),cap(q),cap(p),f"{cap(np)} dan {nq}"],f"Mengingkari sebab adalah sesat pikir. Meskipun {np}, akibatnya tetap mungkin terjadi karena hal lain.")
def l_sebagian(r):
    a,b,c=r.choice(CAT)
    return Q(prem(f"sebagian {a} adalah {b}",f"sebagian {b} adalah {c}"),TDK,[f"Sebagian {a} adalah {c}",f"Semua {a} adalah {c}",f"Tidak ada {a} yang merupakan {c}",f"Semua {b} adalah {a}"],f"Dua premis “sebagian” tidak menghasilkan simpulan pasti: {b} yang merupakan {a} dapat berbeda dari {b} yang merupakan {c}.")
def l_hanya_jika(r):
    p,q,np,nq=r.choice(COND)
    return Q(f"“{cap(q)} hanya jika {p}.” Pernyataan yang pasti benar berdasarkan kalimat itu adalah …",f"Jika {q}, maka {p}",[f"Jika {p}, maka {q}",f"Jika {nq}, maka {np}",f"{cap(p)} dan {q}",f"Jika {np}, maka {q}"],"“A hanya jika B” berarti B syarat perlu bagi A, yaitu A → B.")
def l_rantai_tollens(r):
    p,q,s,np,nq,ns=r.choice(CHAIN)
    return Q(prem(f"jika {p}, maka {q}",f"jika {q}, maka {s}",ns),cap(np),[cap(p),cap(q),f"{cap(nq)}, tetapi {p}",TDK],f"{cap(ns)}, jadi {nq}; karena itu {np} (modus tollens dua kali).")
FORMAL=[v for k,v in list(globals().items()) if k.startswith("l_")]

# ───────────── Penalaran analitis: teka-teki syarat, diselesaikan dengan penelusuran lengkap ─────────────
URUT=[ # latar, sebutan posisi (format), ciri, kata sebelum/sesudah
 ("Enam orang—{0}—duduk berjajar pada enam kursi yang dinomori 1 sampai 6 dari kiri ke kanan.","kursi {}","duduk di","di sebelah kiri","bersebelahan dengan"),
 ("Enam pembicara—{0}—tampil bergantian dalam sebuah seminar dengan urutan 1 sampai 6.","urutan {}","tampil pada","sebelum","tepat berurutan dengan"),
 ("Enam keluarga—{0}—menempati rumah susun berlantai 6, satu keluarga di setiap lantai. Lantai 1 paling bawah.","lantai {}","tinggal di","di bawah","tinggal di lantai yang berbatasan dengan"),
 ("Enam mobil milik {0} diparkir berjajar pada petak 1 sampai 6 dari kiri ke kanan.","petak {}","berada di","di sebelah kiri","bersebelahan dengan"),
 ("Enam pasien—{0}—diperiksa dokter satu per satu dengan nomor antrean 1 sampai 6.","nomor {}","mendapat","sebelum","tepat berurutan dengan"),
 ("Enam pelari—{0}—mencapai garis akhir pada waktu yang berbeda, sehingga ada peringkat 1 sampai 6.","peringkat {}","meraih","lebih dahulu daripada","berselisih satu peringkat dengan"),
 ("Enam pegawai—{0}—mendapat giliran piket dari Senin (hari ke-1) sampai Sabtu (hari ke-6), satu orang sehari.","hari ke-{}","bertugas pada","lebih awal daripada","bertugas pada hari yang berdampingan dengan"),
 ("Enam lukisan karya {0} digantung berjajar pada posisi 1 sampai 6 dari kiri ke kanan.","posisi {}","berada di","di sebelah kiri","bersebelahan dengan"),
 ("Enam paket untuk {0} diantar kurir satu per satu, dari pengantaran ke-1 sampai ke-6.","pengantaran ke-{}","menerima","lebih awal daripada","berurutan langsung dengan"),
 ("Enam petani—{0}—mendapat giliran air dari giliran ke-1 sampai ke-6.","giliran ke-{}","mendapat","sebelum","tepat berurutan dengan"),
]
def mc(r, sols, stm, given, n_expl, intro, cond_ok=True):
    """Susun soal dari himpunan penyelesaian. stm: daftar (teks, fungsi)."""
    val={t:[f(s) for s in sols] for t,f in stm}
    must=[t for t in val if all(val[t]) and t not in given]; never=[t for t in val if not any(val[t])]
    some=[t for t in val if any(val[t]) and not all(val[t])]
    return val,must,never,some
def skenario_urut(r,k):
    lat,pos,verb,bef,adj=URUT[k]; N=sorted(r.sample([n for n in NAMES],6)); P=list(itertools.permutations(range(6)))  # s[i]=posisi orang i
    P=[tuple(x+1 for x in p) for p in P]
    def at(i,p): return (f"{N[i]} {verb} {pos.format(p)}",lambda s:s[i]==p)
    def notat(i,p): return (f"{N[i]} tidak {verb} {pos.format(p)}",lambda s:s[i]!=p)
    def before(i,j): return (f"{N[i]} {bef+' ' if bef.startswith('di') or bef.startswith('lebih') else ''}{'' if bef.startswith('di') or bef.startswith('lebih') else bef+' '}{N[j]}",lambda s:s[i]<s[j])
    def nx(i,j): return (f"{N[i]} {adj} {N[j]}",lambda s:abs(s[i]-s[j])==1)
    def nnx(i,j): return (f"{N[i]} tidak {adj} {N[j]}",lambda s:abs(s[i]-s[j])!=1)
    for _ in range(4000):
        i=r.sample(range(6),6)
        cs=[at(i[0],r.randint(1,6)),before(i[1],i[2]),nx(i[2],i[3]),r.choice([nnx(i[4],i[0]),notat(i[4],r.randint(1,6)),before(i[4],i[3])]),r.choice([before(i[5],i[1]),notat(i[5],r.choice([1,6])),nnx(i[5],i[2])])]
        sols=[p for p in P if all(f(p) for _,f in cs)]
        if not 3<=len(sols)<=6: continue
        if any(len([p for p in P if all(f(p) for j,(_,f) in enumerate(cs) if j!=m)])==len(sols) for m in range(5)): continue
        ats=[at(a,p) for a in range(6) for p in range(1,7)]; oth=[before(a,b) for a in range(6) for b in range(6) if a!=b]+[nx(a,b) for a in range(6) for b in range(a+1,6)]
        order=lambda s:", ".join(N[s.index(p)] for p in range(1,7))
        q=soal5(r,sols,P,cs,ats,oth,order,f"Urutan 1–6 yang mungkin")
        if q: 
            intro=lat.format(", ".join(N[:-1])+", dan "+N[-1])
            return intro+" Ketentuannya:\n"+"\n".join(f"• {t}." for t,_ in cs),q
    raise Retry
def soal5(r,sols,P,cs,ats,oth,show,label):
    given={t for t,_ in cs}; allst=ats+oth
    val={t:[f(s) for s in sols] for t,f in allst}
    F1=dict(allst)
    must=[t for t in val if all(val[t]) and t not in given]; never=[t for t in val if not any(val[t])]
    some=[t for t in val if any(val[t]) and not all(val[t])]
    atn={t for t,_ in ats}
    # hindari pernyataan mustahil yang sepele (posisi yang sudah ditentukan syarat)
    ex0=f"{label}: "+"; ".join(show(s) for s in sols)+"."
    bad=[p for p in P if p not in set(sols) and sum(not f(p) for _,f in cs)==1]
    if len(bad)<4: return None
    fixed={t for t in must if t in atn}
    m2=[t for t in must if t not in atn] or list(must)
    nv=[t for t in never if t in atn]
    if not m2 or not nv or len(some)<8: return None
    qs=[]
    c=r.choice(sols); w=r.sample(bad,4)
    qs.append(Q("Susunan berikut yang memenuhi semua ketentuan adalah …",show(c),map(show,w),ex0+" Setiap pilihan lain melanggar salah satu ketentuan."))
    t=r.choice(m2); qs.append(Q("Pernyataan yang PASTI benar adalah …",t,r.sample(some,4),ex0+f" Hanya “{t}” yang berlaku pada semua susunan."))
    t=r.choice(nv); sa=[x for x in some if x in atn]
    qs.append(Q("Pernyataan yang TIDAK MUNGKIN benar adalah …",t,r.sample(sa if len(sa)>=4 else some,4),ex0+f" “{t}” tidak muncul pada satu pun susunan."))
    cand=[]
    for cnd in some:
        sub=[s for s in sols if F1[cnd](s)]
        if len(sub)==len(sols): continue
        v={x:[f(s) for s in sub] for x,f in allst}
        mm=[x for x in some if x!=cnd and all(v[x]) and not all(F1[x](p) for p in P if F1[cnd](p))]; ww=[x for x in some if x!=cnd and not all(v[x])]
        if cnd in atn: nm=cnd.split()[0]; mm=[x for x in mm if x.split()[0]!=nm]
        if mm and len(ww)>=4: cand.append((cnd,sub,mm,ww))
    if not cand: return None
    cnd,sub,mm,ww=r.choice(cand); t=r.choice(mm)
    qs.append(Q(f"Jika {cnd.replace('Orang yang','orang yang').replace('Sedikitnya','sedikitnya')}, pernyataan yang pasti benar adalah …",t,r.sample(ww,4),f"Dengan syarat tambahan itu, yang tersisa: "+"; ".join(show(s) for s in sub)+f". Pada semuanya berlaku “{t}”."))
    n=len(sols); qs.append(Q("Banyaknya susunan berbeda yang memenuhi semua ketentuan adalah …",str(n),[str(x) for x in r.sample([x for x in range(1,9) if x!=n],4)],ex0+f" Jadi ada {n} susunan."))
    return qs
PILIH=[("Dari tujuh pegawai—{0}—akan dipilih empat orang untuk mengikuti pelatihan.","ikut"),("Sebuah panitia beranggota empat orang akan dibentuk dari tujuh calon: {0}.","terpilih"),("Pelatih harus menurunkan empat dari tujuh pemain: {0}.","diturunkan"),("Kepala sekolah memilih empat dari tujuh siswa—{0}—untuk lomba cerdas cermat.","terpilih"),("Empat dari tujuh relawan—{0}—akan diberangkatkan ke lokasi bencana.","berangkat"),("Seorang sutradara memilih empat dari tujuh pemeran: {0}.","terpilih"),("Tim peneliti beranggota empat orang dibentuk dari tujuh dosen: {0}.","terpilih"),("Empat dari tujuh tamu—{0}—diundang ke jamuan makan malam.","diundang"),("Empat dari tujuh perawat—{0}—dijadwalkan bertugas malam.","bertugas"),("Redaksi memilih empat dari tujuh penulis—{0}—untuk edisi khusus.","terpilih")]
def skenario_pilih(r,k):
    lat,v=PILIH[k]; N=sorted(r.sample(NAMES,7)); P=list(itertools.combinations(range(7),4))
    inn=lambda i:(f"{N[i]} {v}",lambda s:i in s); out=lambda i:(f"{N[i]} tidak {v}",lambda s:i not in s)
    both=lambda i,j:(f"{N[i]} dan {N[j]} sama-sama {v}",lambda s:i in s and j in s)
    imp=lambda i,j:(f"Jika {N[i]} {v}, {N[j]} harus {v}",lambda s:i not in s or j in s)
    nand=lambda i,j:(f"{N[i]} dan {N[j]} tidak boleh sama-sama {v}",lambda s:not(i in s and j in s))
    xor=lambda i,j:(f"Tepat satu di antara {N[i]} dan {N[j]} {v}",lambda s:(i in s)!=(j in s))
    impn=lambda i,j:(f"Jika {N[i]} tidak {v}, {N[j]} {v}",lambda s:i in s or j in s)
    for _ in range(4000):
        i=r.sample(range(7),7)
        cs=[xor(i[0],i[1]),imp(i[2],i[3]),nand(i[3],i[4]),r.choice([impn(i[5],i[0]),imp(i[5],i[1]),nand(i[5],i[2])]),r.choice([imp(i[6],i[4]),nand(i[6],i[0]),impn(i[6],i[2])])]
        sols=[p for p in P if all(f(p) for _,f in cs)]
        if not 3<=len(sols)<=6: continue
        if any(len([p for p in P if all(f(p) for j,(_,f) in enumerate(cs) if j!=m)])==len(sols) for m in range(5)): continue
        ats=[inn(a) for a in range(7)]+[both(a,b) for a in range(7) for b in range(a+1,7)]; oth=[out(a) for a in range(7)]+[(f"Sedikitnya satu di antara {N[a]} dan {N[b]} {v}",(lambda a,b:lambda s:a in s or b in s)(a,b)) for a in range(7) for b in range(a+1,7)]
        # buang pernyataan yang sekadar mengulang ketentuan
        trivial=set()
        for (t,f) in ats+oth:
            for _,g in cs:
                if all(f(p) for p in P if g(p)) or not any(f(p) for p in P if g(p)): trivial.add(t)
        ats=[x for x in ats if x[0] not in trivial]; oth=[x for x in oth if x[0] not in trivial]
        q=soal5(r,sols,P,cs,ats,oth,lambda s:", ".join(N[a] for a in s),"Kelompok yang mungkin")
        if q: 
            for x in q: 
                x['q']=x['q'].replace("Susunan berikut","Kelompok berikut").replace("susunan berbeda","kelompok berbeda"); x['ex']=x['ex'].replace("susunan","kelompok")
            return lat.format(", ".join(N[:-1])+", dan "+N[-1])+" Ketentuannya:\n"+"\n".join(f"• {t}." for t,_ in cs),q
    raise Retry
PASANG=[("Empat sahabat—{0}—masing-masing berprofesi berbeda","profesi",["dokter","guru","petani","pelukis"],"berprofesi sebagai","tinggal di kota yang berbeda",["Bandung","Medan","Solo","Ambon"],"tinggal di"),
("Empat siswa—{0}—masing-masing mengikuti ekstrakurikuler berbeda","",["basket","musik","catur","teater"],"mengikuti ekstrakurikuler","berasal dari kelas yang berbeda",["7A","7B","7C","7D"],"berasal dari kelas"),
("Empat tamu—{0}—masing-masing memesan makanan berbeda","",["soto","rawon","gudeg","pempek"],"memesan","memesan minuman yang berbeda",["teh","kopi","jus","susu"],"minum"),
("Empat wisatawan—{0}—masing-masing mengunjungi pulau berbeda","",["Lombok","Flores","Belitung","Nias"],"mengunjungi Pulau","menggunakan kendaraan yang berbeda",["pesawat","feri","kapal pesiar","perahu motor"],"naik"),
("Empat peneliti—{0}—masing-masing meneliti hewan berbeda","",["orang utan","penyu","rusa","elang"],"meneliti","bekerja pada bulan yang berbeda",["Januari","April","Juli","Oktober"],"bekerja pada bulan"),
("Empat penghuni kos—{0}—masing-masing memiliki hobi berbeda","",["memasak","melukis","berkebun","memotret"],"memiliki hobi","menempati kamar yang berbeda",["Anggrek","Melati","Mawar","Dahlia"],"menempati kamar"),
("Empat mahasiswa—{0}—masing-masing mengambil jurusan berbeda","",["hukum","kimia","sejarah","ekonomi"],"mengambil jurusan","menguasai bahasa asing yang berbeda",["Jepang","Arab","Prancis","Mandarin"],"menguasai bahasa"),
("Empat atlet—{0}—masing-masing menekuni cabang berbeda","",["renang","panahan","atletik","senam"],"menekuni cabang","memakai seragam berwarna berbeda",["merah","biru","hijau","putih"],"berseragam"),
("Empat pedagang—{0}—masing-masing menjual barang berbeda","",["sayur","ikan","kain","buku"],"menjual","membuka kios pada hari pasar yang berbeda",["Senin","Rabu","Jumat","Minggu"],"berjualan pada hari"),
("Empat musisi—{0}—masing-masing memainkan alat berbeda","",["piano","biola","gitar","drum"],"memainkan","menyukai aliran musik yang berbeda",["jazz","keroncong","rok","klasik"],"menyukai aliran")]
def skenario_pasang(r,k):
    lat,_,A,va,lat2,B,vb=PASANG[k]; N=sorted(r.sample(NAMES,4)); P=[(a,b) for a in itertools.permutations(range(4)) for b in itertools.permutations(range(4))]
    a_=lambda i,x:(f"{N[i]} {va} {A[x]}",lambda s:s[0][i]==x); b_=lambda i,x:(f"{N[i]} {vb} {B[x]}",lambda s:s[1][i]==x)
    na=lambda i,x:(f"{N[i]} tidak {va} {A[x]}",lambda s:s[0][i]!=x); nb=lambda i,x:(f"{N[i]} tidak {vb} {B[x]}",lambda s:s[1][i]!=x)
    ab=lambda x,y:(f"Orang yang {va} {A[x]} juga {vb} {B[y]}",lambda s:s[1][s[0].index(x)]==y); nab=lambda x,y:(f"Orang yang {va} {A[x]} tidak {vb} {B[y]}",lambda s:s[1][s[0].index(x)]!=y)
    R=lambda:r.randrange(4)
    for _ in range(6000):
        cs=[r.choice([a_,b_])(R(),R()),ab(R(),R()),na(R(),R()),nb(R(),R()),r.choice([nab,nab,na,nb])(R(),R()),r.choice([na,nb])(R(),R())]
        if len({t for t,_ in cs})<6: continue
        sols=[p for p in P if all(f(p) for _,f in cs)]
        if not 3<=len(sols)<=5: continue
        if any(len([p for p in P if all(f(p) for j,(_,f) in enumerate(cs) if j!=m)])==len(sols) for m in range(6)): continue
        ats=[f(i,x) for f in (a_,b_) for i in range(4) for x in range(4)]; oth=[ab(x,y) for x in range(4) for y in range(4)]
        trivial={t for t,f in ats+oth for _,g in cs if not any(f(p) for p in P if g(p))}
        ats=[x for x in ats if x[0] not in trivial]; oth=[x for x in oth if x[0] not in trivial]
        q=soal5(r,sols,P,cs,ats,oth,lambda s:", ".join(f"{N[i]} ({A[s[0][i]]}–{B[s[1][i]]})" for i in range(4)),"Pasangan yang mungkin")
        if q: 
            for x in q: x['q']=x['q'].replace("Susunan berikut","Pemasangan berikut").replace("susunan berbeda","pemasangan berbeda"); x['ex']=x['ex'].replace("susunan","pemasangan")
            return lat.format(", ".join(N[:-1])+", dan "+N[-1])+f" dan {lat2}. Pilihannya: {', '.join(A)}; serta {', '.join(B)}. Ketentuannya:\n"+"\n".join(f"• {t}." for t,_ in cs),q
    raise Retry
ANALITIS=[skenario_urut,skenario_pilih,skenario_pasang]

# ───────────── Penalaran logis yang dapat dihitung (15 jenis) ─────────────
ATR=[("tinggi","tinggi","pendek"),("tua","tua","muda"),("berat","berat","ringan"),("cepat larinya","cepat larinya","lambat larinya"),("rajin","rajin","malas"),("kaya","kaya","miskin"),("tinggi nilainya","tinggi nilainya","rendah nilainya"),("jauh rumahnya","jauh rumahnya","dekat rumahnya")]
def _rank(r,n):
    N=r.sample(NAMES,n); _,hi,lo=r.choice(ATR) # N[0] paling hi
    cl=[f"{N[i]} lebih {hi} daripada {N[i+1]}" if r.random()<.5 else f"{N[i+1]} lebih {lo} daripada {N[i]}" for i in range(n-1)]; r.shuffle(cl); return N,hi,lo,cl
def g_peringkat(r):
    N,hi,lo,cl=_rank(r,5); k=r.choice([0,2,4,1,3]); t={0:f"paling {hi}",4:f"paling {lo}",2:"berada tepat di tengah",1:f"nomor dua paling {hi}",3:f"nomor dua paling {lo}"}[k]
    return Q("; ".join(cl)+f". Yang {t} adalah …",N[k],[x for x in N if x!=N[k]],f"Urutan dari yang paling {hi}: {' > '.join(N)}.")
def g_peringkat_kurang(r):
    N,hi,lo,_=_rank(r,5); a,b,c,d,e=N # a>b, b>c, a>d, e>a
    cl=[f"{a} lebih {hi} daripada {b}",f"{c} lebih {lo} daripada {b}",f"{a} lebih {hi} daripada {d}",f"{e} lebih {hi} daripada {a}"]; r.shuffle(cl)
    return Q("; ".join(cl)+". Pernyataan yang belum tentu benar adalah …",f"{b} lebih {hi} daripada {d}",[f"{e} lebih {hi} daripada {c}",f"{a} lebih {hi} daripada {c}",f"{d} lebih {lo} daripada {e}",f"{e} paling {hi}"],f"Yang pasti: {e} > {a} > {b} > {c} dan {a} > {d}. Kedudukan {d} terhadap {b} dan {c} tidak diketahui.")
W="BUKU KOTA MEJA PADI RUMAH LAMPU SAWAH PINTU GELAS KAPAL TANAH BUNGA HUTAN KERTAS TOPI RODA SAPU DAUN BATU KUDA JARI NASI KAYU TALI GULA RUSA PETA CINTA DUNIA MALAM PAGAR SENJA".split()
def g_sandi(r):
    a,b=r.sample(W,2); k=r.choice([1,2,3,4,-1,-2,-3]); enc=lambda w,k,rev=False:"".join(chr((ord(c)-65+k)%26+65) for c in (w[::-1] if rev else w)); rv=r.random()<.35
    v=enc(b,k,rv); w={enc(b,k,not rv),enc(b,-k,rv),enc(b,k+1,rv),enc(b,k-1,rv),v[:-2]+v[-1]+v[-2]}-{v}
    if len(w)<4: raise Retry
    return Q(f"Jika {a} ditulis {enc(a,k,rv)} dalam suatu sandi, {b} ditulis …",v,r.sample(sorted(w),4),f"{'Kata dibalik, lalu setiap' if rv else 'Setiap'} huruf digeser {abs(k)} huruf ke {'depan' if k>0 else 'belakang'} dalam abjad. {b} menjadi {v}.")
def g_sandi_angka(r):
    ws=r.sample([w for w in W if len(w)==4],3); L=sorted(set("".join(ws))); 
    if len(L)>9: raise Retry
    d=dict(zip(L,r.sample(range(1,10),len(L)))); a,b,c=ws
    if not set(c)<=set(a+b): raise Retry
    e=lambda w:"".join(str(d[x]) for x in w); v=e(c); w=set()
    while len(w)<4:
        x="".join(r.sample(v,4)) if r.random()<.6 else v[:3]+str(r.randint(1,9))
        if x!=v: w.add(x)
    return Q(f"Jika {a} = {e(a)} dan {b} = {e(b)}, maka {c} = …",v,sorted(w),"Setiap huruf diganti satu angka: "+", ".join(f"{x} = {d[x]}" for x in dict.fromkeys(c))+f". Jadi {c} = {v}.")
KEL=[x.split("|") for x in """{0} adalah ayah {1}. {1} adalah saudara kandung perempuan {2}. Hubungan {0} dengan {2} adalah …|ayah|paman|kakek|saudara|sepupu|Saudara kandung memiliki ayah yang sama.
Ibu {0} adalah anak perempuan dari {1}. {1} seorang laki-laki. {1} bagi {0} adalah …|kakek|paman|ayah|sepupu|mertua|Ayah dari ibu adalah kakek.
{0} dan {1} bersaudara kandung. {2} adalah anak {1}, sedangkan {3} adalah anak {0}. Hubungan {2} dan {3} adalah …|sepupu|saudara kandung|paman dan keponakan|ipar|mertua dan menantu|Anak dari dua orang yang bersaudara kandung adalah sepupu.
{0} menikah dengan {1}. {2} adalah adik kandung {1}. {2} bagi {0} adalah …|adik ipar|adik kandung|menantu|keponakan|sepupu|Adik kandung dari pasangan adalah adik ipar.
{0} seorang laki-laki. Ia adalah saudara kandung ibu {1}. {0} bagi {1} adalah …|paman|kakek|ayah|sepupu|kakak|Saudara laki-laki ibu adalah paman.
Anak laki-laki {0} menikah dengan {1}. {1} bagi {0} adalah …|menantu|ipar|keponakan|cucu|besan|Istri dari anak adalah menantu.
Anak {0} menikah dengan anak {1}. Hubungan {0} dan {1} adalah …|besan|ipar|saudara kandung|sepupu|mertua dan menantu|Orang tua dari sepasang suami istri saling berhubungan sebagai besan.
{0} seorang perempuan. Ayah {0} adalah anak tunggal dari {1}. {0} bagi {1} adalah …|cucu|keponakan|anak|sepupu|menantu|Anak dari anak adalah cucu.
Kakek {0} dari pihak ayah adalah ayah kandung {1}. {1} seorang perempuan. {1} bagi {0} adalah …|bibi|nenek|ibu|sepupu|kakak|Anak perempuan kakek dari pihak ayah adalah saudara ayah, yaitu bibi.
{0} mempunyai seorang saudara kandung, yaitu {1}. Ibu {2} adalah {0}. {2} bagi {1} adalah …|keponakan|sepupu|cucu|anak|adik|Anak dari saudara kandung adalah keponakan.
{0} menunjuk foto seorang laki-laki dan berkata, “Ibunya adalah satu-satunya anak perempuan ibu saya.” {0} seorang perempuan. Laki-laki itu bagi {0} adalah …|anak|keponakan|adik|sepupu|cucu|Satu-satunya anak perempuan ibu {0} adalah {0} sendiri, jadi laki-laki itu anaknya.
{0} seorang laki-laki. Istri {0} adalah anak {1}. {1} bagi {0} adalah …|mertua|besan|ipar|menantu|orang tua kandung|Orang tua istri adalah mertua.
{0} adalah ibu {1}. {2} adalah anak {1}. {3} adalah saudara kandung {2}. {0} bagi {3} adalah …|nenek|ibu|bibi|kakak|mertua|Ibu dari orang tua adalah nenek; {2} dan {3} bersaudara kandung.
Seorang laki-laki bernama {0} berkata, “Anak itu putra dari anak ayah saya.” {0} anak tunggal. Anak itu bagi {0} adalah …|putranya|keponakannya|adiknya|cucunya|sepupunya|Karena {0} anak tunggal, “anak ayah saya” adalah {0} sendiri.
{0} dan {1} suami istri. {2} anak tunggal mereka. {3} adalah putri {2}. {3} bagi {1} adalah …|cucu|anak|keponakan|menantu|sepupu|Anak dari anak adalah cucu.
{0} adalah sepupu {1} dari pihak ibu. Ibu {0} dan ibu {1} adalah …|saudara kandung|sepupu|ipar|besan|mertua dan menantu|Dalam arti umum, sepupu dari pihak ibu yang ibunya terkait adalah anak dari saudara kandung ibu.
Ayah {0} adalah suami dari {1}. {1} adalah anak {2}, seorang laki-laki. {1} ibu kandung {0}. {2} bagi {0} adalah …|kakek|ayah|paman|mertua|kakak|{1} adalah ibu {0} dan {2} adalah ayah {1}, jadi {2} kakek {0}.
{0} memiliki dua anak, {1} dan {2}. {1} memiliki anak bernama {3}. {3} bagi {2} adalah …|keponakan|cucu|sepupu|adik|anak|{1} dan {2} bersaudara kandung, sehingga anak {1} adalah keponakan {2}.
{0} laki-laki, menikah dengan kakak perempuan {1}. {0} bagi {1} adalah …|kakak ipar|kakak kandung|mertua|paman|menantu|Suami kakak perempuan adalah kakak ipar.
{0} adalah cucu {1}. {2} adalah satu-satunya anak {1}. {2} seorang laki-laki. {2} bagi {0} adalah …|ayah|kakek|paman|kakak|sepupu|Karena {2} satu-satunya anak {1}, ia pasti orang tua {0}, yaitu ayahnya.
Suami {0} memiliki seorang ibu bernama {1}. {1} memiliki cucu bernama {2}, anak kandung {0}. {1} bagi {2} adalah …|nenek|ibu|bibi|mertua|kakak|Ibu dari ayah {2} adalah neneknya.""".split("\n") if "sepupu {1} dari pihak ibu" not in x]
KEL_USED=[]
def g_keluarga(r):
    left=[k for k in KEL if k[0] not in KEL_USED]
    k=r.choice(left); KEL_USED.append(k[0]); n=r.sample(NAMES,4); f=lambda s:s.format(*n); return Q(f(k[0]),k[1].capitalize(),[x.capitalize() for x in k[2:6]],f(k[6]))
g_keluarga2=lambda r:g_keluarga(r)
ARAH=["utara","timur","selatan","barat"]
def g_arah(r):
    n=r.choice(NAMES); 
    if r.random()<.6:
        a,b,c=r.choice([(3,4,5),(6,8,10),(5,12,13),(9,12,15),(8,15,17),(12,16,20),(7,24,25)]); m=r.choice([1,10,100]); e=r.randint(1,6); d=r.randrange(4)
        if r.random()<.5: a,b=b,a
        L,Rr=("kanan",1) if r.random()<.5 else ("kiri",-1); d2=ARAH[(d+Rr)%4]
        return Q(f"{n} berjalan {num((a+e)*m)} m ke {ARAH[d]}, berbelok ke {L} dan berjalan {num(b*m)} m, lalu berbelok ke {L} lagi dan berjalan {num(e*m)} m. Jarak lurus {n} dari tempat semula adalah …",f"{num(c*m)} m",near(r,c*m,[(a+b)*m,(a+b+2*e)*m,(c+e)*m],m,lambda v:num(v)+" m"),f"Perpindahan ke {ARAH[d]}: {a+e} − {e} = {a} (× {m} m); ke {d2}: {b} (× {m} m). Jarak = √({a}² + {b}²) × {m} = {num(c*m)} m.")
    d=d0=r.randrange(4); t=[r.choice(["kanan","kiri","balik"]) for _ in range(4)]
    for x in t: d=(d+{"kanan":1,"kiri":-1,"balik":2}[x])%4
    s=", lalu ".join({"kanan":"berbelok ke kanan","kiri":"berbelok ke kiri","balik":"berbalik arah"}[x] for x in t); D=["utara","timur","selatan","barat"]
    pth=[];z=d0
    for x in t: z=(z+{"kanan":1,"kiri":-1,"balik":2}[x])%4; pth.append(D[z])
    return Q(f"{n} mula-mula menghadap ke {ARAH[d0]}. Ia {s}. Kini {n} menghadap ke …",cap(D[d]),[cap(x) for x in D if x!=D[d]]+["Barat laut"],f"Arah berturut-turut: {ARAH[d0]} → {' → '.join(pth)}.")
HARI=["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
def g_hari(r):
    h=r.randrange(7); m=r.randrange(3)
    if m==0: n=r.randint(20,400); v=(h+n)%7; q=f"Jika hari ini {HARI[h]}, {n} hari lagi adalah hari …"; ex=f"{n} = 7 × {n//7} + {n%7}. {n%7} hari setelah {HARI[h]} adalah {HARI[v]}."
    elif m==1: n=r.randint(20,300); v=(h-n)%7; q=f"Jika hari ini {HARI[h]}, {n} hari yang lalu adalah hari …"; ex=f"{n} = 7 × {n//7} + {n%7}. {n%7} hari sebelum {HARI[h]} adalah {HARI[v]}."
    else: a,b=r.randint(2,6),r.randint(2,6); v=(h+a+b)%7; q=f"Jika {a} hari yang lalu adalah hari {HARI[h]}, {b} hari lagi adalah hari …"; ex=f"Hari ini {HARI[(h+a)%7]}. {b} hari kemudian adalah {HARI[v]}."
    return Q(q,HARI[v],r.sample([x for x in HARI if x!=HARI[v]],4),ex)
def g_jujur(r):
    """Setiap orang selalu jujur atau selalu berbohong."""
    N=r.sample(NAMES,3); S=list(itertools.product([1,0],repeat=3))
    def st(i):
        j,k=[x for x in range(3) if x!=i]
        return r.choice([(f"{N[j]} pembohong",lambda s:not s[j]),(f"{N[j]} jujur",lambda s:s[j]),(f"{N[j]} dan {N[k]} sama-sama pembohong",lambda s:not s[j] and not s[k]),(f"Saya dan {N[j]} memiliki sifat yang sama",lambda s:s[i]==s[j]),(f"Tepat satu di antara kami bertiga jujur",lambda s:sum(s)==1),(f"{N[j]} dan {N[k]} memiliki sifat berbeda",lambda s:s[j]!=s[k])])
    c=[st(i) for i in range(3)]; sol=[s for s in S if all(bool(c[i][1](s))==bool(s[i]) for i in range(3))]
    if len(sol)!=1 or len({x[0] for x in c})<3: raise Retry
    s=sol[0]; d=lambda s:("Hanya "+" dan ".join(N[i] for i in range(3) if s[i])) if 0<sum(s)<3 else ("Ketiganya" if sum(s)==3 else "Tidak seorang pun")
    return Q(f"Setiap orang berikut selalu jujur atau selalu berbohong.\n"+"\n".join(f"{N[i]}: “{c[i][0]}.”" for i in range(3))+"\nYang jujur adalah …",d(s),[d(x) for x in r.sample([x for x in S if x!=s],4)],"Uji setiap kemungkinan. Satu-satunya yang tidak bertentangan: "+", ".join(f"{N[i]} {'jujur' if s[i] else 'pembohong'}" for i in range(3))+". Dengan susunan itu, "+"; ".join(f"ucapan {N[i]} {'benar' if s[i] else 'salah'}" for i in range(3))+".")
def g_pelaku(r):
    N=r.sample(NAMES,5); k=r.choice([1,4]); 
    def st(i):
        o=[x for x in range(5) if x!=i]; j,l=r.sample(o,2)
        return r.choice([(f"Bukan saya",lambda p:p!=i),(f"{N[j]} pelakunya",lambda p:p==j),(f"Bukan {N[j]}",lambda p:p!=j),(f"Pelakunya {N[j]} atau {N[l]}",lambda p:p in(j,l))])
    c=[st(i) for i in range(5)]; sol=[p for p in range(5) if sum(bool(f(p)) for _,f in c)==k]
    if len(sol)!=1: raise Retry
    p=sol[0]; b=r.choice(["memecahkan vas","memakan kue","menyembunyikan kunci","mematahkan penggaris","menumpahkan cat"])
    tr=[N[i] for i in range(5) if c[i][1](p)]
    return Q(f"Tepat satu dari lima orang {b}. Ketika ditanya, mereka menjawab:\n"+"\n".join(f"{N[i]}: “{c[i][0]}.”" for i in range(5))+f"\nJika {'hanya satu' if k==1 else 'tepat empat'} orang berkata benar, pelakunya adalah …",N[p],[N[i] for i in range(5) if i!=p],f"Uji setiap orang sebagai pelaku dan hitung ucapan yang benar. Jika pelakunya {N[p]}, yang berkata benar adalah {', '.join(tr)} ({len(tr)} orang). Kemungkinan lain tidak menghasilkan jumlah {k}.")
def g_cocokkan(r):
    N=r.sample(NAMES,3); v,I=r.choice([("menyukai warna",["merah","biru","hijau"]),("memelihara",["kucing","kelinci","burung"]),("membawa bekal",["nasi","roti","mi"]),("bertugas sebagai",["ketua","penulis","bendahara"]),("membaca",["novel","komik","majalah"]),("bermain",["tenis","basket","voli"])]); I=I[:]; r.shuffle(I)
    P=list(itertools.permutations(range(3))); 
    a,b=r.sample(range(3),2); t=r.choice(P); x=r.choice([i for i in range(3) if i!=t[a]]); y=r.choice([i for i in range(3) if i!=t[b]]); c=r.randrange(3); z=r.choice([i for i in range(3) if i!=t[c]])
    cl={(a,x),(b,y),(c,z)}; sol=[p for p in P if all(p[i]!=j for i,j in cl)]
    if len(cl)<3 or len(sol)!=1: raise Retry
    d=lambda p:", ".join(f"{N[i]} {I[p[i]]}" for i in range(3)); 
    return Q(f"{N[0]}, {N[1]}, dan {N[2]} masing-masing {v} {I[0]}, {I[1]}, atau {I[2]}; tidak ada yang sama. "+" ".join(f"{N[i]} tidak {v} {I[j]}." for i,j in sorted(cl))+" Pasangan yang benar adalah …",d(t),[d(p) for p in r.sample([p for p in P if p!=t],4)],f"Dengan mencoret pilihan yang dilarang, hanya satu susunan tersisa: {d(t)}.")
def g_laci(r):
    c=r.sample(["merah","biru","hitam","putih","cokelat","hijau"],r.randint(3,4)); n=[r.randint(4,15) for _ in c]; b=r.choice(["kaus kaki","kelereng","bola","sarung tangan"]); L=" , ".join(f"{x} {y}" for x,y in zip(n,c)).replace(" ,",","); m=r.randrange(3)
    if m==0: k=r.randint(2,4); v=(k-1)*len(c)+1; q=f"agar pasti diperoleh {k} {b} berwarna sama"; ex=f"Kemungkinan terburuk: {k-1} buah dari setiap warna, yaitu {(k-1)*len(c)}. Pengambilan berikutnya pasti menghasilkan {k} yang sewarna: {v}."; e=[v-1,k,k*len(c)]
    elif m==1: j=r.randrange(len(c)); v=sum(n)-n[j]+1; q=f"agar pasti diperoleh sebuah {b} berwarna {c[j]}"; ex=f"Kemungkinan terburuk: semua warna lain ({sum(n)-n[j]} buah) terambil dahulu. Jadi {sum(n)-n[j]} + 1 = {v}."; e=[sum(n)-n[j],n[j]+1,len(c)+1]
    else: v=sum(n)-min(n)+1; q="agar pasti diperoleh semua warna"; ex=f"Kemungkinan terburuk: semua {b} selain warna yang paling sedikit terambil dahulu ({sum(n)-min(n)} buah). Jadi {v}."; e=[len(c),sum(n)-max(n)+1,sum(n)]
    return Q(f"Sebuah kotak gelap berisi {b}: {L}. Banyaknya {b} paling sedikit yang harus diambil tanpa melihat {q} adalah …",str(v),near(r,v,e,1),ex)
def g_minimal(r):
    n=r.choice([40,50,60,80,100,120]); a,b=r.randint(n//2,n-5),r.randint(n//2,n-5); v=a+b-n
    if v<2: raise Retry
    x,y=r.choice([("memiliki sepeda","memiliki sepeda motor"),("dapat berenang","dapat memasak"),("membaca koran","menonton berita"),("menyukai apel","menyukai jeruk"),("memakai kacamata","memakai jam tangan")])
    if r.random()<.6: return Q(f"Dari {n} orang, {a} orang {x} dan {b} orang {y}. Jumlah paling sedikit orang yang {x} sekaligus {y} adalah …",str(v),near(r,v,[abs(a-b),n-a,n-b],None),f"Paling sedikit = {a} + {b} − {n} = {v}, yaitu ketika setiap orang memiliki sedikitnya satu ciri.")
    v=min(a,b); return Q(f"Dari {n} orang, {a} orang {x} dan {b} orang {y}. Jumlah paling banyak orang yang {x} sekaligus {y} adalah …",str(v),near(r,v,[a+b-n,max(a,b),n-v],None),f"Irisan tidak dapat melebihi kelompok yang lebih kecil, yaitu {v}.")
def g_antre(r):
    d,b=r.randint(5,25),r.randint(5,25); n=r.choice(NAMES); m=r.randrange(2)
    if m==0: v=d+b-1; return Q(f"Dalam sebuah barisan, {n} berada di urutan ke-{d} dari depan dan ke-{b} dari belakang. Jumlah orang dalam barisan itu adalah …",str(v),near(r,v,[d+b,d+b+1,d+b-2],1),f"{d} + {b} − 1 = {v}, karena {n} terhitung dua kali.")
    p=r.choice([x for x in NAMES if x!=n]); k=r.randint(2,9); t=d+k+b; return Q(f"Dalam antrean {t} orang, {n} berada di urutan ke-{d} dari depan dan {p} di urutan ke-{b} dari belakang. {n} berada di depan {p}. Banyak orang di antara mereka adalah …",str(k),near(r,k,[k+1,k-1,abs(d-b)],1),f"{t} − {d} − {b} = {k}.")
def g_posisi(r):
    N=r.sample(NAMES,5); P=list(itertools.permutations(range(5)))
    ctx="Lima orang berdiri berjajar menghadap ke arah yang sama"
    t=r.choice(P)
    pool=[(f"{N[i]} tepat di sebelah kiri {N[j]}",(lambda i,j:lambda s:s[j]-s[i]==1)(i,j)) for i in range(5) for j in range(5) if t[j]-t[i]==1]+[(f"{N[i]} berada di salah satu ujung",(lambda i:lambda s:s[i] in(0,4))(i)) for i in range(5) if t[i] in(0,4)]+[(f"ada tepat {abs(t[i]-t[j])-1} orang di antara {N[i]} dan {N[j]}",(lambda i,j,g:lambda s:abs(s[i]-s[j])==g)(i,j,abs(t[i]-t[j]))) for i in range(5) for j in range(i+1,5) if abs(t[i]-t[j])>1]+[(f"{N[i]} di sebelah kanan {N[j]}",(lambda i,j:lambda s:s[i]>s[j])(i,j)) for i in range(5) for j in range(5) if t[i]>t[j]]
    c=r.sample(pool,4); 
    if len([p for p in P if all(f(p) for _,f in c)])!=1: raise Retry
    k=r.choice([0,2,4]); o=[N[t.index(x)] for x in range(5)]; nm={0:"paling kiri",2:"di tengah",4:"paling kanan"}[k]
    return Q(f"{ctx}: {', '.join(N)}. Diketahui: "+"; ".join(x for x,_ in c)+f". Yang berdiri {nm} adalah …",o[k],[x for x in o if x!=o[k]],f"Satu-satunya susunan dari kiri ke kanan yang memenuhi: {', '.join(o)}.")
LOGIS=[g_peringkat,g_peringkat_kurang,g_sandi,g_sandi_angka,g_keluarga,g_keluarga2,g_arah,g_hari,g_jujur,g_pelaku,g_cocokkan,g_laci,g_minimal,g_antre,g_posisi]
if __name__=="__main__":
    r=random.Random(3)
    for g in FORMAL+LOGIS:
        while 1:
            try: x=g(r);break
            except Retry: pass
        print(getattr(g,'__name__',''),"|",x['q'],"|",x['ans'],"|",x['wrong'],"|",x['ex'])
    for g in ANALITIS:
        c,q=g(r,0); print("\n##",c)
        for x in q: print("-",x['q'],"|",x['ans'],"|",x['wrong'],"|",x['ex'])
    print(len(KEL))
