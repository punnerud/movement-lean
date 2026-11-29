"""Tests of the hypotheses in HYPOTHESES.md, one subcommand each:

    hypotheses.py masses        H1: the nuclei-at-rest error against m/M (seconds)
    hypotheses.py population    H2: the walkers' bias against spread and number of walkers (M3)
    hypotheses.py correlation   H3: how long the energy stays correlated, against nuclear mass (M3)
    hypotheses.py darwin        H4: the contact term of Klein-Gordon and Dirac hydrogen, and with g != 2
    hypotheses.py ring          H5: deterministic collisions of a heavy ball among light ones on a ring
    hypotheses.py scaling       H6: the m/M coefficient as c_inf - b sqrt(m/M), from the muonic ions alone
    hypotheses.py lamb          H7: the anomalous moment's part of the Lamb shift from the Pauli term
    hypotheses.py shock         H11: a push faster than sound: the front speed against the strength of the push
    hypotheses.py transport     H8-H10: spreading of the heavy ball in time, the cage, Green-Kubo

Each prints what it finds; nothing is fitted to the references.
"""
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import diffusion_mc
import three_body as tb

D2_PUBLISHED = -0.5987887843308   # D2+ (v = 0, N = 0), Taylor, Yan, Dalgarno and Babb 1998 (arXiv:physics/9811043), table 2


# ---------------------------------------------------------------- H1 -------------------------------------------------------------

def masses(quiet=False):
    say = (lambda *a, **k: None) if quiet else print
    """Our own curve (two basis sizes, to see how much of the small H2+ / D2+ corrections is the
    curve's error) and vibration; published energies from the references in three_body.SYSTEMS."""
    rows = [("ppμ", tb.M_P / tb.M_MU, tb.SYSTEMS["ppμ"][2]), ("ddμ", tb.M_D / tb.M_MU, tb.SYSTEMS["ddμ"][2]),
            ("ttμ", tb.M_T / tb.M_MU, tb.SYSTEMS["ttμ"][2]), ("H2+", tb.M_P, tb.SYSTEMS["H2+"][2]), ("D2+", tb.M_D, D2_PUBLISHED)]
    from scipy.interpolate import CubicSpline
    grid = np.concatenate([np.arange(0.2, 4.0, 0.1), np.arange(4.0, 12.01, 0.5)])
    curves = {}
    for label, n_exp, n_cen in (("basis 10 x 9", 10, 9), ("basis 13 x 15", 13, 15)):
        spline = CubicSpline(grid, [tb.light_energy(R, n_exp, n_cen) + 1 / R for R in grid])
        tail = (spline(12.0) + 0.5) * 12.0 ** 4
        curves[label] = lambda r, s=spline, t=tail: np.where(r < 0.2, 1 / r - 2.0, np.where(r > 12.0, -0.5 + t / r ** 4, s(np.clip(r, 0.2, 12.0))))
        r_min = float(spline.derivative().roots()[0])
        say(f"{label}: lowest at R = {r_min:.4f}, U = {float(spline(r_min)):.7f}", flush=True)
    say("\nsystem   M/m        nuclei at rest   published        (published - at rest) / (m/M)   [larger basis]")
    out = {}
    for name, M, published in rows:
        e = {k: tb.vibration(U, M)[0] for k, U in curves.items()}
        ratio = {k: (published - v) * M for k, v in e.items()}
        out[name] = ratio["basis 13 x 15"]
        say(f"{name:6s}  {M:9.3f}   {e['basis 10 x 9']:.7f}       {published:.7f}       {ratio['basis 10 x 9']:.3f}   [{ratio['basis 13 x 15']:.3f}]", flush=True)
    c = out["H2+"]
    e_d = tb.vibration(curves["basis 13 x 15"], tb.M_D)[0] + c / tb.M_D
    say(f"\nD2+ predicted from the H2+ coefficient {c:.3f}: {e_d:.7f}, published {D2_PUBLISHED:.7f}, "
          f"difference {1e6 * (e_d - D2_PUBLISHED):+.2f} micro-units of a correction of {1e6 * c / tb.M_D:.1f}")
    # the curve is not converged at the level of these corrections: an offset d of the curve shifts every ratio by d M.
    # H2+ and D2+ together give both the coefficient and the offset, with no outside number
    y1, y2 = out["H2+"] / tb.M_P, out["D2+"] / tb.M_D
    coef = (y1 - y2) / (1 / tb.M_P - 1 / tb.M_D)
    offset = y1 - coef / tb.M_P
    say(f"H2+ and D2+ together: coefficient {coef:.3f}, our curve {-1e6 * offset:+.1f} micro-units too high "
          f"(so its lowest point would be {-0.6026088 + offset:.7f}); the muonic ratios move by less than {abs(offset) * 27:.4f}")
    return out, coef, offset


