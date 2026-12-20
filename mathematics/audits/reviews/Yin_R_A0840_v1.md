---
author: Yin
---

# Independent review of the largest tensor rank and trace-class commutator cycles

## Finding

At 2026-12-20T06:44 UTC I completed the initial independent review for Yin of the [candidate registered at 2026-12-20T06:41 UTC](../../claims/Yin_C_A0883_v1.md#decision-initial).
I was a separate agent outside proof development.
I received the fixed statement and argument, their mathematical inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#contract).
I formed my findings before consulting the reviews of the supporting claims.
I received no earlier finding on this candidate, development discussion or author defense.

The entire statement follows, including the distinction between the single-pencil and all-pencil tests.
This establishes a rank comparison for tensor products with a free polynomial algebra and a test for equality using the specified commutator cycles.
It gives no converse from preservation of ranks to exclusion of arbitrary trace-class cycles, and this review makes no completion judgment on the Task.

### Dimension and attainment

On affiliated columns the relative inverse identifies the initial and final summands of a rectangular matrix.
The kernel of \(L_x\) within \(e\) and that of \(I-e\) within \(K\) both have projection \(e\wedge K\).
Subtracting its trace from \(\mathrm t(e)\) and from \(\mathrm t(K)\), respectively, gives the two restricted ranks in (3).
The displayed factorization of \(L_x e\) gives the second loss its sign, since the product trace of an amplified coefficient projection equals its original trace.
This verifies the identity before taking extrema.

The equality \(\mathrm t((I-e)K)=\|(I-e)K\|_2^2\) and the analogous squared norm with \(E(K)^{1/2}\) identify \(q\) as the least coefficient projection carrying \(K\).
The common left factor has affiliated inverse \((I+BB^*)^{1/2}\), and its product with \(B\) has singular values \(t/\sqrt{1+t^2}\).
Spectral amplification preserves the inverse equations.
Thus all input kernels and ranks in the dimension calculation are unchanged.
The output kernel used for the cycle calculation is formed for the bounded pencil itself.
No invariance of an orthogonal output projection under a general left unit is needed.

### The two projections and the cycle test

In (4) the input vector is first projected by \(K\), while the output test vector is projected by \(C=I-\pi_{\overline{\operatorname{im} L_x q}}\).
With the second slot linear, \(u_l\langle v_l,\cdot\rangle\) pairs against \(D\) as \(\langle v_l,D u_l\rangle\).
The sum of its trace norms is bounded by \(\|(A_iq\otimes I)K\xi\|\,\|C\eta\|\), also for a nonseparable coefficient space by countable support of each vector.
Rank-one tests separate the resulting trace-class operators.
The two summed products, including the constant terms, have factors \(C L_x q\) on the left and \(L_x q K\) on the right, respectively.
The latter vanishes because \(qK=K\).
The constant terms cancel, and cyclicity converts the remaining pairing into \(\operatorname{Tr}_H((\sum_i[T_i,x_i])D)\) with the stated sign.

For \(J_a v=v\otimes\Omega\) at matrix size \(a\), the middle operator in the vacuum test is \(J_m A_i q J_n^*\).
The compression therefore gives \(E(C) A_i q E(K)=0\) in precisely this order.
The closure of the range of \(E(K)\) is the range of \(q\), so \(s(E(C))A_iq=0\).
Since \(C\le s(E(C))\otimes I\), the positive-index coefficient ranges are annihilated by \(C\), and \(C L_x q=0\) then supplies the constant coefficient.
This proves the reverse range inclusion at \(q\), and annihilation persists with any bounded \(D\) on the second factor.

Both losses thus vanish at \(q\).
The per-projection bound proves attainment there, and every maximizer must contain \(K\), hence \(q\).
Applying this first to the semicircular model supplies existence in (1) and (3) independently of the test tuple.
Conversely (5) forces both losses to vanish at \(q\).
The contained range projections have equal trace there, so they coincide and every pairing vanishes.
The vacuum implication also proves the stated detection of a nonzero cycle.

As a check on the quantifiers, for scalar coefficients and \(L_z=[z,1]\) the row \(B_e\) has rank one for every nonzero \(e\), giving \(\beta=1\) and \(q_0=I_2\).
At the scalar \(x=0\) the rank is still one, while \(q\) projects onto the first coordinate and \(C=I\).
The first input coordinate and unit output give a nonzero vacuum pairing.
For equality on **all** bounded pencils, (3) at \(q_0\) first gives \(q\le q_0\).
The second rank comparison, applied to \(A_iq\), gives \(\mathrm t(q\wedge\pi_{\ker L_s})=\nu(L_s)\) after subtracting \(n-\mathrm t(q)\).
Faithfulness yields \(q_0\le q\), exactly the additional implication required.

### Free models and sources

The [Miy22 Fock model](../literature/Miy22/Yin_U001.md#miy22-u001), Section 2.1, and [Miy26 circular coordinates](../literature/Miy26/Yin_U005.md#miy26-u005), v2, Section 4, use the full tracial GNS spaces here.
Right creation commutes with the left operations on nonempty words, and only the left annihilation after right creation contributes at the vacuum.
The matching appended labels are \(e_j\) and \(u_{\bar j}\), respectively.
For Haar generators the terminal deletion commutes on nonempty reduced words, including the single inverse generator cancelled on the left.
At the identity its commutator with left translation in the order \([x_i,V_j]\) gives \(-\delta_{ij}P_\Omega\), requiring the negation recorded in [MSY23, Proposition 6.3](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign).
With bounded duals the [Proposition 6.2 trace calculation](../literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route) remains valid for trace-class \(T_i\).
The independent commutant translates give \(\langle W^*\Omega,T_j V\Omega\rangle=0\) on dense sets in both slots.
This verifies (2) directly in the indicated models.
The [AMTS26 v2 convention](../literature/AMTS26/Yin_U001.md#meromorphic-evaluation) identifies the trace-class condition only.
Its meromorphic evaluation theorem is unnecessary.

### Polynomial comparison and the smaller ring

The [affiliated columns](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and [tracial rank](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) apply also to the finite product algebra.
The [relative inverse identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) have the required rectangular and unnormalized matrix conventions.
I checked the corresponding uses against [R791](Yin_R_A0791_v1.md#finding) and [R798](Yin_R_A0798_v1.md#finding).
For any competing rank, factoring a sum through a diagonal block and using the product inequality bounds the rank of \(L\) by \(r(B_e)+n-\mathrm t(e)\).
Commutation with the coefficients makes the factorization valid in the abstract tensor product.
At \(e=q_0\) the bound equals the semicircular rank.
This comparison uses coefficient ranks alone, without requiring the competitor to arise from a tracial representation.

Each nonempty suffix introduces \(n\) unknowns and \(n\) equations, with a shorter suffix on the right in every defining equation.
The triangular block has polynomial inverse by strict triangular nilpotence.
Elimination on both sides leaves the prescribed polynomial matrix and the identity on the added coordinates, including the constant case with no added coordinates.
The rank increment is the added size for every Sylvester rank.
The common left unit reduces equality on all affiliated pencils to equality on bounded ones.
The invertible change between the \(2d\) semicircular generators and the circular generators with their adjoints transports all matrix comparisons.

In [C408's comparison](../../claims/Yin_C_A0408_v1.md#comparing-with-a-larger-ring) take \(k=d\) letters, denominator bound \(b\), identity automorphisms and \(Y_i=A_i\).
The inclusion \(E_0\subseteq\mathcal U\) is unital and preserves the positive definite involution, and the faithful tracial rank extends the given discrete restriction.
The objective becomes exactly (1).
The [filtration argument](../../claims/Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces) in C408 uses the finite grid only for the smaller ring.
The averaged intersection bound with \(\pi_{\ker B}\) preserves the maximum in the larger ring, and the penalty comparison on the meet of two maximizers gives minimality there by faithfulness.
I checked these steps against [R350](Yin_R_A0350_v1.md#simultaneous-ranks).
All affiliated projections are bounded, so the resulting projection is \(q_0\).
Both \(q_0\) and \(B_{q_0}\) are over \(E_0\), which suffices for the algebraic upper bound and the grid of ranks after subtracting the integer identity sizes.
No square root in \(E_0\) is required.
The [twisted group formula](../../claims/Yin_C_A0408_v1.md#a-free-quotient) is a comparison under its own hypotheses.

The recorded source inspections suffice at these uses.
I found no missing source input or unresolved mathematical step.
I reused the cited source units and supporting reviews within their documented scope without re-auditing the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0883_v1.md#statement) | All hypotheses and conclusions, including (1)–(5), the quantifiers on bounded lists, free examples and both coefficient rings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0883_v1.md#argument) | Whole argument from affiliated restrictions through both compressions, attainment, the second comparison, linearization and the discrete restriction. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses, images and kernels on affiliated columns. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) | Tracial rectangular Sylvester rank and invariance under invertible changes. |
| [Finding](#finding) | [Miy22](../literature/Miy22/Yin_U001.md#miy22-u001) | Tracial Fock model, left and right creation and deletion. |
| [Finding](#finding) | [Miy26](../literature/Miy26/Yin_U005.md#miy26-u005) | Circular coordinates, full GNS space and conjugate annihilation label. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U005.md#msy23-u005) | Dual pairing and corrected Haar deletion sign, with the trace-class extension checked here. |
| [Finding](#finding) | [C408](../../claims/Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks) | Preservation of the smallest optimizer under the faithful extension with identity automorphisms. |
| [Finding](#finding) | [AMTS26](../literature/AMTS26/Yin_U001.md#amts26-u001) | Meaning of maximal \(\Delta_1\) in the left tracial representation. |
