"""Numerical audit: shoot twice, integrate the original second-derivative formula."""

from fractions import Fraction as Q
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from pulse import enclose, sample


def trial(t, rows):
    d = t * t

    def shoot(r):
        init = r
        y = [r, 1.0, 0.0]
        for row in rows:
            w, a, b = [float(Q(x)) for x in row]

            def ode(u, y):
                r, v, _ = y
                f = np.cos(np.pi * u)
                B = (a + b + (a - b) * f) / 2
                Bpp = (b - a) * np.pi**2 * f / (2 * w**2)
                cost = (
                    d * (r * B) ** 4
                    + 2 * d**2 * (r * B * v) ** 2
                    - r**4 * B * Bpp
                    + d**3 * v**4
                ) / 2
                return w * np.array([d * v, -r * B**2, cost])

            sol = solve_ivp(
                ode,
                (0, 1),
                y,
                method="DOP853",
                atol=2.0e-14,
                rtol=8.0e-14,
                max_step=0.04,
            )
            assert sol.success
            y = sol.y[:, -1]
        r, v, f = y
        return r, v, f + d**2 * (init + r) / 2

    a = shoot(2.0)[1]
    b = shoot(3.0)[1]
    lft = 2 + (-1 - a) / (b - a)
    rgt, v, f = shoot(lft)
    assert abs(v + 1) < 1.0e-11
    return np.array([lft, rgt, f])


def audit():
    controls = {
        "limit": sample,
        "shorter": [["399/500", 0, 1], ["101/500", 1, 1], ["399/500", 1, 0]],
        "asym": [["3/5", 0, 1], ["1/5", 1, 1], [1, 1, 0]],
        "two": [
            ["1/2", 0, 1],
            ["1/2", 1, 0],
            ["1/2", 0, 0],
            ["1/2", 0, 1],
            ["1/2", 1, 0],
        ],
    }
    for angle in [Q(1, 10), Q(1, 2)]:
        values = {}
        for name, rows in controls.items():
            numeric = trial(float(angle), rows)
            bounds = enclose(angle, rows, 40)
            assert all(x.overlaps(y) for x, y in zip(bounds, enclose(angle, rows, 56)))
            err = max(abs(numeric - np.array(list(map(float, bounds)))))
            print(name, angle, bounds[-1].str(20), "abs. discrepancy", err)
            assert err < 2.0e-10
            values[name] = bounds[-1]
        assert values["shorter"] < values["limit"]
        reverse = [[w, b, a] for w, a, b in reversed(controls["asym"])]
        rl, rr, rf = enclose(angle, reverse)
        al, ar, af = enclose(angle, controls["asym"])
        assert rl.overlaps(ar) and rr.overlaps(al) and rf.overlaps(af) and al > ar


def figure():
    x = np.linspace(-0.9, 0.9, 7201)
    b = np.cos(np.pi * np.maximum(np.abs(x) - 0.1, 0) / 1.6) ** 2
    t = np.r_[0, np.cumsum((b[1:] + b[:-1]) * np.diff(x) / 2)]
    v = 1 - 2.5 * np.r_[0, np.cumsum((b[1:] ** 2 + b[:-1] ** 2) * np.diff(x) / 2)]
    assert abs(v[-1] + 1) < 1.0e-11
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.7), layout="constrained")
    for ax, xx, yy, vv, span, title, xlabel in [
        (
            axes[0],
            x,
            b,
            v,
            (-0.1, 0.1),
            "Field and slope",
            "Axial distance from center, s",
        ),
        (
            axes[1],
            t,
            b * 2.5,
            v,
            (0.4, 0.6),
            "Weighted field and slope",
            "Fraction of rotation, t",
        ),
    ]:
        ax.axvspan(*span, color="#fde2ab", label="At field limit")
        ax.plot(xx, yy, color="#08695d", lw=2.6, label="b" if span[0] < 0 else "q")
        ax.plot(xx, vv, color="#9f4129", lw=2, label="v", linestyle="--")
        ax.axhline(0, color="#35495a", lw=0.7)
        ax.spines[["right", "top"]].set_visible(False)
        ax.set(title=title, xlabel=xlabel)
        ax.legend(frameon=False, loc="lower left")
    fig.savefig("profile.png", dpi=200)


if __name__ == "__main__":
    audit()
    figure()
