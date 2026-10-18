#!/usr/bin/env python3
"""What 'fixing C' requires: the gauge freedom in R = d(lnI)/d(lnC), and how to pin it.

Results (reproduced below):
  A) Multiplicative units never affect an elasticity. The freedom that matters is a
     POWER reparametrization C -> C^k, which divides R by k.
  B) The choice of sweep/index variable is irrelevant: R is a ratio of two exponents
     against the same index, and any power reparametrization of the index cancels.
  C) The relational band  gamma <= R <= mu/theta_top  is INVARIANT under C -> C^k,
     because gamma, R and mu all divide by k together and theta_top does not move.
     Only comparisons against the absolute number 1 depend on k.
  D) The pin: require C and I to be EXTENSIVE (additive over independent subsystems)
     and measured in the same unit (bits). The doubling test then fixes k = 1.
  E) Under that pin, R = 1 has a concrete meaning: it is exactly the elasticity of
     growth by independent replication. R < 1 is growth with coupling; R > 1 means
     variety grows super-additively -- faster than independent copies could supply.

Run from anywhere:  python3 analysis/scripts/c_gauge.py
Standard library only. Deterministic.
"""

import math


def slope(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return (sum((xs[i] - mx) * (ys[i] - my) for i in range(n))
            / sum((xs[i] - mx) ** 2 for i in range(n)))


def elasticity(ys, xs):
    return slope([math.log(v) for v in xs], [math.log(v) for v in ys])


# A toy system whose exponents are known by construction, chosen to sit inside the band.
SWEEP = [1, 2, 4, 8, 16, 32, 64]
C_BASE = [100.0 * s for s in SWEEP]                 # constraint
I_VAR = [20.0 * s ** 0.80 for s in SWEEP]           # variety:      R      = 0.80
DISTURB = [5.0 * s ** 0.30 for s in SWEEP]          # disturbance:  gamma  = 0.30
CAPACITY = [50.0 * s ** 1.00 for s in SWEEP]        # mediator:     mu     = 1.00
LOAD = [0.3 * v ** 1.20 for v in I_VAR]             # integration:  theta  = 1.20


def band(c_measure):
    R = elasticity(I_VAR, c_measure)
    gamma = elasticity(DISTURB, c_measure)
    mu = elasticity(CAPACITY, c_measure)
    delta = elasticity(LOAD, c_measure)
    theta = delta / R
    return R, gamma, mu, theta


def main():
    print("=" * 80)
    print("A + C) Reparametrizing C: what moves and what does not")
    print("=" * 80)
    print("   %-16s %7s %7s %7s %7s %9s %20s %8s"
          % ("C measured as", "R", "gamma", "mu", "theta", "mu/theta",
             "gamma<=R<=mu/theta", "R<=1"))
    for name, f in (("C", lambda c: c),
                    ("1000 * C", lambda c: 1000.0 * c),
                    ("C^2", lambda c: c ** 2),
                    ("C^0.5", lambda c: c ** 0.5),
                    ("C^4", lambda c: c ** 4)):
        R, g, mu, th = band([f(c) for c in C_BASE])
        print("   %-16s %7.3f %7.3f %7.3f %7.3f %9.3f %20s %8s"
              % (name, R, g, mu, th, mu / th, g <= R <= mu / th, R <= 1.0))
    print()
    print("   * multiplicative units (1000*C) change nothing at all.")
    print("   * C -> C^k divides R, gamma and mu by k; theta_top is untouched.")
    print("   * so the band inequality holds or fails identically in every row,")
    print("     while 'R <= 1' flips at C^0.5. Only the absolute comparison needs C pinned.")
    print()

    print("=" * 80)
    print("B) The sweep/index variable is irrelevant")
    print("=" * 80)
    for name, f in (("N", lambda x: x), ("N^3", lambda x: x ** 3), ("N^0.2", lambda x: x ** 0.2)):
        idx = [f(x) for x in SWEEP]
        a, b = elasticity(I_VAR, idx), elasticity(C_BASE, idx)
        print("   index %-6s  dlnI/dlnN = %6.3f   dlnC/dlnN = %6.3f   ratio R = %.3f"
              % (name, a, b, a / b))
    print()
    print("   R is a ratio of exponents against a common index; reparametrizing the")
    print("   index cancels. The repository's use of a sweep parameter s is fine --")
    print("   what is not fine is leaving the measure of C itself unpinned.")
    print()

    print("=" * 80)
    print("D) The pin: extensivity, tested by doubling")
    print("=" * 80)
    print("   Compose two independent copies of a system. An extensive measure must")
    print("   exactly double. Any power k != 1 of an extensive measure gives 2^k instead.")
    print()
    # one subsystem: 2^b equiprobable states before constraint, 2^a after
    bits_before, bits_after = 12.0, 7.0
    constraint_bits = bits_before - bits_after      # entropy removed by constraint
    variety_bits = bits_after                        # entropy remaining
    states = 2.0 ** bits_after
    print("   %-38s %12s %12s %10s %8s"
          % ("candidate measure", "one copy", "two copies", "ratio", "pass"))
    for name, one in (("constraint, bits removed", constraint_bits),
                      ("variety, entropy in bits", variety_bits),
                      ("variety in nats (unit change)", variety_bits * math.log(2)),
                      ("(constraint bits)^2", constraint_bits ** 2),
                      ("sqrt(constraint bits)", constraint_bits ** 0.5),
                      ("raw count of reachable states", states)):
        if "^2" in name:
            two = (2 * constraint_bits) ** 2
        elif "sqrt" in name:
            two = (2 * constraint_bits) ** 0.5
        elif "raw count" in name:
            two = states * states       # independent state spaces multiply
        else:
            two = 2 * one
        ratio = two / one
        print("   %-38s %12.4g %12.4g %10.4g %8s"
              % (name, one, two, ratio, "yes" if abs(ratio - 2.0) < 1e-9 else "NO"))
    print()
    print("   Entropy-style measures in bits pass; changing the log base (nats) passes")
    print("   too, as it should -- that is a unit change. Powers fail. A raw state count")
    print("   fails badly because state spaces MULTIPLY under composition: its logarithm")
    print("   is the extensive quantity, which is exactly why it should be in bits.")
    print()

    print("=" * 80)
    print("E) Under the pin, R = 1 is the independent-replication baseline")
    print("=" * 80)
    print("   Build systems from m components. Independent: each adds its own variety")
    print("   and constraint. Coupled: each new component must also be constrained")
    print("   against those already present, so constraint grows faster than variety.")
    print()
    m_vals = [1, 2, 4, 8, 16, 32, 64]
    v0, c0 = 7.0, 5.0
    indep_I = [m * v0 for m in m_vals]
    indep_C = [m * c0 for m in m_vals]
    # coupling: each new component is also constrained against those present
    kappa = 0.6
    coup_I = [m * v0 for m in m_vals]
    coup_C = [m * c0 + kappa * m * math.log2(m) * c0 for m in m_vals]
    # super-additive: components unlock combinatorial variety beyond their own
    syn_I = [m * v0 + 0.5 * m * math.log2(m) * v0 for m in m_vals]
    syn_C = [m * c0 for m in m_vals]
    for name, I_, C_ in (("independent replication", indep_I, indep_C),
                         ("coupled growth", coup_I, coup_C),
                         ("super-additive variety", syn_I, syn_C)):
        print("   %-26s R = %.3f" % (name, elasticity(I_, C_)))
    print()
    print("   With extensive measures in a common unit, independent copying gives")
    print("   R = 1 exactly, by construction. So the universal cap acquires a concrete")
    print("   reading: R < 1 is growth through coupling; R > 1 means variety is growing")
    print("   faster than any number of independent copies could supply it.")
    print()
    print("   Without the pin, '1' is an arbitrary point on a scale whose exponent was")
    print("   never fixed, and none of the absolute claims -- the original R >= 1, the")
    print("   cap R <= 1, Tainter's growth threshold -- has content.")


if __name__ == "__main__":
    main()
