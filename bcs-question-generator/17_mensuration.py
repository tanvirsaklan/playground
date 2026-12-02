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

TITLE = "১৭। পরিমিতি, সরলক্ষেত্র ও ঘনবস্তু"
PI = Fraction(22, 7)
BOX = [(1, 2, 2), (2, 3, 6), (4, 4, 7), (2, 10, 11), (6, 6, 7), (1, 4, 8), (2, 6, 9)]
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
HERON = [(13, 14, 15, 84), (5, 12, 13, 30), (7, 15, 20, 42), (10, 13, 13, 60), (13, 13, 24, 60), (17, 25, 26, 204), (6, 25, 29, 60), (9, 10, 17, 36)]


@gen
def rectangle():
    """আয়তক্ষেত্রের ক্ষেত্রফল/পরিসীমা"""
    l, b = ri(5, 40), ri(3, 30)
    if l == b:
        raise ValueError
    t = ri(1, 3)
    if t == 1:
        return mcq(f"একটি আয়তক্ষেত্রের দৈর্ঘ্য {l} মিটার ও প্রস্থ {b} মিটার হলে ক্ষেত্রফল কত?", l * b, unit="বর্গমিটার", sol=f"{l}×{b}")
    if t == 2:
        return mcq(f"একটি আয়তক্ষেত্রের দৈর্ঘ্য {l} মিটার ও প্রস্থ {b} মিটার হলে পরিসীমা কত?", 2 * (l + b), unit="মিটার", sol=f"2({l}+{b})")
    return mcq(f"একটি আয়তক্ষেত্রের ক্ষেত্রফল {l * b} বর্গমিটার ও দৈর্ঘ্য {l} মিটার হলে পরিসীমা কত?", 2 * (l + b), unit="মিটার", sol=f"প্রস্থ = {b}; পরিসীমা = 2({l}+{b})")


@gen
def square():
    """বর্গক্ষেত্রের ক্ষেত্রফল/পরিসীমা"""
    a = ri(3, 30)
    if rc([True, False]):
        return mcq(f"একটি বর্গক্ষেত্রের পরিসীমা {4 * a} মিটার হলে ক্ষেত্রফল কত?", a * a, unit="বর্গমিটার", sol=f"বাহু = {a}")
    return mcq(f"একটি বর্গক্ষেত্রের ক্ষেত্রফল {a * a} বর্গমিটার হলে কর্ণের দৈর্ঘ্য কত?", f"{a}√2 মিটার", [f"{a}√3 মিটার", f"{2 * a} মিটার", f"{a * a}√2 মিটার"], sol=f"বাহু = {a}; কর্ণ = {a}√2")


