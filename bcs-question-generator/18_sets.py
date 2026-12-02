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

TITLE = "১৮। সেট"


def S(xs): return "{" + ", ".join(map(str, sorted(xs))) + "}"


@gen
def union_count():
    """n(A∪B) নির্ণয়"""
    a, b, c = ri(10, 60), ri(10, 60), ri(2, 9)
    return mcq(f"n(A) = {a}, n(B) = {b} এবং n(A∩B) = {c} হলে n(A∪B) = কত?", a + b - c, sol=f"{a} + {b} − {c}")


@gen
def intersection_count():
    """n(A∩B) নির্ণয়"""
    a, b, c = ri(10, 60), ri(10, 60), ri(2, 9)
    return mcq(f"n(A) = {a}, n(B) = {b} এবং n(A∪B) = {a + b - c} হলে n(A∩B) = কত?", c, sol=f"{a} + {b} − {a + b - c}")


@gen
def only_a():
    """কেবল A বা শুধু একটি সেটে"""
    a, b, c = ri(15, 60), ri(15, 60), ri(3, 12)
    if rc([True, False]):
        return mcq(f"n(A) = {a}, n(B) = {b}, n(A∩B) = {c} হলে কেবল A এর সদস্য সংখ্যা (n(A − B)) কত?", a - c, sol=f"{a} − {c}")
    return mcq(f"n(A) = {a}, n(B) = {b}, n(A∩B) = {c} হলে ঠিক একটি সেটের সদস্য এমন উপাদান কয়টি?", a + b - 2 * c, sol=f"({a} − {c}) + ({b} − {c})")


@gen
def survey_neither():
    """সমীক্ষা - কোনোটিই নয়"""
    N, a, b = ri(8, 20) * 10, ri(30, 70), ri(30, 70)
    c = ri(5, min(a, b) - 5)
    nei = N - (a + b - c)
    if nei < 0:
        raise ValueError
    sp = rc([("ক্রিকেট", "ফুটবল"), ("বাংলা", "ইংরেজি"), ("চা", "কফি")])
    return mcq(f"একটি দলে {N} জন; {a} জন {sp[0]} পছন্দ করে, {b} জন {sp[1]} এবং {c} জন উভয়টি। কতজন কোনোটিই পছন্দ করে না?", nei, sol=f"{N} − ({a}+{b}−{c})")


@gen
def three_sets():
    """তিনটি সেটের সদস্য সংখ্যা"""
    a, b, c = ri(20, 50), ri(20, 50), ri(20, 50)
    ab, bc, ca, abc = ri(5, 12), ri(5, 12), ri(5, 12), ri(1, 4)
    v = a + b + c - ab - bc - ca + abc
    return mcq(f"n(A)={a}, n(B)={b}, n(C)={c}, n(A∩B)={ab}, n(B∩C)={bc}, n(C∩A)={ca}, n(A∩B∩C)={abc} হলে n(A∪B∪C) = কত?", v, sol="যোগ-বিয়োগ সূত্র প্রয়োগ")


@gen
def subsets():
    """উপসেট ও পাওয়ার সেট"""
    n = ri(3, 8)
    xs = random.sample(range(1, 30), n)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"A = {S(xs)} সেটটির উপসেটের সংখ্যা কত?", 2 ** n, sol=f"2^{n}")
    if t == 2:
        return mcq(f"A = {S(xs)} সেটটির প্রকৃত উপসেটের সংখ্যা কত?", 2 ** n - 1, sol=f"2^{n} − 1")
    return mcq(f"A = {S(xs)} হলে পাওয়ার সেট P(A) এর সদস্য সংখ্যা কত?", 2 ** n, sol=f"2^{n}")


