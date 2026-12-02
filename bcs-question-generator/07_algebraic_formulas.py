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

TITLE = "৭। বীজগাণিতিক সূত্রাবলি"


@gen
def sum_prod_square_sum():
    """a+b ও ab থেকে a²+b²"""
    a, b = ri(1, 12), ri(1, 12)
    s, p = a + b, a * b
    return mcq(f"a + b = {s} এবং ab = {p} হলে a² + b² এর মান কত?", a * a + b * b, sol=f"a²+b² = (a+b)² − 2ab = {s}² − 2×{p}")


@gen
def diff_prod_square_sum():
    """a−b ও ab থেকে a²+b²"""
    a, b = ri(2, 14), ri(1, 12)
    if a <= b:
        raise ValueError
    return mcq(f"a − b = {a - b} এবং ab = {a * b} হলে a² + b² এর মান কত?", a * a + b * b, sol=f"a²+b² = (a−b)² + 2ab = {(a - b) ** 2} + {2 * a * b}")


@gen
def prod_from_sum_diff():
    """a+b ও a−b থেকে ab"""
    a, b = ri(2, 20), ri(1, 15)
    if a <= b:
        raise ValueError
    return mcq(f"a + b = {a + b} এবং a − b = {a - b} হলে ab এর মান কত?", a * b, sol=f"ab = [(a+b)² − (a−b)²]/4 = ({(a + b) ** 2} − {(a - b) ** 2})/4")


@gen
def x_plus_inv():
    """x + 1/x সংক্রান্ত"""
    k = ri(3, 9)
    t = ri(1, 4)
    if t == 1:
        return mcq(f"x + 1/x = {k} হলে x² + 1/x² এর মান কত?", k * k - 2, sol=f"x²+1/x² = ({k})² − 2")
    if t == 2:
        return mcq(f"x − 1/x = {k} হলে x² + 1/x² এর মান কত?", k * k + 2, sol=f"x²+1/x² = ({k})² + 2")
    if t == 3:
        return mcq(f"x + 1/x = {k} হলে x³ + 1/x³ এর মান কত?", k ** 3 - 3 * k, sol=f"x³+1/x³ = {k}³ − 3×{k}")
    return mcq(f"x + 1/x = {k} হলে (x − 1/x)² এর মান কত?", k * k - 4, sol=f"(x−1/x)² = (x+1/x)² − 4 = {k}² − 4")


@gen
def cube_sum():
    """a³+b³ ও a³−b³"""
    a, b = ri(2, 9), ri(1, 8)
    if a <= b:
        raise ValueError
    if rc([True, False]):
        return mcq(f"a + b = {a + b} এবং ab = {a * b} হলে a³ + b³ এর মান কত?", a ** 3 + b ** 3, sol=f"(a+b)³ − 3ab(a+b) = {(a + b) ** 3} − 3×{a * b}×{a + b}")
    return mcq(f"a − b = {a - b} এবং ab = {a * b} হলে a³ − b³ এর মান কত?", a ** 3 - b ** 3, sol=f"(a−b)³ + 3ab(a−b) = {(a - b) ** 3} + 3×{a * b}×{a - b}")


@gen
def numeric_square():
    """সূত্র প্রয়োগে সংখ্যার বর্গ/গুণফল"""
    t = ri(1, 3)
    if t == 1:
        n = rc([98, 99, 101, 102, 103, 97, 199, 201, 49, 51])
        return mcq(f"({n})² এর মান কত?", n * n, sol=f"({n})² = {n * n}")
    if t == 2:
        a, b = ri(51, 99), ri(11, 49)
        return mcq(f"{a}² − {b}² এর মান কত?", a * a - b * b, sol=f"({a}+{b})({a}−{b}) = {a + b}×{a - b}")
    a, b = ri(2, 20) * 5, ri(1, 9)
    return mcq(f"{a + b} × {a - b} এর মান কত?", a * a - b * b, sol=f"({a})² − ({b})² = {a * a - b * b}")


@gen
def expand_xab():
    """(x+a)(x+b) এর বিস্তৃতি"""
    a, b = ri(-9, 9), ri(-9, 9)
    if a == 0 or b == 0:
        raise ValueError
    def f(u, v): return pol([1, u + v, u * v])
    sg = lambda n: f"{'+' if n > 0 else '−'} {abs(n)}"
    ok = f(a, b)
    wr = [f(-a, -b), f(a, -b), f(a + 1, b), pol([1, a + b, -a * b])]
    return mcq(f"(x {sg(a)})(x {sg(b)}) এর বিস্তৃতি কোনটি?", ok, wr, sol="(x+a)(x+b) = x² + (a+b)x + ab")


@gen
def three_var_square():
    """a+b+c ও ab+bc+ca থেকে a²+b²+c²"""
    a, b, c = ri(1, 9), ri(1, 9), ri(1, 9)
    return mcq(f"a + b + c = {a + b + c} এবং ab + bc + ca = {a * b + b * c + c * a} হলে a² + b² + c² এর মান কত?", a * a + b * b + c * c,
               sol=f"(a+b+c)² − 2(ab+bc+ca) = {(a + b + c) ** 2} − {2 * (a * b + b * c + c * a)}")


@gen
def zero_sum_cube():
    """a+b+c=0 হলে ঘনের সমষ্টি"""
    a, b = ri(1, 9), ri(1, 9)
    c = -(a + b)
    return mcq(f"a + b + c = 0 এবং abc = {a * b * c} হলে a³ + b³ + c³ এর মান কত?", 3 * a * b * c, sol="a+b+c=0 হলে a³+b³+c³ = 3abc")


@gen
def sq_diff():
    """(a+b)² − (a−b)² সূত্র"""
    a, b = ri(2, 15), ri(2, 15)
    return mcq(f"a = {a}, b = {b} হলে (a + b)² − (a − b)² এর মান কত?", 4 * a * b, sol=f"4ab = 4×{a}×{b}")


@gen
def sum_sq_find_sum():
    """a²+b² ও ab থেকে a+b"""
    a, b = ri(1, 12), ri(1, 12)
    return mcq(f"a, b ধনাত্মক, a² + b² = {a * a + b * b} এবং ab = {a * b} হলে a + b এর মান কত?", a + b,
               sol=f"(a+b)² = {a * a + b * b} + {2 * a * b} = {(a + b) ** 2}")


@gen
def surd_form():
    """x = n + √(n²−1) ধরনের সমস্যা"""
    n = ri(2, 6)
    return mcq(f"x = {n} + √{n * n - 1} হলে x + 1/x এর মান কত?", 2 * n, sol=f"1/x = {n} − √{n * n - 1}; যোগ করে {2 * n}")


@gen
def surd_sq():
    """x = n + √(n²−1) হলে x²+1/x²"""
    n = ri(2, 6)
    return mcq(f"x = {n} + √{n * n - 1} হলে x² + 1/x² এর মান কত?", 4 * n * n - 2, sol=f"x+1/x = {2 * n}; x²+1/x² = {4 * n * n} − 2")


if __name__ == "__main__":
    run(TITLE)
