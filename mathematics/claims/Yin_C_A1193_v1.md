---
author: Yin
---
# Integrated distance to the integers for affine pencils

How much of a logarithmic determinant can be seen if we only record distance to the nearest integer along each ray of the quadratic spectrum?
For families admitting independent tensor factors, the resulting uniform bound on affine pencils is equivalent to bounded logarithmic dispersion for **all** scalar regular expressions.
If this bound holds and determinants are still unbounded below, all matrix ranks must be integral and there must be a loss of rank in a limit.
Neither integrality nor continuity is a hypothesis.

I developed this test for Yin on 22 December 2026 UTC using [the spectrum in A0009](Yin_C_A1078_v1.md#what-the-points-are) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Independent factors serve two purposes.
Taking tensor powers detects a nonintegral rank.
A small scalar from a second tuple allows one to read a rational expression on the first tuple from a polynomial matrix, with bounded error even for very poorly conditioned denominators.

## Statement

### Testing a ray

Use finite tuples of contractions in finite von Neumann algebras with faithful normal tracial states, with a field \(k\subseteq\mathbb C\) closed under conjugation.
Test each fixed tuple length separately.
Suppose the family is closed in law under taking two independent tensor factors, meaning that with \(X,Y\) it contains a tuple with the joint law of \((X\otimes 1,1\otimes Y)\) in the von Neumann tensor product with product trace.

For an \(m\)-by-\(n\) matrix \(M\), use the summed trace \(\mathrm t\), the rank \(r_M\) and [the quadratic observation](Yin_C_A1078_v1.md#what-the-points-are)
\[
      f_M(t)=\tfrac12 F(e^t M\mid\varnothing)
         =\mathrm t\frac{e^{2t}M^*M}{I+e^{2t}M^*M},\qquad
                    r_M=f_M(+\infty).
\]
Put \(\|a\|_{\mathbb R/\mathbb Z}=\operatorname{dist}(a,\mathbb Z)\) for real \(a\).
Consider the following test.
\[
 \boxed{\quad\sup\int_0^\infty
                  \|r_M-f_M(t)\|_{\mathbb R/\mathbb Z}\,dt<\infty
               \quad\text{for each fixed affine pencil } M.\quad}   \tag{1}
\]
The supremum is over evaluations in the family.
Coefficients lie in \(k\), and adjoints of the tuple are allowed.
The following are equivalent.

1. Test (1) holds.
2. For every fixed polynomial matrix,
   \[
        \sup\int_0^\infty
             \|b_M(e^{-t})\|_{\mathbb R/\mathbb Z}\,dt<\infty,
          \qquad b_M(s)=\mathrm t\mathbf1_{(0,s]}(|M|).              \tag{2}
   \]
3. Every scalar regular expression has integrable logarithm of its absolute value with zero omitted, with uniformly bounded mean absolute deviation as in [C1191 (1)](Yin_C_A1191_v1.md#scalar-hypothesis).
4. Every regular matrix has uniformly bounded \(w\) in [C1192 (1)](Yin_C_A1192_v1.md#statement), the absolute integral error of approximating the decreasing logarithms by one constant per unit interval of trace.

In (1) one can equivalently use selfadjoint pencils of the form
\(\left(\begin{smallmatrix}0&M\\M^*&0\end{smallmatrix}\right)\), **halving** both their rank and their \(f\) before taking distance.
For \(k=\mathbb Q\) one may restrict the pencil coefficients to integers.
The restriction to contractions can be replaced by a common finite bound at each tuple length.

### When the bound controls determinants

For polynomial matrices let
\[
           L_-(M)=\int_0^\infty b_M(e^{-t})\,dt .
\]
Then \(\sup L_-(M)<\infty\) for each fixed polynomial matrix if and only if (1) holds and ranks of polynomial matrices converge along every sequence of fixed length with convergent joint moments, to the ranks in the limiting tracial law.
The limit need not belong to the family.

If (1) holds but these determinant bounds fail, **all** polynomial ranks over \(k\) in the family and in all its limits are integral.
In fact there is one fixed scalar regular expression \(a\) and a sequence of evaluations on which it is invertible in the affiliated algebra and its log center tends to \(-\infty\).
It can be taken to be a Schur complement of one polynomial block with uniformly bounded positive logarithmic moment of the inverse on that sequence.
The loss of rank on any sequence is described along ultrafilters by [C1191](Yin_C_A1191_v1.md#two-alternatives).
The pivot values of [C1192](Yin_C_A1192_v1.md#statement) are independent of the diagonalization by invertible multipliers over the valuation ring.

These assertions apply to the regular unitaries of all marked torsion-free groups, since a direct product of two such groups is torsion-free.
Taking \(k=\mathbb Q\) gives the uniform lower bound question of A0006, because fixed integral templates have uniformly bounded positive logarithmic moment.
If the ranks are integral one can omit \(r_M\) from (1).
The implication from (1) to rank continuity for torsion-free groups is not asserted.
For general tuples it fails even for all finite tuples of scalar contractions on the one-dimensional space, where \(w\) is always zero but a nonzero scalar can tend to zero.

## Argument

### Distance to integer tails

Use the logarithm equal to zero on the kernel.
If \(A(t)\) is the upper tail of its law with total mass \(n\), then
\[
                        w(M)=\int_{\mathbb R}
                             \|A(t)\|_{\mathbb R/\mathbb Z}\,dt .    \tag{3}
\]
Indeed [the area identity](Yin_C_A1192_v1.md#area-between-tails) shows that the cost for any decreasing list of \(n\) constants is the integral distance of \(A\) from its integer tail.
Rounding \(A\) to the nearest integer, using the smaller one at a tie, gives a decreasing right continuous integer tail from \(n\) to zero.
It is the tail of such a list and is pointwise optimal.
In particular adjoining identity blocks changes no cost.
At \(t<0\) the upper tail is \(n-b_M(e^t)\).
For polynomial matrices the integral on \(t>0\) is uniformly bounded by the common norm bound at the fixed length, using the positive logarithmic moment.

The error in replacing \(b_M(e^{-t})\) by \(r_M-f_M(t)\), integrated in absolute value over \(t\ge0\), is at most \(n\log 2\).
A singular value \(s>0\) contributes the difference between \(\mathbf1_{\{t+\log s\le0\}}\) and \(1/(1+e^{2(t+\log s)})\).
The integral of its absolute value on the whole line is \(\log 2\).
A zero contributes nothing to either.
Distance to the integers is 1-Lipschitz.
This proves the equivalence on any one polynomial template of the three boundedness tests using \(w\), (1) and (2).
It also proves the selfadjoint version by doubling the positive singular values with multiplicity.
Clearing rational denominators by a fixed positive multiple changes the logarithm on the support by a constant and hence changes \(w\) by at most \(n\) times the absolute logarithm of that multiple.

We will use the following elementary estimates several times.
Write \(L_+(X)\) for the integral of the positive logarithm with zero contribution at the kernel.
For a fixed finite sum or product of matrices with bounded \(L_+\) these moments stay bounded.
For sums, cut each summand in a sum of length \(h\) at \(s/h\) and intersect the low spaces.
For two factors cut each at \(\sqrt s\), and on the low space of the right factor impose that its image belongs to the low space of the left one.
The sum of discarded masses bounds the upper tail at \(s\) by the dimension inequality.
Integration for \(s>1\) gives the assertions.
For block matrices one sums their separate entries or blocks placed in position, which preserves each positive moment.
A block shear and its inverse thus have bounded positive logarithmic moments when the off-diagonal block does.
By [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) such row and column operations cost bounded integral distance of the ordered logarithms, hence bounded change in \(w\).

To pass from affine to polynomial tests, replace a product term in an entry by a new row and column with diagonal pivot \(1\), putting the two factors, with a sign, in the new column and row.
The old block is the matrix without that term.
The Schur complement restores it.
For a monomial of length at least two take a letter and the remaining shorter monomial with its coefficient.
Each step reduces the total excess of monomial lengths over one, counting only positive excess.
The shear coefficients are fixed polynomials with uniformly bounded norms.
Iteration and (3) prove the equivalence of (1) and (2).
[C1192](Yin_C_A1192_v1.md#statement) gives equivalence of conditions 3 and 4, and 4 implies 2.

### Losing rank in whole units

Suppose (2) holds.
Fix a polynomial matrix and take a sequence of fixed length.
Pass to a subsequence with convergent joint moments by diagonal extraction on words and the common norm bounds.
The limiting law exists, for example by bounded tracial realization as in [C1077](Yin_C_A1077_v1.md#coordinates-on-the-generators) after a common rescaling.
The singular measures converge weakly by uniform polynomial approximation on a compact interval for the squared singular variable.

Choose decreasing medians on the unit intervals of the ordered logarithms.
They are bounded above.
After a further subsequence \(l\) of them tend to \(-\infty\), with the others bounded.
Then
\[
                \lim_j r_{M_j}-r_{M_\infty}=l .                    \tag{4}
\]
Indeed the total absolute error about the medians is bounded.
For any large \(T\), the logarithmic mass below \(-T\) on the bounded intervals is at most \(C/(T-C')\).
On each escaping interval that mass tends to one for fixed \(T\).
The kernel is placed at logarithm zero, so these estimates concern just the positive singular values below \(e^{-T}\).
Adding the mass above or at that threshold and using weak convergence at continuity thresholds gives (4) on letting \(T\) increase to infinity.
This argument gives bounded \(L_-\) on the subsequence if \(l=0\).
If \(L_-\rightarrow\infty\), necessarily \(l\ge1\).

Consequently rank continuity at all limits, in addition to (2), gives the uniform determinant bounds, by taking a sequence tending to infinity in any failing test.
Conversely a uniform bound on \(L_-\) gives (2) and the mass estimate \(b_M(e^{-T})\le L_-(M)/T\), which gives rank convergence by continuous cutoffs at zero.

If the uniform determinant bounds hold, the remaining implication to condition 3 follows from [C1191 (6)](Yin_C_A1191_v1.md#testing-scalar-expressions).
Each scalar is an entry of a polynomial relative inverse whose \(L_+\) is bounded by hypothesis.
An entry has no larger upper tails, by cutting to the low space of the matrix on the input coordinate and projecting the output.
Apply the same argument to the scalar relative inverse to bound both logarithmic moments.

Suppose now that some sequence has \(L_-\rightarrow\infty\).
Use (4) with \(l>0\).
If any polynomial matrix at any one tuple has rank \(b\), take the tensor product of \(M_j\) with \(h\) independent copies of this fixed matrix.
This is a fixed polynomial test on concatenated tuples for each \(h\ge1\).
The joint limit is the tensor product law with the same fixed factors, by moments.
Ranks multiply because the supports of the absolute values tensor.
Its rank loss is therefore \(l b^h\), which is an integer by (4) after further extraction.
Already \(h=1\) forces \(b\) rational.
A denominator greater than one in lowest terms is impossible for all powers.
Thus all polynomial ranks in the family are integral and by (4) the same holds in every limit.
The argument uses no assumed rank property of tensor products beyond the displayed multiplication on independent factors.

### Finding a small independent scalar

By [C1191 (7)](Yin_C_A1191_v1.md#testing-scalar-expressions), the integral ranks just obtained extend to every regular matrix.
In particular the actual regular scalar ring at each tuple and limit is a division ring, since every nonzero scalar has rank one and hence an affiliated inverse equal to its relative inverse.
Ordinary elimination computes each matrix rank over it.

Write \(r=r_{M_\infty}\) for the limit rank in (4) and take an \(r\)-by-\(r\) submatrix \(Q\) invertible at the limit, allowing the empty matrix.
It is invertible along the sequence after deleting finitely many indices by lower semicontinuity of rank and integrality.
Lower semicontinuity follows from weak convergence of the bounded singular laws.
The inverses \(Q_j^{-1}\) have bounded \(L_+\), since no rank is lost for \(Q\) and a subsequence with \(L_-\) tending to infinity would contradict (4).
As \(r_{M_j}>r\) eventually, a scalar entry of the Schur complement of \(Q\) is nonzero for infinitely many indices.
Fix such an entry on that subsequence, so that
\[
             B_j=\begin{pmatrix}Q_j&C_j\\ L_j&D_j\end{pmatrix},
               \qquad a_j=D_j-L_jQ_j^{-1}C_j
\]
give an invertible border of size \(r+1\) and its scalar complement.
Here \(B_j\) is a submatrix of \(M_j\) up to permutations.
Its limit rank is \(r\).
Apply (4) to \(B_j\), after further extraction.
There is just one escaping center \(c_j\rightarrow-\infty\).

The ordered logarithms for \(B_j\) have bounded integral distance from those of \(Q_j\oplus a_j\) by the two elimination shears, since \(Q_j^{-1}\) has bounded \(L_+\).
The first law is at bounded distance from \(r\) copies of the number zero and one copy of \(c_j\).
The logarithms of \(Q_j\) have bounded absolute integral.
Subtract their tails from the direct sum, using the area identity and the triangle inequality.
This gives
\[
                         \tau_j|\log|a_j|-c_j|\le C .               \tag{5}
\]
The word for \(a\) on this sequence uses the ordinary inverse of a fixed polynomial matrix.
We use its relative inverse for a regular expression defined everywhere.

### Suppressing the other entries of a border

Take a scalar regular expression \(x\) on any tuple \(Y\) of the family.
It suffices to handle evaluations with \(x\ne0\).
On those evaluations there is a **finite list** of polynomial block templates, depending only on the expression, such that one of them gives
\[
                          x=d-LH^{-1}C                               \tag{6}
\]
with \(H\) square invertible at \(Y\).
To see this, eliminate over the division ring, branching on scalar zero tests when choosing pivots.
For a relative inverse use a full rank factorization and the Gram formula in [C1191](Yin_C_A1191_v1.md#which-ranks-are-lost).
All steps have a bounded number of branches for fixed sizes and expression length.
The result on each branch is a scalar rational expression with all indicated inverses defined.
It has form (6) by introducing auxiliary unknowns for intermediate results on a given input.
Sums require the two independent systems, products use their successive systems, and an inverse interchanges input and output by adding the old output equation and treating the old input as an unknown.
The new square system then has unique solutions on arbitrary inputs since the operand is invertible.
Adjoints can be moved through the operations before this construction, reversing products.
This proves the finite list assertion.

Fix \(Y\) and a template as in (6).
Take independent tensor factors \(Y\) and the tuples for \(a_j\) just found, suppressing the tensor symbols when multiplying their entries.
Use
\[
                 W_j=\begin{pmatrix}
                           H&C a_j\\
                           a_j L&a_j^2d
                       \end{pmatrix}.                               \tag{7}
\]
There is a uniform bound for \(w(W_j)\) independent of \(Y\) and \(j\) on the chosen sequence.
Indeed every entry in (7) is made by sums and products of fixed polynomials and entries of \(Q_j^{-1}\).
As in (6), the whole matrix is the Schur complement of an auxiliary square block in a polynomial matrix, this time using **only** copies of \(Q_j\) and identity blocks on the diagonal of a block triangular system.
For each occurrence of \(Q_j^{-1}\) add the unknown solving \(Q_j z=v\) for the previously computed input \(v\).
Each polynomial application or addition uses a new output with identity coefficient.
Consequently the auxiliary inverse has bounded \(L_+\) by triangular substitution and the sum and product bounds.
The auxiliary block is uniformly bounded in norm, as are the polynomial borders.
Eliminating that block costs bounded integral distance and its logarithms have bounded absolute integral.
The resulting direct sum has bounded \(w\) by (2), (3) and the shear estimates.
Replacing the auxiliary logarithms by zeros costs bounded distance and deleting the zeros changes no \(w\), proving the claim about (7).

Eliminating \(H\) from (7) gives \(H\oplus a_j^2 x\).
The shear coefficients are \(a_jLH^{-1}\) and \(H^{-1}Ca_j\), up to signs.
Their positive logarithmic moments have a common bound in upper limit as \(j\rightarrow\infty\), **independent of the choice of \(Y\)**.
Indeed for either fixed matrix \(Z=LH^{-1}\) or \(H^{-1}C\), \(L_+(Z)<\infty\) by the individual bound for \(H^{-1}\).
This last bound follows from (2) at the one tuple, since each logarithm then has finite absolute integral by (3) and (1) of C1192.
By independence the positive logarithmic integral of \(a_j Z\) on its support is bounded by
\[
          \int_{s>0}(\log s+c_j)^+\,d\mu_{|Z|}(s)
                           +\operatorname{rk}(Z)\, C ,              \tag{8}
\]
using (5), where \(\mu_{|Z|}\) is the singular measure.
The first term tends to zero by integrability.
The second is bounded by a constant depending only on the template and (5).
Thus the upper limit of \(w(H\oplus a_j^2 x)\) has a common finite bound.

The scalar log law of \(a_j^2 x\) can be replaced at bounded cost by that of \(x\) translated by \(2c_j\).
Here one need not assume \(a_j\) normal.
Indeed \(e^{-c_j}a_j\) has bounded absolute logarithmic integral by (5), so two successive multiplications by this variable on the scalar block cost at most \(2C\) by C1192 (3).
The remaining law is exactly that of the positive scaling \(e^{2c_j}x\), and \(x\) has zero kernel.

For each fixed \(Y\), as \(j\rightarrow\infty\) the translated scalar law has mass one going to the left of the fixed law of \(H\).
In (3) restrict the logarithmic integration to \(t=2c_j+u,\ |u|\le R\).
The upper tail from \(H\) tends to its full width, an integer, at each such \(u\).
The other upper tail is that of \(\log|x|\) at \(u\).
Bounded convergence followed by \(R\rightarrow\infty\) gives the same uniform upper bound for \(w(x)\), by (3).
Only finitely many templates occurred, and \(w(0)=0\).
This gives condition 3 by the scalar mean versus median inequality.
It completes the equivalences.

### Independence of pivot choices

For completeness the multiset of nonzero diagonal pivot values in C1192 is the same for any diagonalization by invertible matrices over the valuation ring \(O\).
For a matrix \(M\) over the limiting division ring of width \(n\), and \(\gamma\) in its ordered value group, form the right submodule
\[
                \{z\in O^n:v((Mz)_i)>\gamma\text{ for every }i\}.
\]
Take its image in the residue space of dimension \(n\).
The codimension is unchanged by invertible left and right multipliers over \(O\), since they and their inverses preserve the strict inequalities on the target and act invertibly on the residue of the source.
For a diagonal matrix this codimension counts exactly the values at most \(\gamma\).
Indeed the corresponding input coordinates must have zero residue, and setting them to zero suffices with all other coordinates arbitrary.
These counts determine all finite values with multiplicity.
Thus the centers computed by the pivot algorithm agree up to bounded differences with those from any such diagonalization, without having to lift arbitrary invertible multipliers.

## Current assessment

[Selected decision](#decision-reviewed-ray-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:18 |
| status | open |
| reason | I submit the affine ray test for logarithmic dispersion, including the restriction to tensor-stable families, the integral rank obstruction to a loss of uniform bounds and invariance of the pivot values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four tests, determinant bounds, consequences of failure and pivot values. |
| argument | [Argument](#argument) | Rounding tails, independent powers, the two eliminations of the weighted border and the residue subspace calculation. |
| dependency | [C1192](Yin_C_A1192_v1.md#statement) | Area identity, integral change under multiplication, uniform matrix criterion and pivot algorithm. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Graphs, valuation and representation of ranks, Gram formula and loss along ultrafilters. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Tracial realization of the limiting contraction law. |
| dependency | [C1078](Yin_C_A1078_v1.md#what-the-points-are) | Normalization of the quadratic observation. |

### Decision reviewed-ray-test

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:25 |
| status | proved |
| reason | Rounding gives the distance integral. Independent powers force integral ranks in the case of loss, and the two eliminations of the weighted border recover arbitrary scalar dispersion. The residue subspace count identifies pivot values for all diagonalizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four tests, determinant bounds, consequences of failure and pivot values. |
| argument | [Argument](#argument) | Rounding tails, independent powers, the two eliminations of the weighted border and the residue subspace calculation. |
| dependency | [C1192](Yin_C_A1192_v1.md#statement) | Area identity, integral change under multiplication, uniform matrix criterion and pivot algorithm. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Graphs, valuation and representation of ranks, Gram formula and loss along ultrafilters. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Tracial realization of the limiting contraction law. |
| dependency | [C1078](Yin_C_A1078_v1.md#what-the-points-are) | Normalization of the quadratic observation. |
| review | [R1144](../audits/reviews/Yin_R_A1144_v1.md#finding) | The four tests, all consequences for rank and determinants and the direct inputs. The affine enlargement uses [Higman's trick](../audits/literature/Coh06/Yin_U002.md#coh06-u002). |