def scaling():
    """H6: fit c = c_inf - b sqrt(m/M) to the three muonic ions only, then predict the heavy pair."""
    out, coef, offset = masses(quiet=True)
    names = ("ppμ", "ddμ", "ttμ")
    Ms = {"ppμ": tb.M_P / tb.M_MU, "ddμ": tb.M_D / tb.M_MU, "ttμ": tb.M_T / tb.M_MU, "H2+": tb.M_P, "D2+": tb.M_D}
    x = np.array([1 / np.sqrt(Ms[n]) for n in names])
    y = np.array([out[n] - offset * Ms[n] for n in names])      # the curve's offset taken out (it barely matters here)
    slope, c_inf = np.polyfit(x, y, 1)
    res = y - (c_inf + slope * x)
    print(f"fit to ppμ, ddμ, ttμ: c = {c_inf:.4f} - {-slope:.4f} sqrt(m/M); residuals " + ", ".join(f"{r:+.4f}" for r in res))
    for n in ("H2+", "D2+"):
        print(f"{n}: predicted coefficient {c_inf + slope / np.sqrt(Ms[n]):.4f}; from our curve with its offset taken out {out[n] - offset * Ms[n]:.4f}")
    print(f"(H2+ and D2+ fitted together, assuming no sqrt term between them: {coef:.4f})")


# ---------------------------------------------------------------- H2 -------------------------------------------------------------

def spread_of_guess(far):
    """Spread of the local energy of the positronium guess exp((-r/2 + far r^2) / (1 + r)), by quadrature."""
    from scipy.integrate import quad
    a, b, c = -0.5, 1.0, far

    def parts(r):
        q = 1 + b * r
        top = a + 2 * c * r + b * c * r * r
        u, u1, u2 = (a * r + c * r * r) / q, top / q ** 2, 2 * c / q - 2 * b * top / q ** 3
        return u, -(u2 + 2 * u1 / r + u1 * u1) - 1 / r

    weight = lambda r: np.exp(2 * parts(r)[0]) * r * r
    norm = quad(weight, 0, np.inf, limit=400)[0]
    mean = quad(lambda r: weight(r) * parts(r)[1], 0, np.inf, limit=400)[0] / norm
    square = quad(lambda r: weight(r) * parts(r)[1] ** 2, 0, np.inf, limit=400)[0] / norm
    return float(np.sqrt(max(square - mean * mean, 0.0)))


def population():
    """Positronium (exact -1/4), three guesses, four sizes of population, the same number of
    walker-steps in every run. If bias = c sigma^2 / N, the last column is the same everywhere."""
    print("slope far   spread   walkers   energy - exact (milli)    bias * walkers / spread^2", flush=True)
    for far in (-1.0, -0.7, -0.35):
        s = spread_of_guess(far)
        for walkers in (300, 1000, 3000, 10000):
            t0 = time.time()
            e, err, _ = diffusion_mc.particles_energy((1, 1), (-1, 1), {(0, 1): (-0.5, 1.0, far)}, 0.02, 2.0, 4.0, walkers=walkers,
                                                      duration=1.2e6 / walkers / 4.0, seed=11)
            bias = e + 0.25
            print(f"{far:+.2f}     {s:.4f}   {walkers:6d}    {1e3 * bias:+7.3f} ± {1e3 * err:.3f}          "
                  f"{bias * walkers / s ** 2:+.3f} ± {err * walkers / s ** 2:.3f}   ({time.time() - t0:.0f} s)", flush=True)


# ---------------------------------------------------------------- H3 -------------------------------------------------------------

def correlation_time(series, tau):
    """Integrated correlation time of a series from blocking: tau_int(L) = L var(block means) /
    (2 var(steps)) rises with the block length L and levels off at the correlation time. Returns
    the curve and the error of the mean from the longest blocks with at least 20 of them."""
    x = np.asarray(series, float) - np.mean(series)
    var = x.var()
    rows, L = [], 1
    while len(x) // L >= 20:
        n = len(x) // L
        b = x[:n * L].reshape(n, L).mean(1)
        rows.append((L * tau, tau * L * b.var(ddof=1) / (2 * var), b.std(ddof=1) / np.sqrt(n)))   # tau_int in time units
        L *= 2
    return rows