@gen
def triangle_area():
    """ত্রিভুজের ক্ষেত্রফল (সূত্র/হেরন)"""
    if rc([True, False]):
        b, h = ri(4, 40), ri(3, 30)
        if b * h % 2:
            raise ValueError
        return mcq(f"একটি ত্রিভুজের ভূমি {b} সে.মি. ও উচ্চতা {h} সে.মি. হলে ক্ষেত্রফল কত?", b * h // 2, unit="বর্গ সে.মি.", sol=f"½×{b}×{h}")
    a, b, c, A = rc(HERON)
    k = rc([1, 1, 2])
    return mcq(f"একটি ত্রিভুজের বাহু তিনটির দৈর্ঘ্য {a * k}, {b * k} ও {c * k} সে.মি. হলে ক্ষেত্রফল কত?", A * k * k, unit="বর্গ সে.মি.", sol=f"হেরনের সূত্রে s = {(a + b + c) * k / 2:g}")


@gen
def equilateral_area():
    """সমবাহু ত্রিভুজের ক্ষেত্রফল"""
    m = ri(1, 10)
    a = 2 * m
    ok = f"{m * m}√3 বর্গ সে.মি."
    return mcq(f"একটি সমবাহু ত্রিভুজের বাহুর দৈর্ঘ্য {a} সে.মি. হলে ক্ষেত্রফল কত?", ok, [f"{a * a}√3 বর্গ সে.মি.", f"{m * m}√2 বর্গ সে.মি.", f"{m}√3 বর্গ সে.মি.", f"{2 * m * m}√3 বর্গ সে.মি."],
               sol=f"(√3/4)×{a}² = {m * m}√3")


@gen
def quad_areas():
    """সামান্তরিক, রম্বস, ট্রাপিজিয়াম"""
    t = ri(1, 3)
    if t == 1:
        b, h = ri(4, 30), ri(3, 20)
        return mcq(f"একটি সামান্তরিকের ভূমি {b} সে.মি. ও উচ্চতা {h} সে.মি. হলে ক্ষেত্রফল কত?", b * h, unit="বর্গ সে.মি.", sol=f"{b}×{h}")
    if t == 2:
        d1, d2 = ri(4, 30), ri(4, 30)
        if d1 * d2 % 2:
            raise ValueError
        return mcq(f"একটি রম্বসের কর্ণদ্বয়ের দৈর্ঘ্য {d1} সে.মি. ও {d2} সে.মি. হলে ক্ষেত্রফল কত?", d1 * d2 // 2, unit="বর্গ সে.মি.", sol=f"½×{d1}×{d2}")
    a, b, h = ri(4, 20), ri(4, 20), ri(2, 12)
    if (a + b) * h % 2:
        raise ValueError
    return mcq(f"একটি ট্রাপিজিয়ামের সমান্তরাল বাহু দুইটি {a} সে.মি. ও {b} সে.মি. এবং উচ্চতা {h} সে.মি. হলে ক্ষেত্রফল কত?", (a + b) * h // 2, unit="বর্গ সে.মি.", sol=f"½×({a}+{b})×{h}")


@gen
def circle():
    """বৃত্তের ক্ষেত্রফল ও পরিধি"""
    r = 7 * ri(1, 8)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"একটি বৃত্তের ব্যাসার্ধ {r} সে.মি. হলে ক্ষেত্রফল কত? (π = 22/7)", PI * r * r, unit="বর্গ সে.মি.", sol=f"πr² = 22/7 × {r}²")
    if t == 2:
        return mcq(f"একটি বৃত্তের ব্যাস {2 * r} সে.মি. হলে পরিধি কত? (π = 22/7)", PI * 2 * r, unit="সে.মি.", sol=f"2πr = 2×22/7×{r}")
    return mcq(f"একটি বৃত্তের পরিধি {int(PI * 2 * r)} সে.মি. হলে ব্যাসার্ধ কত? (π = 22/7)", r, unit="সে.মি.", sol=f"r = পরিধি/2π")


@gen
def cuboid():
    """আয়তাকার ঘনবস্তু"""
    l, b, h = ri(2, 15), ri(2, 12), ri(2, 10)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"একটি আয়তাকার বাক্সের দৈর্ঘ্য {l}, প্রস্থ {b} ও উচ্চতা {h} সে.মি. হলে আয়তন কত?", l * b * h, unit="ঘন সে.মি.", sol=f"{l}×{b}×{h}")
    if t == 2:
        return mcq(f"একটি আয়তাকার বাক্সের দৈর্ঘ্য {l}, প্রস্থ {b} ও উচ্চতা {h} সে.মি. হলে সমগ্রতলের ক্ষেত্রফল কত?", 2 * (l * b + b * h + h * l), unit="বর্গ সে.মি.", sol=f"2(lb+bh+hl)")
    x, y, z = rc(BOX)
    k = ri(1, 4)
    return mcq(f"একটি আয়তাকার ঘনবস্তুর দৈর্ঘ্য, প্রস্থ ও উচ্চতা যথাক্রমে {x * k}, {y * k} ও {z * k} সে.মি. হলে কর্ণের দৈর্ঘ্য কত?", (x * x + y * y + z * z) ** 0.5 * k if False else int(math.isqrt(x * x + y * y + z * z)) * k,
               unit="সে.মি.", sol="কর্ণ = √(l²+b²+h²)")


@gen
def cube():
    """ঘনক"""
    a = ri(2, 15)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"একটি ঘনকের এক বাহুর দৈর্ঘ্য {a} সে.মি. হলে আয়তন কত?", a ** 3, unit="ঘন সে.মি.", sol=f"{a}³")
    if t == 2:
        return mcq(f"একটি ঘনকের এক বাহুর দৈর্ঘ্য {a} সে.মি. হলে সমগ্রতলের ক্ষেত্রফল কত?", 6 * a * a, unit="বর্গ সে.মি.", sol=f"6×{a}²")
    return mcq(f"একটি ঘনকের আয়তন {a ** 3} ঘন সে.মি. হলে প্রতিটি বাহুর দৈর্ঘ্য কত?", a, unit="সে.মি.", sol=f"∛{a ** 3}")


