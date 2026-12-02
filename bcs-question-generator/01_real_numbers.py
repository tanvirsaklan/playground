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

TITLE = "১। বাস্তব সংখ্যা"


@gen
def bodmas():
    """BODMAS নিয়মে সরলীকরণ"""
    f = ri(1, 4)
    if f == 1:
        a, b, c, d, e = ri(10, 60), ri(2, 12), ri(2, 9), ri(2, 9), ri(2, 9)
        v, s = a + b * c - d * e, f"{a} + {b} × {c} − {d} × {e}"
    elif f == 2:
        a, b, c, d = ri(3, 30), ri(3, 30), ri(2, 9), ri(2, 20)
        v, s = (a + b) * c - d, f"({a} + {b}) × {c} − {d}"
    elif f == 3:
        c, k, b, d = ri(2, 9), ri(2, 15), ri(2, 12), ri(5, 50)
        a = c * k
        v, s = a // c * b + d, f"{a} ÷ {c} × {b} + {d}"
    else:
        a, b, c, d = ri(20, 90), ri(2, 9), ri(2, 9), ri(2, 9)
        v, s = a - (b + c) * d, f"{a} − ({b} + {c}) × {d}"
    return mcq(f"সরল করুন: {s} = কত?", v, sol=f"{s} = {v}")


@gen
def fraction_ops():
    """ভগ্নাংশের যোগ-বিয়োগ-গুণ-ভাগ"""
    f1, f2 = Fraction(ri(1, 9), ri(2, 9)), Fraction(ri(1, 9), ri(2, 9))
    op = rc(["+", "−", "×", "÷"])
    if op == "−" and f1 < f2:
        f1, f2 = f2, f1
    v = {"+": f1 + f2, "−": f1 - f2, "×": f1 * f2, "÷": f1 / f2}[op]
    if v == 0 or f1 == f2:
        raise ValueError
    s = f"({fmt(f1)}) {op} ({fmt(f2)})"
    return mcq(f"মান নির্ণয় করুন: {s}", v, sol=f"{s} = {fmt(v)}")


@gen
def decimal_ops():
    """দশমিক সংখ্যার হিসাব"""
    a, b = Fraction(ri(11, 99), 10), Fraction(ri(11, 99), 10)
    op = rc(["+", "−", "×"])
    if op == "−" and a < b:
        a, b = b, a
    v = {"+": a + b, "−": a - b, "×": a * b}[op]
    if v == 0:
        raise ValueError
    s = f"{fmt(float(a))} {op} {fmt(float(b))}"
    return mcq(f"{s} = কত?", round(float(v), 2), sol=f"{s} = {fmt(round(float(v), 2))}")


@gen
def recurring():
    """পৌনঃপুনিক দশমিককে ভগ্নাংশে রূপান্তর"""
    k = ri(1, 3)
    if k == 1:
        a = ri(1, 8)
        v, s = Fraction(a, 9), "০." + str(a) * 5 + "..."
    elif k == 2:
        ab = ri(10, 98)
        v, s = Fraction(ab, 99), "0." + str(ab) * 3 + "..."
    else:
        a, b = ri(1, 9), ri(1, 9)
        v, s = Fraction(9 * a + b, 90), f"0.{a}" + str(b) * 4 + "..."
    s = s.replace("০", "0")
    return mcq(f"পৌনঃপুনিক দশমিক {s} কে সরল ভগ্নাংশে প্রকাশ করলে হয়-", v,
               sol=f"{s} = {fmt(v)}")


@gen
def primes():
    """মৌলিক সংখ্যা সংক্রান্ত"""
    f = ri(1, 3)
    if f == 1:
        n = rc([20, 30, 40, 50, 60, 70, 80, 90, 100])
        v = sum(is_prime(i) for i in range(2, n))
        return mcq(f"{n} এর চেয়ে ছোট মৌলিক সংখ্যা কয়টি?", v, sol=f"১ থেকে {n} এর মধ্যে মৌলিক সংখ্যা {v}টি")
    if f == 2:
        n = ri(20, 200)
        v = next(i for i in range(n + 1, n + 100) if is_prime(i))
        return mcq(f"{n} এর চেয়ে বড় ক্ষুদ্রতম মৌলিক সংখ্যা কোনটি?", v, sol=f"{n} এর পরের মৌলিক সংখ্যা {v}")
    a = ri(10, 90)
    b = a + ri(10, 30)
    ps = [i for i in range(a + 1, b) if is_prime(i)]
    return mcq(f"{a} ও {b} এর মধ্যবর্তী মৌলিক সংখ্যা কয়টি?", len(ps), sol="মৌলিক সংখ্যাগুলো: " + ", ".join(map(str, ps)))


@gen
def perfect_square():
    """পূর্ণবর্গ সংখ্যা"""
    f = ri(1, 3)
    if f == 3:
        m = ri(8, 90)
        r = math.isqrt(m)
        if r * r == m:
            raise ValueError
        v = (r + 1) ** 2 - m
        return mcq(f"{m} এর সাথে ক্ষুদ্রতম কোন সংখ্যা যোগ করলে যোগফল পূর্ণবর্গ হবে?", v,
                   sol=f"{m} এর পরের পূর্ণবর্গ {(r + 1) ** 2}; {(r + 1) ** 2} − {m} = {v}")
    p, k = rc([2, 3, 5, 6, 7, 10, 11, 13]), ri(2, 12)
    n = p * k * k
    if f == 1:
        return mcq(f"ক্ষুদ্রতম কোন সংখ্যা দ্বারা {n} কে গুণ করলে গুণফল পূর্ণবর্গ হবে?", p, sol=f"{n} = {p} × {k}²")
    return mcq(f"ক্ষুদ্রতম কোন সংখ্যা দ্বারা {n} কে ভাগ করলে ভাগফল পূর্ণবর্গ হবে?", p, sol=f"{n} = {p} × {k}²")


