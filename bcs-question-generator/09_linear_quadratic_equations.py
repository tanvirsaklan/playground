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

TITLE = "৯। সরল ও দ্বিঘাত (দ্বিপদী) সমীকরণ"


def ax(a, v="x"):
    return f"{'' if a == 1 else '−' if a == -1 else a}{v}"


@gen
def linear_basic():
    """ax + b = c ধরনের সমীকরণ"""
    x, a, b = ri(-12, 20), ri(2, 9), ri(-20, 20)
    c = a * x + b
    return mcq(f"{pol([a, b])} = {c} হলে x এর মান কত?", x, sol=f"{a}x = {c} − ({b}); x = {x}")


@gen
def linear_both_sides():
    """দুই পক্ষে x আছে এমন সমীকরণ"""
    x, a, c = ri(-10, 15), ri(2, 9), ri(1, 9)
    if a == c:
        raise ValueError
    b, d = ri(-15, 15), 0
    d = a * x + b - c * x
    return mcq(f"{a}x + {b} = {c}x + ({d}) হলে x = ?", x, sol=f"({a} − {c})x = {d} − ({b}) ⟹ x = {x}")


@gen
def linear_fraction():
    """ভগ্নাংশযুক্ত সমীকরণ"""
    a, b = random.sample([2, 3, 4, 5, 6], 2)
    x = lcm(a, b) * ri(1, 5)
    c = Fraction(x, a) + Fraction(x, b)
    if c.denominator != 1:
        raise ValueError
    return mcq(f"x/{a} + x/{b} = {int(c)} হলে x এর মান কত?", x, sol=f"x × ({a}+{b})/{a * b} = {int(c)} ⟹ x = {x}")


@gen
def quad_roots():
    """দ্বিঘাত সমীকরণের মূল"""
    p, q = ri(-9, 9), ri(-9, 9)
    if p == q or p == 0 or q == 0:
        raise ValueError
    eq = pol([1, -(p + q), p * q])
    which = rc(["বৃহত্তম", "ক্ষুদ্রতম"])
    v = max(p, q) if which == "বৃহত্তম" else min(p, q)
    return mcq(f"{eq} = 0 সমীকরণের {which} মূল কত?", v, sol=f"মূল দুইটি {p} ও {q}")


@gen
def sum_prod_roots():
    """মূলদ্বয়ের যোগফল ও গুণফল"""
    a, b, c = ri(1, 4), ri(-12, 12), ri(-12, 12)
    if b == 0 or c == 0:
        raise ValueError
    if rc([True, False]):
        return mcq(f"{pol([a, b, c])} = 0 সমীকরণের মূলদ্বয়ের যোগফল কত?", Fraction(-b, a), sol=f"−b/a = {fmt(Fraction(-b, a))}")
    return mcq(f"{pol([a, b, c])} = 0 সমীকরণের মূলদ্বয়ের গুণফল কত?", Fraction(c, a), sol=f"c/a = {fmt(Fraction(c, a))}")


@gen
def alpha_beta():
    """α, β সংক্রান্ত রাশি"""
    p, q = ri(1, 9), ri(1, 9)
    s, pr = p + q, p * q
    eq = pol([1, -s, pr])
    t = ri(1, 2)
    if t == 1:
        return mcq(f"{eq} = 0 সমীকরণের মূল α ও β হলে α² + β² এর মান কত?", p * p + q * q, sol=f"(α+β)² − 2αβ = {s}² − 2×{pr}")
    return mcq(f"{eq} = 0 সমীকরণের মূল α ও β হলে 1/α + 1/β এর মান কত?", Fraction(s, pr), sol=f"(α+β)/αβ = {s}/{pr}")


@gen
def find_k_given_root():
    """একটি মূল দেওয়া থাকলে k নির্ণয়"""
    r, s = ri(1, 8), ri(-8, 8)
    if s == 0:
        raise ValueError
    c = r * s
    return mcq(f"x² + kx {'+' if c > 0 else '−'} {abs(c)} = 0 সমীকরণের একটি মূল {r} হলে k এর মান কত?", -(r + s), sol=f"{r}² + {r}k + ({c}) = 0 ⟹ k = {-(r + s)}")


