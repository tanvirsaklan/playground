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

TITLE = "৮। বহুপদী উৎপাদক"


def lin(p, v="x"):
    return f"({v} {'+' if p > 0 else '−'} {abs(p)})"


def fac2(p, q):
    return lin(p) + lin(q)


def _fac_options(p, q):
    ok = fac2(p, q)
    cand = [(-p, -q), (p, -q), (-p, q), (p + 1, q - 1), (p * 2, q), (q + 1, p)]
    wr = []
    for u, v in cand:
        if u and v and fac2(u, v) != ok and fac2(v, u) != ok:
            wr.append(fac2(u, v))
    return ok, wr


@gen
def monic_quadratic():
    """x² + bx + c এর উৎপাদক"""
    p, q = ri(-9, 9), ri(-9, 9)
    if p == 0 or q == 0 or p == q:
        raise ValueError
    ok, wr = _fac_options(p, q)
    return mcq(f"{pol([1, p + q, p * q])} এর উৎপাদক কোনটি?", ok, wr, sol=f"{p}+{q} = {p + q}, {p}×{q} = {p * q}")


@gen
def general_quadratic():
    """ax² + bx + c এর উৎপাদক"""
    m, n, p, q = ri(1, 4), ri(1, 4), ri(-6, 6), ri(-6, 6)
    if m == n == 1 or p == 0 or q == 0:
        raise ValueError
    f = lambda m_, p_, n_, q_: f"({m_ if m_ > 1 else ''}x {'+' if p_ > 0 else '−'} {abs(p_)})({n_ if n_ > 1 else ''}x {'+' if q_ > 0 else '−'} {abs(q_)})"
    poly = pol([m * n, m * q + n * p, p * q])
    ok = f(m, p, n, q)
    wr = [f(m, -p, n, -q), f(m, q, n, p) if (m, q, n, p) != (m, p, n, q) and (m != n or p != q) else f(m, p + 1, n, q),
          f(m, -q, n, p), f(m, p, n, -q)]
    if m == n and p == q:
        raise ValueError
    return mcq(f"{poly} এর একটি উৎপাদকবিশ্লেষণ কোনটি?", ok, wr, sol="মধ্যপদ বিভক্তি করে উৎপাদকে বিশ্লেষণ")


@gen
def diff_squares():
    """দুই বর্গের অন্তর"""
    a, b = ri(1, 6), ri(1, 9)
    v = rc(["x", "a", "y"])
    ok = f"({a if a > 1 else ''}{v} + {b})({a if a > 1 else ''}{v} − {b})"
    wr = [f"({a if a > 1 else ''}{v} − {b})²", f"({a if a > 1 else ''}{v} + {b})²", f"({a * a}{v} + {b})({a * a}{v} − {b})"]
    return mcq(f"{pol([a * a, 0, -b * b], v)} এর উৎপাদক কোনটি?", ok, wr, sol="a²−b² = (a+b)(a−b)")


@gen
def sum_diff_cubes():
    """ঘনের সমষ্টি/অন্তর"""
    a, plus = ri(2, 6), rc([True, False])
    s = "+" if plus else "−"
    o = "−" if plus else "+"
    ok = f"(x {s} {a})(x² {o} {a}x + {a * a})"
    wr = [f"(x {o} {a})(x² {s} {a}x + {a * a})", f"(x {s} {a})(x² {s} {a}x + {a * a})", f"(x {s} {a})(x² {o} {a}x − {a * a})"]
    return mcq(f"x³ {s} {a ** 3} এর উৎপাদক কোনটি?", ok, wr, sol=f"a³{s}b³ = (a{s}b)(a² {o} ab + b²)")


@gen
def remainder_thm():
    """ভাগশেষ উপপাদ্য"""
    cs = [ri(1, 3), ri(-6, 6), ri(-6, 6), ri(-9, 9)]
    a = ri(-3, 3)
    if a == 0:
        raise ValueError
    r = sum(c * a ** (3 - i) for i, c in enumerate(cs))
    return mcq(f"{pol(cs)} কে (x {'−' if a > 0 else '+'} {abs(a)}) দ্বারা ভাগ করলে ভাগশেষ কত?", r, sol=f"f({a}) = {r}")


@gen
def factor_thm_k():
    """উৎপাদক উপপাদ্য - k নির্ণয়"""
    a, b = ri(1, 6), ri(-6, 6)
    if b == 0:
        raise ValueError
    f_ = f"x² + kx {'+' if a * b > 0 else '−'} {abs(a * b)}"
    return mcq(f"{f_} এর একটি উৎপাদক (x − {a}) হলে k এর মান কত?", -(a + b), sol=f"x = {a} বসিয়ে {a}² + {a}k + ({a * b}) = 0 ⟹ k = {-(a + b)}")


@gen
def which_factor():
    """কোনটি উৎপাদক"""
    rts = random.sample(range(-4, 7), 3)
    cs = [1, -sum(rts), rts[0] * rts[1] + rts[1] * rts[2] + rts[0] * rts[2], -rts[0] * rts[1] * rts[2]]
    non = [c for c in range(-6, 8) if c not in rts and c != 0]
    r = rc(rts)
    if r == 0:
        raise ValueError
    ok = lin(-r)
    wr = [lin(-c) for c in random.sample(non, 3) if c != 0]
    return mcq(f"নিচের কোনটি {pol(cs)} এর একটি উৎপাদক?", ok, wr, sol=f"x = {r} বসালে মান 0 হয়")


@gen
def perfect_sq_k():
    """পূর্ণবর্গ হওয়ার শর্ত"""
    h = ri(2, 12)
    if rc([True, False]):
        return mcq(f"x² + {2 * h}x + k একটি পূর্ণবর্গ রাশি হলে k এর মান কত?", h * h, sol=f"k = ({2 * h}/2)² = {h * h}")
    return mcq(f"x² − {2 * h}x + k একটি পূর্ণবর্গ রাশি হলে k এর মান কত?", h * h, sol=f"k = ({2 * h}/2)² = {h * h}")


@gen
def degree():
    """বহুপদীর ঘাত ও পদসংখ্যা"""
    m, n = ri(2, 4), ri(2, 5)
    A, B = pol([1] + [ri(1, 5) for _ in range(m)]), pol([1] + [ri(1, 5) for _ in range(n)])
    return mcq(f"({A})({B}) বহুপদীটির ঘাত কত?", m + n, sol=f"{m} + {n} = {m + n}")


@gen
def gcd_poly():
    """সাধারণ উৎপাদক (গ.সা.গু)"""
    a, b, c = random.sample([1, 2, 3, 4, 5, 6], 3)
    f1 = pol([1, a + b, a * b])
    f2 = pol([1, a + c, a * c])
    return mcq(f"{f1} এবং {f2} এর সাধারণ উৎপাদক (গ.সা.গু) কোনটি?", lin(a), [lin(b), lin(c), lin(-a)], sol=f"{f1} = {fac2(a, b)}; {f2} = {fac2(a, c)}")


if __name__ == "__main__":
    run(TITLE)
