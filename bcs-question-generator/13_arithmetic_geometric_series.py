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

TITLE = "১৩। সমান্তর ও গুণোত্তর অনুক্রম ও ধারা"


def seq(a, d, k=4):
    return ", ".join(str(a + i * d) for i in range(k)) + ", ..."


@gen
def ap_nth():
    """সমান্তর ধারার n তম পদ"""
    a, d, n = ri(-5, 20), ri(2, 9), ri(8, 40)
    return mcq(f"{seq(a, d)} সমান্তর অনুক্রমটির {n}তম পদ কত?", a + (n - 1) * d, sol=f"a + (n−1)d = {a} + {n - 1}×{d}")


@gen
def ap_sum():
    """সমান্তর ধারার n পদের সমষ্টি"""
    a, d, n = ri(1, 15), ri(1, 8), ri(5, 30)
    S = n * (2 * a + (n - 1) * d) // 2
    return mcq(f"{seq(a, d)} ধারাটির প্রথম {n}টি পদের সমষ্টি কত?", S, sol=f"n/2 × (2a + (n−1)d) = {n}/2 × {2 * a + (n - 1) * d}")


@gen
def ap_find_n():
    """শেষ পদ থেকে পদসংখ্যা"""
    a, d, n = ri(1, 20), ri(2, 9), ri(8, 40)
    l = a + (n - 1) * d
    return mcq(f"{seq(a, d, 3)} {l} সমান্তর ধারাটির পদসংখ্যা কত?", n, sol=f"n = (l − a)/d + 1 = ({l}−{a})/{d} + 1")


@gen
def ap_sum_first_last():
    """প্রথম ও শেষ পদ দিয়ে সমষ্টি"""
    a, d, n = ri(1, 15), ri(1, 8), ri(6, 40)
    l = a + (n - 1) * d
    S = Fraction(n * (a + l), 2)
    if S.denominator != 1:
        raise ValueError
    return mcq(f"একটি সমান্তর ধারার প্রথম পদ {a}, শেষ পদ {l} এবং পদসংখ্যা {n} হলে ধারাটির সমষ্টি কত?", int(S), sol=f"n(a+l)/2 = {n}×{a + l}/2")