@gen
def cylinder():
    """সিলিন্ডার"""
    r, h = 7 * ri(1, 4), ri(2, 20)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"একটি বেলনের ব্যাসার্ধ {r} সে.মি. ও উচ্চতা {h} সে.মি. হলে আয়তন কত? (π = 22/7)", PI * r * r * h, unit="ঘন সে.মি.", sol="πr²h")
    if t == 2:
        return mcq(f"একটি বেলনের ব্যাসার্ধ {r} সে.মি. ও উচ্চতা {h} সে.মি. হলে বক্রপৃষ্ঠের ক্ষেত্রফল কত? (π = 22/7)", PI * 2 * r * h, unit="বর্গ সে.মি.", sol="2πrh")
    return mcq(f"একটি বেলনের ব্যাসার্ধ {r} সে.মি. ও উচ্চতা {h} সে.মি. হলে সমগ্রতলের ক্ষেত্রফল কত? (π = 22/7)", PI * 2 * r * (r + h), unit="বর্গ সে.মি.", sol="2πr(r+h)")


@gen
def cone():
    """শঙ্কু"""
    if rc([True, False]):
        r, h = 7 * ri(1, 3), 3 * ri(1, 8)
        return mcq(f"একটি শঙ্কুর ভূমির ব্যাসার্ধ {r} সে.মি. ও উচ্চতা {h} সে.মি. হলে আয়তন কত? (π = 22/7)", PI * r * r * h / 3, unit="ঘন সে.মি.", sol="⅓πr²h")
    a, b, c = rc([(3, 4, 5), (5, 12, 13), (8, 15, 17)])
    k = ri(1, 3) * 7
    return mcq(f"একটি শঙ্কুর ভূমির ব্যাসার্ধ {a * k} সে.মি. ও উচ্চতা {b * k} সে.মি.। তির্যক উচ্চতা কত?", c * k, unit="সে.মি.", sol=f"l = √(r²+h²) = {c * k}")


@gen
def sphere():
    """গোলক"""
    if rc([True, False]):
        r = rc([21, 42])
        return mcq(f"একটি গোলকের ব্যাসার্ধ {r} সে.মি. হলে আয়তন কত? (π = 22/7)", Fraction(4, 3) * PI * r ** 3, unit="ঘন সে.মি.", sol="⁴⁄₃πr³")
    r = 7 * ri(1, 5)
    return mcq(f"একটি গোলকের ব্যাসার্ধ {r} সে.মি. হলে পৃষ্ঠতলের ক্ষেত্রফল কত? (π = 22/7)", 4 * PI * r * r, unit="বর্গ সে.মি.", sol="4πr²")


@gen
def tank_litre():
    """চৌবাচ্চার ধারণক্ষমতা (লিটার)"""
    l, b, h = ri(2, 10), ri(2, 8), ri(1, 5)
    return mcq(f"একটি আয়তাকার চৌবাচ্চার দৈর্ঘ্য {l} মিটার, প্রস্থ {b} মিটার ও গভীরতা {h} মিটার। এতে কত লিটার পানি ধরবে? (১ ঘনমিটার = ১০০০ লিটার)".replace("১", "1").replace("০", "0"),
               l * b * h * 1000, unit="লিটার", sol=f"{l}×{b}×{h}×1000")


@gen
def tiles():
    """টাইলসের সংখ্যা"""
    s, m, n = rc([10, 20, 25, 30, 40, 50]), ri(2, 12), ri(2, 12)
    L, B = s * m, s * n
    return mcq(f"{L} সে.মি. দৈর্ঘ্য ও {B} সে.মি. প্রস্থবিশিষ্ট ঘরের মেঝেতে {s} সে.মি. বাহুবিশিষ্ট বর্গাকার টাইলস বসাতে কয়টি টাইলস লাগবে?", m * n, sol=f"({L}×{B})/({s}×{s})")


@gen
def path_area():
    """রাস্তার ক্ষেত্রফল"""
    l, b, w = ri(20, 60), ri(15, 40), ri(1, 4)
    return mcq(f"{l} মিটার দৈর্ঘ্য ও {b} মিটার প্রস্থবিশিষ্ট আয়তাকার মাঠের ভিতরে চারদিকে {w} মিটার প্রশস্ত রাস্তা আছে। রাস্তার ক্ষেত্রফল কত?",
               l * b - (l - 2 * w) * (b - 2 * w), unit="বর্গমিটার", sol=f"{l}×{b} − {l - 2 * w}×{b - 2 * w}")


if __name__ == "__main__":
    run(TITLE)
