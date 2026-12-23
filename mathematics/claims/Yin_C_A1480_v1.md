---
author: Yin
---
# Uncut sections over a cyclic quotient and the cost of arbitrary finite sets

On an infinite cyclic quotient a finite denominator for kernel ranks gives a polynomial idempotent splitting every kernel over the affiliated coefficient ring.
For intervals this suffices to pass from determinant class on the kernel to convergence of the entire logarithmic integral.
Allowing arbitrary Følner sets tests a stronger estimate on finite sections.
The estimate can be stated entirely for group-ring matrices.

I obtained the argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1479](Yin_C_A1479_v1.md#statement) and the [regular closure description of C1436](Yin_C_A1436_v1.md#statement).
It also gives a comparison with the rank question [A0004](../tasks/Yin_T_A0004_v2.md#contract).

## Statement

### The two kinds of convergence

Let \(K\lhd G\), \(G/K\simeq\mathbb Z\), and let \(k\subseteq\mathbb C\) be a conjugation-stable subfield.
Assume the ranks of all \(kK\)-matrices have a common finite denominator.
Use left convolution and summed regular traces.
For finite nonempty \(P\subset\mathbb Z\), \(T_P\) is the whole column section over \(K\) of [C1479](Yin_C_A1479_v1.md#sections-and-the-boundary-matrix), with all reached rows.
Write
\[
             \frac{\mathcal P_K(T_P)}{|P|}\longrightarrow
                         \mathcal P_G(T)>-\infty                    \tag{1}
\]
for convergence with zero omitted and no removal of small positive singular values.
All matrices can be rectangular.

The following are equivalent.

* Every \(kK\)-matrix has finite logarithmic integral omitting zero, denoted by \(\mathrm{DC}_k(K)\).
* For every \(T\) over \(kG\), (1) holds along intervals of increasing length.
* The same interval assertion holds just for \(T\) with \(TT^*\ge I\).

Under these conditions (1) also holds when \(P\) is any union of finitely many disjoint integer intervals whose minimum length tends to infinity, allowing the number of intervals to grow.

The following second pair of conditions are equivalent, still under the denominator hypothesis.

* For every \(T\) over \(kG\), (1) holds on every increasing exhaustive Følner sequence in \(\mathbb Z\).
* For every \(T\) over \(kG\) there is a constant \(C_T\) such that
  \[
                 \mathcal P_K(T_P)\ge-C_T |P|                      \tag{2}
  \]
  on **all** finite nonempty sets \(P\subset\mathbb Z\).

Either one implies (1) on every Følner sequence and implies \(\mathrm{DC}_k(K)\).
For a direct product \(G=K\times\mathbb Z\) it also suffices in the second pair to assume (1) on increasing exhaustive Følner sequences for matrices with \(TT^*\ge I\).
For \(k=\mathbb Q\) one may replace the matrices over the two group rings by integral matrices throughout.

### A consequence for torsion-free groups

The individual assertion in the torsion-free part of A0006 is equivalent to (1) for every integral \(T\) over every \(K\times\mathbb Z\) with \(K\) finitely generated torsion-free, along intervals only.
It is also equivalent to this requirement just for \(TT^*\ge I\).
Here no separate rank hypothesis is needed.
The equivalences persist when the individual assertion and the groups \(K\) are both restricted to finite presentations.
In that case even the restricted interval condition implies the assertion of A0004.

## Argument

### Necessity on intervals

Use a lift \(z\) of the positive generator and representatives \(z^i\) of the sites.
The entry in row \(i\), column \(j\) of a section is
\(\alpha^i(a_{j-i})\) when the matrix is \(\sum_s a_s z^s\) and \(\alpha\) denotes conjugation by \(z\).
Translating the whole configuration conjugates by a power of \(z\), preserving the singular distribution.

Given an \(m\)-by-\(n\) matrix \(A\) over \(kK\), use \(T=[I_m,\ A z]\).
It satisfies \(TT^*\ge I\).
On an interval, the row just below the first site carries a separate copy of \(A\) up to conjugation.
At every occupied row the identity block gives a row Gram matrix at least the identity, with separate input columns for different rows.
If \(\mathcal P_K(A)=-\infty\), (1) fails on every such interval.
Similarly (2) for constant matrices implies \(\mathrm{DC}_k(K)\) by a singleton test.

### A polynomial idempotent for each kernel

Assume \(\mathrm{DC}_k(K)\).
Write \(R_K,R_G\) for the actual star-regular closures of the corresponding group rings in the affiliated algebras.
By [C1437 (2)](Yin_C_A1437_v1.md#group-extensions) the group \(G\) has \(\mathrm{DC}_k(G)\).
By [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), all matrices over the respective regular closures have finite logarithms of both signs on the positive spectrum.

Put \(B=R_K*\mathbb Z\subseteq R_G\) with the indicated lift.
For \(T\) over \(kG\) with \(n\) columns, there exists an idempotent \(Q\in M_n(B)\) with the same affiliated kernel.
Indeed by [C1436 (3)](Yin_C_A1436_v1.md#statement), in each central orbit summand the inclusion \(B\subseteq R_G\) identifies with full matrix rings of the same size over a skew Laurent ring and a division ring containing it.
The stabilizer of each orbit representative is of finite index in \(\mathbb Z\) and is infinite cyclic.
The coefficient ring in its minimal corner is a division ring.
Choosing a homogeneous unit over a generator absorbs the twisting factors into its powers.

For clarity, over such a skew Laurent ring row and column additions, swaps and unit multiplications diagonalize a rectangular matrix.
For a nonzero polynomial use the span of its exponents as size.
If a dividend has at least the size of the divisor, match its highest term by a left or right monomial multiple of the divisor and subtract.
The lowest exponent does not decrease and the highest decreases.
The coefficient equation is solvable on either side because the coefficients form a division ring and the twist acts by an automorphism.
This gives division with remainder of smaller size on either side.
Choose a nonzero pivot and divide to clear its column and row.
Whenever a nonzero remainder occurs, restart with the smaller pivot.
After finitely many restarts the column and row clear, and induction gives a diagonal form.

In that form take the input projection selecting the nonzero diagonal entries and conjugate it back by the column change.
The diagonal entries are units in the larger division ring, so the resulting idempotent has the same kernel as the matrix over that division ring.
More explicitly, on each summand \(TQ=T\) and \(Q=VT\) for some \(V\) over the larger matrix ring, by dividing those diagonal entries there.
These identities assemble over \(R_G\) and give the required equality of kernels also over \(U_G\).

### Endpoints of intervals

Apply [C1479](Yin_C_A1479_v1.md#statement) to this \(Q\).
Its coefficients are in \(R_K\), so the logarithmic hypotheses hold.
Take \(w\ge1\) bounding the absolute displacements in \(Q\).
For an interval of length at least \(2w\), the nonzero part of the boundary matrix \((1-E)QE\), with \(E\) selecting the interval, separates into two blocks at the endpoints.
Up to conjugation, each is fixed and has finite \(L_-\) over \(R_K\).

More generally assume every interval component of \(P\) has length at least \(2w\).
Group the outside rows by component of the complement.
Each component sees only the adjacent \(w\) sites at the corresponding ends of its neighboring intervals, and distinct components use disjoint columns.
For a gap of length at most \(2w\) there are only finitely many shapes up to translation.
A longer gap gives the two separate end blocks, and an unbounded gap gives one.
The sum of their negative logarithms is therefore at most a fixed constant times the number of interval components plus one fixed constant.
When the minimum length tends to infinity this is \(o(|P|)\), and \(P\) is Følner.
This proves the first set of assertions by the boundary criterion.

### Testing all finite sets

Assume (2) for every group-ring matrix and take \(Q\) as above.
For any finite nonempty \(P\) put \(B_P=(1-E)QE\).
We first prove
\[
                         L_-(B_P)\le C |P|                          \tag{3}
\]
with \(C\) independent of \(P\).
The entries of \(Q\) are allowed to have unbounded coefficients in the regular closure, so (2) cannot yet be applied to this matrix.

Write \(Q=\sum_s z^s b_s\), with coefficients on the right, \(b_s\in M_n(R_K)\).
Use the [finite graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) over \(kK\) for the graph \(x\mapsto (b_s x)_s\).
Thus the kernel of a matrix \(D\) on variables \(x,(y_s)_s,h\), where \(h\) denotes auxiliaries, projects over the affiliated ring exactly onto \(y_s=b_s x\).
Form one matrix \(W\) over \(kG\) with an additional \(n\)-component variable \(u\) and outputs
\[
                    D(x,(y_s)_s,h),\qquad \sum_s z^s y_s+u .
\]
On inputs at \(P\), the equations \(D=0\) impose precisely the conjugated graph at each site.
Consequently the second output equals \(Qx+u\).
The variable \(u\) is arbitrary on \(P\) and zero off \(P\).

Each output \((0,y)\) with \(y=B_P x\) supported outside \(P\) is thus attained, by taking \(u=-EQx\).
Every preimage of this output has first coordinate solving \(B_P x=y\).
It follows that \(B_P^\dagger\) is the corresponding restriction of \(W_P^\dagger\) to these outputs, followed by selection of \(x\) and projection off the kernel of \(B_P\), extended by zero off its output support.
These identities hold on affiliated columns, where the range module is the module of the range projection.
All outside factors are contractions, so
\[
                L_-(B_P)\le L_-(W_P)
                      \le C_W |P|+ L_+(W_P)
\]
by the product tail inequality and (2).
The last term is \(O(|P|)\) by the fixed column count per site and the bound \(\|W_P\|\le\|W\|\).
This proves (3).

Now retain only
\[
                P'=\{i\in P:\ \operatorname{dist}(i,\mathbb Z\setminus P)
                                                   \le 2w\}.
\]
The block \(B_P\), up to padding, is a direct summand of \(B_{P'}\).
Indeed only the columns of depth at most \(w\) can reach the old exterior.
None of these columns reaches the newly deleted sites of depth greater than \(2w\).
Thus \(L_-(B_P)\le C|P'|\).
On every Følner sequence \(|P'|=o(|P|)\) by invariance under the finitely many shifts of size at most \(2w\).
This gives (1) by C1479.

### Diluting a bad set

The converse uses only finite propagation and the invariance under translation of a whole section.
Suppose the left side in (2) divided by \(|P|\) is unbounded below for some fixed \(T\).
For \(j\ge2\) take such a set \(F_j\) with ratio at most \(-j^3\).
Take \(l_j\) disjoint translated copies and an interval \(I_j\) of length \(j l_j |F_j|\).
Require \(I_j\) to contain \([-j,j]\) and the preceding entire selection, by first increasing \(l_j\) as necessary.
Translate the copies sufficiently far apart and from \(I_j\) that no two components of this assembly share any output site.
The union is increasing and exhaustive.
It is Følner since the copies occupy a fraction \(1/(j+1)\) of the total length.
Its section splits as a direct sum, and the interval part contributes at most \(O(|I_j|)\) by the norm and column count.
The normalized logarithmic integrals thus tend to \(-\infty\), which contradicts (1).

In a direct product write \(T=T(z)\) with the central letter \(z\).
If \(T\) violates (2), put
\[
                         U=[T(z^2),\ z I].
\]
Then \(UU^*\ge I\), and on the doubled set \(\{2i:i\in P\}\) the two blocks have disjoint output parities.
The first gives the original \(T_P\) up to zero padding, the second is an isometry, and their inputs are separate.
So \(U\) violates (2) as well and the dilution argument applies to \(U\).

Clearing rational denominators in a fixed matrix changes the logarithmic integral by the rank times a constant.
The section ranks divided by \(|P|\) converge to the global rank on Følner sequences by C1477 and are bounded for all \(P\).
Clearing denominators by a positive integer also preserves the condition \(TT^*\ge I\).

### The torsion-free assertions

The interval test on the direct products implies individual determinant class on every allowed \(K\) by the first construction, without assuming any denominator.
Conversely, if individual determinant class holds throughout the torsion-free class, [C1108](Yin_C_A1108_v1.md#statement) forces integral complex ranks throughout that class.
For the finitely presented version use [C1396](Yin_C_A1396_v1.md#statement) with trivial central subgroup, giving A0004 under the corresponding individual hypothesis.
Thus in either case the necessary denominator for \(k=\mathbb Q\) is one, and the first assertion gives (1) on intervals.
Passing to finitely generated support subgroups preserves the regular trace distributions for the unrestricted torsion-free individual assertion.
This proves the equivalences without deciding the torsion-free questions.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:05 |
| status | open |
| reason | The interval criterion, arbitrary-set criterion and implications for the individual assertion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An interval equivalence for cyclic quotients at a finite rank denominator, an all-sets linear bound equivalent to convergence on arbitrary Følner sequences, and torsion-free specializations. |
| argument | [Argument](#argument) | Diagonalization over the skew Laurent corners, separation of the two ends of long components, a graph encoding on the thin boundary and dilution of a bad finite set. |
| dependency | [C1479](Yin_C_A1479_v1.md#decision-reviewed-boundary-test) | The boundary criterion, inverse and product tail estimates, and whole column sections. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The decomposition of the crossed product and the regular closure on each orbit of central blocks. |
| dependency | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Passage of determinant class through a locally indicable quotient. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic integrals for the regular closure and graph equations over the group ring. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Convergence of ranks on Følner sections. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Individual determinant class on all torsion-free groups implies integral complex ranks there. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | The corresponding implication on finitely presented torsion-free groups. |

### Decision reviewed-cyclic-sections

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:11 |
| status | proved |
| reason | I accept both equivalences and the applications. The last implication uses the existing rank-to-divergence results. I add the classical diagonalization attribution verified in R1437. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An interval equivalence for cyclic quotients at a finite rank denominator, an all-sets linear bound equivalent to convergence on arbitrary Følner sequences, and torsion-free specializations. |
| argument | [Argument](#argument) | Diagonalization over the skew Laurent corners, separation of the two ends of long components, a graph encoding on the thin boundary and dilution of a bad finite set. |
| dependency | [C1479](Yin_C_A1479_v1.md#decision-reviewed-boundary-test) | The boundary criterion, inverse and product tail estimates, and whole column sections. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The decomposition of the crossed product and the regular closure on each orbit of central blocks. |
| dependency | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Passage of determinant class through a locally indicable quotient. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic integrals for the regular closure and graph equations over the group ring. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Convergence of ranks on Følner sections. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Individual determinant class on all torsion-free groups implies integral complex ranks there. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | The corresponding implication on finitely presented torsion-free groups. |
| support | [Levandovskyy and Schindelar, §4.1 and Theorem 4.1](../literature/pdf/LS11b--arxiv-v1.pdf#page=18) | Classical diagonal equivalence over a left and right Euclidean domain, attributed there to Cohn and Jacobson. The [pivot argument](#a-polynomial-idempotent-for-each-kernel) proves the needed version without divisibility conditions. |
| review | [R1437](../audits/reviews/Yin_R_A1437_v1.md#finding) | Independent inspection of the full statement and proof, both classes of sets and the conditional rank implications. |
