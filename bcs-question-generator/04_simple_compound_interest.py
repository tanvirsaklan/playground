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

TITLE = "৪। সরল ও যৌগিক মুনাফা"
RATES = [4, 5, 6, 8, 10, 12, 15]


def _spr():
    return ri(1, 40) * 500, rc(RATES), ri(2, 10)


@gen
def si_interest():
    """সরল মুনাফা নির্ণয়"""
    P, r, t = _spr()
    I = P * r * t // 100
    return mcq(f"{P} টাকার বার্ষিক {r}% সরল মুনাফায় {t} বছরের মুনাফা কত?", I, unit="টাকা", sol=f"{P}×{r}×{t}/100 = {I}")


@gen
def si_amount():
    """সরল মুনাফায় সবৃদ্ধিমূল"""
    P, r, t = _spr()
    I = P * r * t // 100
    return mcq(f"বার্ষিক {r}% সরল মুনাফায় {P} টাকার {t} বছরের সবৃদ্ধিমূল কত?", P + I, unit="টাকা", sol=f"{P} + {I} = {P + I}")


@gen
def si_rate():
    """সরল মুনাফার হার নির্ণয়"""
    P, r, t = _spr()
    I = P * r * t // 100
    return mcq(f"সরল মুনাফায় {P} টাকা {t} বছরে মুনাফাসহ {P + I} টাকা হলে মুনাফার হার কত?", r, unit="%", sol=f"r = {I}×100/({P}×{t}) = {r}%")


@gen
def si_time():
    """সরল মুনাফায় সময় নির্ণয়"""
    P, r, t = _spr()
    I = P * r * t // 100
    return mcq(f"বার্ষিক {r}% সরল মুনাফায় {P} টাকা কত বছরে মুনাফা-আসলে {P + I} টাকা হবে?", t, unit="বছর", sol=f"t = {I}×100/({P}×{r}) = {t}")


@gen
def si_principal():
    """সরল মুনাফায় আসল নির্ণয়"""
    P, r, t = _spr()
    I = P * r * t // 100
    return mcq(f"বার্ষিক {r}% সরল মুনাফায় {t} বছরে মুনাফা {I} টাকা হলে আসল কত?", P, unit="টাকা", sol=f"P = {I}×100/({r}×{t}) = {P}")


@gen
def si_multiple():
    """কত বছরে দ্বিগুণ/তিনগুণ"""
    r, k = rc([4, 5, 8, 10, 20, 25]), rc([2, 3, 4])
    t = Fraction(100 * (k - 1), r)
    w = {2: "দ্বিগুণ", 3: "তিনগুণ", 4: "চারগুণ"}[k]
    return mcq(f"সরল মুনাফার হার বার্ষিক {r}% হলে কত বছরে আসল {w} হবে?", t, unit="বছর", sol=f"t = 100×({k}−1)/{r}")


def _ci_args():
    n = rc([2, 3])
    r = rc([5, 10, 20]) if n == 3 else rc([5, 10, 20, 25])
    P = ri(1, 5) * 8000 if n == 3 else ri(1, 25) * 400
    return P, r, n


@gen
def ci_interest():
    """যৌগিক মুনাফা নির্ণয়"""
    P, r, n = _ci_args()
    A = Fraction(P) * Fraction(100 + r, 100) ** n
    if A.denominator != 1:
        raise ValueError
    return mcq(f"বার্ষিক {r}% যৌগিক মুনাফায় {P} টাকার {n} বছরের মুনাফা কত?", int(A) - P, unit="টাকা", sol=f"A = {P}×(1+{r}/100)^{n} = {int(A)}; মুনাফা = {int(A) - P}")


@gen
def ci_amount():
    """যৌগিক মুনাফায় সবৃদ্ধিমূল"""
    P, r, n = _ci_args()
    A = Fraction(P) * Fraction(100 + r, 100) ** n
    if A.denominator != 1:
        raise ValueError
    return mcq(f"বার্ষিক {r}% চক্রবৃদ্ধি হারে {P} টাকার {n} বছরের সবৃদ্ধিমূল কত?", int(A), unit="টাকা", sol=f"{P}×({100 + r}/100)^{n} = {int(A)}")


@gen
def diff_ci_si():
    """যৌগিক ও সরল মুনাফার পার্থক্য"""
    P, r = ri(1, 40) * 1000, rc([5, 10, 20, 25])
    d = Fraction(P * r * r, 10000)
    if d.denominator != 1:
        raise ValueError
    return mcq(f"বার্ষিক {r}% হারে {P} টাকার ২ বছরের যৌগিক ও সরল মুনাফার পার্থক্য কত?", int(d), unit="টাকা", sol=f"P×(r/100)² = {P}×({r}/100)² = {int(d)}")


@gen
def two_amounts():
    """দুই সময়ের সবৃদ্ধিমূল থেকে আসল"""
    P, r = ri(2, 30) * 500, rc([4, 5, 8, 10])
    t1, t2 = ri(1, 4), ri(5, 9)
    A1, A2 = P + P * r * t1 // 100, P + P * r * t2 // 100
    return mcq(f"সরল মুনাফায় কোনো আসল {t1} বছরে সবৃদ্ধিমূল {A1} টাকা এবং {t2} বছরে সবৃদ্ধিমূল {A2} টাকা হয়। আসল কত?", P, unit="টাকা",
               sol=f"বার্ষিক মুনাফা = ({A2}−{A1})/({t2}−{t1}); আসল = {A1} − {t1}×মুনাফা")


@gen
def half_yearly():
    """অর্ধবার্ষিক চক্রবৃদ্ধি"""
    r, P = rc([10, 20]), ri(1, 25) * 400
    A = Fraction(P) * Fraction(200 + r, 200) ** 2
    if A.denominator != 1:
        raise ValueError
    return mcq(f"বার্ষিক {r}% হারে অর্ধবার্ষিক চক্রবৃদ্ধিতে {P} টাকার ১ বছরের সবৃদ্ধিমূল কত?", int(A), unit="টাকা",
               sol=f"হার {r // 2}% করে ২ বার: {P}×({100 + r // 2}/100)² = {int(A)}")


@gen
def ci_rate():
    """যৌগিক মুনাফার হার নির্ণয়"""
    r, P = rc([5, 10, 20, 25]), ri(1, 25) * 400
    A = Fraction(P * (100 + r) ** 2, 10000)
    if A.denominator != 1:
        raise ValueError
    return mcq(f"যৌগিক মুনাফায় {P} টাকা ২ বছরে সবৃদ্ধিমূল {int(A)} টাকা হলে বার্ষিক মুনাফার হার কত?", r, unit="%",
               sol=f"({int(A)}/{P}) = (1+r/100)² ⟹ r = {r}%")


if __name__ == "__main__":
    run(TITLE)
