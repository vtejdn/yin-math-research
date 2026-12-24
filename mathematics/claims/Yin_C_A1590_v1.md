---
author: Yin
---

# Uniform logarithmic comparisons over a central algebra of the kernel

Conditional ranks can have a gap even when scalar traces of nonzero projections are arbitrarily small.
We obtain estimates at every logarithmic depth under this conditional gap.
The controlling kernel matrices and the constant are independent of the central algebra.
In particular a uniform bound on the scalar nilpotence index of the complex regular closures suffices for transfer of uniform lower bounds along locally indicable extensions.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the two lists of C1588](Yin_C_A1588_v1.md#two-lists) with the [central rank criterion of C409](Yin_C_A0409_v1.md#a-normal-subgroup).
We will only use conditional expectations and central cuts, even for algebras without a countable generating set.

## Statement

### Conditional comparisons

Let \(N\lhd G\) be discrete and \(Z\) any unital von Neumann subalgebra of \(M_N\cap Z(M_G)\), where \(M_J\) is the group von Neumann algebra with trace \(\tau\).
Use the trace preserving conditional expectation \(T_Z\) onto \(Z\), with sums on matrix diagonals.
On \(M_N\) it agrees with the expectation computed there, by trace pairing.
For a finite matrix \(Y\) of affiliated operators define
\[
 \begin{split}
   r_Z(Y)&=T_Z(\operatorname{lp}(Y)),\\
   J^\pm_{Z,u}(Y)&=T_Z(g^\pm_u(|Y|)),\qquad
   g^\pm_u(x)=
   \begin{cases}
     \min(u,\max(0,\pm\log x))&x>0,\\
     0&x=0 .
   \end{cases}
 \end{split}
\]
Here \(\operatorname{lp}\) denotes the range projection and \(0<u<\infty\).
At infinity take increasing limits in the extended positive cone.
Write \(J_{Z,u}=J^+_{Z,u}+J^-_{Z,u}\).
Inequalities and selections in \(Z\) are pointwise up to null sets, or equivalently use spectral projections in the abelian algebra.

Use the [matrix expressions \(X\), quotient markings \(Q\), parameters, rational gap \(0<\delta\le1\) and tests of C1587](Yin_C_A1587_v1.md#a-finite-list-for-all-errors-and-depths).
Require the marked subgroup \(Q\le G/N\) locally indicable.
Let \(e\in Z\) be bounded and nonnegative.
Impose on the respective designated used kernel pairs
\[
             r_Z(B)-r_Z(D)\ \in\ [0,e]\cup[\delta,\infty)
                          \quad\text{pointwise}.                    \tag{1}
\]
Keep the same data and rules as follows.

1. With the neighborhood hypothesis of C1587 use its data and put \(q=0\).
2. Without that hypothesis use the data of [C1588](Yin_C_A1588_v1.md#two-lists), selecting its whole-group pair on each part and setting \(q=r_Z(B_*)-r_Z(D_*)\) there.

In both cases make the comparisons and evaluate the selected linear combination \(f\) with the conditional ranks and \(e\).
Then
\[
 \boxed{\begin{split}
      |r_Z(X)-f|&\le C(e+q),\\
      J_{Z,u}(X)&\le
          C\left(1+\sum_{T\in\mathcal T\ {\rm used}}J^-_{Z,u}(T)+u(e+q)\right).
 \end{split}}                                                       \tag{2}
\]
For \(\delta>1/2\) one has the integer selections and the entry formulas of [C1587 (3)](Yin_C_A1587_v1.md#a-finite-list-for-all-errors-and-depths) on the same parts with conditional ranks and right side \(C(e+q)\).
In case 2 the additional tests and tolerance of C1588 (3) give \(q<\xi\) pointwise whenever (1) holds on the enlarged list and \(e\le\varepsilon_\xi\).
All assertions apply on any projection of \(Z\) on which the hypotheses hold.
The rules use only finitely many spectral comparisons for a fixed choice of their lists.
The cuts need not belong to a regular closure or its rank closure.

### Exact gaps and uniform transfer

Take a unital conjugation-stable subring \(k\subseteq\mathbb C\), all parameter values in \(k\), and let \(R_J\) be the regular closure of \(kJ\) in the affiliated algebra, with adjoints and all matrix relative inverses.
Here suppose \(G/N\) locally indicable.
Let \(p\in Z\) be a projection such that for every scalar projection \(a\in R_N\)
\[
                     r_Z(a)\ \in\ \{0\}\cup[\delta,1]
                                 \quad\text{on }p .                  \tag{3}
\]
Then (3) holds for every scalar projection of \(R_G\) as well.
On \(p\) use case 2 with \(e=0\).
One gets \(q=0\) and
\[
           r_Z(X)=f,\qquad
       J_{Z,u}(X)\le C\left(1+\sum_{T\in\mathcal T\ {\rm used}}
                                     J^-_{Z,u}(T)\right)
                               \qquad(0<u\le\infty).                 \tag{4}
\]
In particular with \(X\) of size \(m\)-by-\(n\) and scalar trace integrals, for \(u<\infty\),
\[
         J^+_u(X)+J^-_u(X)
          \le C\left(\tau(p)+\sum_{T\in\mathcal T\ {\rm used}}J^-_u(pT)\right)
                        +u\min(m,n)\tau(1-p).                       \tag{5}
\]
Consequently in the full integral one can discard at most \(\min(m,n)\tau(1-p)\) of the largest absolute logarithms, using the first term on the right at infinity.

With \(p=1\), individual finiteness of the omitted-zero logarithmic integral for all integral matrices passes from \(N\) to \(G\).
Over families satisfying (3) with the same \(\delta\) and \(p=1\), uniform lower bounds at fixed size and bounded coefficient sum pass in the same direction.
Both reverse implications hold by restriction.
One can use \(k=\mathbb Q\) for the integral questions.

For \(k=\mathbb C\) take \(Z=M_N\cap Z(M_G)\).
For a positive integer \(B\), (3) at \(p=1,\ \delta=1/B\) is equivalent to
\[
                     \iota(R_G)\le B,                               \tag{6}
\]
where \(\iota\) is the [scalar nilpotence index of C409](Yin_C_A0409_v1.md#statement).
Thus a bound on this index suffices in both transfer assertions.
We do not infer (6) from torsion-freeness.

## Argument

### Testing on smaller central projections

For any nonzero projection \(b\in Z\) use the trace divided by \(\tau(b)\) in the corner with identity \(b\).
Restrict first to the preimage of \(Q\), which contains \(M_N\) at the level of von Neumann algebras.
Every restricted expression equals \(b\) times the ambient expression by centrality and the four equations for relative inverses.
The normalized ranks and clipped integrals are the averages on \(b\) of the corresponding \(Z\)-valued quantities, since the functions vanish at zero.

The unrestricted requirements in [the tables of C1587](Yin_C_A1587_v1.md#ranks-and-upper-integrals-in-one-ordered-space), meaning those before (8) there, hold with these averages at every depth.
Indeed the verification in [C1589](Yin_C_A1589_v1.md#the-logarithmic-comparison-on-a-cut) up to the extra rank alternatives only uses \(b\in M_N\) and centrality in the group algebra of operators.
We spell out the distinction from imposing a gap.
The group words still use the original quotient labels, and normalizing the coefficients in the kernel or degree-zero algebra preserves orthogonality at distinct labels or degrees.
Each coordinate of a degree section has kernel-group dimension \(\tau(b)\) because the lifts commute with \(b\).
The boundary cost therefore has the same factor as the traces of the compressions, giving the two inequalities after division by \(\tau(b)\).
The graph for each scalar kernel expression cuts with the same coordinate identity \(b\), and every tuple circle fixes \(b\).
The trace of a further scalar corner is at most one with the new normalization.
The arithmetic, graph and circle inequalities thus hold with the same constants.
These checks use no membership in the kernel expression ring for \(b\) and no condition on positive ranks.

On the specified region take the finite partition by the results of the comparisons in the rule and by the alternatives of (1), choosing the small alternative first on overlaps.
One may include every pair and threshold used on any branch, with invalid tests ignored.
On a part take any nonzero subprojection \(b\) in \(Z\).
With the scalar error equal to the average of \(e\) on \(b\), all the specified alternatives and comparisons still hold for the averaged data.
In particular strict signs persist, by faithfulness of the trace.
The word tests are unchanged.
The finite implications extracted in [C1587](Yin_C_A1587_v1.md#selection-and-uniform-constants) and [C1588](Yin_C_A1588_v1.md#one-row-on-the-whole-group) therefore apply.
They require the unrestricted table conditions verified above and only the stated finite comparisons, including the neighborhood restriction in case 1.
For large errors the trivial bounds used there have the same normalized matrix dimensions.

The selected formula in the corner equals the average of \(f\) since the chosen integer coefficients are fixed throughout the part.
The same is true of \(q\) and of the ranks for each of the selected entry formulas and their inversion defects.
Consequently testing both signs in the first estimate of (2) and the upper bound in the second gives the claimed inequalities on the part.
Indeed any nonzero spectral projection of violation would give a contradicting average.
The same argument on a refined finite partition gives the strict inequality \(q<\xi\), by testing the projection \(q\ge\xi\).
The formula assertions use the same test.
All depth comparisons can be taken simultaneously by rational depths and monotonicity on taking increasing limits to any finite depth.

### Consequences of the gap

For each used pair write \(B\) as the rows of \(D\) followed by \(L\).
The row space splits orthogonally into the old space and the row space of \(L(I-D^\dagger D)\).
Indeed subtracting \(LD^\dagger D\) from \(L\) preserves the joint right support, and the two resulting right supports are orthogonal.
The trace of a right support equals that of a left support on each central cut.
Thus the increment in (1) is the conditional rank of \(L(I-D^\dagger D)\).
It dominates the rank of each entry, and vanishes on the common zero region of the entry ranks by subadditivity.
Each entry has left support in \(R_N\).
Condition (3) therefore implies (1) at \(e=0\) on \(p\) for every finite enlargement.
Apply case 2 for \(\xi=1/j\), \(j\ge1\).
The same \(q\) occurs throughout, so \(q=0\) on \(p\).
This gives (4), including the infinite depth by monotone convergence.

To verify (3) upstairs, take any one scalar expression, using a finite marking and parameters in \(k\).
Suppose \(p\ne0\) and apply a character of \(pZ\) to \(p\) times each conditional rank and clipped cost, at one fixed finite depth.
These give an actual real table in [the first space of C1588](Yin_C_A1588_v1.md#what-the-kernel-already-determines) with error zero.
Here are details concerning possible zero ranks.
Use the quotient by the scalar expressions whose evaluated rank is zero.
The Sylvester inequalities hold pointwise before character evaluation, since they are non-strict linear inequalities on every cut.
They show that the zero expressions form a two-sided ideal stable under adjoint and that matrix ranks are well defined modulo it by the entrywise rank bound.
The Gram rank inequality gives positive definiteness on the quotient.
The four relative inverse equations pass to the quotient, where they again give the unique relative inverses.
Clipped costs pass to the quotient by the rank bound on their differences.
The other unrestricted conditions just verified on cuts, including the circle inequalities with the defects, are non-strict linear inequalities for fixed expressions and quotient degrees.
They pass to each character by positivity, with the original degree choices.
The scalar kernel gap survives because the spectrum on \(p\) lies in the closed set in (3).
No normality of the character is used.

Now [C1588 (5)](Yin_C_A1588_v1.md#what-the-kernel-already-determines) gives the same gap on the whole expression ring in this table.
Characters of \(pZ\) detect the spectrum, as in [C409](Yin_C_A0409_v1.md#the-gap-on-a-central-cut).
Varying the finite expression proves (3) upstairs.

Taking the trace on \(p\) in (4) and using the rank bound on \(1-p\) proves (5).
Apply [the trimming identity of C1587](Yin_C_A1587_v1.md#deducing-the-two-variants).
For \(p=1\) use the signed placements argument of [C1589](Yin_C_A1589_v1.md#the-logarithmic-comparison-on-a-cut).
At fixed size and bounded coefficient sum there are only finitely many signed forms, whose tests are integral with bounded sizes and coefficient sums.
Their positive logarithms are then bounded by the norm bounds, so lower bounds on the signed integrals control all negative parts in (4).
Subgroup inclusions preserve the spectral laws.

Finally for the stated complex case, the gap gives \(b_G(N)\le B\) in [C822](Yin_C_A0822_v1.md#a-normal-subgroup), by adding conditional traces over orthogonal families on the intersection of their supports.
Conversely this bound gives the gap by [C409](Yin_C_A0409_v1.md#the-gap-on-a-central-cut).
Equation (1) of [C822](Yin_C_A0822_v1.md#decision-reviewed-central-descent) identifies \(b_G(N)\) with \(\iota(R_G)\).
This proves the equivalence.

## Current assessment

[Selected decision](#decision-reviewed-conditional-comparisons)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:54 |
| status | open |
| reason | The central cut comparison, the gap at characters and the uniform transfer await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional rank and integral estimates with both choices of lists, the gap, the two transfers and the nilpotence criterion. |
| argument | [Argument](#argument) | Cut verification, finite spectral partitions, character ranks, trimming and transfer. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Unrestricted table conditions, finite implications with a neighborhood and trimming. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | The first space and its scalar gap, the finite implications and the extra rank difference. |
| dependency | [C1589](Yin_C_A1589_v1.md#decision-reviewed-projection-traces) | Verification in a normalized cut and passage to integral tests of fixed size. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Conditional rank gap from orthogonal families and detection by characters. |
| dependency | [C822](Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Equality of the family bound and the scalar nilpotence index for complex coefficients. |

### Decision reviewed-conditional-comparisons

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:58 |
| status | proved |
| reason | I accept both conditional estimates. Averaging on each smaller cut preserves a fixed finite branch, and character evaluation of bounded coordinates transfers the scalar gap. The added whole-group loss therefore vanishes under the exact kernel condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional rank and integral estimates with both choices of lists, the gap, the two transfers and the nilpotence criterion. |
| argument | [Argument](#argument) | Cut verification, finite spectral partitions, character ranks, trimming and transfer. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Unrestricted table conditions, finite implications with a neighborhood and trimming. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | The first space and its scalar gap, the finite implications and the extra rank difference. |
| dependency | [C1589](Yin_C_A1589_v1.md#decision-reviewed-projection-traces) | Verification in a normalized cut and passage to integral tests of fixed size. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Conditional rank gap from orthogonal families and detection by characters. |
| dependency | [C822](Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Equality of the family bound and the scalar nilpotence index for complex coefficients. |
| review | [R1550](../audits/reviews/Yin_R_A1550_v1.md#finding) | Independent inspection of both finite comparisons, the gap argument, the integral transfers and the index criterion. |
