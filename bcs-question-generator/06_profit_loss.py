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

TITLE = "৬। লাভ ও ক্ষতি"
PL = [5, 10, 12, 15, 20, 25, 30, 40, 50]


def _pl(v, unit="%"):
    return f"{fmt(v)}{unit}"


@gen
def sp_from_profit():
    """ক্রয়মূল্য ও লাভ% থেকে বিক্রয়মূল্য"""
    C, p = ri(2, 50) * 100, rc(PL)
    up = rc([True, False])
    S = C * (100 + p if up else 100 - p) // 100
    return mcq(f"একটি জিনিস {C} টাকায় কিনে {p}% {'লাভে' if up else 'ক্ষতিতে'} বিক্রি করলে বিক্রয়মূল্য কত?", S, unit="টাকা",
               sol=f"{C}×{100 + p if up else 100 - p}/100 = {S}")


@gen
def cp_from_sp():
    """বিক্রয়মূল্য ও লাভ/ক্ষতি% থেকে ক্রয়মূল্য"""
    C, p, up = ri(2, 50) * 100, rc(PL), rc([True, False])
    S = C * (100 + p if up else 100 - p) // 100
    return mcq(f"একটি জিনিস {S} টাকায় বিক্রি করায় {p}% {'লাভ' if up else 'ক্ষতি'} হলো। জিনিসটির ক্রয়মূল্য কত?", C, unit="টাকা",
               sol=f"ক্রয়মূল্য = {S}×100/{100 + p if up else 100 - p} = {C}")


@gen
def profit_percent():
    """লাভ/ক্ষতির শতকরা হার"""
    C, p, up = ri(2, 50) * 100, rc(PL + [60, 75]), rc([True, False])
    S = C * (100 + p if up else 100 - p) // 100
    w = "লাভ" if up else "ক্ষতি"
    return mcq(f"{C} টাকায় ক্রয় করা একটি জিনিস {S} টাকায় বিক্রি করলে শতকরা কত {w} হয়?", p, unit="%", sol=f"{w} = {abs(S - C)} টাকা; ({abs(S - C)}/{C})×100 = {p}%")


@gen
def amount_profit_loss():
    """লাভ/ক্ষতি কত টাকা"""
    C, d = ri(5, 60) * 50, ri(1, 30) * 10
    up = rc([True, False])
    S = C + d if up else C - d
    if S <= 0:
        raise ValueError
    ok = f"{d} টাকা {'লাভ' if up else 'ক্ষতি'}"
    wr = [f"{d} টাকা {'ক্ষতি' if up else 'লাভ'}", f"{d + 10} টাকা {'লাভ' if up else 'ক্ষতি'}", f"{max(d - 10, 5)} টাকা {'ক্ষতি' if up else 'লাভ'}"]
    return mcq(f"একটি জিনিস {C} টাকায় কিনে {S} টাকায় বিক্রি করলে কত টাকা লাভ বা ক্ষতি হবে?", ok, wr, sol=f"{S} − {C} = {S - C}")


@gen
def equal_profit_loss():
    """একই দামে সমান% লাভ ও ক্ষতি"""
    p = rc([5, 10, 15, 20, 25, 30, 40, 50])
    v = round(p * p / 100, 2)
    return mcq(f"দুইটি জিনিস একই দামে বিক্রি করে একটিতে {p}% লাভ ও অপরটিতে {p}% ক্ষতি হলো। সামগ্রিকভাবে শতকরা কত ক্ষতি হবে?", v, unit="%",
               sol=f"ক্ষতি = ({p})²/100 = {fmt(v)}%")


@gen
def discount_price():
    """ছাড় সংক্রান্ত"""
    L, d = ri(2, 40) * 100, rc([5, 10, 15, 20, 25, 30, 40])
    S = L * (100 - d) // 100
    if rc([True, False]):
        return mcq(f"তালিকা মূল্য {L} টাকা। {d}% ছাড় দিলে বিক্রয়মূল্য কত?", S, unit="টাকা", sol=f"{L}×(100−{d})/100 = {S}")
    return mcq(f"একটি জিনিসের তালিকা মূল্য {L} টাকা। ক্রেতা {S} টাকায় কিনলে শতকরা কত ছাড় পেলেন?", d, unit="%", sol=f"ছাড় = {L - S} টাকা; ({L - S}/{L})×100 = {d}%")


