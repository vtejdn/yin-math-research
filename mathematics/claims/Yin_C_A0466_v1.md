---
author: Yin
---
# Finite determinant tests, sofic quotients and the complexity of a counterexample

The main agent developed these reductions for Yin on 13 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v1.md#contract) along [S19](../strategies/Yin_S_A0019.md#route).
The polynomial construction is a direct alternative to the [approximation used for invariant random subgroups](../audits/literature/Man25/Yin_U001.md#finite-word-tests).

## Statement

Let \(F_d\) be free of finite rank \(d\ge1\).
Encode \(G=F_d/N\) by the bits \(\mathbf 1_N(w)\) in a computable enumeration of freely reduced words.
Write \(D(G)\) for Lück's bound of one on every integral matrix with zero singular values omitted, as in the [contract](../tasks/Yin_T_A0007_v1.md#original-question).
For a set of relators \(R\subset F_d\) let
\[
   \mathcal R_{\mathcal C}(R)
    =\bigcap\{N\triangleleft F_d:R\subset N,\ F_d/N\in\mathcal C\},
\]
where \(R\subset N\) allows equality and \(\mathcal C\) is either the class of groups satisfying \(D\) or the class of sofic groups.

1. The locus of marked groups satisfying \(D\) is effectively closed, uniformly in \(d\).
   For computably enumerable \(R\), membership of a word in \(\mathcal R_D(R)\) is computably enumerable uniformly in the presentation.
2. The following three conditions are equivalent.
   * \(D(G)\) implies soficity for every discrete group.
   * \(\mathcal R_D(R)=\mathcal R_{\rm sof}(R)\) for every finite \(R\) in every finite rank.
   * There is a total computable \(b(d,n)\), \(n\ge1\), such that for every marked group satisfying \(D\) there is a homomorphism \(\sigma:F_d\to S_k\) with \(1\le k\le b(d,n)\) and
     \[
          \left|k^{-1}|\operatorname{Fix}\sigma(w)|-\mathbf 1_N(w)\right|
              <1/n \qquad(|w|\le n).                                \tag{1}
     \]
     Under the first condition there is also a computable bound on how many determinant tests and normal-subgroup axioms suffice to force such a model.
3. If the implication fails, a counterexample exists with a low word problem, meaning that its Turing jump is computable in the ordinary halting set \(0'\).
   There is also a counterexample of every prescribed word problem degree at least \(0'\).
   These assertions on degrees hold within the torsion-free class as well if a torsion-free counterexample exists.

In particular, non-enumerability of the sofic radical on finite presentations would disprove the implication.
An independent sufficient condition for disproof is absence of any recursive uniform size bound in (1) even just for marked finite groups.
Here (1) asks for approximate permutation traces, without requiring the finite model to respect the exact relations of \(G\).

## Argument

### A rational logarithm approximation

Let \(f(0)=0\), \(f(t)=\log t\) for \(t>0\).
For an integral square word matrix \(A\) choose an integer \(M\ge1\) at least the square of the sum of the absolute values of its coefficients.
Then \(A^*A\) has spectrum in \([0,M]\) in every unitary representation.
Set \(H_0=0\), \(H_j=\sum_{i=1}^j 1/i\), \(s=1-1/M\).
For \(l\ge M\) let
\[
  u_l=\min\left(H_M,\ \sum_{i=1}^l\frac{s^i}{i}
                    +\frac{M s^{l+1}}{l+1}\right),\qquad
  p_l(t)=\frac{t}{M}\sum_{j=0}^l(u_l-H_j)(1-t/M)^j.                 \tag{2}
\]
The number \(H_M\) dominates \(\log M\) by integration.
The second bound on \(\log M=-\log(1-s)\) uses the geometric tail after replacing each denominator by \(l+1\).
On increasing \(l\) by one the bound decreases by \(M s^{l+2}/((l+1)(l+2))\).
Thus \(u_l\downarrow\log M\), and the coefficients in (2) are rational and computable.
On the interval \([0,M]\) the polynomials decrease pointwise because \(u_l\) decreases and the new term has coefficient \(u_{l+1}-H_{l+1}\le0\).
All vanish at zero.
For \(x=t/M>0\), multiplication of the geometric and logarithmic series yields
\[
           x\sum_{j=0}^\infty H_j(1-x)^j=-\log x .
\]
Consequently \(p_l(t)\downarrow f(t)\) on the entire interval, including its endpoint at zero.

All integral matrices on a quotient lift to integral word matrices.
Let \(\tau_N=\mathbf 1_N\) denote the pullback of its regular trace, extended by linearity.
By monotone convergence applied to \(p_M-p_l\), the determinant inequalities are exactly
\[
                  (\operatorname{Tr}\otimes\tau_N)(p_l(A^*A))\ge0
                           \qquad(A,\ l\ge M(A)).                      \tag{3}
\]
Indeed \(f(t^2)=2f(t)\) also at zero, and the matrix trace is unnormalized.
Each inequality uses only a computable finite list of bits, with exact rational arithmetic.
The bound \(M(A)\) is chosen separately for every matrix before its tests are run.
This avoids using a polynomial outside its guaranteed interval.

### Effective compactness and radicals

The axioms of a normal subgroup impose computably enumerable finite Boolean constraints, using both signs of the generators for conjugation.
Together with (3), they define the marked determinant locus as the complement of an enumerable union of finite cylinders.
Adding the bits \(r\in N\) for a computably enumerable list \(R\) and \(w\notin N\) preserves effective closedness.
Emptiness is semidecidable by looking for a finite inconsistent subset of the constraints.
Indeed every finite subset can be tested by enumerating the assignments on its finite support, and compactness of the product of two-point spaces supplies a finite inconsistency whenever there is no solution.
This proves the assertion about \(\mathcal R_D\).

The [Elek–Szabó theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) gives \(\mathcal R_D\subseteq\mathcal R_{\rm sof}\), with equality if the implication in question holds.
Conversely suppose equality holds for all finite presentations and let \(F_d/N\) satisfy \(D\).
Fix a word ball of radius \(n\) and take as \(R\) its words in \(N\).
For each remaining word \(w\) in the ball, \(w\notin\mathcal R_D(R)\) since \(N\) witnesses this.
Hence some sofic quotient killing \(R\) detects \(w\).
Take the diagonal image in the product of these finitely many quotients, or the trivial quotient if no words need detection.
This image is sofic.
Indeed, use the product action of finite permutation models on the Cartesian product of their sets.
The normalized fixed-point fractions multiply, so convergence on words gives the regular trace of the diagonal image.
This uses the [free presentation criterion](../audits/literature/BS15/Yin_U001.md#bs15-u001).
The image agrees with \(\mathbf1_N\) throughout the chosen ball, hence (1) holds for some finite \(k\).
Letting \(n\) tend to infinity proves soficity.
For arbitrary groups one uses the finitely generated subgroups, since the determinant tests restrict by trace preservation and each test of soficity uses only finitely many elements.

### A finite model size bound

For fixed \(d,n\), enumerate the finitely many binary assignments to the ball of radius \(n\).
For each assignment run two searches in parallel.
The first seeks a finite inconsistency of that assignment with the normal-subgroup axioms and (3).
The second enumerates tuples of permutations and tests (1) with that assignment.
If the implication holds, each assignment is eventually handled by at least one search.
Indeed if the first never succeeds, some marked group satisfying \(D\) realizes the assignment and is sofic.
Keep the first success for each assignment.
The maximum of the recorded model sizes, with a default of one, is a computable bound \(b(d,n)\).
The largest index of a constraint used in any recorded inconsistency, under a fixed computable ordering, gives the additional bound on the prefix of tests.
Thus even an arbitrary binary pattern on the larger finite support satisfying that prefix has the stated approximation on the ball.
Conversely, existence of the models in (1) at all radii already implies soficity by the same trace criterion.
The argument permits a search to find a model even for an inconsistent assignment and makes no decision about its extendibility in that case.

### Word problem degrees

Suppose a counterexample exists and restrict to some finitely generated counterexample.
For its marking there is an \(n\) for which (1) has no model of any size.
Fix that finite pattern.
The effectively closed class of \(D\)-markings extending it is nonempty and contains only counterexamples.
If working within torsion-free groups add all implications \(w^l\in N\Rightarrow w\in N\) for \(l\ge1\), which are again effective finite constraints.

For clarity, the following is the low basis argument of Jockusch and Soare, as stated in [Hir14, Theorem 3.10, p. 30](../literature/pdf/Hir14--author.pdf#page=30).
Starting with this class, at step \(e\) restrict it further by requiring that oracle machine \(e\) on input \(e\) never halts.
This is effectively closed since halting uses finitely many bits.
Use \(0'\) to decide emptiness of that restriction.
Keep the restriction if nonempty, and otherwise keep the preceding class.
All classes at finite stages have effective indices computable from \(0'\) and are nonempty.
By compactness a common member exists, and the choices determine its jump using \(0'\).
Its word problem is thus low, in particular computable in \(0'\).

To reach a prescribed degree \(Y\ge_T0'\), use the following two-generator torsion-free LEF group \(H_Y\), indexing \(Y\) by positive integers.
Let \(V=\bigoplus_{i\in\mathbb Z}\mathbb Z e_i\) and \(W=\bigoplus_{j>0,\ j\notin Y}\mathbb Z c_j\).
Use the bilinear map \(\beta:V\times V\to W\) with
\[
  \beta(e_i,e_h)=
  \begin{cases}
        c_{h-i}& h>i,\ h-i\notin Y,\\
        0&\text{otherwise}.
  \end{cases}
\]
On \(V\times W\) use the product \((v,z)(v',z')=(v+v',z+z'+\beta(v,v'))\).
Bilinearity gives associativity, and the central subgroup and the quotient are torsion-free.
Adjoin the infinite cyclic shift of the \(e_i\) fixing \(W\), which preserves \(\beta\).
The shift and \(e_0\) generate the semidirect product since \([e_0,e_j]=c_j\) for \(j\notin Y\), using \([a,b]=aba^{-1}b^{-1}\).
The commutator is trivial precisely for \(j\in Y\), and computation in the displayed coordinates is effective in \(Y\).
This proves the exact degree.

For local finite embeddings of any finite multiplication table, reduce the shift and the indices modulo a large integer \(b\).
For cyclic indices use \(c_j\) in the bilinear map only when the positive residue \(j\) of the difference lies below \(b/2\) and \(j\notin Y\).
Use zero otherwise and retain just these finitely many central generators.
Choose \(b\) so large that all shifts, indices, shifted indices, their differences and central labels occurring in the finite tests have absolute values below \(b/2\).
On those tests the rule then agrees with the original one, including negative differences.
Reduce all coefficients modulo a large integer preserving every tested nonzero difference.
The same multiplication law now gives a finite group with a cyclic shift of order dividing \(b\) on its base, and the finite table embeds.
Thus \(H_Y\) is a marked limit of finite groups.

If \(G\) satisfies \(D\), so does \(G\times F\) for every finite group \(F\).
Use the regular matrices of \(F\) to obtain integral matrices over \(G\), with matrix trace multiplied by \(|F|\) on every spectral measure.
Taking marked limits preserves \(D\) by (3), so \(D(G\times H_Y)\) follows.
The product of the low counterexample with \(H_Y\) is still nonsofic since it contains the first factor, and its word problem has exactly the degree of \(Y\).
The construction also preserves torsion-freeness.

## Current assessment

[Selected decision](#decision-reviewed-finite-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:14 |
| status | open |
| reason | The explicit polynomial hierarchy, radical criterion and degree transfer await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective closedness, comparison on finite presentations, uniform model bounds and word problem degrees. |
| argument | [Argument](#argument) | Harmonic-number polynomials, finite certificates, diagonal products, low basis and finite local models. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Sofic groups satisfy the ordinary integral bound with zero singular values omitted. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Pointwise approximation of regular traces along a free presentation. |
| support | [Man25](../audits/literature/Man25/Yin_U001.md#finite-word-tests) | The polynomial approach to determinant conditions, with a separate explicit formula here. |
| support | [Hir14](../literature/pdf/Hir14--author.pdf#page=30) | Theorem 3.10 for attribution of the low basis argument reproduced here. |

### Decision reviewed-finite-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:43 |
| status | proved |
| reason | The explicit rational majorants yield the effective compactness argument, both equivalences and the conditional assertions on degrees. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective closedness, comparison on finite presentations, uniform model bounds and word problem degrees. |
| argument | [Argument](#argument) | Harmonic-number polynomials, finite certificates, diagonal products, low basis and finite local models. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Sofic groups satisfy the ordinary integral bound with zero singular values omitted. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Pointwise approximation of regular traces along a free presentation. |
| support | [Man25](../audits/literature/Man25/Yin_U001.md#finite-word-tests) | The polynomial approach to determinant conditions, with a separate explicit formula here. |
| support | [Hir14](../literature/pdf/Hir14--author.pdf#page=30) | Theorem 3.10 for attribution of the low basis argument reproduced here. |
| review | [Independent finding R410](../audits/reviews/Yin_R_A0410_v1.md#finding) | Full proof including both disproof criteria, the low basis argument and the torsion-free restriction. |
