---
author: Yin
---

# Independent review of exact rank on two marked groups in C2665

## Finding

At 2026-12-31T03:57 UTC an isolated agent outside proof development reviewed the full statement and argument of [C2665 v1](../../claims/Yin_C_A2665_v1.md#statement) for Yin.
The assignment specified the fixed mathematics, dependency passages, original theorem and comparison scopes below, without prior findings, development discussion or author defenses.
I find both conclusions and the finite search valid, including the uniformity in all scalar specializations for rank and in rational heights for the logarithmic estimate.
I checked the actual uses of the supporting results, with the source limits below.

### The two markings and scalar injectivity

With bounded exponents take a common multiple \(h\) of the possible exponents.
If \(w\ne 1\) in the torsion-free limit, \(w^h\ne 1\) there and eventually in the first marking, excluding \(w\in E_i\).
Relations pass to each quotient directly.
Without that bound the argument uses convergence of both markings as assumed.
I checked and accept [Kropholler, Linnell and Moody, Theorem 1.4, p. 676](../../literature/pdf/KLM88.pdf#page=2) at statement level.
It covers torsion-free elementary amenable groups over division rings, in particular all the indicated fields.
I did not audit its proof.

The boundary in (3) is the difference of the union and intersection of the finitely many \(dS\), so left Følner sets give the strict inequality.
The specified tests determine both sets and the product equations, and matching equalities in both markings give the required injectivity on the collected support.
If the actual least common multiple is \(m_Q\le m\), the strict bound by \(|S|/m\) suffices for \(|S|/m_Q\).
The table excludes every pair in C2664 (3), including proper sublists after reduction of coefficients.
The quotient has no nontrivial finite normal subgroup, and countability follows from the marking.
In C2664 the finite \(p\)-group used for the annihilator need only contain the finitely many coset corrections and coefficient supports.
Taking the first nonvanishing augmentation layer makes each left correction act trivially and preserves a nonzero coefficient under a suitable functional.
Thus no global bound on the normal subgroup enters this application.

I could not check the locator of C1 v2 (3) against its file and verified its needed implication directly in both uses.
For a kernel projection \(P\ne0\) of a scalar supported on \(D\) with \(1\in D\), compression to \(S\) has trace \(|S|\tau(P)>0\) and norm at most one.
Restrictions of kernel vectors therefore span at least \(|S|\tau(P)\) dimensions.
Their zero extensions satisfy every interior equation, leaving at most one scalar equation per point of the boundary in (3).
Choose a left Følner set with boundary smaller than \(|S|\tau(P)\) to obtain a nonzero finitely supported annihilator.
This applies in the amenable extension and in the amenable limit, where the complex domain hypothesis excludes that annihilator.
An injective square scalar has full range projection by finiteness of the trace, hence an affiliated inverse.

### Uniformity of elimination

C1584's equality bits suffice after dropping the valuation data and imposing \(p=0\) and \(1\ne0\).
With one invertible coordinate from each list, consistency of every finite subset gives a field of term classes by compactness, contradicting the domain test.
There are finitely many coordinate choices, so enumeration finds certificates for each required table.

The distinct elements of \(F\) give \(2|F|\) scalar unknowns for at most \(|FD|\) equations.
Right Følner sets provide the strict deficit, also for the trivial group.
In \(c b'=e a\), a zero component forces both to vanish by invertibility of the two entries.
The scalar tests on \(F\) therefore make \(c\) invertible for every chosen nonzero solution.
After the left row operations, multiply the first column on the right by \(a^{-1}\), then subtract this column times each remaining first-row entry from the corresponding column.
The lower block is unchanged, and the rank drops by exactly one on deleting the pivot.
The next supports lie in \(D\cup FD\) even for untouched rows.
Deterministic scalar elimination branches on finitely many tests, with all denominators nonzero on the branch that uses them.
Substituting the polynomial slots gives the claimed integer polynomial tests after clearing denominators.
The zero matrix ends the recursion at any stage.
Enumerating finite choices for the entire recursion covers each eligible limit and gives identical rank functions on all qualified realizations of one pattern.

### Relative inverses, atoms and logarithms

The auxiliary quotient in C1582 and C1583 is trivial even when \(Q_i\) is nontrivial.
It is locally indicable, and requiring every marked generator to be trivial describes the singleton effectively.
Every test is used, and integral ranks give the required row gaps at \(\delta=1\).
In this special case the graph argument also verifies the two interfaces directly.
For a matrix \(Y\), the relation \(y=Y^\dagger x\) is equivalent on affiliated columns to \(y=Y^*w\) for some \(w\) and \(Y^*(x-Yy)=0\), by the two support projections.
After moving adjoints inwards, introducing intermediate variables thus gives a finite word system \(D\) with input and output selectors \(I,J\) whose solutions project onto the graph of \(X\).
Consequently \(r(X)=r\binom{D}{J}-r(D)\) by the dimension of \(J\ker D\).
With \(A=\binom{D}{I}\), the right hand side \(\binom{0}{x}\) is attainable for every \(x\), so \(Xx=JA^\dagger\binom{0}{x}\).
The coordinate contractions cannot increase positive singular tails, by comparison of the squared forms for left contraction and passage to adjoints for right contraction.
Thus \(L_+(X)\le L_-(A)\), and applying the same construction to \(X^\dagger\) controls \(L_-(X)\).
All these tests depend only on the expression.

For integral tests the finite Gram products in C499 are at least one, including the empty product.
Moment convergence with normalization by set size gives the summed group trace.
Upper semicontinuity of the logarithm assigned zero at zero gives the required lower bound on the limiting integral, and taking square roots halves it.
For a test with \(n\) columns, scaling back costs at most \(n\log D_0\) in the negative tail, while the integral multiple has positive cost at most \(n\log\max(1,\|D_0B\|_{\ell^1})\).
For \(s\) rational parameters and maximal degree \(d\), take \(D_0\) equal to the product of their denominators raised to \(d\).
Every cleared monomial is a product of \(sd\) numerator or denominator factors, each bounded in magnitude by \(H\).
Summing with the absolute polynomial coefficients bounds both logarithmic costs by a computable multiple of \(\log(2+H)\), uniformly even when terms cancel.
The finite list fixes the constant independently of the patterns, \(p,m\) and the height.

Nullity is input width minus rank.
Including the additional expression \(X^*X-\lambda I\) in the finite list treats every atom simultaneously, including zero.
This excludes [C2660 v1 (1)](../../claims/Yin_C_A2660_v1.md#statement) under the extra hypotheses here.
It leaves the unrestricted and torsion-free lower-bound questions in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) open.
Those two comparisons do not constitute a review of C2660's construction or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2665 statement](../../claims/Yin_C_A2665_v1.md#statement) | All hypotheses, quantifiers, conclusions, applications and finite tests. |
| [Finding](#finding) | [C2665 argument](../../claims/Yin_C_A2665_v1.md#argument) | Entire proof and direct uses of supporting results, with the source limits recorded above. |
| [Finding](#finding) | [C2664](../../claims/Yin_C_A2664_v1.md#passing-through-a-normal-subgroup) | Scalar injectivity from the quotient test and its strict boundary. |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#finite-data) | Finite rank rule for the trivial quotient. |
| [Finding](#finding) | [C1583](../../claims/Yin_C_A1583_v1.md#two-logarithmic-tails) | Both costs in (2) with the whole group as kernel. |
| [Finding](#finding) | [C1584](../../claims/Yin_C_A1584_v1.md#an-effective-compact-description) | Field terms and finite inconsistency certificates only. |
| [Finding](#finding) | [C499](../../claims/Yin_C_A0499_v1.md#a-pencil-detecting-just-the-trace) | Følner compression and the omitted-zero logarithm only. |
