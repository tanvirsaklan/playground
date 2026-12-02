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

TITLE = "১০। সরল ও দ্বিঘাত (দ্বিপদী) অসমতা"


def inter(a, b): return f"{a} < x < {b}"


@gen
def linear_ineq():
    """ax + b > c এর সমাধান"""
    a, b, c = rc([2, 3, 4, 5, -2, -3, -4, -5]), ri(-10, 10), ri(-20, 20)
    gt = rc([True, False])
    k = Fraction(c - b, a)
    flip = a < 0
    sym = ">" if gt else "<"
    ans_sym = ("<" if gt else ">") if flip else sym
    op = {">": "<", "<": ">"}
    ok = f"x {ans_sym} {fmt(k)}"
    wr = [f"x {op[ans_sym]} {fmt(k)}", f"x {ans_sym} {fmt(-k)}", f"x {op[ans_sym]} {fmt(-k)}", f"x {ans_sym} {fmt(k + 1)}"]
    return mcq(f"{pol([a, b])} {sym} {c} অসমতার সমাধান কোনটি?", ok, wr, sol=f"{'ঋণাত্মক সংখ্যা দ্বারা ভাগে চিহ্ন উল্টে যায়; ' if flip else ''}x {ans_sym} {fmt(k)}")


@gen
def smallest_integer():
    """ক্ষুদ্রতম/বৃহত্তম পূর্ণসংখ্যা সমাধান"""
    a, b, c = ri(2, 6), ri(-10, 10), ri(5, 40)
    k = Fraction(c - b, a)
    if rc([True, False]):
        v = math.floor(k) + 1
        return mcq(f"{pol([a, b])} > {c} অসমতার ক্ষুদ্রতম পূর্ণসংখ্যা সমাধান কত?", v, sol=f"x > {fmt(k)}")
    v = math.ceil(k) - 1
    return mcq(f"{pol([a, b])} < {c} অসমতার বৃহত্তম পূর্ণসংখ্যা সমাধান কত?", v, sol=f"x < {fmt(k)}")


@gen
def count_positive():
    """ধনাত্মক পূর্ণসংখ্যার সংখ্যা"""
    a, b, c = ri(2, 5), ri(-5, 10), ri(20, 80)
    k = Fraction(c - b, a)
    v = max(math.floor(k), 0)
    if v == 0:
        raise ValueError
    return mcq(f"{pol([a, b])} ≤ {c} অসমতার ধনাত্মক পূর্ণসংখ্যা সমাধান কয়টি?", v, sol=f"x ≤ {fmt(k)}; ধনাত্মক পূর্ণসংখ্যা: ১ থেকে {v}")


@gen
def abs_ineq():
    """পরমমান অসমতা"""
    a, b = ri(-6, 8), ri(2, 7)
    sg = f"{'−' if a > 0 else '+'} {abs(a)}" if a != 0 else ""
    expr = f"|x {sg}|" if a != 0 else "|x|"
    t = ri(1, 2)
    if t == 1:
        ok = inter(a - b, a + b)
        wr = [inter(-a - b, -a + b), f"x < {a - b} অথবা x > {a + b}", inter(a, a + b), inter(a - b - 1, a + b + 1)]
        return mcq(f"{expr} < {b} অসমতার সমাধান কোনটি?", ok, wr, sol=f"{a - b} < x < {a + b}")
    return mcq(f"{expr} ≤ {b} অসমতার পূর্ণসংখ্যা সমাধান কয়টি?", 2 * b + 1, sol=f"{a - b} ≤ x ≤ {a + b}")


@gen
def quad_ineq():
    """দ্বিঘাত অসমতা"""
    p, q = random.sample(range(-8, 9), 2)
    p, q = min(p, q), max(p, q)
    sgn = lambda n: f"{'−' if n > 0 else '+'} {abs(n)}" if n != 0 else ""
    poly = pol([1, -(p + q), p * q])
    if rc([True, False]):
        ok = inter(p, q)
        wr = [f"x < {p} অথবা x > {q}", inter(-q, -p), f"x < {-q} অথবা x > {-p}", inter(p - 1, q + 1)]
        return mcq(f"{poly} < 0 অসমতার সমাধান কোনটি?", ok, wr, sol=f"({'x' + ' ' + sgn(p)})(x {sgn(q)}) < 0 ⟹ {p} < x < {q}")
    ok = f"x < {p} অথবা x > {q}"
    wr = [inter(p, q), f"x < {-q} অথবা x > {-p}", inter(-q, -p), f"x ≤ {p} অথবা x ≥ {q}"]
    return mcq(f"{poly} > 0 অসমতার সমাধান কোনটি?", ok, wr, sol=f"{p} ও {q} এর বাইরের অংশ")


@gen
def square_ineq():
    """x² < k এর সমাধান"""
    k = ri(2, 12)
    ok = inter(-k, k)
    if rc([True, False]):
        return mcq(f"x² < {k * k} অসমতার সমাধান কোনটি?", ok, [f"x < {k}", f"x > {k}", f"x < −{k} অথবা x > {k}"], sol=f"|x| < {k}")
    ok2 = f"x < −{k} অথবা x > {k}"
    return mcq(f"x² > {k * k} অসমতার সমাধান কোনটি?", ok2, [inter(-k, k), f"x > {k}", f"x < {k}"], sol=f"|x| > {k}")


@gen
def quad_int_count():
    """দ্বিঘাত অসমতায় পূর্ণসংখ্যা"""
    p, q = random.sample(range(-8, 9), 2)
    p, q = min(p, q), max(p, q)
    if q - p < 2:
        raise ValueError
    poly = pol([1, -(p + q), p * q])
    return mcq(f"{poly} ≤ 0 অসমতার সমাধান সেটে কয়টি পূর্ণসংখ্যা আছে?", q - p + 1, sol=f"{p} ≤ x ≤ {q}")


@gen
def compound_ineq():
    """যুগ্ম অসমতা"""
    a, b = ri(2, 5), ri(-5, 5)
    lo, hi = ri(-4, 3), None
    hi = lo + ri(2, 6)
    L, H = a * lo + b, a * hi + b
    ok = inter(lo, hi)
    wr = [inter(L, H), inter(lo - 1, hi), inter(lo, hi + 1), inter(-hi, -lo)]
    return mcq(f"{L} < {pol([a, b])} < {H} হলে x এর সমাধান কোনটি?", ok, wr, sol=f"{L} − ({b}) < {a}x < {H} − ({b})")


@gen
def property_ineq():
    """অসমতার মৌলিক ধর্ম"""
    a, b = ri(5, 15), ri(1, 4)
    c = -ri(2, 5)
    ok = f"{a}×({c}) < {b}×({c})"
    wr = [f"{a}×({c}) > {b}×({c})", f"{a} + ({c}) < {b} + ({c})", f"{a}/({c}) > {b}/({c})"]
    return mcq(f"a = {a}, b = {b}, c = {c} এবং a > b হলে নিচের কোনটি সত্য?", ok, wr, sol="ঋণাত্মক সংখ্যা দিয়ে গুণ/ভাগ করলে অসমতার চিহ্ন উল্টে যায়")


@gen
def am_gm_min():
    """x + k/x এর সর্বনিম্ন মান"""
    r = ri(1, 9)
    return mcq(f"x > 0 হলে x + {r * r}/x এর ক্ষুদ্রতম মান কত?", 2 * r, sol=f"AM ≥ GM ⟹ x + {r * r}/x ≥ 2√{r * r} = {2 * r}")


if __name__ == "__main__":
    run(TITLE)