@gen
def discriminant():
    """নিশ্চায়ক ও মূলের প্রকৃতি"""
    a, b, c = ri(1, 5), ri(-9, 9), ri(-9, 9)
    D = b * b - 4 * a * c
    if rc([True, False]):
        return mcq(f"{pol([a, b, c])} = 0 সমীকরণের নিশ্চায়ক (b²−4ac) এর মান কত?", D, sol=f"({b})² − 4×{a}×({c}) = {D}")
    nature = "মূলদ্বয় বাস্তব, অসমান ও মূলদ" if D > 0 and math.isqrt(D) ** 2 == D else "মূলদ্বয় বাস্তব, অসমান ও অমূলদ" if D > 0 else "মূলদ্বয় বাস্তব ও সমান" if D == 0 else "মূলদ্বয় জটিল (অবাস্তব)"
    allv = ["মূলদ্বয় বাস্তব, অসমান ও মূলদ", "মূলদ্বয় বাস্তব, অসমান ও অমূলদ", "মূলদ্বয় বাস্তব ও সমান", "মূলদ্বয় জটিল (অবাস্তব)"]
    return mcq(f"{pol([a, b, c])} = 0 সমীকরণের মূলদ্বয়ের প্রকৃতি কী?", nature, [v for v in allv if v != nature], sol=f"নিশ্চায়ক D = {D}")


@gen
def equal_roots():
    """সমান মূলের শর্ত"""
    h = ri(2, 9)
    return mcq(f"x² + kx + {h * h} = 0 সমীকরণের মূলদ্বয় সমান হলে k এর ধনাত্মক মান কত?", 2 * h, sol=f"k² = 4×{h * h} ⟹ k = {2 * h}")


@gen
def number_problem():
    """সংখ্যা সংক্রান্ত সমস্যা"""
    n = ri(3, 20)
    t = ri(1, 2)
    if t == 1:
        return mcq(f"দুইটি ক্রমিক ধনাত্মক পূর্ণসংখ্যার গুণফল {n * (n + 1)}। সংখ্যা দুইটির বড়টি কত?", n + 1, sol=f"x(x+1) = {n * (n + 1)} ⟹ x = {n}")
    return mcq(f"একটি ধনাত্মক সংখ্যার বর্গ ও সংখ্যাটির যোগফল {n * n + n} হলে সংখ্যাটি কত?", n, sol=f"x² + x = {n * n + n} ⟹ x = {n}")


@gen
def rectangle_problem():
    """আয়তক্ষেত্রের দৈর্ঘ্য-প্রস্থ সমস্যা"""
    w, d = ri(3, 20), ri(1, 8)
    return mcq(f"একটি আয়তাকার মাঠের দৈর্ঘ্য প্রস্থ অপেক্ষা {d} মিটার বেশি এবং ক্ষেত্রফল {w * (w + d)} বর্গমিটার। মাঠের প্রস্থ কত?", w, unit="মিটার",
               sol=f"x(x+{d}) = {w * (w + d)} ⟹ x = {w}")


@gen
def age_problem():
    """বয়স সংক্রান্ত সরল সমীকরণ"""
    S, a, b = ri(5, 20), ri(4, 7), ri(2, 3)
    if a <= b:
        raise ValueError
    t = Fraction(S * (a - b), b - 1)
    if t.denominator != 1 or t <= 0:
        raise ValueError
    t = int(t)
    return mcq(f"পিতার বয়স পুত্রের বয়সের {a} গুণ। {t} বছর পর পিতার বয়স পুত্রের বয়সের {b} গুণ হবে। পুত্রের বর্তমান বয়স কত?", S, unit="বছর",
               sol=f"{a}x + {t} = {b}(x + {t}) ⟹ x = {S}")


@gen
def reciprocal_eq():
    """x + 1/x = k ধরনের সমীকরণ"""
    p, q = random.sample(range(1, 7), 2)
    if gcd(p, q) != 1:
        raise ValueError
    big = max(p, q)
    return mcq(f"x + 1/x = {fmt(Fraction(p * p + q * q, p * q))} সমীকরণের বৃহত্তর মূল কত?", Fraction(max(p, q), min(p, q)),
               sol=f"মূল দুইটি {p}/{q} ও {q}/{p}")


if __name__ == "__main__":
    run(TITLE)
