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

TITLE = "১১। সরল সহসমীকরণ"


def eq(a, b, c):
    t = pol([a, 0], "x") if a else ""
    return f"{pol([a], 'x')} {'+' if b > 0 else '−'} {abs(b) if abs(b) != 1 else ''}y = {c}"


def eqs(a, b, c):
    s = ("" if a == 1 else "−" if a == -1 else str(a)) + "x"
    t = ("" if abs(b) == 1 else str(abs(b))) + "y"
    return f"{s} {'+' if b > 0 else '−'} {t} = {c}"


@gen
def system_general():
    """ax+by=c জোড়া সমীকরণ"""
    x, y = ri(-8, 9), ri(-8, 9)
    a, b, d, e = ri(1, 6), ri(-6, 6), ri(1, 6), ri(-6, 6)
    if b == 0 or e == 0 or a * e == b * d:
        raise ValueError
    c, f = a * x + b * y, d * x + e * y
    tgt = rc(["x", "y", "x + y", "x − y", "xy"])
    v = {"x": x, "y": y, "x + y": x + y, "x − y": x - y, "xy": x * y}[tgt]
    return mcq(f"{eqs(a, b, c)} এবং {eqs(d, e, f)} হলে {tgt} এর মান কত?", v, sol=f"সমাধান: x = {x}, y = {y}")


@gen
def sum_diff_system():
    """x+y ও x−y দেওয়া"""
    x, y = ri(2, 30), ri(1, 25)
    tgt = rc(["x", "y", "xy", "x² + y²"])
    v = {"x": x, "y": y, "xy": x * y, "x² + y²": x * x + y * y}[tgt]
    return mcq(f"x + y = {x + y} এবং x − y = {x - y} হলে {tgt} এর মান কত?", v, sol=f"x = {x}, y = {y}")


@gen
def two_numbers():
    """দুই সংখ্যার যোগফল ও অন্তর"""
    a, b = ri(10, 90), ri(2, 40)
    if a <= b:
        raise ValueError
    return mcq(f"দুইটি সংখ্যার যোগফল {a + b} ও অন্তর {a - b} হলে বড় সংখ্যাটি কত?", a, sol=f"বড় সংখ্যা = ({a + b} + {a - b})/2")


@gen
def two_digit():
    """দুই অঙ্কের সংখ্যা"""
    a, b = ri(1, 9), ri(0, 9)
    if a == b:
        raise ValueError
    n, sw = 10 * a + b, 10 * b + a
    S = a + b
    d = sw - n
    w = "বাড়ে" if d > 0 else "কমে"
    return mcq(f"একটি দুই অঙ্কবিশিষ্ট সংখ্যার অঙ্কদ্বয়ের যোগফল {S}। অঙ্কদ্বয় স্থান বিনিময় করলে সংখ্যাটি {abs(d)} {w}। সংখ্যাটি কত?", n,
               sol=f"a + b = {S}; (10b + a) − (10a + b) = {d} ⟹ b − a = {d // 9}")


@gen
def price_problem():
    """দাম নির্ণয়ের সমস্যা"""
    p, q = ri(5, 40), ri(5, 40)
    if p == q:
        raise ValueError
    a, b, c, d = ri(1, 5), ri(1, 5), ri(1, 5), ri(1, 5)
    if a * d == b * c:
        raise ValueError
    I, J = a * p + b * q, c * p + d * q
    return mcq(f"{a}টি কলম ও {b}টি খাতার দাম {I} টাকা এবং {c}টি কলম ও {d}টি খাতার দাম {J} টাকা। একটি কলমের দাম কত?", p, unit="টাকা",
               sol=f"কলম = {p} টাকা, খাতা = {q} টাকা")


@gen
def boat_stream():
    """নৌকা ও স্রোত"""
    u, v = ri(2, 9), ri(1, 6)
    if u <= v:
        raise ValueError
    down, up = u + v, u - v
    if rc([True, False]):
        return mcq(f"একটি নৌকা স্রোতের অনুকূলে ঘণ্টায় {down} কি.মি. এবং প্রতিকূলে ঘণ্টায় {up} কি.মি. যায়। স্থির পানিতে নৌকার বেগ কত?", u, unit="কি.মি./ঘণ্টা",
                   sol=f"({down}+{up})/2")
    return mcq(f"একটি নৌকা স্রোতের অনুকূলে ঘণ্টায় {down} কি.মি. এবং প্রতিকূলে ঘণ্টায় {up} কি.মি. যায়। স্রোতের বেগ কত?", v, unit="কি.মি./ঘণ্টা",
               sol=f"({down}−{up})/2")


@gen
def infinite_solutions():
    """অসংখ্য সমাধান/কোনো সমাধান নেই এর শর্ত"""
    a, b, c, m = ri(1, 5), ri(1, 5), ri(1, 9), ri(2, 4)
    if rc([True, False]):
        return mcq(f"{a}x + {b}y = {c} এবং {a * m}x + ky = {c * m} সমীকরণ জোড়ার অসংখ্য সমাধান থাকলে k এর মান কত?", b * m, sol=f"অনুপাত সমান: k = {b}×{m}")
    return mcq(f"{a}x + {b}y = {c} এবং {a * m}x + ky = {c * m + 1} সমীকরণ জোড়ার কোনো সমাধান না থাকলে k এর মান কত?", b * m, sol=f"x এর সহগের অনুপাত = y এর সহগের অনুপাত ≠ ধ্রুবকের অনুপাত; k = {b * m}")


@gen
def intersection_point():
    """দুই সরলরেখার ছেদবিন্দু"""
    x, y = ri(-6, 8), ri(-6, 8)
    a, b, d, e = ri(1, 4), ri(1, 4), ri(1, 4), ri(-4, -1)
    if a * e == b * d:
        raise ValueError
    c, f = a * x + b * y, d * x + e * y
    ok = f"({x}, {y})"
    wr = [f"({y}, {x})", f"({x + 1}, {y})", f"({x}, {y - 1})", f"({-x}, {y})"]
    return mcq(f"{eqs(a, b, c)} এবং {eqs(d, e, f)} রেখাদ্বয়ের ছেদবিন্দু কোনটি?", ok, wr, sol=f"সমাধান: x = {x}, y = {y}")


@gen
def ticket_problem():
    """টিকিট/মুদ্রা সংক্রান্ত সমস্যা"""
    a, b = ri(5, 40), ri(5, 40)
    pa, pb = rc([10, 20, 50]), rc([100, 200, 500])
    tot = a + b
    amt = a * pa + b * pb
    return mcq(f"মোট {tot}টি টিকিট বিক্রি হলো; কিছু টিকিটের দাম {pa} টাকা, বাকিগুলোর {pb} টাকা। মোট বিক্রয় {amt} টাকা হলে {pb} টাকার টিকিট কয়টি?", b,
               sol=f"{pa}x + {pb}y = {amt}, x + y = {tot} ⟹ y = {b}")


@gen
def age_system():
    """বয়সের সহসমীকরণ"""
    f_, s_ = ri(30, 50), ri(5, 20)
    if f_ <= 2 * s_:
        raise ValueError
    return mcq(f"পিতা ও পুত্রের বয়সের সমষ্টি {f_ + s_} বছর এবং বয়সের পার্থক্য {f_ - s_} বছর। পুত্রের বয়স কত?", s_, unit="বছর", sol=f"({f_ + s_} − {f_ - s_})/2")


if __name__ == "__main__":
    run(TITLE)