@gen
def marked_price():
    """ছাড়ে লাভের জন্য তালিকা মূল্য"""
    C, p, d = ri(2, 40) * 100, rc([10, 20, 25, 30, 40, 50]), rc([10, 20, 25])
    L = Fraction(C * (100 + p), 100 - d)
    if L.denominator != 1:
        raise ValueError
    return mcq(f"একটি জিনিসের ক্রয়মূল্য {C} টাকা। {d}% ছাড় দিয়ে {p}% লাভ করতে হলে তালিকা মূল্য কত ধার্য করতে হবে?", int(L), unit="টাকা",
               sol=f"বিক্রয়মূল্য = {C}×{100 + p}/100; তালিকা মূল্য = বিক্রয়মূল্য×100/{100 - d} = {int(L)}")


@gen
def cp_equals_sp_items():
    """x টির ক্রয়মূল্য = y টির বিক্রয়মূল্য"""
    y = ri(5, 20)
    x = y + ri(1, 6)
    v = Fraction(100 * (x - y), y)
    return mcq(f"{x}টি কলার ক্রয়মূল্য {y}টি কলার বিক্রয়মূল্যের সমান হলে শতকরা কত লাভ হবে?", round(float(v), 2), unit="%",
               sol=f"লাভ% = (({x} − {y})/{y}) × 100")


@gen
def repair_cost():
    """অতিরিক্ত খরচসহ লাভ/ক্ষতি"""
    C, R, d = ri(10, 80) * 500, ri(1, 10) * 100, ri(-10, 20) * 100
    S = C + R + d
    if d == 0 or S <= 0:
        raise ValueError
    ok = f"{abs(d)} টাকা {'লাভ' if d > 0 else 'ক্ষতি'}"
    return mcq(f"একটি পুরনো মোটরসাইকেল {C} টাকায় কিনে মেরামতে {R} টাকা খরচ করে {S} টাকায় বিক্রি করা হলো। কত টাকা লাভ বা ক্ষতি হলো?", ok,
               [f"{abs(d)} টাকা {'ক্ষতি' if d > 0 else 'লাভ'}", f"{abs(S - C)} টাকা {'লাভ' if S > C else 'ক্ষতি'}" if abs(S - C) != abs(d) else f"{abs(d) + 100} টাকা লাভ",
                f"{abs(d) + 200} টাকা {'লাভ' if d > 0 else 'ক্ষতি'}", f"{abs(d) + R} টাকা {'লাভ' if d < 0 else 'ক্ষতি'}"],
               sol=f"মোট খরচ = {C + R}; বিক্রয় = {S}")


@gen
def chain_sale():
    """ধারাবাহিক বিক্রয়ে লাভ"""
    C, p, q = ri(2, 30) * 100, rc([10, 20, 25, 50]), rc([10, 20, 25, 50])
    S = Fraction(C * (100 + p) * (100 + q), 10000)
    if S.denominator != 1:
        raise ValueError
    return mcq(f"ক একটি সাইকেল খ কে {p}% লাভে এবং খ তা গ কে {q}% লাভে বিক্রি করে। ক এর ক্রয়মূল্য {C} টাকা হলে গ কত টাকা দিয়ে কিনল?", int(S), unit="টাকা",
               sol=f"{C}×{100 + p}/100×{100 + q}/100 = {int(S)}")


@gen
def equal_gain_loss():
    """দুই বিক্রয়মূল্যে সমান লাভ-ক্ষতি"""
    C, d = ri(5, 60) * 50, ri(1, 5) * 50
    S1, S2 = C + d, C - d
    return mcq(f"একটি জিনিস {S1} টাকায় বিক্রি করলে যত লাভ হয়, {S2} টাকায় বিক্রি করলে তত ক্ষতি হয়। জিনিসটির ক্রয়মূল্য কত?", C, unit="টাকা",
               sol=f"({S1} + {S2})/2 = {C}")


@gen
def dozen():
    """ডজন/সংখ্যায় কেনা-বেচা"""
    n, a, b = rc([12, 24, 36]), ri(2, 12) * 10, rc([5, 10, 15, 20, 25])
    cost_total = n * a
    S = cost_total * (100 + b) // 100
    return mcq(f"প্রতিটি {a} টাকা দরে {n}টি ডিম কিনে মোট {S} টাকায় বিক্রি করলে শতকরা কত লাভ হয়?", b, unit="%",
               sol=f"ক্রয় = {cost_total}; লাভ = {S - cost_total}; ({S - cost_total}/{cost_total})×100 = {b}%")


if __name__ == "__main__":
    run(TITLE)
