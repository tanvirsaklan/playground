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

TITLE = "১৬। বৃত্ত সংক্রান্ত উপপাদ্য"
D = "°"
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]


def tri():
    a, b, c = rc(TRI)
    k = ri(1, 4)
    return a * k, b * k, c * k


@gen
def central_inscribed():
    """কেন্দ্রস্থ কোণ ও বৃত্তস্থ কোণ"""
    x = ri(15, 85)
    t = ri(1, 2)
    if t == 1:
        return mcq(f"একটি চাপের উপর বৃত্তস্থ কোণ {x}{D} হলে ঐ চাপের উপর কেন্দ্রস্থ কোণ কত?", 2 * x, unit=D, sol="কেন্দ্রস্থ কোণ = ২ × বৃত্তস্থ কোণ")
    return mcq(f"একটি চাপের উপর কেন্দ্রস্থ কোণ {2 * x}{D} হলে ঐ চাপের উপর বৃত্তস্থ কোণ কত?", x, unit=D, sol="বৃত্তস্থ কোণ = কেন্দ্রস্থ কোণের অর্ধেক")


@gen
def semicircle_angle():
    """অর্ধবৃত্তস্থ কোণ"""
    x = ri(20, 70)
    return mcq(f"AB বৃত্তের ব্যাস এবং C বৃত্তের উপরস্থ একটি বিন্দু। ∠BAC = {x}{D} হলে ∠ABC = কত?", 90 - x, unit=D, sol=f"∠ACB = 90°; ∠ABC = 90° − {x}°")


@gen
def cyclic_quad():
    """বৃত্তস্থ চতুর্ভুজ"""
    a = ri(50, 130)
    if rc([True, False]):
        return mcq(f"ABCD একটি বৃত্তস্থ চতুর্ভুজ। ∠A = {a}{D} হলে ∠C = কত?", 180 - a, unit=D, sol="বিপরীত কোণদ্বয় সম্পূরক")
    return mcq(f"ABCD বৃত্তস্থ চতুর্ভুজের AB বাহুকে E পর্যন্ত বাড়ানো হলো। বহিঃস্থ কোণ ∠CBE = {a}{D} হলে ∠ADC = কত?", a, unit=D, sol="বৃত্তস্থ চতুর্ভুজের বহিঃস্থ কোণ = বিপরীত অন্তঃস্থ কোণ")


@gen
def same_arc():
    """একই চাপের উপর বৃত্তস্থ কোণ"""
    x = ri(20, 80)
    return mcq(f"A, B, C, D বৃত্তের উপর চারটি বিন্দু। ∠ACB = {x}{D} হলে ∠ADB = কত? (C ও D একই পাশে)", x, unit=D, sol="একই চাপের উপর বৃত্তস্থ কোণ সমান")


@gen
def tangent_length():
    """স্পর্শকের দৈর্ঘ্য"""
    r, t, d = tri()
    return mcq(f"বৃত্তের কেন্দ্র O, ব্যাসার্ধ {r} সে.মি.। বহিঃস্থ বিন্দু P থেকে কেন্দ্রের দূরত্ব {d} সে.মি. হলে P থেকে বৃত্তের স্পর্শকের দৈর্ঘ্য কত?", t, unit="সে.মি.",
               sol=f"PT = √({d}² − {r}²) = {t}")


@gen
def chord_length():
    """জ্যা এর দৈর্ঘ্য"""
    d_, h, r = tri()
    return mcq(f"{r} সে.মি. ব্যাসার্ধের বৃত্তের কেন্দ্র থেকে একটি জ্যা এর দূরত্ব {d_} সে.মি.। জ্যা এর দৈর্ঘ্য কত?", 2 * h, unit="সে.মি.", sol=f"জ্যা = 2√({r}² − {d_}²) = 2×{h}")


@gen
def intersecting_chords():
    """ছেদী জ্যা-এর অংশের গুণফল"""
    a, b, c = ri(2, 12), ri(2, 12), ri(2, 12)
    if (a * b) % c or a * b // c == c:
        raise ValueError
    d = a * b // c
    return mcq(f"একটি বৃত্তের দুইটি জ্যা AB ও CD পরস্পরকে P বিন্দুতে ছেদ করেছে। PA = {a}, PB = {b}, PC = {c} হলে PD = কত?", d, unit="সে.মি.", sol=f"PA×PB = PC×PD ⟹ PD = {a * b}/{c}")


