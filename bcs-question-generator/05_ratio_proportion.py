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

TITLE = "৫। অনুপাত ও সমানুপাত"


def R(a, b): return f"{a}:{b}"


@gen
def simplify_ratio():
    """অনুপাত সরলীকরণ"""
    m, n, g = ri(1, 12), ri(1, 12), ri(2, 15)
    if m == n or gcd(m, n) != 1:
        raise ValueError
    wr = [R(n, m), R(m + 1, n), R(m, n + 1), R(2 * m, 3 * n), R(g * m, n)]
    return mcq(f"{g * m} : {g * n} অনুপাতটির সরলতম রূপ কোনটি?", R(m, n), wr, sol=f"উভয়কে {g} দ্বারা ভাগ করে {m}:{n}")


@gen
def ratio_units():
    """ভিন্ন এককের রাশির অনুপাত"""
    a, b = ri(1, 9), ri(1, 9) * 100
    x, y = a * 1000, b
    g = gcd(x, y)
    if x // g == y // g:
        raise ValueError
    c = R(x // g, y // g)
    return mcq(f"{a} কিলোমিটার ও {b} মিটারের অনুপাত কত?", c, [R(y // g, x // g), R(a, b), R(a * 100, b), R(a * 10, b)] ,
               sol=f"{a} কি.মি. = {x} মিটার; {x}:{y} = {c}")


@gen
def fourth_proportional():
    """সমানুপাতে অজ্ঞাত রাশি / চতুর্থ সমানুপাতিক"""
    a, k, c = ri(2, 12), ri(2, 9), ri(2, 20)
    b = a * k
    x = b * c // a
    if rc([True, False]):
        return mcq(f"{a} : {b} = {c} : x হলে x এর মান কত?", x, sol=f"x = ({b}×{c})/{a} = {x}")
    return mcq(f"{a}, {b} ও {c} এর চতুর্থ সমানুপাতিক কত?", x, sol=f"চতুর্থ সমানুপাতিক = ({b}×{c})/{a} = {x}")


@gen
def third_proportional():
    """তৃতীয় সমানুপাতিক"""
    a, k = ri(2, 9), ri(2, 6)
    b = a * k
    return mcq(f"{a} ও {b} এর তৃতীয় সমানুপাতিক কত?", b * k, sol=f"তৃতীয় = {b}²/{a} = {b * k}")


@gen
def mean_proportional():
    """মধ্য সমানুপাতিক"""
    m, u, v = ri(1, 6), ri(1, 6), ri(1, 6)
    if u == v:
        raise ValueError
    a, b = m * u * u, m * v * v
    return mcq(f"{a} ও {b} এর মধ্য সমানুপাতিক কত?", m * u * v, sol=f"√({a}×{b}) = {m * u * v}")


@gen
def share_money():
    """নির্দিষ্ট অনুপাতে ভাগ"""
    k = rc([2, 3])
    parts = [ri(1, 9) for _ in range(k)]
    if len(set(parts)) < k:
        raise ValueError
    unit_ = ri(2, 40) * 50
    N = unit_ * sum(parts)
    txt = " : ".join(map(str, parts))
    which = rc(["বৃহত্তম", "ক্ষুদ্রতম"])
    v = unit_ * (max(parts) if which == "বৃহত্তম" else min(parts))
    return mcq(f"{N} টাকা {txt} অনুপাতে ভাগ করলে {which} অংশ কত টাকা হবে?", v, unit="টাকা", sol=f"প্রতি ভাগ = {N}/{sum(parts)} = {unit_}")


@gen
def two_numbers_sum_diff():
    """দুই সংখ্যার অনুপাত, যোগফল/অন্তর"""
    a, b, k = ri(1, 9), ri(1, 9), ri(2, 20)
    if a == b:
        raise ValueError
    a, b = max(a, b), min(a, b)
    if rc([True, False]):
        return mcq(f"দুইটি সংখ্যার অনুপাত {a}:{b} এবং যোগফল {k * (a + b)}। বড় সংখ্যাটি কত?", k * a, sol=f"বড় সংখ্যা = {k * (a + b)}×{a}/{a + b}")
    return mcq(f"দুইটি সংখ্যার অনুপাত {a}:{b} এবং অন্তর {k * (a - b)}। ছোট সংখ্যাটি কত?", k * b, sol=f"ছোট সংখ্যা = {k * (a - b)}×{b}/{a - b}")


@gen
def mixture_add():
    """মিশ্রণে পানি যোগ"""
    a, b = ri(2, 7), ri(1, 4)
    k = ri(2, 8)
    M, W = a * k, b * k
    x = ri(1, 6)
    n2 = W + x
    g = gcd(M, n2)
    return mcq(f"একটি মিশ্রণে দুধ ও পানির পরিমাণ যথাক্রমে {M} ও {W} লিটার। আরও {x} লিটার পানি মেশালে দুধ ও পানির অনুপাত কত হবে?",
               R(M // g, n2 // g), [R(n2 // g, M // g), R(a, b), R(M, n2 + 1), R(M + 1, n2)], sol=f"{M}:{n2} = {M // g}:{n2 // g}")


@gen
def compound_ratio():
    """যৌগিক অনুপাত"""
    a, b, c, d = (ri(1, 9) for _ in range(4))
    g = gcd(a * c, b * d)
    if a * c == b * d:
        raise ValueError
    return mcq(f"{a}:{b} এবং {c}:{d} অনুপাত দুইটির যৌগিক অনুপাত কত?", R(a * c // g, b * d // g),
               [R(a * d // gcd(a * d, b * c), b * c // gcd(a * d, b * c)), R(a + c, b + d), R(a * b, c * d)], sol=f"({a}×{c}):({b}×{d})")


@gen
def three_term_ratio():
    """তিন রাশির অনুপাত নির্ণয়"""
    m, n, p, q = ri(1, 7), ri(2, 8), ri(1, 7), ri(2, 8)
    A, B, C = m * p, n * p, n * q
    g = gcd_all(A, B, C)
    ans = f"{A // g}:{B // g}:{C // g}"
    return mcq(f"a:b = {m}:{n} এবং b:c = {p}:{q} হলে a:b:c কত?", ans,
               [f"{m}:{n}:{q}", f"{m * q}:{n * q}:{n * p}" if f"{m * q}:{n * q}:{n * p}" != ans else f"{m}:{p}:{q}", f"{m}:{p}:{n * q}", f"{m + p}:{n}:{q}"],
               sol=f"b এর মান সমান করে: a:b:c = {ans}")


@gen
def inverse_proportion():
    """ব্যস্তানুপাত (লোক-দিন)"""
    m, d, k = ri(2, 12), ri(2, 24), ri(2, 4)
    m2 = m * k
    if d % k:
        raise ValueError
    return mcq(f"{m} জন লোক একটি কাজ {d} দিনে করতে পারে। {m2} জন লোক ঐ কাজ কত দিনে করবে?", d // k, unit="দিন", sol=f"{m}×{d} = {m2}×x ⟹ x = {d // k}")


@gen
def direct_proportion():
    """সরল সমানুপাত (দাম/পরিমাণ)"""
    n1, n2, p = ri(2, 12), ri(2, 30), ri(2, 40)
    price = n1 * p
    return mcq(f"{n1}টি কলমের দাম {price} টাকা হলে {n2}টি কলমের দাম কত?", n2 * p, unit="টাকা", sol=f"প্রতিটি {p} টাকা; {n2} × {p}")


@gen
def age_ratio():
    """বয়স সংক্রান্ত অনুপাত"""
    a, b, k, t = ri(2, 9), ri(1, 8), ri(2, 8), ri(2, 10)
    if a <= b:
        raise ValueError
    f_, s_ = a * k, b * k
    return mcq(f"পিতা ও পুত্রের বর্তমান বয়সের অনুপাত {a}:{b} এবং বয়সের সমষ্টি {f_ + s_} বছর। {t} বছর পরে পুত্রের বয়স কত হবে?", s_ + t, unit="বছর",
               sol=f"পুত্রের বর্তমান বয়স = {f_ + s_}×{b}/{a + b} = {s_}; {t} বছর পরে = {s_ + t}")


if __name__ == "__main__":
    run(TITLE)