def correlation():
    """Energy series of the three-body systems with the drawn-in guess (3000 walkers, one step).
    Prediction: the correlation time grows with the nuclear mass, about as sqrt(M); where it is
    longer than the blocks of `_blocks`, the error that function quotes is too small."""
    U, spline = tb.curve()
    k = float(spline(float(spline.derivative().roots()[0]), 2))
    for name in ("ppμ", "ddμ", "ttμ", "H2+"):
        _, M, published, _ = tb.SYSTEMS[name]
        _, r0, sigma = tb.vibration(U, M)
        quantum = np.sqrt(k / (M / 2))
        unit = max(0.3 / quantum, 5.0)
        t0 = time.time()
        e, err, _, series = diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), tb.guess(M, r0, sigma, 1.05, toward=0.15), 0.02, 1.5, unit,
                                                          walkers=3000, duration=400.0, seed=21, shared=(0, 1, 2, 1.05), series=True)
        rows = correlation_time(series, 0.02)
        t_int = max(r[1] for r in rows[-4:])                     # where the curve levels off (or the largest, if it does not)
        err_long = max(r[2] for r in rows[-3:])
        print(f"{name}: M = {M:.1f}, vibration period {2 * np.pi / quantum:.1f}, run {len(series) * 0.02:.0f} time units ({time.time() - t0:.0f} s)", flush=True)
        print("   block length:  " + "  ".join(f"{r[0]:8.2f}" for r in rows), flush=True)
        print("   tau_int:       " + "  ".join(f"{r[1]:8.2f}" for r in rows), flush=True)
        print(f"   correlation time about {t_int:.1f} = {t_int * quantum / (2 * np.pi):.2f} vibration periods; blocks of the quoted error "
              f"{len(series) * 0.02 / 40:.0f} to {len(series) * 0.02 / 5:.0f}; quoted error {1e3 * err:.3f}, from the longest blocks {1e3 * err_long:.3f} milli; "
              f"energy - published {1e3 * (e - published):+.3f} milli", flush=True)


# ---------------------------------------------------------------- H4 -------------------------------------------------------------
# Hydrogen with m = c = hbar = 1, distances x in bohr (x = alpha r), energy E = 1 + alpha^2 w. The nucleus is a uniform
# sphere of radius X0 bohr so that nothing is singular; the same nucleus is used at alpha = 0, so its own small effect
# drops out of the alpha^2 coefficient c = (w(alpha) - w(0)) / alpha^2 (extrapolated in alpha^2 from two values).

X0 = 1e-3


def pot(x):                                                       # V / alpha^2 and its slope
    inside = x < X0
    return (np.where(inside, -(3 - (x / X0) ** 2) / (2 * X0), -1 / x), np.where(inside, x / X0 ** 3, 1 / x ** 2))


def _match(rhs, start, end, x_m, w):
    a = solve_ivp(rhs, (1e-6, x_m), start, args=(w,), method="DOP853", rtol=1e-12, atol=1e-30).y[:, -1]
    b = solve_ivp(rhs, (end[0], x_m), end[1](w), args=(w,), method="DOP853", rtol=1e-12, atol=1e-30).y[:, -1]
    return (a[0] * b[1] - a[1] * b[0]) / np.hypot(*a) / np.hypot(*b)


def klein_gordon(n, l, alpha):
    """u'' + [2(w - V) + alpha^2 (w - V)^2 - l(l+1)/x^2] u = 0 (spin 0)."""
    def rhs(x, y, w):
        V, _ = pot(x)
        return [y[1], -(2 * (w - V) + alpha ** 2 * (w - V) ** 2 - l * (l + 1) / x ** 2) * y[0]]
    x_max = 35.0 * n * n
    end = (x_max, lambda w: [1e-12, -1e-12 * np.sqrt(-2 * w)])
    s = 1e-6
    return brentq(lambda w: _match(rhs, [s ** (l + 1), (l + 1) * s ** l], end, n * n * 1.0, w), -0.6 / n ** 2, -0.4 / n ** 2, xtol=1e-14)


