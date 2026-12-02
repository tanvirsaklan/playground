# -*- coding: utf-8 -*-
"""
৫১তম বিশেষ বিসিএস (প্রিলিমিনারি) - গণিত MCQ প্রশ্ন জেনারেটর
ব্যবহার:
    python <script>.py                 # ডিফল্ট সংখ্যক প্রশ্ন (প্রশ্ন + শেষে উত্তরমালা)
    python <script>.py -n 30           # ৩০টি প্রশ্ন
    python <script>.py -n 30 -s 7      # একই seed = একই প্রশ্নসেট (পুনরায় তৈরি করা যায়)
    python <script>.py --inline        # প্রতিটি প্রশ্নের নিচেই উত্তর
    python <script>.py -o out.txt      # ফাইলে সংরক্ষণ
    python <script>.py --list-types    # প্রশ্নের ধরনগুলোর তালিকা
"""
import random, math, argparse, sys, itertools, re
from fractions import Fraction
from functools import reduce
from math import gcd, factorial, comb, perm, sqrt, pi
from collections import Counter

ri = random.randint
rc = random.choice
_BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
_SUP = str.maketrans("0123456789-+n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ")
_SUB = str.maketrans("0123456789-+x", "₀₁₂₃₄₅₆₇₈₉₋₊ₓ")
LABELS = ["ক", "খ", "গ", "ঘ"]
GENS = []


def gen(f):
    """প্রশ্নের ধরন নিবন্ধন করার ডেকোরেটর"""
    GENS.append(f)
    return f


def sup(n): return str(n).translate(_SUP)
def sub(n): return str(n).translate(_SUB)
def bn(s):
    """ইংরেজি অঙ্ককে বাংলায় রূপান্তর এবং ঋণাত্মক চিহ্ন সুন্দর করা"""
    t = str(s).translate(_BN)
    return re.sub(r"(?<![\w])-(?=[০-৯])", "−", t)
def lcm(a, b): return a * b // gcd(a, b)
def gcd_all(*xs): return reduce(gcd, xs)
def lcm_all(*xs): return reduce(lcm, xs)


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def fmt(x):
    if isinstance(x, Fraction):
        return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return f"{x:.2f}".rstrip("0").rstrip(".")
    return str(x)


def pol(cs, v="x"):
    """বহুপদী সাজানো। cs = সর্বোচ্চ ঘাত থেকে শুরু করে সহগের তালিকা"""
    n = len(cs) - 1
    out, first = "", True
    for i, c in enumerate(cs):
        d = n - i
        if c == 0:
            continue
        a = abs(c)
        if d == 0:
            body = str(a)
        else:
            body = ("" if a == 1 else str(a)) + v + ("" if d == 1 else sup(d))
        if first:
            out = ("−" if c < 0 else "") + body
            first = False
        else:
            out += (" − " if c < 0 else " + ") + body
    return out or "0"


