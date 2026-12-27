"""Ball check for an upper bound on theta^5 C, in units with peak limit one."""

import argparse
import json
from fractions import Fraction as Q
from flint import arb, arb_series as series, ctx

sample = [["4/5", 0, 1], ["1/5", 1, 1], ["4/5", 1, 0]]


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def rational(x):
    check(type(x) in [str, int], "use integers or quoted fractions")
    return Q(x)


def shape(rows):
    items = []
    end = Q(0)
    area = Q(0)
    for row in rows:
        w, a, b = map(rational, row)
        check(0 < w and a == end and 0 <= b <= 1, "width, continuity or peak")
        items.append(tuple(arb(str(y)) for y in (w, a, b)))
        area += w * (a + b) / 2
        end = b
    check(end == 0 and area == 1, "end value or rotation")
    return items


def evaluate(g, h, err, n, integrate=False):
    y = arb(0)
    for j in reversed(range(n)):
        term = g[j]
        y = h * y + (term / (j + 1) if integrate else term)
    y += arb(0, err)
    return h * y if integrate else y


def panels(items, d, n, steps=16):
    ctx.cap = n
    p = arb.pi()
    h = arb(1) / steps
    for w, a, b in items:
        for i in range(steps):
            phase = series([p * h * i, p])
            field = (a + b) / 2 + phase.cos() * ((a - b) / 2)
            grad = phase.sin() * ((b - a) * p / (2 * w))
            yield w, h, field, grad, field * field


def propagate(rows, d, n, r, v, energy=False):
    total = arb(0)
    for w, h, b, g, b2 in rows:
        # Radius 1/4 in fractional segment coordinate. h=1/16.
        tail = (4 * h) ** n / (1 - 4 * h)
        sup = (1 + abs(r) + abs(v)) * w.exp()
        if energy:
            check(r > d * w * h * sup, "first image not certified on a panel")
        rr = [r]
        vv = [v]
        for j in range(n - 1):
            rr.append(w * d * vv[j] / (j + 1))
            vv.append(-w * sum(b2[k] * rr[j - k] for k in range(j + 1)) / (j + 1))
        if energy:
            R, V = series(rr), series(vv)
            Y = R * b
            F = d * Y**4 + (R * (R * g + V * d * b)) ** 2 / 2 + (Y * V * d) ** 2 / 2
            bound = sup**4 * (18 + (4 / w + 2) ** 2 / 2)
            total += w * evaluate(F, h, bound * tail, n, True)
        r = evaluate(rr, h, sup * tail, n)
        v = evaluate(vv, h, sup * tail, n)
    return r, v, total


def enclose(theta, profile=sample, n=40):
    check(0 < theta <= 1, "theta range")
    ctx.prec = 4 * n
    d = arb(str(theta)) ** 2
    data = list(panels(shape(profile), d, n))
    a, c, _ = propagate(data, d, n, arb(1), arb(0))
    b, e, _ = propagate(data, d, n, arb(0), arb(1))
    check((a * e - b * c).contains(1) and c < 0, "transfer")
    left = (-1 - e) / c
    right, final, f = propagate(data, d, n, left, arb(1), True)
    check(left > 0 and right > 0 and final.contains(-1), "conjugate planes")
    return left, right, f


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theta", type=Q, default=Q(1, 10))
    parser.add_argument("--segments", type=json.loads, default=sample)
    parser.add_argument("--order", choices=(32, 40, 56), type=int, default=40)
    parser.add_argument("--below", type=Q)
    args = parser.parse_args()
    try:
        lft, rgt, f = enclose(args.theta, args.segments, args.order)
        print("scaled end heights", lft.str(20), rgt.str(20))
        print("scaled cost", f.str(24))
        if args.below is not None:
            check(f < arb(str(args.below)), "strict bound not certified")
            print("certified below", args.below)
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