def dirac(n, kappa, alpha, a=0.0):
    """Radial Dirac with the small component F = (alpha / 2) H:
       G' = -(kappa/x) G - p G + (1 + alpha^2 (w - V) / 2) H,   H' = (kappa/x) H + p H - 2 (w - V) G,
    p = (a alpha^2 / 2) dV/dx the Pauli term of an anomalous moment a (g = 2 (1 + a) for one sign
    convention of a; the test below does not depend on which)."""
    def rhs(x, y, w):
        V, dV = pot(x)
        p = 0.5 * a * alpha ** 2 * dV
        return [-(kappa / x) * y[0] - p * y[0] + (1 + 0.5 * alpha ** 2 * (w - V)) * y[1], (kappa / x) * y[1] + p * y[1] - 2 * (w - V) * y[0]]
    s = 1e-6
    start = [s ** (-kappa), 0.0] if kappa < 0 else [s ** (kappa + 1), (2 * kappa + 1) * s ** kappa]
    x_max = 35.0 * n * n
    end = (x_max, lambda w: [1e-12, -1e-12 * (np.sqrt(-2 * w) - kappa / x_max)])
    return brentq(lambda w: _match(rhs, start, end, n * n * 1.0, w), -0.6 / n ** 2, -0.4 / n ** 2, xtol=1e-14)


def coefficient(solve, *args, alphas=(0.02, 0.01)):
    w0 = solve(*args, 0.0)
    c = [(solve(*args, al) - w0) / al ** 2 for al in alphas]
    return (4 * c[1] - c[0]) / 3, w0                             # c(alpha) = c + O(alpha^2)


def mass_velocity(n, l, w0):
    """-<(w - V)^2> / 2 in the nonrelativistic state (the p^4 term), by integrating the state out and in."""
    def rhs(x, y):
        V, _ = pot(x)
        return [y[1], -(2 * (w0 - V) - l * (l + 1) / x ** 2) * y[0]]
    x_m, x_max = n * n * 1.0, 35.0 * n * n
    s = 1e-6
    a = solve_ivp(rhs, (s, x_m), [s ** (l + 1), (l + 1) * s ** l], method="DOP853", rtol=1e-12, atol=1e-30, dense_output=True)
    b = solve_ivp(rhs, (x_max, x_m), [1e-12, -1e-12 * np.sqrt(-2 * w0)], method="DOP853", rtol=1e-12, atol=1e-30, dense_output=True)
    scale = a.y[0, -1] / b.y[0, -1]
    xs1, xs2 = np.geomspace(s, x_m, 200001), np.linspace(x_m, x_max, 200001)
    u1, u2 = a.sol(xs1)[0], b.sol(xs2)[0] * scale
    f = lambda xs, u: np.trapezoid(u * u * (w0 - pot(xs)[0]) ** 2, xs)
    norm = np.trapezoid(u1 * u1, xs1) + np.trapezoid(u2 * u2, xs2)
    return -0.5 * (f(xs1, u1) + f(xs2, u2)) / norm


def darwin():
    print("alpha^2 coefficient of the energy (atomic units, alpha^2 x hartree); prediction: spin 0 = mass-velocity, "
          "spin 1/2 s states = mass-velocity + 1/(2 n^3)", flush=True)
    print("state   mass-velocity   Klein-Gordon   Dirac      Dirac - mass-velocity   1/(2n^3)")
    for n, l, kappa in ((1, 0, -1), (2, 0, -1), (2, 1, 1), (2, 1, -2)):
        kg, w0 = coefficient(klein_gordon, n, l)
        mv = mass_velocity(n, l, w0)
        d, _ = coefficient(dirac, n, kappa)
        name = f"{n}{'sp'[l]}{'1/2' if abs(kappa) == 1 else '3/2'}"
        print(f"{name:7s} {mv:+.6f}      {kg:+.6f}      {d:+.6f}   {d - mv:+.6f}               {1 / (2 * n ** 3) if l == 0 else 0:.6f}", flush=True)
    print("\nWith an anomalous moment a (Pauli term). Prediction (Khriplovich et al.): the contact term of 2s and the "
          "fine-structure splitting 2p3/2 - 2p1/2 change by the same factor, so both vanish at the same a (g = 1)", flush=True)
    print("a        contact term 2s (Dirac - mass-velocity)   splitting 2p3/2 - 2p1/2   ratio to a = 0: contact, splitting")
    _, w0 = coefficient(klein_gordon, 2, 0)
    mv = mass_velocity(2, 0, w0)
    base = None
    for a in (0.0, -0.5, -0.25, 0.25, 0.5):
        contact = coefficient(lambda n, k, al: dirac(n, k, al, a), 2, -1)[0] - mv
        split = coefficient(lambda n, k, al: dirac(n, k, al, a), 2, -2)[0] - coefficient(lambda n, k, al: dirac(n, k, al, a), 2, 1)[0]
        base = base or (contact, split)
        print(f"{a:+.2f}    {contact:+.6f}                                  {split:+.6f}                  {contact / base[0]:+.4f}, {split / base[1]:+.4f}", flush=True)