def _near(c):
    """সংখ্যাসূচক উত্তরের কাছাকাছি ভুল অপশন"""
    if isinstance(c, int):
        step = max(1, abs(c) // 10)
        pool = []
        for k in (1, 2, 3, 4, 5):
            pool += [c + k * step, c - k * step]
        pool += [c * 2, c + 1, c - 1, c + 10]
        if c % 2 == 0:
            pool.append(c // 2)
        if c > 0:
            pool = [p for p in pool if p > 0]
        elif c == 0:
            pool = [p for p in pool if p >= 0]
        return pool
    isf = isinstance(c, float)
    base = Fraction(c).limit_denominator(1000) if isf else c
    facs = [Fraction(1, 2), 2, Fraction(3, 2), Fraction(2, 3), Fraction(4, 5),
            Fraction(5, 4), Fraction(9, 10), Fraction(11, 10), Fraction(3, 4), Fraction(4, 3)]
    pool = [base * f for f in facs] + [base + 1, base - 1, base + Fraction(1, 2)]
    if base > 0:
        pool = [p for p in pool if p > 0]
    if 0 < base < 1:
        pool = [p for p in pool if p < 1]
    if isf:
        pool = [round(float(p), 2) for p in pool]
    return pool


def mcq(q, correct, wrong=(), sol="", unit=""):
    """একটি এমসিকিউ তৈরি। wrong না দিলে সংখ্যার ক্ষেত্রে স্বয়ংক্রিয়ভাবে ভুল অপশন তৈরি হয়।"""
    if isinstance(correct, Fraction) and correct.denominator == 1:
        correct = int(correct)
    seen = {fmt(correct)}
    opts = []
    for w in wrong:
        k = fmt(w)
        if k not in seen:
            seen.add(k)
            opts.append(w)
    if len(opts) > 3:
        opts = random.sample(opts, 3)
    if len(opts) < 3 and isinstance(correct, (int, float, Fraction)):
        pool = []
        for p in _near(correct):
            if fmt(p) not in seen:
                seen.add(fmt(p))
                pool.append(p)
        pool = pool[:7]
        opts += random.sample(pool, min(3 - len(opts), len(pool)))
    if len(opts) < 3:
        raise ValueError("যথেষ্ট অপশন নেই")
    ci = random.randint(0, 3)
    opts.insert(ci, correct)
    u = (unit if unit in ("°", "%") else " " + unit) if unit else ""
    return {"q": q, "opts": [fmt(o) + u for o in opts], "ans": ci, "sol": sol}


def render(qs, title, seed, inline=False, solutions=True):
    L = ["=" * 64,
         f"৫১তম বিশেষ বিসিএস প্রিলি - গণিত | {title}",
         bn(f"মোট প্রশ্ন: {len(qs)}   |   Seed: {seed}"),
         "প্রতিটি প্রশ্নের মান ১, ভুল উত্তরের জন্য ০.৫ নম্বর কাটা যাবে",
         "=" * 64, ""]
    for i, x in enumerate(qs, 1):
        L.append(bn(f"{i}। {x['q']}"))
        for j, o in enumerate(x["opts"]):
            L.append(bn(f"    ({LABELS[j]}) {o}"))
        if inline:
            s = f"    ✔ উত্তর: ({LABELS[x['ans']]}) {x['opts'][x['ans']]}"
            if solutions and x["sol"]:
                s += f"   [{x['sol']}]"
            L.append(bn(s))
        L.append("")
    if not inline:
        L += ["-" * 64, "উত্তরমালা", "-" * 64]
        L.append("  ".join(bn(f"{i}-{LABELS[x['ans']]}") for i, x in enumerate(qs, 1)))
        if solutions:
            L += ["", "বিস্তারিত সমাধান:"]
            for i, x in enumerate(qs, 1):
                s = f"{i}। ({LABELS[x['ans']]}) {x['opts'][x['ans']]}"
                if x["sol"]:
                    s += f"   ⟹ {x['sol']}"
                L.append(bn(s))
    return "\n".join(L)


def run(title):
    ap = argparse.ArgumentParser(description=f"৫১তম বিশেষ বিসিএস প্রিলি - {title} (এমসিকিউ জেনারেটর)")
    ap.add_argument("-n", "--count", type=int, default=max(20, len(GENS)),
                    help="কতগুলো প্রশ্ন তৈরি হবে")
    ap.add_argument("-s", "--seed", type=int, help="একই seed দিলে একই প্রশ্নসেট পাওয়া যায়")
    ap.add_argument("-o", "--output", help="ফলাফল ফাইলে সংরক্ষণ করুন")
    ap.add_argument("--inline", action="store_true", help="প্রতিটি প্রশ্নের নিচেই উত্তর দেখান")
    ap.add_argument("--no-solution", action="store_true", help="সংক্ষিপ্ত সমাধান বাদ দিন")
    ap.add_argument("--list-types", action="store_true", help="প্রশ্নের ধরনগুলো দেখান")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if a.list_types:
        for i, g in enumerate(GENS, 1):
            print(bn(f"{i}। {g.__doc__}"))
        return
    seed = a.seed if a.seed is not None else random.randrange(10 ** 6)
    random.seed(seed)
    if a.count < len(GENS):
        print(f"[সতর্কতা] এই টপিকে {len(GENS)} ধরনের প্রশ্ন আছে; সব ধরন পেতে -n {len(GENS)} বা তার বেশি দিন।",
              file=sys.stderr)
    order = []
    while len(order) < a.count:      # প্রতিটি ধরন অন্তত একবার, তারপর পুনরাবৃত্তি
        batch = GENS[:]
        random.shuffle(batch)
        order += batch
    order = order[:a.count]
    random.shuffle(order)
    qs, seen = [], set()
    for g in order:
        for _ in range(60):
            try:
                x = g()
            except (ValueError, ZeroDivisionError, AssertionError, StopIteration):
                continue
            if x["q"] not in seen:
                seen.add(x["q"])
                qs.append(x)
                break
    text = render(qs, title, seed, a.inline, not a.no_solution)
    if a.output:
        with open(a.output, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"{len(qs)}টি প্রশ্ন '{a.output}' ফাইলে সংরক্ষিত হয়েছে (seed={seed})")
    else:
        print(text)

TITLE = "৩। শতকরা"
P5 = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80]


def chg_str(v):
    v = float(v)
    if abs(v) < 1e-9:
        return "কোনো পরিবর্তন হয় না"
    return f"{fmt(round(abs(v), 2))}% " + ("বৃদ্ধি" if v > 0 else "হ্রাস")


def chg_mcq(q, v, sol, extra=()):
    ok = chg_str(v)
    mag = round(abs(float(v)), 2)
    wr = [chg_str(-v), chg_str(mag + 5), chg_str(abs(mag - 5)) if mag > 5 else chg_str(mag + 10)]
    wr += [chg_str(w) for w in extra]
    return mcq(q, ok, wr, sol=sol)


@gen
def pct_of():
    """একটি সংখ্যার শতকরা মান"""
    p, n = rc(P5 + [120, 150]), ri(1, 40) * 20
    v = p * n // 100
    return mcq(f"{n} এর {p}% কত?", v, sol=f"{n} × {p}/100 = {v}")


@gen
def what_percent():
    """একটি সংখ্যা অপরটির শতকরা কত"""
    y, p = ri(1, 30) * 20, rc(P5 + [120, 150])
    x = y * p // 100
    return mcq(f"{x} কে {y} এর শতকরা কত অংশ বলা যায়?", p, unit="%", sol=f"({x}/{y}) × 100 = {p}%")


@gen
def original_after_change():
    """বৃদ্ধি/হ্রাসের পর মূল সংখ্যা"""
    p, n, up = rc([5, 10, 20, 25, 40, 50]), ri(2, 50) * 20, rc([True, False])
    new = n * (100 + p) // 100 if up else n * (100 - p) // 100
    w = "বৃদ্ধি পেলে" if up else "হ্রাস পেলে"
    return mcq(f"একটি সংখ্যা {p}% {w} {new} হয়। সংখ্যাটি কত?", n, sol=f"মূল সংখ্যা = {new} × 100/{100 + p if up else 100 - p} = {n}")


@gen
def net_change():
    """পরপর দুইটি শতকরা পরিবর্তন"""
    p, q = rc([10, 20, 25, 30, 40, 50]), rc([10, 20, 25, 30, 40, 50])
    s1, s2 = rc([1, -1]), rc([1, -1])
    v = Fraction((100 + s1 * p) * (100 + s2 * q), 100) - 100
    if v == 0:
        raise ValueError
    lab = lambda s: "বৃদ্ধি" if s > 0 else "হ্রাস"
    naive = s1 * p + s2 * q
    ex = [naive] if naive != 0 else []
    return chg_mcq(f"একটি পণ্যের দাম প্রথমে {p}% {lab(s1)} ও পরে {q}% {lab(s2)} পেলে নীট কত পরিবর্তন হবে?", v,
                   f"নীট পরিবর্তন = ({100 + s1 * p}×{100 + s2 * q})/100 − 100 = {fmt(float(v))}%", ex)


@gen
def area_change():
    """ক্ষেত্রফলের শতকরা পরিবর্তন"""
    if rc([True, False]):
        p = rc([10, 20, 30, 40, 50])
        s = rc([1, -1])
        v = Fraction((100 + s * p) ** 2, 100) - 100
        return chg_mcq(f"একটি বর্গক্ষেত্রের বাহু {p}% {'বৃদ্ধি' if s > 0 else 'হ্রাস'} পেলে ক্ষেত্রফলের কত পরিবর্তন হবে?", v,
                       f"({100 + s * p})²/100 − 100 = {fmt(float(v))}%")
    p, q = rc([10, 20, 30, 40, 50]), rc([10, 20, 30, 40])
    v = Fraction((100 + p) * (100 - q), 100) - 100
    if v == 0:
        raise ValueError
    return chg_mcq(f"একটি আয়তক্ষেত্রের দৈর্ঘ্য {p}% বৃদ্ধি ও প্রস্থ {q}% হ্রাস পেলে ক্ষেত্রফলের কত পরিবর্তন হবে?", v,
                   f"({100 + p}×{100 - q})/100 − 100 = {fmt(float(v))}%")


@gen
def pass_marks():
    """পরীক্ষার পাস নম্বর"""
    T, p = ri(2, 10) * 100, rc([30, 35, 40, 45, 50])
    pm = T * p // 100
    if rc([True, False]):
        got = ri(10, pm - 5)
        short = pm - got
        return mcq(f"একটি পরীক্ষায় পাস নম্বর {p}%। একজন পরীক্ষার্থী {got} নম্বর পেয়ে {short} নম্বরের জন্য অকৃতকার্য হলো। পূর্ণমান কত?", T,
                   sol=f"পাস নম্বর = {got}+{short} = {pm}; পূর্ণমান = {pm}×100/{p}")
    got, extra = pm + ri(5, 30), None
    return mcq(f"পূর্ণমান {T} এর একটি পরীক্ষায় পাস নম্বর {p}%। কোনো পরীক্ষার্থীর পাস করতে কমপক্ষে কত নম্বর পেতে হবে?", pm,
               sol=f"{T} এর {p}% = {pm}")


@gen
def election():
    """নির্বাচনে ভোট"""
    T, p = ri(2, 50) * 100, rc([55, 60, 65, 70, 75])
    if rc([True, False]):
        m = T * (2 * p - 100) // 100
        return mcq(f"দুইজন প্রার্থীর নির্বাচনে বিজয়ী প্রার্থী {p}% ভোট পেয়ে {m} ভোটে জয়ী হলেন। (সব ভোট বৈধ) মোট ভোট কত?", T,
                   sol=f"ভোটের পার্থক্য = ({p} − {100 - p})% = {2 * p - 100}%; মোট = {m}×100/{2 * p - 100}")
    return mcq(f"দুইজন প্রার্থীর নির্বাচনে মোট {T} ভোটের মধ্যে বিজয়ী {p}% ভোট পেলেন। পরাজিত প্রার্থী কত ভোট পেলেন?", T * (100 - p) // 100,
               sol=f"{T} × {100 - p}/100")


@gen
def consumption_cut():
    """দাম বাড়া/কমায় ব্যবহার পরিবর্তন"""
    if rc([True, False]):
        p = rc([20, 25, 50, 100, 150, 300])
        v = round(100 * p / (100 + p), 2)
        return mcq(f"চালের দাম {p}% বৃদ্ধি পেলে ব্যয় অপরিবর্তিত রাখতে ভোগ কত শতাংশ কমাতে হবে?", v, unit="%",
                   sol=f"{p}/(100+{p}) × 100 = {fmt(v)}%")
    q = rc([20, 25, 40, 50])
    v = round(100 * q / (100 - q), 2)
    return mcq(f"চিনির দাম {q}% কমে গেলে ব্যয় অপরিবর্তিত রাখতে ভোগ কত শতাংশ বাড়াতে হবে?", v, unit="%",
               sol=f"{q}/(100−{q}) × 100 = {fmt(v)}%")


@gen
def compound_growth():
    """জনসংখ্যা/মূল্যের ধারাবাহিক বৃদ্ধি-হ্রাস"""
    r, P, up = rc([5, 10, 20, 25]), ri(1, 25) * 400, rc([True, False])
    v = Fraction(P * (100 + r if up else 100 - r) ** 2, 10000)
    if v.denominator != 1:
        raise ValueError
    w = "বৃদ্ধি" if up else "হ্রাস"
    return mcq(f"একটি শহরের বর্তমান জনসংখ্যা {P}। প্রতি বছর {r}% হারে {w} পেলে ২ বছর পরে জনসংখ্যা কত হবে?", int(v),
               sol=f"{P}×({100 + r if up else 100 - r}/100)² = {int(v)}")


@gen
def percent_rate():
    """বৃদ্ধি/হ্রাসের হার নির্ণয়"""
    old, p, up = ri(1, 25) * 20, rc([5, 10, 20, 25, 40, 50, 60, 80]), rc([True, False])
    new = old * (100 + p if up else 100 - p) // 100
    w = "বৃদ্ধি" if up else "হ্রাস"
    return mcq(f"কোনো জিনিসের দাম {old} টাকা থেকে {new} টাকা হলে শতকরা কত {w} হলো?", p, unit="%",
               sol=f"({abs(new - old)}/{old}) × 100 = {p}%")


@gen
def class_pct():
    """শ্রেণিকক্ষের ছাত্র-ছাত্রী"""
    N, p = ri(2, 20) * 20, rc([20, 25, 30, 35, 40, 45, 55, 60])
    g = N * p // 100
    return mcq(f"একটি শ্রেণিতে মোট {N} জন শিক্ষার্থীর {p}% ছাত্রী হলে ছাত্র সংখ্যা কত?", N - g, sol=f"ছাত্র = {100 - p}% of {N}")


@gen
def pct_of_pct():
    """শতকরার শতকরা"""
    n, a, b = ri(1, 20) * 100, ri(1, 9), ri(1, 9)
    return mcq(f"{n} এর {a * 10}% এর {b * 10}% কত?", n * a * b // 100, sol=f"{n} × {a * 10}/100 × {b * 10}/100")


@gen
def savings():
    """আয়-ব্যয়-সঞ্চয়"""
    I, p = ri(2, 30) * 1000, rc([40, 50, 60, 70, 75, 80, 85])
    S = I * (100 - p) // 100
    return mcq(f"একজন ব্যক্তি তার আয়ের {p}% ব্যয় করে মাসে {S} টাকা সঞ্চয় করেন। তার মাসিক আয় কত?", I, unit="টাকা",
               sol=f"সঞ্চয় = {100 - p}%; আয় = {S}×100/{100 - p}")


if __name__ == "__main__":
    run(TITLE)
