---
author: Yin
---

# Algebraicity of the stationary determinant on two p-adic disks

## Finding

At 2027-01-01T17:47 UTC I independently checked the complete statement and argument of [C2937 v1](../../claims/Yin_C_A2937_v1.md#statement) for Yin.
I had no part in developing the proof.
I received the fixed mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope comparison, without development discussions, defenses, assessments or prior findings on the proof.
I found no mathematical gap in the equivalence, the closed-disk obstruction or the substitution bounds.
I checked the cited upstream mathematics for applicability, including the changes needed in characteristic five, without independently recertifying the entire upstream chain.

### The open disk

In the [formal factorization of C2244](../../claims/Yin_C_A2244_v1.md#passing-to-the-formal-determinant), the four linear factors agree after regrouping, and symmetry gives the same expectation for the two translated squares.
Mass one gives one factor of \(q\) per square, hence \(q^2\) in (4).
Splitting the numerator and denominator into even and odd series is valid at each squared radius by convergence at its square root.
The translations and the affine change for \(P_0\) are invertible on the open disk in the reciprocal variable since \(|q|_p=1\).
In the Laurent field containing \(K_u(W)\), neither \(u\) nor \(q(u-1)\) can have a square root by its odd pole order.
The two tower computations therefore give degree \(2d\) over \(K_u\) and \(d\) over \(K_x\) for each compositum.
The substituted monic equation remains minimal, so the common field norm uses \(N(P_i)^h\) and raises the scalar to \(q^{2dh}\).
The leading comparison forces \(l=d\) since \(-8\) has infinite order in characteristic zero.
For \(N/(aW^d)\) the first possible discrepancy at \(x^{-2j}\) is \(2h(1-q^j)b\), nonzero even when \(p\mid 2h\).
Thus the degree itself gives a meromorphic power.

Division by the monic polynomial has operator norms at most one on polynomials and extends by density over either complete coefficient ring.
Each error contracts by at most \(|g|_1<1\).
For \(t^n\) the quotient is consequently a unit, including at \(n=0\).
The polynomial factor splits on the disk since the successive root distances in the approximation argument tend to zero, which suffices for a Cauchy sequence here.
Dividing out an integral root preserves integrality of the remaining monic polynomial.
This proves the finite divisor assertion on each smaller closed disk.

After clearing denominators the powered identity holds on the entire exterior.
At radius \(R>1\) every target has two simple inverse images of magnitude \(\sqrt R\) under each map.
The inequality for absolute orders thus has identical finite sums on both sides.
Equality carries every square root \(s\) of a support point to a supported \(P_0(1+s)\).
The two-to-one count forces reflection in \(-1\), hence translation by two up to sign, impossible on a nonempty finite set in characteristic zero.
Cancellation on each smaller disk now makes the power and its reciprocal analytic with constant term one.
Their [multiplicative Gauss norms](../../claims/Yin_C_A2936_v1.md#coefficient-norms-under-substitution) are both one, so passage to the limit bounds every rational coefficient by one.
Conversely a positive power with integral coefficients converges on the open disk and gives a polynomial equation for the germ.
This includes \(p=7\) and requires no convergence of the chosen root on that whole disk.

### The closed disk and characteristic five

The [local estimate in C2936](../../claims/Yin_C_A2936_v1.md#coefficient-norms-under-substitution) at three would give \(1\le 3^{-3/2}\) for the identity change.
For \(p=5\) or \(p\ge11\), under closed-disk algebraicity, the power with integral coefficients admits an equation whose finitely many restricted coefficient series attain a joint maximum.
Normalizing by a maximizing scalar coefficient gives a nonzero polynomial upon reduction, while the power itself need only reduce as a formal series.
The monic term \(u^d\) survives and all three substitutions commute with reduction since \(q\) is a unit.
For \(p\ge11\) the [C2244 obstruction](../../claims/Yin_C_A2244_v1.md#a-functional-equation) covers precisely these data, including \(p\mid d\).

At five I checked both uses of finite support in [C2244](../../claims/Yin_C_A2244_v1.md#no-algebraic-solution).
The [conjugate order calculation](../../claims/Yin_C_A2244_v1.md#orders-of-the-three-substitutions) still scales orders by the local degrees and counts each distinct conjugate with equal weight, since inseparable multiplicities are uniform.
Even at a critical value the pullback mass doubles with multiplicity.
Thus equality in the summed triangle inequality gives stationary support, whose square roots obey the two branches.
At infinity the three laws coincide, so the midpoint identity gives \(\mathbb E[(Z_{-}-Z_{+})^2]=0\).
The quotient then has all conjugate orders zero everywhere, forcing constant minimal polynomial coefficients and quotient one by its leading term.
The other ratio has sign fixed by the same comparison.
Period two implies period one, and taking the fourth power removes \(a=2\).
The resulting invariant is nonconstant even if \(5\mid d\), so the orbit lies among finitely many roots over the invariant field.
The translations, negation and monic quadratic lifts are integral over the polynomial ring, allowing specialization at zero since \(1/x\) is not integral.
This gives the second symmetric closed set.

For either set the [reflection argument of C2235](../../claims/Yin_C_A2235_v1.md#reflection-and-translation) in the full-coset case uses \(U=y^5-2y^3+y\).
With zero present, \(H\) has degree \(3\bmod 5\), and otherwise squarefreeness gives nonzero \(H'=K'(U)(1-y^2)\) of degree \(2\bmod 5\).
Both have zero next coefficient, which substitution by \(2(y-1)\) makes nonzero.
For the [incomplete progression](../../claims/Yin_C_A2235_v1.md#a-single-incomplete-progression), the paired full cosets contribute zero to the first power sum.
The possible runs give \(1=3\) or \(0=4\) modulo five, both impossible.

### Substitutions and scope

For \(R=|\phi|_s\), division by \(f(t)-w\) works because its last unit coefficient has positive index \(n\), the lower coefficients have norm at most one and the tail has norm less than one.
Evaluation at \(w=f(t)\) is bounded and gives generation by the first \(n\) powers of \(t\).
Positive order gives injectivity even at a ramified origin.
Localization yields a finite field extension, so transitivity and injectivity on formal Laurent series descend the equation to \(\mathcal M_R\).
For \(R\ge1\) its inclusion in \(\mathcal M_1\) contradicts (1).
Thus \(R<1\) at each permitted closed radius, giving only a weak coefficient bound as \(s\uparrow1\).
Taking any nonzero integral power preserves algebraicity in both directions since the germ is a unit.

By [C2936 (1)](../../claims/Yin_C_A2936_v1.md#two-series-and-a-finite-set-of-places) the product \(B\) for the thirteen listed primes and the complex place satisfies \(B<15/140\).
I rechecked the integer comparisons for the table and \((\prod_{p\in S}l_p)/100^{13}>140\).
Since \(9M_1=7\), integrality of the linear coefficients gives \(|\phi_2'(0)|_2\le1\) and \(|\phi_7'(0)|_7\le7\).
All further factors lie in \([0,1]\), so the decreasing limit is at most \(7B<3/4\), including when a factor vanishes.
The [group application](../../claims/Yin_C_A2244_v1.md#the-group-obstruction) concerns \(D^k\) for the summed trace at good reductions.
Integrality gives open-disk convergence without a closed-disk conclusion.
This review resolves neither group realization nor either determinant bound in the contract.

### Source scope

I checked [Ber21b, p. 156](../../literature/pdf/Ber21b.pdf#page=2) and [p. 161, Section 4](../../literature/pdf/Ber21b.pdf#page=7) in the 2021 journal edition.
The comparisons with preparation over a ring of integers and factorization for roots on the unit circle of restricted series on the closed disk are accurate.
Those pages do not state the precise Weierstrass division result over \(\mathbb C_p\langle w\rangle\) used here.
Its proof is supplied locally and checked above.
An exact reference for that standard form of Tate algebra division remains an attribution follow-up outside the supplied sources.
I did not audit Berger's proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2937 v1 statement](../../claims/Yin_C_A2937_v1.md#statement) | All three equivalent conditions, degree, prime ranges, closed-disk transcendence, local and simultaneous substitutions and limits of the group application. |
| [Finding](#finding) | [C2937 v1 argument](../../claims/Yin_C_A2937_v1.md#argument) | Entire proof and direct input applicability, including the characteristic-five extension, division with a second variable and descent of algebraicity. |