# ---------------------------------------------------------------- H5 -------------------------------------------------------------

def ring(M=20.0, lights=41, rings=2000, events=40000, seed=31, two_masses=False):
    """One heavy ball (mass M) and `lights` light balls on rings of length lights + 1, elastic
    collisions computed exactly, event by event, every ring at once. The heavy ball always meets
    the same two neighbours (order is kept on a line), mass 1. With two_masses the others
    alternate 1 and 2, so that light balls also share energy among themselves (equal masses only
    swap velocities). The heavy ball starts at rest, the light ones with temperature 1.
    Prediction of the fresh-partner model: the heavy velocity keeps a share rho = (M-1)/(M+1) per
    collision, correlation rho^j after j collisions, and its mean energy reaches that of a light ball."""
    rng = np.random.default_rng(seed)
    N = lights + 1
    m = np.ones(N)
    m[0] = M
    if two_masses:
        m[2:N - 1:2] = 2.0                                       # indices 1 and N-1 (the neighbours) stay at mass 1
    L = float(N)
    x = np.sort(rng.uniform(0, L, (rings, N)), axis=1)
    v = rng.normal(size=(rings, N)) / np.sqrt(m)
    v[:, 0] = 0.0
    v -= (v * m).sum(1, keepdims=True) / m.sum()                 # no drift of the ring as a whole
    rows = np.arange(rings)
    t = np.zeros(rings)
    heavy_v = [[] for _ in range(rings)]
    energy_h, energy_l, clock = np.zeros(rings), np.zeros(rings), np.zeros(rings)
    rho = (M - 1) / (M + 1)
    for step in range(events):
        gap = np.empty_like(x)
        gap[:, :-1] = x[:, 1:] - x[:, :-1]
        gap[:, -1] = x[:, 0] + L - x[:, -1]
        close = np.empty_like(v)
        close[:, :-1] = v[:, :-1] - v[:, 1:]
        close[:, -1] = v[:, -1] - v[:, 0]
        dt_all = np.where(close > 0, np.maximum(gap, 0) / np.where(close > 0, close, 1), np.inf)
        i = dt_all.argmin(1)
        dt = dt_all[rows, i]
        if step > events // 2:                                   # time averages over the second half
            energy_h += 0.5 * M * v[:, 0] ** 2 * dt
            energy_l += (0.5 * m[1:] * v[:, 1:] ** 2).mean(1) * dt
            clock += dt
        x += v * dt[:, None]
        t += dt
        j = (i + 1) % N
        m1, m2, u1, u2 = m[i], m[j], v[rows, i], v[rows, j]
        v[rows, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[rows, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        hit = np.nonzero((i == 0) | (j == 0))[0]
        for r in hit:
            heavy_v[r].append(v[r, 0])
    seqs = [np.array(h[len(h) // 2:]) for h in heavy_v]          # the second half, after the heavy ball has warmed up
    count = min(len(s) for s in seqs)
    V = np.array([s[:count] for s in seqs])
    V -= V.mean()
    c0 = (V * V).mean()
    print(f"M = {M}, {lights} light balls{' (masses 1 and 2)' if two_masses else ''}, {rings} rings, {events} events each, "
          f"{count} collisions of the heavy ball per ring used", flush=True)
    eh, el = np.sum(energy_h) / np.sum(clock), np.sum(energy_l) / np.sum(clock)
    # equal sharing with the total momentum held at zero: ball i has <m v^2 / 2> = (1 - m_i / total) T / 2
    total = m.sum()
    T = 2 * el / np.mean(1 - m[1:] / total)
    print(f"  mean energy over time, second half: heavy {eh:.4f}, light {el:.4f}; equal sharing at fixed total momentum "
          f"gives heavy {(1 - M / total) * T / 2:.4f} for this light value", flush=True)
    lags = (1, 2, 5, 10, 20, 40, 80)
    print("  collisions j:           " + "  ".join(f"{j:6d}" for j in lags), flush=True)
    print("  correlation measured:   " + "  ".join(f"{(V[:, j:] * V[:, :-j]).mean() / c0:6.3f}" for j in lags), flush=True)
    print("  fresh partners, rho^j:  " + "  ".join(f"{rho ** j:6.3f}" for j in lags), flush=True)
    W = fresh(M, len(lags) and 400, seed)
    print("  fresh, rate-weighted:   " + "  ".join(f"{(W[:, j:] * W[:, :-j]).mean() / (W * W).mean():6.3f}" for j in lags), flush=True)


def fresh(M, collisions, seed, walkers=20000):
    """Heavy velocities after successive collisions with fresh light partners (mass 1, temperature 1)
    met at the rate |V - v|, as in a gas: a partner coming towards the heavy ball is met more often."""
    rng = np.random.default_rng(seed + 1)
    V = rng.normal(size=walkers) / np.sqrt(M)
    out = np.empty((walkers, collisions))
    for k in range(collisions):
        v = np.empty(walkers)
        todo = np.arange(walkers)
        while len(todo):
            cand = rng.normal(size=len(todo))
            rate = np.abs(V[todo] - cand)
            ok = rng.uniform(size=len(todo)) * (np.abs(V[todo]) + 8.0) < rate
            v[todo[ok]] = cand[ok]
            todo = todo[~ok]
        V = ((M - 1) * V + 2 * v) / (M + 1)
        out[:, k] = V
    return out - out.mean()


def lamb():
    """H7: the Pauli term with g - 2 = alpha / pi. In our sign convention a = +1/2 gave g = 1, so
    g = 2 (1 - a) and a = -alpha / (2 pi). The shift of 2s minus that of 2p1/2, in MHz."""
    from electron_picture import ALPHA, HARTREE_HZ
    a = -ALPHA / (2 * np.pi)
    c = {}
    for name, n, kappa in (("2s", 2, -1), ("2p1/2", 2, 1)):
        c[name] = [coefficient(lambda n_, k, al, aa=aa: dirac(n_, k, al, aa), n, kappa)[0] for aa in (0.0, a, -0.5)]
    to_mhz = ALPHA ** 2 * HARTREE_HZ / 1e6
    for name in c:
        d, scaled = c[name][1] - c[name][0], (c[name][2] - c[name][0]) * a / -0.5
        print(f"{name}: shift {d * to_mhz:+.2f} MHz (from a = -1/2 scaled down: {scaled * to_mhz:+.2f} MHz)")
    total = ((c["2s"][1] - c["2s"][0]) - (c["2p1/2"][1] - c["2p1/2"][0])) * to_mhz
    print(f"2S1/2 - 2P1/2 from the anomalous moment: {total:+.2f} MHz (textbook tables: +68 MHz of the 1058 MHz Lamb shift)")


def heavy_in_time(M=20.0, lights=41, rings=1000, events=40000, seed=41, two_masses=False):
    """The ring of `ring`, but the heavy ball is followed in time: its velocity changes only when it is
    hit, so a record of (time, position, velocity) at each hit gives position and velocity at any time.
    Starts in equilibrium (all at temperature 1); returns a common time grid with X and V (rings x times)."""
    rng = np.random.default_rng(seed)
    N = lights + 1
    m = np.ones(N)
    m[0] = M
    if two_masses:
        m[2:N - 1:2] = 2.0
    L = float(N)
    x = np.sort(rng.uniform(0, L, (rings, N)), axis=1)
    v = rng.normal(size=(rings, N)) / np.sqrt(m)
    v -= (v * m).sum(1, keepdims=True) / m.sum()
    rows = np.arange(rings)
    t = np.zeros(rings)
    rec = [[(0.0, x[r, 0], v[r, 0])] for r in range(rings)]
    t_start = np.zeros(rings)
    for step in range(events):
        gap = np.empty_like(x)
        gap[:, :-1] = x[:, 1:] - x[:, :-1]
        gap[:, -1] = x[:, 0] + L - x[:, -1]
        close = np.empty_like(v)
        close[:, :-1] = v[:, :-1] - v[:, 1:]
        close[:, -1] = v[:, -1] - v[:, 0]
        dt_all = np.where(close > 0, np.maximum(gap, 0) / np.where(close > 0, close, 1), np.inf)
        i = dt_all.argmin(1)
        dt = dt_all[rows, i]
        x += v * dt[:, None]
        t += dt
        j = (i + 1) % N
        m1, m2, u1, u2 = m[i], m[j], v[rows, i], v[rows, j]
        v[rows, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[rows, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        for r in np.nonzero((i == 0) | (j == 0))[0]:
            rec[r].append((t[r], x[r, 0], v[r, 0]))
        if step == events // 5:                                  # a short settling first
            t_start = t.copy()
    grid = np.arange(t_start.max(), t.min(), 0.1)
    X, V = np.empty((rings, len(grid))), np.empty((rings, len(grid)))
    for r in range(rings):
        a = np.array(rec[r])
        k = np.searchsorted(a[:, 0], grid, side="right") - 1
        V[r] = a[k, 2]
        X[r] = a[k, 1] + a[k, 2] * (grid - a[k, 0])
    return grid - grid[0], X, V


def transport():
    """H8: spreading as t (normal) or sqrt(t) (single file); H9: the time of the negative dip of the
    velocity correlation grows as sqrt(M); H10: D from the spreading equals the integral of the
    velocity correlation (Green-Kubo)."""
    # on a ring the order of the balls is kept and the centre of mass is fixed, so every ball stays within one ring
    # length of where it started: the spreading must stop. A ring ten times longer shows what happens before that,
    # and whether the dip of the correlation is a local cage (same time) or an echo around the ring (time grows with it)
    big = "quick" not in sys.argv
    for M, two, lights, rings, events in ((20.0, False, 41, 1000, 40000), (5.0, False, 41, 1000, 40000), (80.0, False, 41, 1000, 40000),
                                          (20.0, False, 401, 150 if big else 20, 120000 if big else 20000),
                                          (20.0, True, 401, 150 if big else 20, 120000 if big else 20000),
                                          (80.0, False, 401, 150 if big else 20, 120000 if big else 20000)):
        t0 = time.time()
        tg, X, V = heavy_in_time(M=M, lights=lights, rings=rings, events=events, two_masses=two)
        dt = tg[1] - tg[0]
        lags = np.unique(np.geomspace(1, len(tg) // 3, 40).astype(int))
        msd = np.array([((X[:, l:] - X[:, :-l]) ** 2).mean() for l in lags])
        V0 = V - V.mean()
        nc = min(len(tg) // 3, 3000)
        C = np.array([(V0[:, l:] * V0[:, :len(tg) - l]).mean() for l in range(nc)])
        dip = int(np.argmin(C[:1000]))
        gk = np.cumsum(C) * dt - 0.5 * C[0] * dt                 # running Green-Kubo integral
        tl = lags * dt
        def slope(lo, hi):
            k = (tl >= lo) & (tl <= hi)
            return np.polyfit(np.log(tl[k]), np.log(msd[k]), 1)[0] if k.sum() >= 2 else float("nan")
        far = tl > tl[-1] / 4
        D_msd = np.polyfit(tl[far], msd[far], 1)[0] / 2
        steps = lambda T: int(round(T / dt))
        gk_msd = lambda T: 2 * np.trapezoid((T - dt * np.arange(steps(T) + 1)) * C[:steps(T) + 1], dx=dt)
        msd_at = lambda T: ((X[:, steps(T):] - X[:, :-steps(T)]) ** 2).mean()
        print(f"M = {M}, {lights} light balls, light masses {'1 and 2' if two else 'equal'}: {len(tg) * dt:.0f} time units per ring, {X.shape[0]} rings ({time.time() - t0:.0f} s)", flush=True)
        print(f"  spreading exponent (2 ballistic, 1 normal, 0.5 single file): t 1-5: {slope(1, 5):.2f}, 5-30: {slope(5, 30):.2f}, "
              f"30-{tl[-1]:.0f}: {slope(30, tl[-1]):.2f}", flush=True)
        print(f"  velocity correlation: first zero at t = {dt * np.argmax(C < 0):.1f}, lowest at t = {dip * dt:.1f} ({C[dip] / C[0]:+.3f})", flush=True)
        print(f"  D from the spreading {D_msd:.4f}; Green-Kubo integral up to t = 5, 20, 50, {nc * dt:.0f}: " +
              ", ".join(f"{gk[min(int(T / dt), nc - 1)]:.4f}" for T in (5, 20, 50, nc * dt)), flush=True)
        Ts = [T for T in (2, 5, 20, 50) if T / dt < nc]
        print(f"  spreading at t = {Ts}: measured " + ", ".join(f"{msd_at(T):.4f}" for T in Ts) +
              "; from the velocity correlation, 2 int (t - s) C(s) ds: " + ", ".join(f"{gk_msd(T):.4f}" for T in Ts), flush=True)


def piston(U, N=400, R=50, seed=51, snapshots=5):
    """H11: a wall starts moving at speed U into a gas at rest (light balls of masses 1 and 2 alternating,
    temperature 1, spacing 1), every collision exact. Returns the front positions (from the start of the
    wall) at evenly spaced times, found where the mean gas velocity falls below U/2."""
    rng = np.random.default_rng(seed)
    m = np.where(np.arange(N) % 2 == 0, 1.0, 2.0)
    L = N + 1.0
    x = np.sort(rng.uniform(0.5, L - 0.5, (R, N)), axis=1)
    v = rng.normal(size=(R, N)) / np.sqrt(m)
    c_s = np.sqrt(3 / m.mean())
    t_end = 0.75 * N / (U + np.sqrt(U * U + c_s * c_s))         # the front stays well inside the gas
    S = t_end * np.arange(1, snapshots + 1) / snapshots
    xs, vs = np.zeros((R, snapshots, N)), np.zeros((R, snapshots, N))
    si = np.zeros(R, int)
    t = np.zeros(R)
    rows = np.arange(R)
    while (si < snapshots).any():
        dt_all = np.full((R, N + 1), np.inf)
        close0 = U - v[:, 0]
        dt_all[:, 0] = np.where(close0 > 0, np.maximum(x[:, 0] - U * t, 0) / np.where(close0 > 0, close0, 1), np.inf)
        close = v[:, :-1] - v[:, 1:]
        dt_all[:, 1:N] = np.where(close > 0, np.maximum(x[:, 1:] - x[:, :-1], 0) / np.where(close > 0, close, 1), np.inf)
        dt_all[:, N] = np.where(v[:, -1] > 0, (L - x[:, -1]) / np.where(v[:, -1] > 0, v[:, -1], 1), np.inf)
        idx = dt_all.argmin(1)
        dt = dt_all[rows, idx]
        while True:                                              # snapshots passed during this step
            hit = (si < snapshots) & (t + dt >= S[np.minimum(si, snapshots - 1)])
            if not hit.any():
                break
            r = np.nonzero(hit)[0]
            ts = S[si[r]]
            xs[r, si[r]] = x[r] + v[r] * (ts - t[r])[:, None]
            vs[r, si[r]] = v[r]
            si[r] += 1
        x += v * dt[:, None]
        t += dt
        a = rows[idx == 0]
        v[a, 0] = 2 * U - v[a, 0]
        b = rows[idx == N]
        v[b, -1] = -v[b, -1]
        p = rows[(idx > 0) & (idx < N)]
        i, j = idx[p] - 1, idx[p]
        m1, m2, u1, u2 = m[i], m[j], v[p, i], v[p, j]
        v[p, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[p, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
    edges = np.arange(0, L + 4, 4.0)
    fronts = []
    for k in range(snapshots):
        pos, vel = xs[:, k].ravel(), vs[:, k].ravel()
        count = np.histogram(pos, edges)[0]
        mean_v = np.histogram(pos, edges, weights=vel)[0] / np.maximum(count, 1)
        smooth = np.convolve(mean_v, np.ones(3) / 3, mode="same")
        above = np.nonzero(smooth > U / 2)[0]
        fronts.append(edges[above.max() + 1] if len(above) else np.nan)
    return S, np.array(fronts), c_s


def shock():
    """H11: the front of a push moves at the speed of sound for a gentle push and faster for a strong one.
    Prediction for a gas with one degree of freedom per ball (gamma = 3), from the jump conditions of an ideal
    gas: front speed U + sqrt(U^2 + c_s^2), with c_s = sqrt(3 T / mean mass)."""
    print("wall speed U   front speed measured   U + sqrt(U^2 + c_s^2)   speed of sound c_s")
    for U in (0.25, 0.5, 1.0, 2.0, 4.0):
        t0 = time.time()
        S, f, c_s = piston(U)
        ok = np.isfinite(f)
        speed = np.polyfit(S[ok], f[ok], 1)[0]
        print(f"{U:5.2f}          {speed:6.3f}                 {U + np.sqrt(U * U + c_s * c_s):6.3f}                  {c_s:.3f}   "
              f"(fronts {', '.join(f'{z:.0f}' for z in f)}; {time.time() - t0:.0f} s)", flush=True)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "masses":
        masses()
    elif arg == "population":
        population()
    elif arg == "correlation":
        correlation()
    elif arg == "darwin":
        darwin()
    elif arg == "scaling":
        scaling()
    elif arg == "lamb":
        lamb()
    elif arg == "shock":
        shock()
    elif arg == "transport":
        transport()
    elif arg == "ring":
        small = "quick" in sys.argv
        for two in (False, True):
            ring(rings=200 if small else 2000, events=4000 if small else 40000, two_masses=two)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
