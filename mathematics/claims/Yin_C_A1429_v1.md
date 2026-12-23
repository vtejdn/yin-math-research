---
author: Yin
---
# Rank approximation through kernel matrices of corank one

For the three quotient tests the possible upward error in rank reduces to finitely many singular matrices over the kernel and errors on full squares over the group.
Each singular matrix can be taken to have nullity one and an invertible submatrix of codimension one.
This distinguishes a coefficient identity that could fail from loss of invertibility in the rest of the calculation.

I developed this comparison on 23 December 2026 UTC for Yin under [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S3](../strategies/Yin_S_A0003.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1427](Yin_C_A1427_v1.md#statement) for the factorization at the limit and [C1422](Yin_C_A1422_v1.md#the-rate) for the moment estimate.

## Statement

Take \(G,N,Q,k,A\) as in [C1427](Yin_C_A1427_v1.md#three-support-conditions), including the assumption that \(D_k(N)\) is a division ring.
Fix a finite tuple in \(G\) in whose words \(A\) is given, keeping its scalar coefficients fixed.
Write \(r=\operatorname{rk}_G A\).
Evaluate the same words on any tuple of unitaries in a finite von Neumann algebra with a faithful normal tracial state, using the summed trace for matrices.
Use primes for this second evaluation, and put \(\nu(X')=\dim\ker X'\).
In particular one can take regular representations of arbitrary marked groups.

There are finite lists of square word matrices \(T_i,W_j\) over \(k\) and a constant \(C\) such that

* \(T_i\) uses only words evaluating in \(N\) on the original tuple.
  Its size is \(d_i+1\), its rank there is \(d_i\), and it has a \(d_i\)-square submatrix invertible in \(U_N\).
  The case \(d_i=0\) is allowed.
* Each \(W_j\) is invertible in \(U_G\) at the original tuple.
* At every second tuple,
\[
 \left|\operatorname{rk}(A')-r\right|
       \le C\left(\sum_i(\operatorname{rk}(T_i')-d_i)_+
                                      +\sum_j \nu(W_j')\right).          \tag{1}
\]
Here \(x_+=\max(0,x)\).
There is no order, quotient, rank integrality or relator requirement on the second tuple.
For \(k=\mathbb Q\) one may take all \(T_i,W_j\) integral.

If every finite matrix over \(kN\) has finite omitted-zero logarithm, the \(W_j\) and the displayed full submatrices of the \(T_i\) have finite ordinary logarithm.
In this case when word traces agree through length \(R\), (1) gives
\[
  \left|\operatorname{rk}(A')-r\right|
      \le C\sum_i(\operatorname{rk}(T_i')-d_i)_+ + o(1/\log R)           \tag{2}
\]
uniformly for the fixed input.
Even without that logarithmic hypothesis, convergence of word traces and vanishing of the positive rank excesses on the \(T_i\) give convergence on \(A\).

If \(N\) is amenable, the \(T_i\) in (1) can all be taken to be scalar relator errors \(w-1\) vanishing on the original tuple.
Thus under the logarithmic hypothesis the rate \(o(1/\log R)\) then holds with no further error for agreement through length \(R\).

## Argument

### Errors on a single scalar expression

Use formal expressions on the marked words with field coefficients and scalar inversions at actual units in \(U_G\).
At the second tuple evaluate every inverse as a Moore–Penrose inverse, writing \(e'\) for the resulting scalar.
Adjoints can be moved to the leaves since the Moore–Penrose inverse of an adjoint is the adjoint of the inverse.
Use rank subadditivity, the product bounds and invariance under invertibles in the affiliated algebra as in [C1422](Yin_C_A1422_v1.md#rank-error-from-the-scalar-inverse-rules).

We record a square linear system for applying \(e\) to \(x\) on the right module of affiliated columns.
Use \(d\) auxiliary coordinates \(y\), \(d\) equations and one output, with word matrices over \(k\)
\[
                     D y+b x=0,\qquad c y+a x,\qquad
                     T=\begin{pmatrix}D&b\\ c&a\end{pmatrix}.           \tag{3}
\]
Leaves use no auxiliary coordinates.
For addition take separate systems and add the outputs.
For a product insert the output of the right factor as the input of the left, keeping their auxiliary variables separate.
For \(f^{-1}\) use an extra variable \(v\), feed it into the system for \(f\), and set its output equal to \(x\) by an extra equation.
Use \(v\) as the new output.
The new \(D\) in this last step is precisely the previous \(T\) for \(f\).
Consequently \(D\) is invertible at the original tuple by induction, using triangular block forms for sums and products and Schur complementation for an inverse.
The Schur complement of \(D\) in \(T\) is \(e\).
Thus if \(e=0\) the rank of \(T\) is \(d\), while for \(e\) a unit the matrix \(T\) is invertible.
If all the operands and their inverses used for inversion belong to the logarithmic ring, then \(D^{-1}\) has logarithmic entries by the same construction.
When \(e,e^{-1}\) also belong to this ring so does \(T^{-1}\).
These full squares have finite ordinary logarithm by the [logarithmic unit criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).

At the new tuple fill the variables by the successive forward evaluations of these systems, taking \(v=(f')^\dagger x\) at an inverse step with current input \(x\).
For a product feed the actual evaluated output into the next system, so every final output is exactly \(e'x\).
This gives a column \(y=Lx\).
The stack of equation errors \(E=D'L+b'\) satisfies
\[
                        \operatorname{rk} E
                           \le\sum_f \nu(f')=:\Delta_e,                 \tag{4}
\]
summing over the operands at every inverse occurrence inside \(e\).
Indeed the new equation at such a step has error \((f'(f')^\dagger-1)\) times its input, of rank at most \(\nu(f')\) by polar decomposition.
Other equations contribute only their own errors evaluated at the indicated inputs.
Right multiplication of \(T'\) by the invertible block matrix with first column \(\binom L1\) and remaining columns \(\binom{I_d}0\) gives
\[
                         \begin{pmatrix}E&D'\\e'&c'\end{pmatrix}.
\]
After deleting \(E\) at rank cost at most \(\Delta_e\), its rank lies between \(\operatorname{rk}D'+\operatorname{rk}e'\) and \(d+\operatorname{rk}e'\), by the triangular rank bound and the column bound.
In particular
\[
 \begin{split}
 e\text{ a unit}\quad&\Longrightarrow\quad
                     \nu(e')\le\nu(T')+\Delta_e,\\
 e=0\quad&\Longrightarrow\quad
                     \operatorname{rk}e'\le
                    (\operatorname{rk}T'-d)_++\nu(D')+\Delta_e .        \tag{5}
 \end{split}
\]
Every summand in (4) has a proper subexpression as its argument and that subexpression is a unit at the original tuple.
Iteration therefore bounds (4) by nullities of finitely many full squares at the limit, counted with multiplicity.
When \(e=0\) uses only kernel words, both matrices in its second line of (5) use only those words.

### The finite proof at the limit

Use the [factorization from C1427](Yin_C_A1427_v1.md#elimination) at inner size \(r\).
Work in the group generated by the tuple as in that proof.
It gives \(A=X Y\) by arithmetic with coefficients from the division closure of the kernel and two-sided scalar inverse rules for nonzero crossed-product polynomials.
Represent coefficients by expressions using only inverses of actual units, replacing any inversions totalized at zero by the constant zero.
Use the same representation every time a named expression occurs.
For clarity we describe precisely what must hold after choosing lifts of words.

* Every polynomial relation used becomes a finite list of coefficient relations over the kernel.
  In a finite sum of homogeneous products, group terms with the same quotient label and choose one word \(v\) with that label.
  A term \(a u\) with word \(u\) is \((a u v^{-1})v\).
  The word \(u v^{-1}\) evaluates in \(N\) at the original tuple.
  Moving coefficients past a word conjugates all of their group inputs and preserves kernel membership there.
  These rewritings themselves hold identically on every unitary tuple, including under Moore–Penrose inversion.
  What remains to be tested is vanishing of the collected coefficient differences.
  They are scalar expressions \(e=0\) in the kernel words, hence their errors are covered by the second line of (5).
* Each actual inverse equation for a scalar \(f\) has error of rank \(\nu(f')\) in either order by polar decomposition.
  For a kernel operand or a nonzero crossed-product polynomial, the first line of (5) covers it since it is an affiliated unit at the original tuple by [C1426](Yin_C_A1426_v1.md#affiliated-evaluation).
  For the upper rank factorization there is no need to invert any of the final border pivots.
  A relation obtained by taking adjoints has the same rank error.

The remaining steps are ring derivations.
Rank errors add under addition and under multiplication of two approximate identities, by writing \(a b-c d=(a-c)b+c(b-d)\) and using the product bounds.
The same reasoning applies to matrices or by summing the errors in their entries.
Thus \(\operatorname{rk}(A'-X'Y')\) is bounded by the right side of (1) with some constant accounting for repeated uses, and \(\operatorname{rk}(X'Y')\le r\).
In the other direction include in the \(W_j\) the selected submatrix \(M\) of \(A\) from C1427 when \(r>0\).
Then \(r-\operatorname{rk}(A')\le\nu(M')\).
This proves (1), with empty full squares omitted.
Clearing numerical denominators separately in each matrix proves the integral option.

If all \(kN\)-matrices have finite omitted-zero logarithm, the kernel coefficients and inverses at the limit belong to \(\mathscr L_N\) by [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
Every crossed-product polynomial inverted above is then a logarithmic unit by C1426.
Thus the full squares in (5) have finite ordinary logarithm by (3), and \(M\) has the same property by C1427.

### Amenability and approximation

If \(N\) is amenable, its group algebra over \(k\) is a domain under the division assumption.
The [Ore argument](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) makes the kernel division closure the right fraction division ring.
Indeed the fractions embed by actual inversion and form a division ring containing the group algebra.
This works too after restriction to the subgroup generated by the tuple, since the kernel subgroup remains amenable by [the coset argument of C1422](Yin_C_A1422_v1.md#elimination-and-finite-proofs-of-identities).
Thus each needed coefficient identity can be proved by the [finite fraction calculations](Yin_C_A1426_v1.md#right-actions-and-retractions) with common multiples, inverses of nonzero kernel polynomials, and ordinary kernel group-ring identities.
The latter follow from collecting equal words through relators \(w=1\) at the original tuple.
Their errors are bounded by sums of the ranks of \(w'-1\), so no other \(T_i\) are required.
Trace one forces a unitary to be the identity by faithfulness, so under exact moment agreement all the listed relators hold for sufficiently large \(R\).

Finally apply [the moment estimate of C1422](Yin_C_A1422_v1.md#the-rate) to the finitely many \(W_j\).
Under trace convergence their kernel dimensions tend to zero since the limit has no kernel.
With finite ordinary logarithm and agreement through length \(R\) they are uniformly \(o(1/\log R)\), proving (2).
All assertions concern the fixed coefficients and matrices at the limit.

## Current assessment

[Selected decision](#decision-reviewed-corank-one)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:17 |
| status | open |
| reason | The defect estimate and its specialization to arbitrary tracial approximants await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite rank-error estimate by kernel matrices of corank one and full squares, moment rate and reduction to relators for amenable kernels. |
| argument | [Argument](#argument) | Systems for scalar expressions and their errors, finite kernel relations in the rank factorization, the Ore case and the moment estimate. |
| dependency | [C1427](Yin_C_A1427_v1.md#decision-reviewed-quotient-matrices) | Rank factorization, selection of an invertible submatrix and logarithm at the limit. |
| dependency | [C1426](Yin_C_A1426_v1.md#decision-reviewed-division-coefficients) | Crossed-product polynomial units, finite identities and logarithmic membership. |
| dependency | [C1422](Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Rank error propagation, amenable subgroups and moment estimates. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic membership of the regular closure. |
| dependency | [Lin06, U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable Ore domains. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithms and inversion for full square matrices. |

### Decision reviewed-corank-one

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:20 |
| status | proved |
| reason | I accept the proof after R1385. Linear systems for scalar expressions separate the actual zero relations on the kernel from losses on invertible squares. The rate needs finite ordinary logarithm on the latter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite rank-error estimate by kernel matrices of corank one and full squares, moment rate and reduction to relators for amenable kernels. |
| argument | [Argument](#argument) | Systems for scalar expressions and their errors, finite kernel relations in the rank factorization, the Ore case and the moment estimate. |
| dependency | [C1427](Yin_C_A1427_v1.md#decision-reviewed-quotient-matrices) | Rank factorization, selection of an invertible submatrix and logarithm at the limit. |
| dependency | [C1426](Yin_C_A1426_v1.md#decision-reviewed-division-coefficients) | Crossed-product polynomial units, finite identities and logarithmic membership. |
| dependency | [C1422](Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Rank error propagation, amenable subgroups and moment estimates. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic membership of the regular closure. |
| dependency | [Lin06, U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable Ore domains. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithms and inversion for full square matrices. |
| review | [R1385](../audits/reviews/Yin_R_A1385_v1.md#finding) | Independent inspection of both rank estimates, the corank-one reduction, amenable case, tracial specialization and all cited interfaces. |
