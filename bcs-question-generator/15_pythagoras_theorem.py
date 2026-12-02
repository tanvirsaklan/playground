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

TITLE = "১৫। পিথাগোরাসের উপপাদ্য"
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37)]


def triple():
    a, b, c = rc(TRI)
    k = ri(1, 4) if c < 20 else ri(1, 2)
    a, b = (a, b) if rc([True, False]) else (b, a)
    return a * k, b * k, c * k


def U(): return rc(["সে.মি.", "মিটার"])


@gen
def hypotenuse():
    """সমকোণী ত্রিভুজের অতিভুজ"""
    a, b, c = triple()
    u = U()
    return mcq(f"একটি সমকোণী ত্রিভুজের সমকোণ সংলগ্ন বাহু দুইটির দৈর্ঘ্য {a} {u} ও {b} {u} হলে অতিভুজের দৈর্ঘ্য কত?", c, unit=u, sol=f"√({a}² + {b}²) = √{a * a + b * b}")


@gen
def other_side():
    """অপর বাহু নির্ণয়"""
    a, b, c = triple()
    u = U()
    return mcq(f"একটি সমকোণী ত্রিভুজের অতিভুজ {c} {u} এবং একটি বাহু {a} {u} হলে অপর বাহুর দৈর্ঘ্য কত?", b, unit=u, sol=f"√({c}² − {a}²) = √{c * c - a * a}")


@gen
def rectangle_diagonal():
    """আয়তক্ষেত্রের কর্ণ"""
    a, b, c = triple()
    return mcq(f"একটি আয়তক্ষেত্রের দৈর্ঘ্য {max(a, b)} মিটার ও প্রস্থ {min(a, b)} মিটার হলে কর্ণের দৈর্ঘ্য কত?", c, unit="মিটার", sol=f"√({a}² + {b}²) = {c}")


@gen
def square_diagonal():
    """বর্গক্ষেত্রের কর্ণ"""
    a = ri(2, 15)
    if rc([True, False]):
        ok = f"{a}√2 সে.মি."
        wr = [f"{a}√3 সে.মি.", f"{2 * a} সে.মি.", f"{a * a} সে.মি.", f"{a}√5 সে.মি."]
        return mcq(f"একটি বর্গক্ষেত্রের বাহুর দৈর্ঘ্য {a} সে.মি. হলে কর্ণের দৈর্ঘ্য কত?", ok, wr, sol=f"কর্ণ = বাহু × √2 = {a}√2")
    d = a * a * 2
    return mcq(f"একটি বর্গক্ষেত্রের কর্ণের দৈর্ঘ্য {a}√2 সে.মি. হলে বাহুর দৈর্ঘ্য কত?", a, unit="সে.মি.", sol=f"বাহু = কর্ণ/√2 = {a}")


@gen
def equilateral_height():
    """সমবাহু ত্রিভুজের উচ্চতা"""
    m = ri(1, 12)
    a = 2 * m
    ok = f"{m}√3 সে.মি."
    return mcq(f"একটি সমবাহু ত্রিভুজের প্রতিটি বাহুর দৈর্ঘ্য {a} সে.মি. হলে উচ্চতা কত?", ok,
               [f"{a}√3 সে.মি.", f"{m}√2 সে.মি.", f"{a}√2 সে.মি.", f"{m + 1}√3 সে.মি."], sol=f"উচ্চতা = (√3/2) × {a} = {m}√3")


@gen
def ladder():
    """মই ও দেয়াল"""
    a, b, c = triple()
    u = rc(["মিটার", "ফুট"])
    return mcq(f"{c} {u} লম্বা একটি মই দেয়ালের গোড়া থেকে {a} {u} দূরে রাখলে মইটি দেয়ালের কত উচ্চতা পর্যন্ত পৌঁছাবে?", b, unit=u, sol=f"√({c}² − {a}²) = {b}")