@gen
def explicit_ops():
    """তালিকাভুক্ত সেটের ক্রিয়া"""
    U = list(range(1, 16))
    A, B = set(random.sample(U, ri(5, 9))), set(random.sample(U, ri(5, 9)))
    op = rc(["∪", "∩", "−", "△"])
    r = {"∪": A | B, "∩": A & B, "−": A - B, "△": A ^ B}[op]
    if not r:
        raise ValueError
    nm = {"∪": "n(A ∪ B)", "∩": "n(A ∩ B)", "−": "n(A − B)", "△": "n(A △ B) (প্রতিসম পার্থক্য)"}[op]
    return mcq(f"A = {S(A)} এবং B = {S(B)} হলে {nm} = কত?", len(r), sol=f"{op} = {S(r)}")


@gen
def divisible_count():
    """শর্তসাপেক্ষে সেটের সদস্য সংখ্যা"""
    N = rc([20, 30, 50, 60, 100])
    a, b = random.sample([2, 3, 4, 5, 6, 7], 2)
    cnt = sum(1 for x in range(1, N + 1) if x % a == 0 or x % b == 0)
    return mcq(f"১ থেকে {N} পর্যন্ত স্বাভাবিক সংখ্যার মধ্যে {a} অথবা {b} দ্বারা বিভাজ্য সংখ্যা কয়টি?".replace("১", "1"), cnt, sol=f"{N // a} + {N // b} − {N // lcm(a, b)}")


@gen
def complement():
    """পূরক সেট"""
    u, a = ri(30, 100), ri(5, 29)
    return mcq(f"n(U) = {u} এবং n(A) = {a} হলে n(A′) = কত?", u - a, sol=f"{u} − {a}")


@gen
def set_builder():
    """সেট-বিল্ডার নোটেশন"""
    a = ri(1, 15)
    b = a + ri(8, 25)
    t = ri(1, 2)
    if t == 1:
        xs = [x for x in range(a + 1, b) if is_prime(x)]
        if not xs:
            raise ValueError
        return mcq(f"A = {{x ∈ N : {a} < x < {b}, x মৌলিক সংখ্যা}} হলে n(A) = কত?", len(xs), sol=f"A = {S(xs)}")
    p, q = random.sample(range(1, 10), 2)
    return mcq(f"B = {{x : x² − {p + q}x + {p * q} = 0}} সেটটির সদস্য সংখ্যা কত?", 2, sol=f"মূল দুইটি {p} ও {q}")


@gen
def de_morgan():
    """ডি মরগানের সূত্র ও সেটের ধর্ম"""
    if rc([True, False]):
        return mcq("ডি মরগানের সূত্র অনুযায়ী (A ∪ B)′ = কত?", "A′ ∩ B′", ["A′ ∪ B′", "A ∩ B", "A ∩ B′"], sol="(A∪B)′ = A′∩B′")
    return mcq("ডি মরগানের সূত্র অনুযায়ী (A ∩ B)′ = কত?", "A′ ∪ B′", ["A′ ∩ B′", "A ∪ B", "A′ ∩ B"], sol="(A∩B)′ = A′∪B′")


@gen
def subset_property():
    """উপসেট সংক্রান্ত ধর্ম"""
    return mcq("A ⊂ B হলে নিচের কোনটি সর্বদা সত্য?", "A ∩ B = A", ["A ∪ B = A", "A ∩ B = B", "A − B ≠ ∅"], sol="A ⊂ B হলে A∩B = A এবং A∪B = B")


@gen
def min_max_intersection():
    """সর্বোচ্চ/সর্বনিম্ন সদস্য সংখ্যা"""
    a, b = ri(5, 30), ri(5, 30)
    t = ri(1, 2)
    if t == 1:
        return mcq(f"n(A) = {a}, n(B) = {b} হলে n(A ∩ B) এর সর্বোচ্চ মান কত?", min(a, b), sol=f"min({a}, {b})")
    return mcq(f"n(A) = {a}, n(B) = {b} হলে n(A ∪ B) এর সর্বোচ্চ মান কত?", a + b, sol=f"{a} + {b} (যখন A∩B = ∅)")


if __name__ == "__main__":
    run(TITLE)
