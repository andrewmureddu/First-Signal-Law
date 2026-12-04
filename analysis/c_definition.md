# Fixing $C$: the gauge freedom in $R$ and how to pin it

**Status:** definition note. [`empirical_review.md`](empirical_review.md) §1c flagged
the definition of $C$ as the **blocking** issue for the endurance criterion: the
same scenario gives $\hat R = 0.50$ under a KL complexity measure and $0.80$ under a
linear one. This note works out exactly what freedom is causing that, how much of
the framework it actually threatens, and the condition that removes it.

All results are reproduced by [`scripts/c_gauge.py`](scripts/c_gauge.py) (instant,
stdlib only).

---

## Summary

| Question | Answer |
|---|---|
| Do the *units* of $C$ matter? | **No.** An elasticity is blind to multiplicative rescaling. Earlier wording in this analysis was wrong on this point |
| What does matter? | **Power reparametrization** $C \to C^k$, which divides $R$ by $k$ |
| Does it threaten the viability band? | **No.** $\gamma \le R \le \mu/\theta_{\text{top}}$ is invariant under it |
| What does it threaten? | Every comparison against the **absolute number 1** |
| The fix | $C$ and $I$ **extensive** (additive over independent parts), in a **common unit** (bits) |
| What $R = 1$ then means | Exactly the elasticity of **independent replication** |

---

## 1. Correction: it was never the units

Earlier documents in this analysis said $\hat R$ "can be moved across the threshold by
choosing units." That is false as stated. $R = d\ln I / d\ln C$, and
$\ln(aC) = \ln a + \ln C$, so a change of unit shifts $\ln C$ by a constant and leaves
every slope untouched:

| $C$ measured as | $R$ |
|---|---|
| $C$ | 0.800 |
| $1000\,C$ | 0.800 |
| $C$ in nats instead of bits | unchanged |

The freedom that actually moves $R$ is the **exponent** of the measure. If one analyst
measures complexity as $C$ and another as $C' = C^k$ — both perfectly monotone,
both "valid complexity measures" — then

$$R' = \frac{d\ln I}{d\ln C^k} = \frac{R}{k}$$

That is the real source of the 0.50 vs 0.80 disagreement class: two measures that
agree on *ordering* but differ in *curvature*. Nothing about choosing a complexity
measure fixes $k$, so the original criterion was a threshold on a quantity whose
scale was never set.

---

## 2. What this freedom does **not** threaten

### 2a. The relational band is invariant

$\gamma$, $R$ and $\mu$ are all elasticities against the *same* $C$. Under
$C \to C^k$ they all divide by $k$ together. $\theta_{\text{top}} = \delta / R$ is a
ratio of two such exponents, so $k$ cancels and it does not move at all.

| $C$ measured as | $R$ | $\gamma$ | $\mu$ | $\theta_{\text{top}}$ | $\mu/\theta$ | $\gamma \le R \le \mu/\theta$ | $R \le 1$ |
|---|---|---|---|---|---|---|---|
| $C$ | 0.800 | 0.300 | 1.000 | 1.200 | 0.833 | **True** | True |
| $1000\,C$ | 0.800 | 0.300 | 1.000 | 1.200 | 0.833 | **True** | True |
| $C^2$ | 0.400 | 0.150 | 0.500 | 1.200 | 0.417 | **True** | True |
| $C^{0.5}$ | 1.600 | 0.600 | 2.000 | 1.200 | 1.667 | **True** | **False** |
| $C^4$ | 0.200 | 0.075 | 0.250 | 1.200 | 0.208 | **True** | True |

**The band condition has the same truth value under every reparametrization.** It is
a gauge-invariant statement, and it never needed $C$ to be pinned. This is the
strongest structural argument so far for the band over the original law: the
original law's content lives entirely in the one comparison the gauge freedom
destroys.

### 2b. The sweep variable is irrelevant

$R$ can be computed against any index $N$ as a ratio of exponents,
$R = (d\ln I/d\ln N)/(d\ln C/d\ln N)$. Reparametrizing the index cancels:

| index | $d\ln I/d\ln N$ | $d\ln C/d\ln N$ | $R$ |
|---|---|---|---|
| $N$ | 0.800 | 1.000 | 0.800 |
| $N^3$ | 0.267 | 0.333 | 0.800 |
| $N^{0.2}$ | 4.000 | 5.000 | 0.800 |

So the repository's practice of sweeping a parameter $s$ is fine. The fact recorded
in [`empirical_review.md`](empirical_review.md) §1b — $C$ exactly linear in $s$ — is
not itself a defect. The defect is that $C$'s *own* measure is unpinned.

---

## 3. What it **does** threaten

Everything that compares an exponent to the absolute number 1:

- the original criterion, $R \ge 1$
- the universal ceiling, $R \le 1$ ([`viability_band.md`](viability_band.md) §3a)
- the growth threshold that separates bounded from unbounded complexity budgets
  (§1 there), since the upkeep term $\lambda C$ is linear in $C$ — which only means
  something once $C$'s exponent is fixed
- the reading of individual exponents (Kleiber 0.75, urban 0.85) as directly
  comparable to FSL's $\hat R$

