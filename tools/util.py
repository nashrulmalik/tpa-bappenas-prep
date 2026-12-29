from fractions import Fraction as F
import random

class Retry(Exception): pass

def num(x, dec=4):
    """Format angka gaya Indonesia."""
    x = F(x)
    if x.denominator == 1:
        return f"{int(x):,}".replace(",", ".").replace("-", "−")
    d = x.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d != 1: return frac(x)
    s = f"{float(x):.{dec}f}".rstrip("0")
    if F(s) != x: raise Retry
    a, b = s.replace("-", "").split(".")
    return ("−" if x < 0 else "") + f"{int(a):,}".replace(",", ".") + "," + b

def frac(x):
    x = F(x)
    s = "−" if x < 0 else ""; x = abs(x)
    if x.denominator == 1: return s + str(x.numerator)
    return f"{s}{x.numerator}/{x.denominator}"

def rp(x): return "Rp" + num(x)

def near(r, ans, extra=(), step=None, fmt=num, positive=True):
    """Empat pengecoh angka yang berbeda: kesalahan umum dahulu, lalu angka di sekitar jawaban."""
    ans = F(ans); out = []
    def add(v):
        v = F(v)
        if ans.denominator == 1 and v.denominator != 1: return
        if v != ans and v not in out and not (positive and v <= 0):
            try: fmt(v)
            except Retry: return
            out.append(v)
    extra = list(extra); r.shuffle(extra)
    for e in extra:
        if len(out) < 3: add(e)
    if step is None:
        step = 1 if abs(ans) < 40 else 5 if ans % 5 == 0 and abs(ans) < 400 else 10 if abs(ans) >= 100 else 2
        if ans.denominator > 1: step = F(1, ans.denominator)
    k = 1; ks = [1, -1, 2, -2, 3, -3]; r.shuffle(ks)
    for m in ks + list(range(4, 30)):
        if len(out) >= 4: break
        add(ans + m * F(step))
    return [fmt(v) for v in out[:4]]

def Q(q, ans, wrong, ex, **k):
    return dict(q=q, ans=ans, wrong=list(wrong), ex=ex, **k)

NAMES = "Ani Budi Citra Dedi Eka Fajar Gita Hadi Indah Joko Kiki Lina Maya Nanda Oki Putri Rudi Sari Tono Umar Vina Wati Yudi Zaki Bayu Dewi Farah Galih Hana Irfan Laras Mira Niko Raka Sinta Tari Wira Yoga Ayu Bima".split()