@gen
def natural_series_formula():
    """স্বাভাবিক সংখ্যার বর্গ/ঘনের সমষ্টি"""
    n = ri(5, 20)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"১² + ২² + ৩² + ... + {n}² এর মান কত?".replace("১", "1").replace("২", "2").replace("৩", "3"), n * (n + 1) * (2 * n + 1) // 6, sol="n(n+1)(2n+1)/6")
    if t == 2:
        return mcq(f"1³ + 2³ + 3³ + ... + {n}³ এর মান কত?", (n * (n + 1) // 2) ** 2, sol="[n(n+1)/2]²")
    return mcq(f"1 + 3 + 5 + ... + {2 * n - 1} (বিজোড় সংখ্যার ধারা) এর মান কত?", n * n, sol=f"প্রথম {n}টি বিজোড় সংখ্যার যোগফল = {n}²")


@gen
def gp_nth():
    """গুণোত্তর ধারার n তম পদ"""
    a, r, n = ri(1, 5), rc([2, 3, -2]), ri(4, 8)
    terms = ", ".join(str(a * r ** i) for i in range(4))
    return mcq(f"{terms}, ... গুণোত্তর অনুক্রমটির {n}তম পদ কত?", a * r ** (n - 1), sol=f"ar^(n−1) = {a}×({r})^{n - 1}")


@gen
def gp_sum():
    """গুণোত্তর ধারার সমষ্টি"""
    a, r, n = ri(1, 5), rc([2, 3]), ri(4, 9)
    S = a * (r ** n - 1) // (r - 1)
    terms = ", ".join(str(a * r ** i) for i in range(3))
    return mcq(f"{terms}, ... গুণোত্তর ধারাটির প্রথম {n}টি পদের সমষ্টি কত?", S, sol=f"a(r^n − 1)/(r − 1) = {a}({r}^{n} − 1)/{r - 1}")


@gen
def gp_infinite():
    """অসীম গুণোত্তর ধারার সমষ্টি"""
    r = rc([Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(2, 3), Fraction(3, 4), Fraction(1, 5)])
    a = ri(1, 9) * r.denominator
    S = Fraction(a) / (1 - r)
    ts = ", ".join(fmt(a * r ** i) for i in range(3))
    return mcq(f"{ts}, ... অসীম গুণোত্তর ধারাটির সমষ্টি কত?", S, sol=f"a/(1−r) = {a}/(1 − {fmt(r)})")


@gen
def gp_common_ratio():
    """দুই পদ থেকে সাধারণ অনুপাত"""
    a, r = ri(1, 4), rc([2, 3, 4, -2, -3])
    return mcq(f"একটি গুণোত্তর ধারার তৃতীয় পদ {a * r ** 2} এবং ষষ্ঠ পদ {a * r ** 5}। সাধারণ অনুপাত কত?", r, sol=f"r³ = {a * r ** 5}/{a * r ** 2} = {r ** 3}")


@gen
def ap_two_terms():
    """দুইটি পদ থেকে প্রথম পদ/সাধারণ অন্তর"""
    a, d = ri(-5, 20), ri(2, 9)
    p, q = ri(2, 6), ri(7, 15)
    t = ri(1, 3)
    base = f"একটি সমান্তর ধারার {p}ম পদ {a + (p - 1) * d} এবং {q}তম পদ {a + (q - 1) * d}।"
    if t == 1:
        return mcq(base + " সাধারণ অন্তর কত?", d, sol=f"d = ({a + (q - 1) * d} − {a + (p - 1) * d})/({q} − {p})")
    if t == 2:
        return mcq(base + " প্রথম পদ কত?", a, sol=f"d = {d}; a = {a + (p - 1) * d} − {p - 1}×{d}")
    n = ri(16, 25)
    return mcq(base + f" {n}তম পদ কত?", a + (n - 1) * d, sol=f"a = {a}, d = {d}")


@gen
def three_consecutive_ap():
    """তিনটি সমান্তর সংখ্যা"""
    a, d = ri(3, 30), ri(1, 6)
    return mcq(f"সমান্তর ধারাভুক্ত তিনটি সংখ্যার যোগফল {3 * a} এবং সাধারণ অন্তর {d}। ক্ষুদ্রতম সংখ্যাটি কত?", a - d, sol=f"মধ্যম সংখ্যা = {3 * a}/3 = {a}")


@gen
def multiples_sum():
    """নির্দিষ্ট সংখ্যার গুণিতকের যোগফল"""
    k, N = ri(3, 12), rc([50, 100, 200, 500])
    m = N // k
    S = k * m * (m + 1) // 2
    return mcq(f"১ থেকে {N} পর্যন্ত {k} দ্বারা বিভাজ্য সংখ্যাগুলোর যোগফল কত?".replace("১", "1"), S, sol=f"{k}(1+2+...+{m}) = {k}×{m}({m}+1)/2")


@gen
def savings_ap():
    """সঞ্চয় (সমান্তর ধারার প্রয়োগ)"""
    a, d, n = ri(2, 10) * 100, ri(1, 5) * 50, ri(6, 24)
    S = n * (2 * a + (n - 1) * d) // 2
    return mcq(f"একজন প্রথম মাসে {a} টাকা জমায় এবং প্রতি মাসে আগের মাসের চেয়ে {d} টাকা বেশি জমায়। {n} মাসে মোট কত টাকা জমাবে?", S, unit="টাকা",
               sol=f"n/2 × (2a+(n−1)d) = {n}/2 × {2 * a + (n - 1) * d}")


@gen
def geometric_mean():
    """গুণোত্তর গড়"""
    a, k = ri(1, 6), ri(2, 6)
    return mcq(f"{a * a} ও {a * k * k * 1} এর গুণোত্তর গড় কত? (ধনাত্মক)".replace(f"{a * k * k * 1}", f"{k * k * 1 * 1}") if False else
               f"{a} ও {a * k * k} এর গুণোত্তর গড় কত?", a * k, sol=f"√({a}×{a * k * k}) = {a * k}")


if __name__ == "__main__":
    run(TITLE)
