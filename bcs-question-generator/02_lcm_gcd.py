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

TITLE = "২। ল.সা.গু ও গ.সা.গু"


def _pair():
    g, m, n = ri(2, 20), ri(2, 15), ri(2, 15)
    if m == n:
        raise ValueError
    return g * m, g * n


@gen
def gcd_two():
    """দুই সংখ্যার গ.সা.গু"""
    a, b = _pair()
    return mcq(f"{a} ও {b} এর গ.সা.গু কত?", gcd(a, b), sol=f"গ.সা.গু({a}, {b}) = {gcd(a, b)}")


@gen
def gcd_three():
    """তিন সংখ্যার গ.সা.গু"""
    g = ri(2, 12)
    a, b, c = (g * ri(2, 14) for _ in range(3))
    return mcq(f"{a}, {b} ও {c} এর গ.সা.গু কত?", gcd_all(a, b, c), sol=f"গ.সা.গু = {gcd_all(a, b, c)}")


@gen
def lcm_two_three():
    """দুই/তিন সংখ্যার ল.সা.গু"""
    k = rc([2, 3])
    ns = random.sample(range(4, 31), k)
    return mcq(f"{', '.join(map(str, ns))} এর ল.সা.গু কত?", lcm_all(*ns), sol=f"ল.সা.গু = {lcm_all(*ns)}")


@gen
def lcm_from_product():
    """গুণফল ও গ.সা.গু থেকে ল.সা.গু"""
    a, b = _pair()
    g = gcd(a, b)
    return mcq(f"দুইটি সংখ্যার গুণফল {a * b} এবং গ.সা.গু {g} হলে ল.সা.গু কত?", a * b // g,
               sol=f"ল.সা.গু = গুণফল ÷ গ.সা.গু = {a * b}/{g}")


@gen
def find_other_number():
    """ল.সা.গু ও গ.সা.গু থেকে অপর সংখ্যা"""
    a, b = _pair()
    g, l = gcd(a, b), lcm(a, b)
    return mcq(f"দুইটি সংখ্যার গ.সা.গু {g} ও ল.সা.গু {l}। একটি সংখ্যা {a} হলে অপর সংখ্যাটি কত?", b,
               sol=f"অপর সংখ্যা = ({g} × {l}) ÷ {a} = {b}")


@gen
def same_remainder_small():
    """ক্ষুদ্রতম সংখ্যা যাকে ভাগ করলে সমান ভাগশেষ"""
    ds = random.sample([4, 5, 6, 8, 9, 10, 12, 15], 3)
    L = lcm_all(*ds)
    r = ri(1, min(ds) - 1)
    return mcq(f"ক্ষুদ্রতম কোন সংখ্যাকে {ds[0]}, {ds[1]} ও {ds[2]} দ্বারা ভাগ করলে প্রতিক্ষেত্রে ভাগশেষ {r} থাকে?",
               L + r, sol=f"ল.সা.গু = {L}; {L} + {r} = {L + r}")


@gen
def greatest_same_remainder():
    """বৃহত্তম সংখ্যা যা দ্বারা ভাগ করলে সমান ভাগশেষ"""
    g, r = ri(5, 15), ri(1, 4)
    ks = random.sample(range(3, 20), 3)
    nums = sorted(g * k + r for k in ks)
    d = gcd_all(nums[1] - nums[0], nums[2] - nums[0])
    if d <= r:
        raise ValueError
    return mcq(f"বৃহত্তম কোন সংখ্যা দ্বারা {nums[0]}, {nums[1]} ও {nums[2]} কে ভাগ করলে প্রতিক্ষেত্রে ভাগশেষ {r} থাকে?",
               d, sol=f"গ.সা.গু({nums[0] - r}, {nums[1] - r}, {nums[2] - r}) = {d}")


@gen
def bells():
    """একসাথে ঘণ্টা বাজা / সময়ের সমস্যা"""
    ts = random.sample([6, 8, 10, 12, 15, 18, 20, 24, 30], 3)
    L = lcm_all(*ts)
    return mcq(f"তিনটি ঘণ্টা যথাক্রমে {ts[0]}, {ts[1]} ও {ts[2]} সেকেন্ড পরপর বাজে। একসাথে বাজার পর আবার কত সেকেন্ড পর একসাথে বাজবে?",
               L, unit="সেকেন্ড", sol=f"ল.সা.গু = {L}")


