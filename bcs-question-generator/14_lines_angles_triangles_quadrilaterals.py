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

TITLE = "১৪। রেখা, কোণ, ত্রিভুজ ও চতুর্ভুজ সংক্রান্ত উপপাদ্য"
D = "°"


def ang(x): return f"{x}{D}"


@gen
def triangle_third_angle():
    """ত্রিভুজের তৃতীয় কোণ"""
    a, b = ri(25, 90), ri(25, 90)
    if a + b >= 170:
        raise ValueError
    return mcq(f"একটি ত্রিভুজের দুইটি কোণ {ang(a)} ও {ang(b)} হলে তৃতীয় কোণটি কত?", 180 - a - b, unit=D, sol=f"180° − ({a}° + {b}°)")


@gen
def exterior_angle():
    """ত্রিভুজের বহিঃস্থ কোণ"""
    a, b = ri(25, 85), ri(25, 85)
    return mcq(f"ত্রিভুজের দুইটি অন্তঃস্থ বিপরীত কোণ {ang(a)} ও {ang(b)} হলে বহিঃস্থ কোণটি কত?", a + b, unit=D, sol="বহিঃস্থ কোণ = বিপরীত অন্তঃস্থ কোণদ্বয়ের সমষ্টি")


@gen
def triangle_ratio_angles():
    """অনুপাতে ত্রিভুজের কোণ"""
    good = [(a, b, c) for a in range(1, 8) for b in range(1, 8) for c in range(1, 8)
            if 180 % (a + b + c) == 0 and len({a, b, c}) == 3]
    a, b, c = rc(good)
    k = 180 // (a + b + c)
    return mcq(f"একটি ত্রিভুজের কোণ তিনটির অনুপাত {a}:{b}:{c} হলে বৃহত্তম কোণটি কত?", max(a, b, c) * k, unit=D, sol=f"প্রতি ভাগ = 180°/{a + b + c} = {k}°")


@gen
def isosceles():
    """সমদ্বিবাহু ত্রিভুজের কোণ"""
    v = ri(10, 80) * 2
    if rc([True, False]):
        return mcq(f"একটি সমদ্বিবাহু ত্রিভুজের শীর্ষকোণ {ang(v)} হলে প্রত্যেক ভূমিকোণ কত?", (180 - v) // 2, unit=D, sol=f"(180° − {v}°)/2")
    b = ri(20, 80)
    return mcq(f"একটি সমদ্বিবাহু ত্রিভুজের প্রত্যেক ভূমিকোণ {ang(b)} হলে শীর্ষকোণ কত?", 180 - 2 * b, unit=D, sol=f"180° − 2×{b}°")


@gen
def right_triangle_acute():
    """সমকোণী ত্রিভুজের সূক্ষ্মকোণ ও পূরক/সম্পূরক"""
    a = ri(10, 80)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"সমকোণী ত্রিভুজের একটি সূক্ষ্মকোণ {ang(a)} হলে অপর সূক্ষ্মকোণ কত?", 90 - a, unit=D, sol=f"90° − {a}°")
    if t == 2:
        return mcq(f"{ang(a)} কোণের পূরক কোণ কত?", 90 - a, unit=D, sol=f"90° − {a}°")
    return mcq(f"{ang(a)} কোণের সম্পূরক কোণ কত?", 180 - a, unit=D, sol=f"180° − {a}°")