@gen
def walkers():
    """দুই ব্যক্তির দূরত্ব"""
    a, b, c = triple()
    return mcq(f"দুইজন লোক একই স্থান থেকে একজন পূর্বদিকে {a} কি.মি. ও অপরজন উত্তর দিকে {b} কি.মি. হেঁটে গেল। এখন তাদের মধ্যে সরাসরি দূরত্ব কত?", c, unit="কি.মি.",
               sol=f"√({a}² + {b}²) = {c}")


@gen
def right_or_not():
    """ত্রিভুজের প্রকৃতি নির্ণয়"""
    a, b, c = triple()
    t = ri(1, 3)
    if t == 2:
        c = c + ri(1, 2)
    elif t == 3:
        c = c - 1
    a, b, c = sorted([a, b, c])
    if a + b <= c:
        raise ValueError
    ok = "সমকোণী" if a * a + b * b == c * c else "স্থূলকোণী" if a * a + b * b < c * c else "সূক্ষ্মকোণী"
    allv = ["সমকোণী", "স্থূলকোণী", "সূক্ষ্মকোণী", "সমবাহু"]
    return mcq(f"{a} সে.মি., {b} সে.মি. ও {c} সে.মি. বাহুবিশিষ্ট ত্রিভুজটি কী ধরনের?", ok, [x for x in allv if x != ok],
               sol=f"{a}² + {b}² = {a * a + b * b}; {c}² = {c * c}")


@gen
def rhombus_side():
    """রম্বসের বাহু"""
    a, b, c = triple()
    return mcq(f"একটি রম্বসের কর্ণদ্বয়ের দৈর্ঘ্য {2 * a} সে.মি. ও {2 * b} সে.মি. হলে বাহুর দৈর্ঘ্য কত?", c, unit="সে.মি.", sol=f"বাহু = √({a}² + {b}²) = {c}")


@gen
def isosceles_height():
    """সমদ্বিবাহু ত্রিভুজের উচ্চতা"""
    a, b, c = triple()
    return mcq(f"একটি সমদ্বিবাহু ত্রিভুজের ভূমি {2 * a} সে.মি. এবং সমান বাহুদ্বয়ের প্রতিটি {c} সে.মি.। ত্রিভুজটির উচ্চতা কত?", b, unit="সে.মি.", sol=f"√({c}² − {a}²) = {b}")


@gen
def right_area():
    """সমকোণী ত্রিভুজের ক্ষেত্রফল"""
    a, b, c = triple()
    return mcq(f"একটি সমকোণী ত্রিভুজের অতিভুজ {c} সে.মি. এবং একটি বাহু {a} সে.মি.। ত্রিভুজটির ক্ষেত্রফল কত বর্গ সে.মি.?", a * b // 2 if a * b % 2 == 0 else Fraction(a * b, 2),
               sol=f"অপর বাহু = {b}; ক্ষেত্রফল = ½×{a}×{b}")


@gen
def pythagorean_triple():
    """পিথাগোরীয় ত্রয়ী চেনা"""
    a, b, c = triple()
    fmt3 = lambda t: "(" + ", ".join(map(str, t)) + ")"
    ok = fmt3(sorted([a, b, c]))
    wr = []
    for _ in range(6):
        d = sorted([a + ri(0, 2), b + ri(0, 2), c + ri(1, 2)])
        if d[0] ** 2 + d[1] ** 2 != d[2] ** 2:
            wr.append(fmt3(d))
    return mcq("নিচের কোনটি পিথাগোরীয় ত্রয়ী?", ok, wr, sol=f"{min(a, b)}² + {max(a, b)}² = {c}²")


@gen
def perimeter_ratio():
    """৩:৪:৫ অনুপাতের সমকোণী ত্রিভুজ"""
    k = ri(2, 15)
    return mcq(f"একটি সমকোণী ত্রিভুজের বাহুগুলোর অনুপাত ৩:৪:৫ এবং পরিসীমা {12 * k} সে.মি.। অতিভুজের দৈর্ঘ্য কত?".replace("৩:৪:৫", "3:4:5"), 5 * k, unit="সে.মি.", sol=f"প্রতি ভাগ = {12 * k}/12 = {k}")


if __name__ == "__main__":
    run(TITLE)