These are exactly the claims that need a pin.

---

## 4. The pin: extensivity in a common unit

**Definition.** $C$ and $I$ must be **extensive**: for two independent subsystems
$A$ and $B$,

$$C(A \otimes B) = C(A) + C(B), \qquad I(A \otimes B) = I(A) + I(B)$$

and both must be measured in the **same unit**, conventionally bits.

Extensivity fixes $k$ because a power of an extensive measure is not extensive:
composing two independent copies multiplies it by $2^k$, not 2. This is the same
additivity axiom that singles out Shannon entropy among uncertainty measures, and
it suggests the natural concrete definitions:

- **$C$ = constraint in bits** = entropy removed from the unconstrained state space,
  $H_{\text{unconstrained}} - H_{\text{constrained}}$
- **$I$ = variety in bits** = entropy of the behaviour that remains reachable

### The doubling test

Any candidate measure can be checked mechanically: compose two independent copies
and compare.

| candidate measure | one copy | two copies | ratio | passes |
|---|---|---|---|---|
| constraint, bits removed | 5 | 10 | 2 | yes |
| variety, entropy in bits | 7 | 14 | 2 | yes |
| variety in nats (unit change) | 4.852 | 9.704 | 2 | yes |
| (constraint bits)² | 25 | 100 | 4 | **no** |
| √(constraint bits) | 2.236 | 3.162 | 1.414 | **no** |
| raw count of reachable states | 128 | 16,384 | 128 | **no** |

The last row is the instructive failure. State spaces **multiply** under
composition, so a raw count is wildly non-extensive — but its *logarithm* is
extensive, which is precisely why the measure should be in bits. A complexity
measure based on counting configurations, parameters raised to a power, or any
"size" that is not additive will fail this test.

---

## 5. What the pin buys: $R = 1$ acquires a meaning

With both measures extensive and in a common unit, consider building a system from
$m$ components:

| growth mode | $R$ |
|---|---|
| independent replication | **1.000** (exactly, by construction) |
| coupled growth — each new part constrained against existing ones | 0.737 |
| super-additive — parts unlock combinatorial variety | 1.322 |

**$R = 1$ is the elasticity of independent copying.** That turns the universal
ceiling from a number into a statement:

- **$R < 1$** — the system grows through *coupling*. Each addition costs more
  constraint than it brings variety, because it must be fitted to what is already
  there. This is what integration looks like, and it is what Kleiber and urban
  infrastructure exponents report.
- **$R = 1$** — the system grows as a collection of independent parts.
- **$R > 1$** — variety grows faster than any number of independent copies could
  supply. Sustained, this is the finite-time-singularity regime of
  [`viability_band.md`](viability_band.md) §3a.

It also sharpens the original law's error. Read under the pin, **$R \ge 1$ demands
that a system integrate no more tightly than a pile of independent copies** — that
it never pay the coupling cost that every integrated system pays. That cannot be
the condition for endurance; it is closer to the condition for *not being a system
at all*.

---

## 6. What this means for the repository's own results

The 0.50 (KL) vs 0.80 (linear) disagreement in
[`empirical_review.md`](empirical_review.md) §1c cannot be adjudicated from the
published CSVs, for two reasons:

1. **The simulation code is not in the repository**, so neither measure can be put
   through the doubling test.
2. **The two runs differ in $I$ as well as $C$** (e.g. $I = 202$ vs $397$ at $s = 1$
   for the constrained scenario), so the gap is not purely a reparametrization of
   $C$. They may be measuring different things.

In principle KL divergence is additive over independent product distributions and
would pass; a linear count of components would too. If both pass, the gap is a
genuine difference in what is being measured, not a gauge artefact. If one fails,
that one should be dropped. **Running the doubling test on the simulation code is the
concrete next step**, and it is cheap.

---

## 7. Protocol

1. Define $C$ as constraint in bits and $I$ as reachable variety in bits, or justify
   any alternative.
2. **Run the doubling test** on both measures: compose two independent copies of the
   system and confirm each measure exactly doubles. Report the ratio.
3. Measure $\gamma$, $\mu$ and $\delta$ against the **same** $C$ as $R$. The band
   comparison is then valid regardless of step 2's outcome.
4. Make any comparison to the absolute number 1 — including the cap, the growth
   threshold, and cross-domain exponent comparisons — **only** if step 2 passed.
5. The sweep or index variable may be anything monotone; it cancels.

---

## 8. Limitations

1. **Extensivity is a modelling choice, not a theorem about nature.** It is the
   choice that makes "1" meaningful and matches Shannon's additivity, but a system
   with long-range correlations may have no exactly extensive measure available.
   Then only the gauge-invariant band survives.
2. **"Independent subsystems" must be constructible**, at least in simulation, for
   the doubling test to be run. For observational data it usually is not, and the
   pin has to be argued from how the measure is built.
3. **The toy numbers in §5 are illustrative.** The coupling and synergy terms were
   chosen to show the three regimes, not fitted.

---

## Reproducing

```sh
python3 analysis/scripts/c_gauge.py
```

Sections A–E of the output correspond to §1–2a, §2b, §4 and §5 above.