@gen
def supplementary_ratio():
    """সম্পূরক কোণের অনুপাত"""
    a, b = ri(1, 8), ri(1, 8)
    s = a + b
    if 180 % s or a == b:
        raise ValueError
    return mcq(f"দুইটি সম্পূরক কোণের অনুপাত {a}:{b} হলে বড় কোণটি কত?", max(a, b) * 180 // s, unit=D, sol=f"প্রতি ভাগ = 180°/{s}")


@gen
def parallel_lines():
    """সমান্তরাল রেখা ও ছেদক"""
    x = ri(30, 150)
    if x == 90:
        raise ValueError
    t = ri(1, 3)
    if t == 1:
        return mcq(f"দুইটি সমান্তরাল রেখাকে একটি ছেদক ছেদ করলে একটি অনুরূপ কোণ {ang(x)} হলে অপর অনুরূপ কোণ কত?", x, unit=D, sol="অনুরূপ কোণ সমান")
    if t == 2:
        return mcq(f"দুইটি সমান্তরাল রেখাকে একটি ছেদক ছেদ করলে একটি একান্তর কোণ {ang(x)} হলে অপর একান্তর কোণ কত?", x, unit=D, sol="একান্তর কোণ সমান")
    return mcq(f"দুইটি সমান্তরাল রেখাকে একটি ছেদক ছেদ করলে ছেদকের একই পাশের একটি অন্তঃস্থ কোণ {ang(x)} হলে অপর কোণটি কত?", 180 - x, unit=D,
               sol="ছেদকের একই পাশের অন্তঃস্থ কোণদ্বয় সম্পূরক")


@gen
def polygon_facts():
    """বহুভুজের কোণ ও কর্ণ"""
    n = ri(5, 14)
    t = ri(1, 4)
    if t == 1:
        return mcq(f"{n} বাহুবিশিষ্ট বহুভুজের অন্তঃস্থ কোণগুলোর সমষ্টি কত ডিগ্রি?", (n - 2) * 180, unit=D, sol=f"({n}−2)×180°")
    if t == 2:
        return mcq(f"{n} বাহুবিশিষ্ট বহুভুজের কর্ণের সংখ্যা কয়টি?", n * (n - 3) // 2, sol=f"n(n−3)/2 = {n}×{n - 3}/2")
    n = rc([5, 6, 8, 9, 10, 12, 15, 18, 20, 24])
    if t == 3:
        return mcq(f"একটি সুষম {n}-ভুজের প্রতিটি বহিঃস্থ কোণ কত?", 360 // n if 360 % n == 0 else Fraction(360, n), unit=D, sol=f"360°/{n}")
    v = Fraction((n - 2) * 180, n)
    return mcq(f"একটি সুষম {n}-ভুজের প্রতিটি অন্তঃস্থ কোণ কত?", v, unit=D, sol=f"({n}−2)×180°/{n}")


@gen
def quadrilateral_angles():
    """চতুর্ভুজের কোণ"""
    a, b, c = ri(50, 120), ri(50, 120), ri(50, 120)
    if a + b + c >= 350:
        raise ValueError
    return mcq(f"একটি চতুর্ভুজের তিনটি কোণ {ang(a)}, {ang(b)} ও {ang(c)} হলে চতুর্থ কোণ কত?", 360 - a - b - c, unit=D, sol=f"360° − {a + b + c}°")


@gen
def parallelogram():
    """সামান্তরিকের কোণ"""
    a = ri(40, 80)
    t = ri(1, 2)
    if t == 1:
        return mcq(f"একটি সামান্তরিকের একটি কোণ {ang(a)} হলে তার সন্নিহিত কোণ কত?", 180 - a, unit=D, sol=f"180° − {a}°")
    return mcq(f"একটি সামান্তরিকের একটি কোণ {ang(a)} হলে তার বিপরীত কোণ কত?", a, unit=D, sol="সামান্তরিকের বিপরীত কোণ সমান")


@gen
def midpoint_theorem():
    """মধ্যবিন্দু উপপাদ্য"""
    bc = ri(3, 30) * 2
    return mcq(f"ABC ত্রিভুজের AB ও AC বাহুর মধ্যবিন্দু যথাক্রমে D ও E। BC = {bc} সে.মি. হলে DE = কত?", bc // 2, unit="সে.মি.", sol="DE = BC/2")


@gen
def triangle_inequality():
    """ত্রিভুজ গঠনের শর্ত"""
    a, b = ri(3, 12), ri(3, 12)
    if a == b:
        raise ValueError
    lo, hi = abs(a - b), a + b
    ok = ri(lo + 1, hi - 1)
    wr = [hi, lo, hi + ri(1, 5), max(1, lo - 1)]
    return mcq(f"একটি ত্রিভুজের দুইটি বাহুর দৈর্ঘ্য {a} সে.মি. ও {b} সে.মি.। তৃতীয় বাহুর দৈর্ঘ্য নিচের কোনটি হতে পারে?", ok, wr, unit="সে.মি.",
               sol=f"{lo} < তৃতীয় বাহু < {hi}")


@gen
def centroid():
    """ত্রিভুজের মধ্যমা ও ভরকেন্দ্র"""
    m = ri(2, 12) * 3
    return mcq(f"ত্রিভুজের একটি মধ্যমার দৈর্ঘ্য {m} সে.মি.। ভরকেন্দ্র থেকে শীর্ষবিন্দুর দূরত্ব কত?", 2 * m // 3, unit="সে.মি.", sol="ভরকেন্দ্র মধ্যমাকে ২:১ অনুপাতে ভাগ করে")


@gen
def similar_triangles():
    """সদৃশ ত্রিভুজ"""
    a, b = random.sample(range(1, 10), 2)
    if gcd(a, b) != 1:
        raise ValueError
    ok = f"{a * a}:{b * b}"
    return mcq(f"দুইটি সদৃশ ত্রিভুজের অনুরূপ বাহুর অনুপাত {a}:{b} হলে ক্ষেত্রফলের অনুপাত কত?", ok, [f"{a}:{b}", f"{a * a * a}:{b * b * b}", f"{a + a}:{b + b + 1}"],
               sol="ক্ষেত্রফলের অনুপাত = বাহুর অনুপাতের বর্গ")


if __name__ == "__main__":
    run(TITLE)