@gen
def sqrt_val():
    """বর্গমূল নির্ণয়"""
    f = ri(1, 3)
    if f == 1:
        n = ri(21, 99)
        return mcq(f"√{n * n} = কত?", n, sol=f"{n}² = {n * n}")
    if f == 2:
        d = ri(2, 29)
        x = Fraction(d * d, 100)
        v = Fraction(d, 10)
        return mcq(f"√{fmt(float(x))} = কত?", float(v), sol=f"√({d * d}/100) = {d}/10")
    r, b = ri(3, 9), ri(2, 7)
    a = r * r - b
    if a <= 0:
        raise ValueError
    return mcq(f"√({a} + √{b * b}) = কত?", r, sol=f"√({a} + {b}) = √{r * r} = {r}")


@gen
def series_sum():
    """স্বাভাবিক/জোড়/বিজোড় সংখ্যার যোগফল"""
    f = ri(1, 4)
    n = ri(10, 100)
    if f == 1:
        return mcq(f"১ থেকে {n} পর্যন্ত স্বাভাবিক সংখ্যার যোগফল কত?", n * (n + 1) // 2, sol=f"n(n+1)/2 = {n}×{n + 1}/2")
    if f == 2:
        return mcq(f"প্রথম {n}টি বিজোড় স্বাভাবিক সংখ্যার যোগফল কত?", n * n, sol=f"প্রথম n বিজোড়ের যোগফল = n² = {n * n}")
    if f == 3:
        return mcq(f"প্রথম {n}টি জোড় স্বাভাবিক সংখ্যার যোগফল কত?", n * (n + 1), sol=f"n(n+1) = {n}×{n + 1}")
    a = ri(2, 20)
    b = a + ri(10, 60)
    v = (b * (b + 1) - (a - 1) * a) // 2
    return mcq(f"{a} থেকে {b} পর্যন্ত স্বাভাবিক সংখ্যাগুলোর যোগফল কত?", v, sol=f"S({b}) − S({a - 1}) = {v}")


@gen
def remainder_div():
    """ভাগশেষ ও বিভাজ্যতা"""
    f = ri(1, 4)
    if f == 1:
        n, d = ri(100, 9999), ri(3, 19)
        return mcq(f"{n} কে {d} দ্বারা ভাগ করলে ভাগশেষ কত?", n % d, sol=f"{n} = {d}×{n // d} + {n % d}")
    if f == 2:
        d = rc([4, 6, 8, 9, 11, 12])
        c = d * ri(12, 900)
        js = random.sample(range(1, d), 3)
        return mcq(f"নিচের কোন সংখ্যাটি {d} দ্বারা নিঃশেষে বিভাজ্য?", c, [c + j for j in js], sol=f"{c} ÷ {d} = {c // d}")
    if f == 3:
        n, d = ri(100, 999), ri(5, 19)
        v = (-n) % d
        if v == 0:
            raise ValueError
        return mcq(f"{n} এর সাথে ক্ষুদ্রতম কত যোগ করলে যোগফল {d} দ্বারা বিভাজ্য হবে?", v, sol=f"{n} ÷ {d} এ ভাগশেষ {n % d}; {d} − {n % d} = {v}")
    a, b = ri(2, 9), ri(10, 99)
    return mcq(f"{a}{sup(b)} এর একক স্থানীয় অঙ্ক কত?", pow(a, b, 10), sol=f"একক অঙ্কের চক্র ধরে হিসাব করলে {pow(a, b, 10)}")


@gen
def compare_frac():
    """ভগ্নাংশের তুলনা"""
    fr = []
    while len(fr) < 4:
        n, d = ri(1, 11), ri(2, 12)
        if n < d and gcd(n, d) == 1 and all(Fraction(n, d) != Fraction(x, y) for x, y in fr):
            fr.append((n, d))
    big = rc([True, False])
    best = (max if big else min)(fr, key=lambda t: Fraction(*t))
    s = lambda t: f"{t[0]}/{t[1]}"
    return mcq(f"নিচের ভগ্নাংশগুলোর মধ্যে কোনটি {'বৃহত্তম' if big else 'ক্ষুদ্রতম'}?", s(best),
               [s(t) for t in fr if t != best], sol="দশমিকে রূপান্তর: " + ", ".join(f"{s(t)}={float(Fraction(*t)):.3f}" for t in fr))


@gen
def rational_irrational():
    """মূলদ ও অমূলদ সংখ্যা চেনা"""
    ps = random.sample([2, 3, 5, 6, 7, 10, 11, 13], 3)
    k = ri(2, 15)
    if rc([True, False]):
        return mcq("নিচের কোনটি অমূলদ সংখ্যা?", f"√{ps[0]}",
                   [f"√{k * k}", f"{ri(1, 9)}/{ri(10, 19)}", f"০.{ri(1, 9)}{ri(1, 9)}{ri(1, 9)}"],
                   sol=f"√{ps[0]} পূর্ণবর্গ নয়, তাই অমূলদ")
    return mcq("নিচের কোনটি মূলদ সংখ্যা?", f"√{k * k}", [f"√{p}" for p in ps],
               sol=f"√{k * k} = {k}")


@gen
def absolute():
    """পরম মান ও ঋণাত্মক সংখ্যা"""
    a, b, c = ri(-30, 30), ri(-30, 30), ri(-30, 30)
    v = abs(a - b) + abs(c)
    return mcq(f"|{a} − ({b})| + |{c}| এর মান কত?", v, sol=f"|{a - b}| + |{c}| = {v}")


if __name__ == "__main__":
    run(TITLE)