@gen
def tangent_secant():
    """স্পর্শক-ছেদক সম্পর্ক"""
    t = ri(4, 20)
    pairs = [(a, t * t // a) for a in range(1, t) if t * t % a == 0 and a < t * t // a]
    a, b = rc(pairs)
    return mcq(f"বহিঃস্থ বিন্দু P থেকে একটি ছেদক বৃত্তকে A ও B বিন্দুতে ছেদ করে (PA = {a}, PB = {b}) এবং PT স্পর্শক। PT = কত?", t, unit="সে.মি.", sol=f"PT² = PA×PB = {a}×{b} = {t * t}")


@gen
def tangent_angle():
    """স্পর্শক-ব্যাসার্ধ কোণ সম্পর্ক"""
    x = ri(40, 140)
    return mcq(f"P বহিঃস্থ বিন্দু থেকে O কেন্দ্রবিশিষ্ট বৃত্তে PA ও PB দুইটি স্পর্শক। ∠AOB = {x}{D} হলে ∠APB = কত?", 180 - x, unit=D, sol="∠OAP = ∠OBP = 90°; চতুর্ভুজের কোণসমষ্টি 360°")


@gen
def arc_length():
    """চাপের দৈর্ঘ্য"""
    r, th = 7 * ri(1, 6), rc([30, 45, 60, 90, 120, 180])
    v = Fraction(th, 360) * 2 * Fraction(22, 7) * r
    return mcq(f"{r} সে.মি. ব্যাসার্ধবিশিষ্ট বৃত্তের কেন্দ্রে {th}{D} কোণ উৎপন্নকারী চাপের দৈর্ঘ্য কত? (π = 22/7)", v, unit="সে.মি.",
               sol=f"({th}/360) × 2 × (22/7) × {r}")


@gen
def tangent_chord_angle():
    """স্পর্শক-জ্যা কোণ"""
    x = ri(20, 80)
    return mcq(f"বৃত্তের একটি স্পর্শক ও স্পর্শবিন্দুগামী জ্যা এর অন্তর্ভুক্ত কোণ {x}{D} হলে বিপরীত বৃত্তাংশস্থ কোণ কত?", x, unit=D, sol="স্পর্শক-জ্যা কোণ = বিপরীত বৃত্তাংশস্থ কোণ")


@gen
def right_triangle_circles():
    """সমকোণী ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত"""
    a, b, c = tri()
    if rc([True, False]):
        return mcq(f"একটি সমকোণী ত্রিভুজের সমকোণ সংলগ্ন বাহু {a} ও {b} সে.মি.। এর পরিব্যাসার্ধ কত?", Fraction(c, 2), unit="সে.মি.", sol=f"অতিভুজ = {c}; পরিব্যাসার্ধ = {c}/2")
    return mcq(f"একটি সমকোণী ত্রিভুজের সমকোণ সংলগ্ন বাহু {a} ও {b} সে.মি.। এর অন্তঃব্যাসার্ধ কত?", (a + b - c) // 2, unit="সে.মি.", sol=f"r = (a + b − c)/2 = ({a}+{b}−{c})/2")


@gen
def two_circles():
    """দুই বৃত্তের কেন্দ্রদূরত্ব"""
    r1, r2 = ri(3, 15), ri(2, 12)
    if r1 <= r2:
        raise ValueError
    if rc([True, False]):
        return mcq(f"{r1} সে.মি. ও {r2} সে.মি. ব্যাসার্ধের দুইটি বৃত্ত পরস্পরকে বহিঃস্পর্শ করলে কেন্দ্রদ্বয়ের দূরত্ব কত?", r1 + r2, unit="সে.মি.", sol=f"{r1} + {r2}")
    return mcq(f"{r1} সে.মি. ও {r2} সে.মি. ব্যাসার্ধের দুইটি বৃত্ত পরস্পরকে অন্তঃস্পর্শ করলে কেন্দ্রদ্বয়ের দূরত্ব কত?", r1 - r2, unit="সে.মি.", sol=f"{r1} − {r2}")


@gen
def isosceles_center():
    """কেন্দ্র-জ্যা ত্রিভুজের কোণ"""
    x = ri(20, 140)
    if x % 2:
        x += 1
    return mcq(f"O কেন্দ্রবিশিষ্ট বৃত্তে AB একটি জ্যা এবং ∠AOB = {x}{D}। ∠OAB = কত?", (180 - x) // 2, unit=D, sol="OA = OB, তাই ত্রিভুজ OAB সমদ্বিবাহু")


if __name__ == "__main__":
    run(TITLE)