@gen
def least_n_digit():
    """ক্ষুদ্রতম/বৃহত্তম n অঙ্কের বিভাজ্য সংখ্যা"""
    a, b = random.sample([4, 5, 6, 8, 9, 10, 12, 15, 18], 2)
    L = lcm(a, b)
    n = rc([3, 4])
    if rc([True, False]):
        lo = 10 ** (n - 1)
        v = -(-lo // L) * L
        return mcq(f"{n} অঙ্কের ক্ষুদ্রতম কোন সংখ্যা {a} ও {b} উভয় দ্বারা বিভাজ্য?", v, sol=f"ল.সা.গু = {L}; ক্ষুদ্রতম গুণিতক = {v}")
    hi = 10 ** n - 1
    v = hi // L * L
    return mcq(f"{n} অঙ্কের বৃহত্তম কোন সংখ্যা {a} ও {b} উভয় দ্বারা বিভাজ্য?", v, sol=f"ল.সা.গু = {L}; বৃহত্তম গুণিতক = {v}")


def _fr():
    while True:
        n, d = ri(1, 12), ri(2, 12)
        if gcd(n, d) == 1 and n != d:
            return n, d


@gen
def fraction_gcd_lcm():
    """ভগ্নাংশের গ.সা.গু / ল.সা.গু"""
    fs = [_fr() for _ in range(3)]
    ns, ds = [f[0] for f in fs], [f[1] for f in fs]
    txt = ", ".join(f"{n}/{d}" for n, d in fs)
    if rc([True, False]):
        v = Fraction(gcd_all(*ns), lcm_all(*ds))
        return mcq(f"{txt} এর গ.সা.গু কত?", v, sol="লবগুলোর গ.সা.গু / হরগুলোর ল.সা.গু")
    v = Fraction(lcm_all(*ns), gcd_all(*ds))
    return mcq(f"{txt} এর ল.সা.গু কত?", v, sol="লবগুলোর ল.সা.গু / হরগুলোর গ.সা.গু")


@gen
def cut_ropes():
    """সমান টুকরা / বৃহত্তম মাপ"""
    g = ri(3, 15)
    ls = [g * ri(2, 12) for _ in range(3)]
    d = gcd_all(*ls)
    return mcq(f"তিনটি দড়ির দৈর্ঘ্য যথাক্রমে {ls[0]}, {ls[1]} ও {ls[2]} মিটার। দড়িগুলোকে সমান দৈর্ঘ্যের টুকরায় কাটলে প্রতিটি টুকরার বৃহত্তম দৈর্ঘ্য কত?",
               d, unit="মিটার", sol=f"গ.সা.গু = {d}")


@gen
def square_tiles():
    """আয়তাকার ঘরে বর্গাকার টাইলস"""
    g = rc([10, 15, 20, 25, 30, 40, 50])
    a, b = g * ri(2, 12), g * ri(2, 12)
    if a == b:
        raise ValueError
    d = gcd(a, b)
    if rc([True, False]):
        return mcq(f"{a} সে.মি. দৈর্ঘ্য ও {b} সে.মি. প্রস্থবিশিষ্ট মেঝেতে বর্গাকার টাইলস বসাতে হবে। বৃহত্তম টাইলসের বাহুর দৈর্ঘ্য কত?",
                   d, unit="সে.মি.", sol=f"গ.সা.গু({a}, {b}) = {d}")
    return mcq(f"{a} সে.মি. দৈর্ঘ্য ও {b} সে.মি. প্রস্থবিশিষ্ট মেঝেতে বৃহত্তম বর্গাকার টাইলস বসালে মোট কয়টি টাইলস লাগবে?",
               a * b // (d * d), sol=f"টাইলসের বাহু {d}; সংখ্যা = ({a}×{b})/{d}²")


@gen
def coprime():
    """সহমৌলিক সংখ্যা"""
    pr = random.sample([3, 5, 7, 11, 13, 17, 19, 23], 2)
    return mcq(f"দুইটি সহমৌলিক সংখ্যার গুণফল {pr[0] * pr[1]} হলে এদের ল.সা.গু কত?", pr[0] * pr[1],
               sol="সহমৌলিক সংখ্যার গ.সা.গু ১, তাই ল.সা.গু = গুণফল")


if __name__ == "__main__":
    run(TITLE)
