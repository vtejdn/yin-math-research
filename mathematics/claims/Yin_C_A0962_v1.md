---
author: Yin
---

# Uniform tracial comparison without almost unitary identification for a torsion-free group

A uniform comparison of the affine slopes recovers the joint tracial behavior of projected systems of equations.
For [commuting normal tuples](Yin_C_A0961_v1.md#decision-reviewed-normal-classification) it also gives almost unitary identification up to vanishing relative rank.
The second conclusion can fail for exact unitary representations of one torsion-free group approaching its canonical trace, even with convergence of all fixed complex matrix ranks to the regular ranks.

## Statement

### Disjoint models of the regular trace

Let
\[
           V=\ker(\operatorname{SL}_3(\mathbb Z)\to
                                      \operatorname{SL}_3(\mathbb F_3))
\]
and fix a finite symmetric generating set \(F\) without the identity.
For primes \(p\ge5\) put \(m=p^2+p+1,\ n=(p-1)m/2\).
There are pairs of unitary representations \(U_p,W_p\) of \(V\) of dimension \(n\), factoring through reduction modulo \(p\), with the following properties.
Use \(\operatorname{tr}_n=\operatorname{Tr}/n\) and its summed extension over additional matrix indices.
Use this trace also for the Hilbert–Schmidt norm \(\|\cdot\|_2\), and use \(\|\cdot\|\) for the operator norm.

1. For each group element the two normalized traces converge to its canonical group trace.
   For every fixed rectangular matrix over \(\mathbb CV\), the two ordinary ranks divided by \(n\) converge to its group rank with the summed matrix trace.
2. With \(r(A)=n^{-1}\operatorname{Tr}(I+A^*A)^{-1}\), for all sufficiently large \(p\),
   \[
         \sup_{1\le k\le p^{1/8}}\ \sup_{L}
                |r(L(U_p))-r(L(W_p))|\le p^{-1/8} .                \tag{1}
   \]
   Here \(L\) ranges over all affine pencils of size \(k\) in the generators in \(F\) with arbitrary complex coefficients.
   In particular all comparisons of [C958](Yin_C_A0958_v1.md#a-uniform-test) hold between the two models for each fixed template, including the use of adjoints, relative inverses and ranks.
   The uniformity over coefficients compares the two finite models.
   Comparison to the canonical rank in part 1 is for each fixed matrix.
3. For a constant \(c>0\) with \(F\) fixed, for every \(p\) and \(S\in M_n(\mathbb C)\),
   \[
          \max_{g\in F}\|U_p(g)S-SW_p(g)\|_2\ge c\|S\|_2 .          \tag{2}
   \]
   For \(S\ne0\) the maximum relative rank of the same defects is at least
   \(c^2\|S\|_2^2/(4\|S\|^2)\).
   In particular no sequence of similarities with uniformly bounded condition numbers can satisfy the vanishing rank condition.
   These conclusions remain true after any common number of copies of each representation, using the new normalized trace.

## Argument

### Scalar multiplication on a finite vector space

The [level-three calculation in C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) gives torsion-freeness and Kazhdan's property (T) for \(V\).
The [finite-index argument there](Yin_C_A0121_v1.md#the-regular-rank-computation) gives finite generation.
The reduction of \(V\) modulo \(p\) is onto \(\operatorname{SL}_3(\mathbb F_p)\) because it contains the reductions of \(I+3aE_{ij}\) for all integers \(a\) and \(i\ne j\).
These give all elementary matrices over the field.
Row addition reduces an invertible matrix to a diagonal one, adding a row with a nonzero entry when a pivot is zero.
For nonzero \(t\), the product of upper, lower and upper transvections with respective coefficients \(t,-t^{-1},t\) in two coordinates has off-diagonal entries \(t,-t^{-1}\) and zero diagonal there.
Multiplication by the corresponding product with parameter \(-1\) gives \(\operatorname{diag}(t,t^{-1})\) there.
These diagonal pairs generate all determinant-one diagonal matrices.

Let \(V\) act by its permutation representation on
\(\ell^2(\mathbb F_p^3\setminus\{0\})\).
The commuting scalar multiplications by \(\mathbb F_p^\times\) split this space orthogonally into its \(p-1\) character spaces, each of dimension \(m\), since each projective line contributes a regular representation of the scalar group.
Each character space is invariant for \(V\).

There is no nonzero \(V\)-intertwiner between different character spaces.
Indeed extend such a map by zero to the full space.
A matrix commuting with this permutation representation has entries constant on orbits of ordered pairs of nonzero vectors.
There is one orbit of independent pairs, by extending each ordered pair to a basis of determinant one.
The other orbits are specified by \(y=t x\) for each nonzero \(t\), by transitivity on nonzero vectors.
Simultaneous scalar multiplication preserves each orbit.
Every commuting matrix therefore commutes with the scalar action and preserves its character spaces.

Each \(g\ne I\) in \(V\) is nonscalar over the integers and stays nonscalar modulo all but finitely many primes.
The fixed projective lines are among the lines of at most three eigenspaces of dimension at most two, at most \(3(p+1)\) lines.
On each character space \(g\) permutes the line summands of dimension one up to unit scalars.
Its normalized trace has modulus at most \(3(p+1)/m\) for these primes.
Consequently any split into two halves gives the asserted trace limit.

### Balancing all pencils

Partition the characters arbitrarily into \(q=(p-1)/2\) pairs.
For each pair choose one member independently with equal probabilities for \(U_p\) and the other for \(W_p\), taking the corresponding direct sums.
For each \(k\) and each character space form
\[
            f_\chi(L)=m^{-1}\operatorname{Tr}
                (I+L_\chi^* L_\chi)^{-1}\in[0,k],
\]
where \(L_\chi\) acts on \(k\) copies of that space.
For fixed \(L\) the difference being compared is
\[
                    q^{-1}\sum_{a=1}^q \varepsilon_a
                          (f_{\chi_a}(L)-f_{\chi'_a}(L))
\]
with independent uniform signs.
Its probability of modulus above \(u>0\) is at most \(2\exp(-q u^2/(2k^2))\).
Indeed the exponential moment of the sum before division by \(q\) is bounded by \(\exp(qt^2 k^2/2)\) using \(\cosh x\le\exp(x^2/2)\).
Use the exponential Markov bound on each side at \(t=u/k^2\).

Put \(\epsilon=p^{-1/8}\).
The values of all \(p-1\) functions can simultaneously be approximated to within \(\epsilon/8\) by using a list of at most
\[
                         \exp(C_F k^2\log p)                        \tag{3}
\]
representative choices of the coefficients, for \(k\le p^{1/8}\).
Indeed there are \(2(|F|+1)k^2\) real coefficient variables.
By the adjugate formula each trace is rational with positive denominator and degrees at most \(2km\).
Choose a grid of levels of mesh less than \(\epsilon/8\) covering \([0,k]\).
All comparisons are determined by signs of \(O(p k/\epsilon)\) polynomials of degree at most \(2km\).
For strict signs of nonzero polynomials the [polynomial sign estimate in C_F0409, (2)](Yin_C_F0409_v2.md#signs) bounds the count by two plus twice the sum of degrees, raised to the number of variables.
This gives (3).
Constant comparisons can be dropped, and the set of coefficient tuples avoiding all remaining equalities is dense since the product of the remaining polynomials is nonzero.
Choose one tuple from each strict pattern.
Every tuple is a limit of tuples in one such pattern by finiteness.
Continuity puts each of its \(f_\chi\) in the closed interval for that pattern, which suffices for the error bound.

Take \(u=\epsilon/2\) for the representatives and sum the probability bounds over the lists and \(k\le p^{1/8}\).
The negative exponent has magnitude at least a constant times \(p^{1/2}\), whereas the logarithm in (3) is \(O_F(p^{1/4}\log p)\).
The sum tends to zero.
Choosing one successful assignment for each sufficiently large prime gives (1), since passage from a representative changes the two averages by at most \(\epsilon/4\) in total.
Use arbitrary assignments for the other primes.
The comparisons at fixed size follow by [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes), since \(F\) includes inverses and the representations are unitary.

### Fixed ranks and separation

The full permutation actions give a sofic approximation of \(V\).
Indeed they respect all relations and for each nonidentity \(g\) the proportion of fixed vectors tends to zero by the projective line estimate, hence also for the union of the failures on each fixed word ball.
For right actions use \(x\cdot g=g^{-1}x\).
On rows the resulting permutation matrices have entries in position \((x,y)\) equal to the indicator of \(x=gy\), the same matrices representing the left action on columns.
The ordinary ranks as row and column transformations of the entire block matrix agree.
The corresponding group ranks agree as well, since the two supports of a rectangular operator have equal summed trace by polar decomposition, with the regular row convention using the right action on the group.
Equivalently the adjoint identification of rows with columns takes right multiplication by a matrix to left multiplication by its adjoint.

By [Jaikin-Zapirain, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) the normalized ranks on the full permutation spaces converge for each fixed complex group-ring matrix to its regular rank.
Here the source input is used at the recorded scope of the [journal inspection](../audits/literature/JZ19/Yin_U001.md#jz19-u001), including its indicated project completion of the cutoff argument.
Each finite normalized rank is the mean of the corresponding normalized ranks in \(U_p,W_p\), since the representations have equal dimension and form that direct sum.
Their difference tends to zero by (1) and the image comparison in C958, representing the entries by fixed polynomials in the generators.
This proves part 1.

On the space of matrices with the Hilbert–Schmidt norm use the unitary representation
\[
                        S\longmapsto U_p(g)S W_p(g)^* .
\]
It has no invariant vector other than zero by the disjointness proved above.
The same is true with any multiplicities on the two sides by taking blocks.
A common positive lower bound in (2) follows by property (T).
Indeed if there were none, take the direct sum of a sequence of the representations with unit vectors whose displacements on \(F\) tend to zero.
The word triangle inequality gives almost invariance on every finite set but there is no nonzero invariant vector.
This contradicts property (T).
The norm of a defect is at most \(2\|S\|\), so its squared Hilbert–Schmidt norm is at most \(4\|S\|^2\) times its relative rank.
If \(S\) is invertible, \(\|S\|_2\ge\|S^{-1}\|^{-1}\), giving the asserted obstruction.
Taking common copies leaves all the traces and normalized ranks unchanged.

## Current assessment

[Selected decision](#decision-reviewed-disjoint-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:24 |
| status | open |
| reason | Test if the uniform affine comparison can detect almost unitary identification of finite models of a fixed torsion-free group approaching the regular trace and ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Disjoint unitary models, convergence of every fixed complex rank, uniform slope comparison over growing sizes, the Hilbert–Schmidt gap, the lower rank bound and common amplification. |
| argument | [Argument](#argument) | Finite-field orbit calculation, strict sign count and simultaneous selection, full sofic permutation approximation, rank comparison, property (T) on the space of matrices and normalization. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-free level-three group with property (T), with finite generation in [the same argument](Yin_C_A0121_v1.md#the-regular-rank-computation). |
| dependency | [C_F0409](Yin_C_F0409_v2.md#signs) | Estimate (2) for strict patterns of nonzero real polynomials. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform fixed-template comparisons and convergence of rank differences on the symmetric alphabet. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 for complex ranks on the full sofic permutation spaces, using the inspection and its [recorded scope](../audits/literature/JZ19/Yin_U001.md#jz19-u001). |
| support | [C961](Yin_C_A0961_v1.md#decision-reviewed-normal-classification) | Identification in the commuting normal case only. |

### Decision reviewed-disjoint-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:29 |
| status | proved |
| reason | Balancing the finite character spaces preserves the tracial tests at growing sizes. The full permutation approximation and equal dimensions give convergence of fixed ranks to regular ranks. Disjointness persists under amplification and gives the Hilbert space gap. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Disjoint unitary models, convergence of every fixed complex rank, uniform slope comparison over growing sizes, the Hilbert–Schmidt gap, the lower rank bound and common amplification. |
| argument | [Argument](#argument) | Finite-field orbit calculation, strict sign count and simultaneous selection, full sofic permutation approximation, rank comparison, property (T) on the space of matrices and normalization. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-free level-three group with property (T), with finite generation in [the same argument](Yin_C_A0121_v1.md#the-regular-rank-computation). |
| dependency | [C_F0409](Yin_C_F0409_v2.md#signs) | Estimate (2) for strict patterns of nonzero real polynomials. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform fixed-template comparisons and convergence of rank differences on the symmetric alphabet. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 for complex ranks on the full sofic permutation spaces, using the inspection and its [recorded scope](../audits/literature/JZ19/Yin_U001.md#jz19-u001). |
| support | [C961](Yin_C_A0961_v1.md#decision-reviewed-normal-classification) | Identification in the commuting normal case only. |
| review | [R920](../audits/reviews/Yin_R_A0920_v1.md#finding) | All three conclusions, both trace conventions, sofic input, sign patterns, condition numbers and common amplifications. |
