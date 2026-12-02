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

TITLE = "১৯। বিন্যাস ও সমাবেশ"


def P_(n, r): return f"{sup(n)}P{sub(r)}"
def C_(n, r): return f"{sup(n)}C{sub(r)}"


@gen
def fact_value():
    """ফ্যাক্টোরিয়াল ও সরলীকরণ"""
    n = ri(4, 9)
    if rc([True, False]):
        return mcq(f"{n}! এর মান কত?", factorial(n), sol=f"{n}!")
    k = ri(2, 4)
    return mcq(f"{n}!/{n - k}! এর মান কত?", factorial(n) // factorial(n - k), sol=f"{'×'.join(str(n - i) for i in range(k))}")


@gen
def perm_value():
    """ⁿPᵣ এর মান"""
    n = ri(5, 12)
    r = ri(2, 4)
    return mcq(f"{P_(n, r)} এর মান কত?", perm(n, r), sol=f"n!/(n−r)! = {'×'.join(str(n - i) for i in range(r))}")


@gen
def comb_value():
    """ⁿCᵣ এর মান"""
    n = ri(6, 14)
    r = ri(2, 5)
    return mcq(f"{C_(n, r)} এর মান কত?", comb(n, r), sol=f"n!/(r!(n−r)!)")


@gen
def solve_n():
    """ⁿCᵣ / ⁿPᵣ সমীকরণ থেকে n নির্ণয়"""
    n = ri(5, 15)
    if rc([True, False]):
        return mcq(f"ⁿC₂ = {comb(n, 2)} হলে n এর মান কত?", n, sol=f"n(n−1)/2 = {comb(n, 2)}")
    return mcq(f"ⁿP₂ = {perm(n, 2)} হলে n এর মান কত?", n, sol=f"n(n−1) = {perm(n, 2)}")


@gen
def word_arrangement():
    """শব্দের বর্ণ সাজানো"""
    w = rc(["BANANA", "APPLE", "LEVEL", "SUCCESS", "MISSISSIPPI", "COMMITTEE", "BANGLADESH", "PARALLEL", "BOOK", "DHAKA", "TOMATO", "SCHOOL", "ENGLISH", "ALLAH"] [:-1])
    v = factorial(len(w))
    for c in Counter(w).values():
        v //= factorial(c)
    return mcq(f"{w} শব্দটির সবগুলো বর্ণ একত্রে নিয়ে কত প্রকারে সাজানো যায়?", v, sol=f"{len(w)}!" + "".join(f"/{c}!" for c in Counter(w).values() if c > 1))


@gen
def committee():
    """কমিটি গঠন"""
    m, w = ri(4, 8), ri(3, 7)
    a, b = ri(2, 3), ri(1, 3)
    t = ri(1, 3)
    if t == 1:
        return mcq(f"{m + w} জন সদস্য থেকে {a + b} সদস্যের একটি কমিটি কত প্রকারে গঠন করা যায়?", comb(m + w, a + b), sol=C_(m + w, a + b))
    if t == 2:
        return mcq(f"{m} জন পুরুষ ও {w} জন মহিলা থেকে {a} জন পুরুষ ও {b} জন মহিলা নিয়ে কত প্রকারে কমিটি গঠন করা যায়?", comb(m, a) * comb(w, b), sol=f"{C_(m, a)} × {C_(w, b)}")
    r = ri(3, 4)
    return mcq(f"{m} জন পুরুষ ও {w} জন মহিলা থেকে {r} সদস্যের এমন কমিটি কত প্রকারে গঠন করা যায় যাতে কমপক্ষে একজন মহিলা থাকে?", comb(m + w, r) - comb(m, r),
               sol=f"{C_(m + w, r)} − {C_(m, r)}")


@gen
def together():
    """দুইজন সবসময় একসাথে / কখনো একসাথে নয়"""
    n = ri(5, 9)
    if rc([True, False]):
        return mcq(f"{n} জন ব্যক্তি একটি সারিতে বসবে। নির্দিষ্ট দুইজন সবসময় পাশাপাশি বসলে কত প্রকারে বসা যায়?", 2 * factorial(n - 1), sol=f"2 × {n - 1}!")
    return mcq(f"{n} জন ব্যক্তি একটি সারিতে বসবে। নির্দিষ্ট দুইজন কখনোই পাশাপাশি না বসলে কত প্রকারে বসা যায়?", factorial(n) - 2 * factorial(n - 1), sol=f"{n}! − 2×{n - 1}!")


@gen
def number_forming():
    """অঙ্ক দিয়ে সংখ্যা গঠন"""
    ds = sorted(random.sample(range(1, 10), 5))
    k = ri(3, 4)
    kind = rc(["জোড়", "বিজোড়", "সব"])
    cnt = 0
    for p in itertools.permutations(ds, k):
        n = int("".join(map(str, p)))
        if kind == "সব" or (kind == "জোড়" and n % 2 == 0) or (kind == "বিজোড়" and n % 2 == 1):
            cnt += 1
    if cnt == 0:
        raise ValueError
    adj = "" if kind == "সব" else f"{kind} "
    return mcq(f"{', '.join(map(str, ds))} অঙ্কগুলো একবার করে ব্যবহার করে {k} অঙ্কবিশিষ্ট কতগুলো {adj}সংখ্যা গঠন করা যায়?", cnt, sol="সরাসরি গণনা/সূত্রে প্রাপ্ত")


@gen
def with_repetition():
    """পুনরাবৃত্তিসহ সংখ্যা গঠন"""
    d, k = ri(3, 6), ri(2, 4)
    return mcq(f"1 থেকে {d} পর্যন্ত অঙ্কগুলো ব্যবহার করে (পুনরাবৃত্তি করা যাবে) {k} অঙ্কবিশিষ্ট কতগুলো সংখ্যা গঠন করা যায়?", d ** k, sol=f"{d}^{k}")


@gen
def circular():
    """বৃত্তাকার বিন্যাস"""
    n = ri(4, 9)
    return mcq(f"{n} জন ব্যক্তি একটি গোলটেবিলের চারপাশে কত প্রকারে বসতে পারে?", factorial(n - 1), sol=f"({n}−1)!")


@gen
def geometry_counts():
    """বিন্দু থেকে রেখা/ত্রিভুজ/কর্ণ"""
    n = ri(5, 12)
    t = ri(1, 4)
    if t == 1:
        return mcq(f"একটি তলে {n}টি বিন্দু আছে, যাদের কোনো তিনটি সমরেখ নয়। এদের সংযোগে কতগুলো সরলরেখা আঁকা যায়?", comb(n, 2), sol=C_(n, 2))
    if t == 2:
        return mcq(f"একটি তলে {n}টি বিন্দু আছে, যাদের কোনো তিনটি সমরেখ নয়। এদের শীর্ষ করে কতগুলো ত্রিভুজ আঁকা যায়?", comb(n, 3), sol=C_(n, 3))
    if t == 3:
        return mcq(f"{n} বাহুবিশিষ্ট বহুভুজের কর্ণের সংখ্যা কত?", n * (n - 3) // 2, sol=f"{C_(n, 2)} − {n}")
    return mcq(f"একটি তলে {n}টি বিন্দু আছে, যাদের কোনো তিনটি সমরেখ নয়। এদের শীর্ষ করে কতগুলো চতুর্ভুজ আঁকা যায়?", comb(n, 4), sol=C_(n, 4))


@gen
def handshake():
    """করমর্দন"""
    n = ri(6, 30)
    return mcq(f"একটি সভায় {n} জন উপস্থিত। প্রত্যেকে প্রত্যেকের সাথে একবার করে করমর্দন করলে মোট কয়টি করমর্দন হবে?", comb(n, 2), sol=C_(n, 2))


@gen
def vowels_together():
    """স্বরবর্ণ একত্রে রেখে সাজানো"""
    w = rc(["EQUATION", "TRIANGLE", "DAUGHTER", "OUTRAGE", "MACHINE", "NATURE"])
    v = sum(1 for c in w if c in "AEIOU")
    c_ = len(w) - v
    return mcq(f"{w} শব্দটির বর্ণগুলো থেকে স্বরবর্ণগুলো সবসময় একত্রে রেখে কত প্রকারে সাজানো যায়?", factorial(c_ + 1) * factorial(v), sol=f"({c_}+1)! × {v}!")


@gen
def sum_binomial():
    """ⁿC₀ + ⁿC₁ + ... + ⁿCₙ"""
    n = ri(4, 12)
    return mcq(f"{C_(n, 0)} + {C_(n, 1)} + {C_(n, 2)} + ... + {C_(n, n)} এর মান কত?", 2 ** n, sol=f"2^{n}")


if __name__ == "__main__":
    run(TITLE)
