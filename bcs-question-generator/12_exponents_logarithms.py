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

TITLE = "১২। সূচক ও লগারিদম"


def P(b, n): return f"{b}{sup(n)}"


@gen
def index_laws():
    """সূচকের নিয়ম (গুণ/ভাগ/ঘাতের ঘাত)"""
    b = rc([2, 3, 5, 7])
    t = ri(1, 3)
    m, n, k = ri(2, 9), ri(2, 9), ri(2, 5)
    if t == 1:
        return mcq(f"{P(b, m)} × {P(b, n)} = {b}{sup('n')} হলে n এর মান কত?", m + n, sol=f"সূচক যোগ: {m}+{n}")
    if t == 2:
        if m <= n:
            m, n = n + 1, m
        return mcq(f"{P(b, m)} ÷ {P(b, n)} = {b}{sup('n')} হলে n এর মান কত?", m - n, sol=f"সূচক বিয়োগ: {m}−{n}")
    return mcq(f"({P(b, m)}){sup(k)} = {b}{sup('n')} হলে n এর মান কত?", m * k, sol=f"সূচক গুণ: {m}×{k}")


@gen
def value_powers():
    """সূচকের মান নির্ণয় (ঋণাত্মক/ভগ্নাংশ সূচক)"""
    t = ri(1, 4)
    if t == 1:
        a, n = rc([2, 3, 4, 5]), ri(2, 4)
        return mcq(f"({fmt(Fraction(1, a))}){sup(-n)} এর মান কত?", a ** n, sol=f"({a})^{n} = {a ** n}")
    if t == 2:
        r, k = rc([2, 3, 4, 5]), rc([2, 3])
        n = r ** k
        m = ri(1, 3) if k == 2 else ri(1, 2)
        return mcq(f"{n} এর {m}/{k} ঘাতের মান ({n}^({m}/{k})) কত?", r ** m, sol=f"{n} = {r}^{k}; ({r}^{k})^({m}/{k}) = {r ** m}")
    if t == 3:
        b = ri(2, 9)
        return mcq(f"{b}⁰ + {b}¹ + {b}{sup(-1)}×{b} এর মান কত?", 1 + b + 1, sol=f"1 + {b} + 1")
    a, m = rc([2, 3]), ri(2, 5)
    return mcq(f"{P(a, m + 3)} ÷ {P(a, m)} এর মান কত?", a ** 3, sol=f"{a}^{3} = {a ** 3}")


@gen
def solve_exponent():
    """সূচকীয় সমীকরণ"""
    b, x = rc([2, 3, 5]), ri(1, 6)
    t = ri(1, 3)
    if t == 1:
        c = ri(1, 4)
        return mcq(f"{b}{sup('x')} = {b ** x} হলে x এর মান কত?", x, sol=f"{b}^{x} = {b ** x}")
    if t == 2:
        c = ri(1, 3)
        return mcq(f"{b}^(x+{c}) = {b ** (x + c)} হলে x এর মান কত?", x, sol=f"x + {c} = {x + c} ⟹ x = {x}")
    return mcq(f"{b}^(x+1) + {b}^x = {b ** x * (b + 1)} হলে x এর মান কত?", x, sol=f"{b}^x({b}+1) = {b ** x * (b + 1)} ⟹ {b}^x = {b ** x}")


@gen
def log_basic():
    """লগের মান নির্ণয়"""
    b, k = rc([2, 3, 4, 5, 10]), ri(1, 5)
    if b == 10 and k > 3:
        raise ValueError
    return mcq(f"log{sub(b)} {b ** k} এর মান কত?", k, sol=f"{b}^{k} = {b ** k}")


@gen
def log_add_sub():
    """লগের যোগ-বিয়োগ"""
    b, k = rc([2, 3, 5, 10]), ri(2, 5)
    m = rc([f for f in [b, b * b, b ** 3] if f <= b ** k])
    n = b ** k // m
    if m == 1 or n == 1:
        raise ValueError
    if rc([True, False]):
        return mcq(f"log{sub(b)} {m} + log{sub(b)} {n} এর মান কত?", k, sol=f"log{sub(b)}({m}×{n}) = log{sub(b)} {b ** k} = {k}")
    big = b ** k * m
    return mcq(f"log{sub(b)} {big} − log{sub(b)} {m} এর মান কত?", k, sol=f"log{sub(b)}({big}/{m}) = log{sub(b)} {b ** k} = {k}")


@gen
def log_find_number():
    """লগ থেকে সংখ্যা/ভিত্তি নির্ণয়"""
    b, k = rc([2, 3, 4, 5, 10]), ri(2, 4)
    if rc([True, False]):
        return mcq(f"log{sub(b)} x = {k} হলে x এর মান কত?", b ** k, sol=f"x = {b}^{k}")
    return mcq(f"log{sub('x')} {b ** k} = {k} হলে x এর মান কত?", b, sol=f"x^{k} = {b ** k} ⟹ x = {b}")


@gen
def log_chain():
    """লগের ভিত্তি পরিবর্তন"""
    a, k, m = rc([2, 3, 5]), ri(2, 4), ri(2, 7)
    b = rc([x for x in [2, 3, 5, 7] if x != a])
    return mcq(f"log{sub(a)} {b} × log{sub(b)} {a ** k} এর মান কত?", k, sol=f"= log{sub(a)} {a ** k} = {k}")


@gen
def log_identity():
    """a^(log_a x) ও অন্যান্য সূত্র"""
    b, x = rc([2, 3, 5, 7]), ri(2, 30)
    t = ri(1, 2)
    if t == 1:
        return mcq(f"{b}^(log{sub(b)} {x}) এর মান কত?", x, sol="a^(log_a x) = x")
    return mcq(f"log{sub(b)} {b} + log{sub(b)} 1 এর মান কত?", 1, sol="log_a a = 1, log_a 1 = 0")


@gen
def exp_to_log():
    """সূচক ও লগের রূপান্তর"""
    b, k = rc([2, 3, 5]), ri(2, 5)
    n = b ** k
    ok = f"log{sub(b)} {n} = {k}"
    wr = [f"log{sub(k)} {n} = {b}", f"log{sub(n)} {b} = {k}", f"log{sub(b)} {k} = {n}"]
    return mcq(f"{P(b, k)} = {n} কে লগারিদমের আকারে লিখলে কোনটি হবে?", ok, wr, sol="a^x = N ⟺ log_a N = x")


@gen
def log_eq_unknown():
    """লগ সমীকরণ"""
    b, k = rc([2, 3, 5]), ri(1, 3)
    c = ri(1, 9)
    return mcq(f"log{sub(b)} (x + {c}) = {k} হলে x এর মান কত?", b ** k - c, sol=f"x + {c} = {b}^{k} = {b ** k}")


@gen
def log_power_rule():
    """লগ সূত্র: m·log a"""
    b, k, n = rc([2, 3, 5]), ri(2, 4), ri(2, 4)
    return mcq(f"log{sub(b)} {b ** k} এর {n} গুণ অর্থাৎ {n} log{sub(b)} {b ** k} এর মান কত?", n * k, sol=f"{n}×{k}")


if __name__ == "__main__":
    run(TITLE)
