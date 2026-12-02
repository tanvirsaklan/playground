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

TITLE = "২০। পরিসংখ্যান ও সম্ভাব্যতা"
Fr = Fraction


def data(n, lo=5, hi=60):
    return [ri(lo, hi) for _ in range(n)]


@gen
def mean_basic():
    """গড় নির্ণয়"""
    n = ri(4, 8)
    xs = data(n)
    xs[-1] += (-sum(xs)) % n
    m = sum(xs) // n
    return mcq(f"{', '.join(map(str, xs))} সংখ্যাগুলোর গড় কত?", m, sol=f"যোগফল {sum(xs)} ÷ {n}")


@gen
def median():
    """মধ্যক"""
    n = ri(5, 9)
    xs = data(n, 3, 50)
    s = sorted(xs)
    v = Fr(s[n // 2]) if n % 2 else Fr(s[n // 2 - 1] + s[n // 2], 2)
    return mcq(f"{', '.join(map(str, xs))} সংখ্যাগুলোর মধ্যক কত?", float(v) if v.denominator != 1 else int(v), sol="সাজানো: " + ", ".join(map(str, s)))


@gen
def mode():
    """প্রচুরক"""
    xs = random.sample(range(2, 40), 4)
    m = rc(xs)
    ls = xs + [m] * ri(1, 2) + [m]
    random.shuffle(ls)
    cnt = Counter(ls).most_common()
    if len(cnt) > 1 and cnt[0][1] == cnt[1][1]:
        raise ValueError
    return mcq(f"{', '.join(map(str, ls))} উপাত্তের প্রচুরক কত?", cnt[0][0], [x for x in xs if x != cnt[0][0]] + [cnt[0][0] + 1], sol=f"{cnt[0][0]} সবচেয়ে বেশিবার ({cnt[0][1]} বার) এসেছে")


@gen
def range_():
    """পরিসর"""
    xs = data(ri(5, 8), 1, 90)
    return mcq(f"{', '.join(map(str, xs))} উপাত্তের পরিসর কত?", max(xs) - min(xs), sol=f"{max(xs)} − {min(xs)}")


@gen
def missing_value():
    """গড় থেকে অনুপস্থিত মান"""
    n, m = ri(4, 8), ri(10, 50)
    xs = [ri(max(1, m - 8), m + 8) for _ in range(n - 1)]
    x = n * m - sum(xs)
    if x <= 0:
        raise ValueError
    return mcq(f"{n}টি সংখ্যার গড় {m}। এদের মধ্যে {n - 1}টি সংখ্যা {', '.join(map(str, xs))} হলে অপর সংখ্যাটি কত?", x, sol=f"{n}×{m} − {sum(xs)}")


@gen
def new_member_mean():
    """নতুন সদস্য যুক্ত হলে গড়"""
    n, m, M2 = ri(5, 15), ri(20, 60), 0
    M2 = m + ri(1, 5)
    x = (n + 1) * M2 - n * m
    return mcq(f"{n} জন শিক্ষার্থীর গড় বয়স {m} বছর। নতুন একজন যুক্ত হওয়ায় গড় বয়স {M2} বছর হলো। নতুন শিক্ষার্থীর বয়স কত?", x, unit="বছর", sol=f"{n + 1}×{M2} − {n}×{m}")


@gen
def combined_mean():
    """দুই দলের মিলিত গড়"""
    n1, n2 = ri(5, 30), ri(5, 30)
    g = gcd(n1, n2)
    M, t = ri(40, 70), ri(1, 2)
    m1, m2 = M + t * n2 // g, M - t * n1 // g
    if m2 <= 0 or m1 > 100 or n1 == n2:
        raise ValueError
    return mcq(f"একটি শ্রেণির ক-শাখার {n1} জনের গড় নম্বর {m1} এবং খ-শাখার {n2} জনের গড় নম্বর {m2}। উভয় শাখার মিলিত গড় কত?", M, sol=f"({n1}×{m1} + {n2}×{m2})/{n1 + n2}")


@gen
def std_dev():
    """প্রমিত বিচ্যুতি ও ভেদাংক"""
    m, d = ri(10, 50), ri(1, 8)
    k = rc([2, 3])
    xs = [m - d, m + d] * k
    random.shuffle(xs)
    if rc([True, False]):
        return mcq(f"{', '.join(map(str, xs))} উপাত্তের প্রমিত বিচ্যুতি কত?", d, sol=f"গড় = {m}; ভেদাংক = {d * d}")
    return mcq(f"{', '.join(map(str, xs))} উপাত্তের ভেদাংক কত?", d * d, sol=f"গড় = {m}; প্রতিটি বিচ্যুতি ±{d}")


@gen
def freq_table_mean():
    """গণসংখ্যা সারণির গড়"""
    for _ in range(500):
        xs = sorted(random.sample(range(1, 15), 4))
        fs = [ri(1, 6) for _ in xs]
        tot, s_ = sum(fs), sum(x * f for x, f in zip(xs, fs))
        if s_ % tot == 0:
            break
    else:
        raise ValueError
    tb = "; ".join(f"মান {x} → গণসংখ্যা {f}" for x, f in zip(xs, fs))
    return mcq(f"নিচের গণসংখ্যা নিবেশনের গড় কত? ({tb})", s_ // tot, sol=f"Σfx/Σf = {s_}/{tot}")


@gen
def dice_prob():
    """ছক্কা নিক্ষেপের সম্ভাব্যতা"""
    t = ri(1, 4)
    if t == 1:
        return mcq("একটি ছক্কা নিক্ষেপ করলে জোড় সংখ্যা আসার সম্ভাব্যতা কত?", Fr(1, 2), sol="৩/৬")
    if t == 2:
        k = ri(2, 5)
        return mcq(f"একটি ছক্কা নিক্ষেপ করলে {k} বা তার চেয়ে বড় সংখ্যা আসার সম্ভাব্যতা কত?", Fr(7 - k, 6), sol=f"{7 - k}/6")
    if t == 3:
        return mcq("একটি ছক্কা নিক্ষেপ করলে মৌলিক সংখ্যা আসার সম্ভাব্যতা কত?", Fr(1, 2), sol="২, ৩, ৫ ⟹ ৩/৬")
    k = rc([3, 6])
    return mcq(f"একটি ছক্কা নিক্ষেপ করলে {k} দ্বারা বিভাজ্য সংখ্যা আসার সম্ভাব্যতা কত?", Fr(6 // k, 6), sol=f"অনুকূল ফল {6 // k}টি")


@gen
def two_dice():
    """দুই ছক্কার যোগফল"""
    s = ri(2, 12)
    if rc([True, False]):
        n = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
        return mcq(f"দুইটি ছক্কা একসাথে নিক্ষেপ করলে পয়েন্টের যোগফল {s} হওয়ার সম্ভাব্যতা কত?", Fr(n, 36), sol=f"অনুকূল ফল {n}টি, মোট ৩৬")
    n = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b >= s)
    return mcq(f"দুইটি ছক্কা একসাথে নিক্ষেপ করলে পয়েন্টের যোগফল কমপক্ষে {s} হওয়ার সম্ভাব্যতা কত?", Fr(n, 36), sol=f"অনুকূল ফল {n}টি, মোট ৩৬")


@gen
def coins():
    """মুদ্রা নিক্ষেপ"""
    n = ri(2, 4)
    k = ri(0, n)
    return mcq(f"{n}টি মুদ্রা একসাথে নিক্ষেপ করলে ঠিক {k}টি হেড আসার সম্ভাব্যতা কত?", Fr(comb(n, k), 2 ** n), sol=f"{C_(n, k)}/2^{n}" if False else f"C({n},{k})/{2 ** n}")


@gen
def cards():
    """তাসের প্যাকেট"""
    opts = [("লাল রঙের কার্ড", 26), ("হরতন কার্ড", 13), ("টেক্কা (এস)", 4), ("রাজা, রানী বা গোলাম (ফেস কার্ড)", 12), ("কালো রঙের টেক্কা", 2)]
    nm, k = rc(opts)
    return mcq(f"৫২টি তাসের একটি প্যাকেট থেকে একটি কার্ড তুললে সেটি {nm} হওয়ার সম্ভাব্যতা কত?", Fr(k, 52), sol=f"{k}/52")


@gen
def balls():
    """বল তোলা"""
    r, b = ri(2, 8), ri(2, 8)
    if rc([True, False]):
        return mcq(f"একটি ব্যাগে {r}টি লাল ও {b}টি নীল বল আছে। দৈবভাবে একটি বল তুললে সেটি লাল হওয়ার সম্ভাব্যতা কত?", Fr(r, r + b), sol=f"{r}/{r + b}")
    if r < 2:
        raise ValueError
    return mcq(f"একটি ব্যাগে {r}টি লাল ও {b}টি নীল বল আছে। একসাথে দুইটি বল তুললে দুইটিই লাল হওয়ার সম্ভাব্যতা কত?", Fr(comb(r, 2), comb(r + b, 2)),
               sol=f"C({r},2)/C({r + b},2)")


@gen
def union_prob():
    """P(A∪B) ও পরিপূরক"""
    a, b = ri(2, 8), ri(2, 8)
    c = ri(1, min(a, b) - 1) if min(a, b) > 1 else 1
    if a + b - c > 10:
        raise ValueError
    if rc([True, False]):
        return mcq(f"P(A) = {a / 10}, P(B) = {b / 10} এবং P(A ∩ B) = {c / 10} হলে P(A ∪ B) = কত?", round((a + b - c) / 10, 2), sol=f"{a / 10} + {b / 10} − {c / 10}")
    return mcq(f"কোনো ঘটনা A এর ঘটার সম্ভাব্যতা {a / 10} হলে A না ঘটার সম্ভাব্যতা কত?", round(1 - a / 10, 2), sol=f"1 − {a / 10}")


@gen
def independent():
    """স্বাধীন ঘটনা"""
    a, b, c, d = ri(1, 4), ri(2, 7), ri(1, 4), ri(2, 7)
    if a >= b or c >= d:
        raise ValueError
    return mcq(f"A ও B দুইটি স্বাধীন ঘটনা। P(A) = {a}/{b} এবং P(B) = {c}/{d} হলে P(A ∩ B) = কত?", Fr(a, b) * Fr(c, d), sol=f"{a}/{b} × {c}/{d}")


@gen
def pie_chart():
    """পাই চার্টের কেন্দ্রীয় কোণ"""
    T = rc([20, 36, 40, 45, 60, 72, 90, 100, 120, 180])
    N = ri(1, T - 1)
    if 360 * N % T:
        raise ValueError
    return mcq(f"একটি পাই চার্টে মোট {T} জন শিক্ষার্থীর মধ্যে {N} জন শিক্ষার্থীর জন্য নির্ধারিত অংশের কেন্দ্রীয় কোণ কত ডিগ্রি?", 360 * N // T, unit="°", sol=f"({N}/{T}) × 360°")


if __name__ == "__main__":
    run(TITLE)
