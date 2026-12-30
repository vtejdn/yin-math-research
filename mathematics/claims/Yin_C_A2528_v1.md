---
author: Yin
---

# Phase constraints in circuits for sparse tensor selections

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), [C2382](Yin_C_A2382_v1.md#decision-reviewed-all-traces) gives a negative logarithm whose magnitude can far exceed the positive part in every tracial representation.
On 30 December 2026 UTC I tested the suggestion from a parallel investigation to separate the labels by phases even when this does not preserve multiplication.
I give an obstruction to doing this at the actual additions of a circuit.
The obstruction concerns the simultaneous choices of phases throughout the calculation.
It allows exceptional rows and reuse of all earlier results.

## Statement

### Input and weights

Use the constant construction of [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection).
Take a fixed \(l\)-square integral group-ring matrix \(A\) on a discrete group \(J\), boundedly invertible under left convolution with
\[
                          \mathcal P_J(A)=-b<0 .
\]
Use the regular trace summed on matrix diagonals for the logarithm on positive singular values, and the same convention in any algebra with a tracial state.
Write \(L_+\) for its positive part integrated on the positive spectrum and \(r(T)\) for trace rank.
Thus \(L_+\) integrates \(\log^+\) before any cancellation of signs in the integral.

In the notation of C2372 let \(B=V(0)^*D_0 V(0)\) have size \(m\), first block size \(a=2l\) and \(p=a/m\).
For \(n\ge1\) select all coordinates of \(B^{\otimes n}\) over \(J^n\) with at least \(r\) first-block positions, where \(np\le r\le n\) is an integer.
Use the principal matrix \(X\) on these coordinates.
Put
\[
 \begin{split}
   h&=r-np,\qquad f(x)=\Pr\{\operatorname{Bin}(n,x)\ge r\},\\
   w&=m^n f(p),\qquad \Gamma=2m^{n-1}f'(p).
 \end{split}
\]
Then \(w\) is the size and \(\mathcal P(X)=-b\Gamma\).
For \(Z\) binomial of parameters \(n,p\) conditioned on \(Z\ge r\), differentiation gives
\[
             \Gamma=\frac{2w}{mp(1-p)}\mathbb E(Z-np)
                       \ge\frac{2wh}{mp(1-p)}.                       \tag{1}
\]

Let \(\Lambda=\{(i,g,j):A_{ij,g}\ne0\}\) index the collected nonzero integer coefficients.
In the scalar matrix \(A(z)\) replace the label in each triple \(\alpha\) by its own variable \(z_\alpha\).
Use independent uniform unit complex numbers for these variables.
Then
\[
             \lambda=\mathbb E\log|\det A(z)|
                        \ge c_0=\tfrac13\log\sqrt3>0.                \tag{2}
\]
The sign of the original coefficient is retained.

For the \(n\) positions use rational parameters \(x_{j,\alpha}\), one per position \(j\) and triple \(\alpha\).
Use them as additive weights on the labels of \(D_0\) coming from \(A\), their negatives on the reverse occurrences from \(A^*\), and zero on the fixed identity blocks.
These rules use the location, even when the original group label is the identity.
They specify the weights on \(B\) by expansion, and on \(X\) by adding through the tensor positions.
In each fixed output row and input column every nonzero collected coefficient of \(X\) has a well-defined weight, as checked below.

### Equations on an addition circuit

Take a circuit over \(J^n\) computing \(X\).
Start with the \(w\) inputs and use \(s\) additions of two earlier coordinates, allowing signs, left multiplication by group elements, zero, copying and reuse.
Absorb all unary operations into uses, counting the outputs as separate terminal uses.
Each stored coordinate is a row of group-ring coefficients on the original inputs.
Use its actual collected entries.

Assign an unknown rational weight to each nonzero coefficient at each stored row.
On input rows take weight zero, and at the outputs prescribe the weights above.
At each use of a signed left translation introduce one further unknown, common to that whole use.
It increases the weight of each incoming coefficient by this amount.
At a target input column and group label require the translated weights arriving there to agree with one another and, if the resulting coefficient is nonzero, with its weight.
At a cancellation to zero the incoming weights must still agree.
These are homogeneous linear equations, including for the final unary uses.

Choose any \(d\) exceptional rows among additions and terminal uses.
Drop the requirements on the incoming weights there, still using their prescribed or unknown outgoing row weights.
Let \(\mathcal V\subseteq\mathbb Q^{n|\Lambda|}\) be the space of parameters extendible to a solution and \(c\) its codimension.

There is a constant \(C_A<\infty\), independent of \(n,r\), the circuit and the exceptional set, such that
\[
  \boxed{\quad
     \Gamma\left(\lambda-(\lambda+b)\min(c/n,1)\right)
           \le \frac{s\log 5+w\log 2}{2}
                         + C_A\sqrt{d w(n+h^2)} .\quad}              \tag{3}
\]
In particular if \(h\ge\sqrt n\) and \(s=o(wh)\), every choice with \(d=o(w)\) leaves
\[
                        c\ge \left(\frac{\lambda}{\lambda+b}
                                      -o(1)\right)n .                \tag{4}
\]
Conversely, an upper bound on \(c/n\) strictly below this fraction forces cost at least of order \(wh\) when the proportion of exceptional rows is sufficiently small.
This applies at the sparse thresholds in C2382 (10).
The restrictions concern actual equations at additions.
No hypothesis that the weights are functions on the group, or characters of it, is made.

### An estimate before equal products of labels are collected

For this comparison only, make a version with distinct labels.
Replace \(J\) by \(J'=J\times\mathbb Z^{2l}\), with independent coordinate generators \(u_i,v_j\), and each \(g\) in triple \((i,g,j)\) by \(u_i g v_j\).
Let \(X'\) be constructed from the new input.
It differs from \(X\) only by monomial changes as described below.
This extension preserves finite presentation and torsion-freeness when present.

Let \(R,S\) be any injective integral \(w\)-square matrices over the same group as \(X'\) or an overgroup.
Use ordinary integer coefficient matrices \(R_g,X'_x,S_y\).
Then
\[
  \boxed{\quad
     \sum_{g,x,y}\|R_g X'_x S_y\|_{\rm F}^2\ge w e^{2\lambda\Gamma/w},
      \qquad
     \sum_{g,x,y}\|R_g X'_x S_y\|_{\ell^1}\ge w e^{\lambda\Gamma/w}.
       \quad}                                                        \tag{5}
\]
Here \({\rm F}\) is the Euclidean norm of all entries and \(\ell^1\) sums their absolute values.
Each scalar matrix multiplication in (5) already includes its internal sums.
In particular, to achieve \(O(w)\) total coefficient sum for \(R X' S\) when \(h\) grows, the collection at equal group products must reduce the second sum by a factor at least of exponential order in \(h\).

For the same distinct labels one can make an orthogonal substitution on the support of \(X'\) with finite scalar samples.
It sends the identity to one and inverses to conjugates.
Write \(X^\sharp\) for the result, with the normalized sample trace and summed matrix trace.
For constants \(c_1,c_2,C>0\) depending only on the input,
\[
   \mathcal P(X^\sharp)\ge c_0\Gamma,\qquad
   \mathrm t\,\mathbf1_{[0,\exp(c_1 h)]}(|X^\sharp|)
                              \le Cw\exp(-c_2 h^2/n).                 \tag{6}
\]
If \(h/\sqrt n\to\infty\), every output computed in that sample algebra with \(o(wh)\) signed binary additions and arbitrary free unitary multipliers differs from \(X^\sharp\) on at least \((1-o(1))w\) singular mass above \(\exp(c_1 h)/2\).
A substitution achieving (6) need not respect group multiplication.
In particular it need not come from a tracial representation of \(J'^n\).
These estimates do not settle the cost of unrestricted circuits or either open torsion-free question of A0006.

## Argument

### Positive scalar mean

Regard the triples as edges of a bipartite graph between rows and columns, including parallel edges.
There is a perfect matching.
Otherwise some set of columns has fewer neighboring rows than its size, impossible for an injective matrix by trace dimension.
For the matching criterion one can take a maximum matching and follow alternating paths from unmatched columns.
No unmatched row can be reached.
All neighbors of the reached columns are reached, and their matched columns are all reached as well, giving the deficient set.

The determinant of \(A(z)\) is a nonzero polynomial of degree at most one in each variable, since different matchings give distinct monomials.
Its logarithmic modulus has finite second moment.
Indeed for a linear polynomial \(s+t z\) with the larger coefficient of modulus one, the modulus on the circle dominates \(|\sin\theta|\) after rotating the argument and, if necessary, factoring out \(z\) and reversing the variable.
The negative logarithm therefore has bounded second moment.
In general first extract \(\max(|s|,|t|)\).
For polynomial coefficients bound the negative part of the logarithm of this maximum by that for a nonzero coefficient polynomial.
Induction proves the assertion, including nonvanishing almost everywhere, since the positive part is bounded on the torus.

The mean in one variable is the logarithm of the larger coefficient modulus, by the logarithmic series after extracting that coefficient and by the sine bound at equality.
Consequently deleting edges while keeping a perfect matching cannot increase the mean.
If a matching uses a coefficient of modulus at least two, retain that matching alone to get at least \(\log 2\).
Suppose then that every matched coefficient has modulus one, for all matchings.
Choose a matching as diagonal, contract its edges and orient each other edge from its column to its row.
Every directed simple cycle, including a loop, gives another matching by using the cycle and the other diagonal entries.
Thus edges on such cycles also carry coefficients of modulus one.

There must be a strongly connected component other than an isolated single vertex in its internal graph or a single directed simple cycle.
Otherwise the original group matrix is block triangular with diagonal blocks given by monomial matrices or the sums of the two matchings on a cycle.
All diagonal blocks are boundedly invertible.
Indeed the first invariant block is bounded below, hence surjective by equality of trace dimensions, and bounded block elimination gives the assertion inductively.
After factoring out the diagonal matching, successive identity pivots on a cycle leave a last block \(1\pm g\) for a group element \(g\), as in the cycle calculation of [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments).
For infinite order the regular operator is not bounded below by the long interval test with the appropriate signs along the cyclic subgroup.
For finite order \(j\) it splits over right cosets into cyclic integer matrices with nonzero determinant if invertible, giving a nonnegative logarithm after normalization by \(j\).
The shears have logarithm zero, so bounded multiplicativity as in [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) would give \(\mathcal P_J(A)\ge0\).

In the remaining component retain a simple cycle and a further directed path with endpoints on it, no internal vertices on it and no repeated internal vertices.
Take an extra edge within the cycle vertices if available.
Otherwise leave the cycle and take a shortest return after the first step, using strong connectivity.
The endpoints may coincide.
Together with the fixed diagonal these edges give exactly three matchings.
There are just two directed simple cycles, sharing a vertex, since the further path must be followed by the directed return on the first cycle.
Each cycle has an edge absent from the other.
Divide by the diagonal term.
The other two terms then have independent uniform phases by conditioning on all variables except one such edge per cycle.
The mean is the circle average of \(\log^+|1+z|\), at least \(c_0\) by using \(|\arg z|\le\pi/3\).
This gives (2).

### Which weights act on the output

In \(D_0\), use one pair of entries in the signed monomial block \(D\) for each signed occurrence of a triple in \(A\), as in C2372.
The two entries have opposite weights.
Write \(C\) for the selector there, each row selecting one coordinate.
In \(B\) the terms involving \(D\) occupy the blocks
\[
                        C^*DC,\quad C^*D,\quad DC,\quad D.
\]
All other nonzero blocks are identity blocks in other locations.
In \(C^*DC\) the two orientations are on opposite sides in
\(H=\left(\begin{smallmatrix}0&A\\A^*&0\end{smallmatrix}\right)\), and a label at a fixed entry determines its triple.
In the remaining three blocks each fixed entry uses at most one occurrence since \(D\) is monomial.
The rule is preserved on tensoring since a group label in \(J^n\) specifies all positions.
Thus the weights indeed assign one value to each nonzero coefficient at each matrix entry.

Take a subspace of the extendible parameters by the following rule.
If projection onto some position is not onto its full list \(\mathbb Q^\Lambda\), impose zero on that position and delete it from the list of positions.
This decreases codimension in the remaining space by at least one.
Indeed imposing zero loses only the dimension of that projection, strictly less than \(|\Lambda|\).
At the end \(j_0\le\min(c,n)\) positions have been set to zero.
Call them fixed and the other positions active.
The remaining space projects onto each active list.

Choose a rational basis of that space, include zeros on fixed positions and extend each basis vector to a solution of all retained equations.
Clear denominators in each solution by a common positive integer for that solution.
Use one independent uniform circle variable per solution.
Give each coefficient and each translation use the phase obtained by raising these variables to their respective integer weights and multiplying.
Zero-dimensional spaces give phase one.
At each active position the phases of its list have the joint uniform distribution on the product of circles.
Indeed every nonconstant character of that list pulls back to a nonconstant character by the full projection rank.
Equivalently the map of tori given by the integer matrix is onto, by solving for arguments over the reals, and its pushforward of uniform measure is translation invariant.
No independence between lists is required.

Evaluate \(J^n\) by using the trivial representation on each active position and the regular representation on each fixed position, with their product trace.
Before this evaluation give each coefficient its phase.
Writing \(X_z\) for the resulting output at a fixed sample, its individual positions are the constant constructions with \(A(z_j)\) on active positions and the original \(A\) on fixed ones.
This follows from the weight rule, including complex conjugation at the reverse occurrences.
Every occurrence in the signed monomial block still has modulus one as a multiplier.

At a nonexceptional row, translating the preceding rows with the indicated additional phases now gives the specified modified row exactly.
The equations keep all contributions to a coefficient together, including the ones that cancel, before any further collection caused by evaluating group elements.
At an exceptional row allow injection of one arbitrary error row.
Compute the actual circuit with the new multipliers, without injecting any errors.
Use phase one for a use whose phase was unspecified.
Its output \(Z_z\) differs from \(X_z\) by a map of trace rank at most \(d\).
Indeed the effects of all errors factor through the stack of their rows by linear propagation, using the same operations on every subsequent use.
This proves the assertion even with unrestricted reuse and exceptional terminal uses.
By [C2375 (8)](Yin_C_A2375_v1.md#decision-reviewed-signed-additions),
\[
                         2 L_+(Z_z)\le s\log5+w\log2 .               \tag{7}
\]

### Mean and second moment after the substitutions

In each position \(j\) write \(H_j\) for the first pivot and \(K_j\) for its Schur complement as in C2372 (6).
At almost every sample both are boundedly invertible, with bounds that need not be uniform in the sample.
In fact the first pivot uses \(A\) or an invertible scalar matrix \(A(z_j)\).
The whole matrix \(B_j\) and its inverse are uniformly bounded by their shear and monomial formulas and the whole logarithm is zero.
Thus \(K_j^{-1}\), a block of \(B_j^{-1}\), is uniformly bounded.
Set
\[
           \lambda_j=\tfrac12\mathcal P(H_j),\qquad
           \mathcal P(K_j)=-2\lambda_j .
\]
Then \(\lambda_j=-b\) on fixed positions and \(\lambda_j=\log|\det A(z_j)|\) on active positions.
With \(\sigma_j=1+|\lambda_j|\), their second moments \(\mathbb E\sigma_j^2\) are bounded uniformly by (2) and its proof.
The logarithms of absolute values of both pivots have operator norms at most \(C_A\sigma_j\).
Indeed the scalar \(A(z_j)\) has bounded norm and its inverse norm is bounded by a constant times \(1/|\det A(z_j)|\) by cofactors.
The Schur formula then bounds \(K_j\) and both off-diagonal shear entries by \(C_A\exp(C_A\sigma_j)\).

By the increasing selection in C2372, \(X_z\) is the product of the compressed lower shears, the selected diagonal pivots and the compressed upper shears.
For each fixed sample the two outer factors are unitriangular in opposite directions and have logarithm zero.
The middle factor at a retained set \(S\) of first-block positions is the tensor product of its \(H_j\)'s and the other \(K_j\)'s.
Write \(D_*\) for the whole middle factor.
Its normalized singular law samples \(S\) from independent Bernoulli choices of probability \(p\) conditioned on \(|S|\ge r\), because the block sizes are \(a^{|S|}(m-a)^{n-|S|}\).
Given \(S\), the logarithms add as independent variables by the product trace at this sample.
Their mean sum is
\[
                        \frac{2}{mp(1-p)}
                         \sum_j(\mathbf1_{j\in S}-p)\lambda_j .
\]
Thus (1) gives
\[
      \mathcal P(X_z)=\Gamma\, n^{-1}\sum_j\lambda_j,\qquad
      \mathbb E\mathcal P(X_z)
                  =\Gamma\left(\lambda-(\lambda+b)j_0/n\right).      \tag{8}
\]

We show that
\[
            \mathbb E\,\mathrm t (\log|X_z|)^2
                              \le C_A w(n+h^2),                       \tag{9}
\]
where \(\mathrm t\) denotes the summed trace at the sample.
The following bound holds for every fixed list of real numbers \(u_j\):
\[
     \mathbb E_S\left(\sum_j(\mathbf1_{j\in S}-p)u_j\right)^2
                   \le C(1+h^2/n)\sum_j u_j^2.                       \tag{10}
\]
Indeed conditional on \(|S|=z\), the mean sum is \((z-np)\bar u\), with \(\bar u\) the arithmetic average.
The variance is at most \(\sum_j u_j^2\), since after subtraction of \(\bar u\) it is
\(z(n-z)\sum_j(u_j-\bar u)^2/(n(n-1))\) for \(n>1\) by the one- and two-site inclusion probabilities, and zero for \(n=1\).
The conditional binomial tail [C2382 (after (9))](Yin_C_A2382_v1.md#decision-reviewed-all-traces) gives \(\mathbb E_S(|S|-r)^2\le Cn\).
This proves (10) by Cauchy–Schwarz.
Apply it to the conditional means for \(D_*\).
The sum of the variances at fixed \(S\) is at most \(C_A\sum_j\sigma_j^2\).
Averaging proves (9) for \(D_*\).

For each lower shear let \(T_j\) be its off-diagonal entry.
Conjugate that shear by a diagonal equal to \(M_j=\max(1,\|T_j\|)\) on the first block and one on the second, multiplying by this diagonal on the left and its inverse on the right.
The new off-diagonal norms are at most one.
The selected tensor of these diagonals still conjugates the compressed shear products since the diagonals preserve the selection and its complement.
Multiply this selected diagonal by the scalar \(\exp(-p\sum_j\log M_j)\), which leaves the conjugation unchanged.
Its logarithm and the logarithm of its inverse now have squared trace at most
\[
                        C(1+h^2/n)w\sum_j \log^2 M_j
\]
by (10).
The expected bound is \(C_A w(n+h^2)\).
Use the inverse diagonal for upper shears.

By [C2382 (6)](Yin_C_A2382_v1.md#decision-reviewed-all-traces) the conjugated shears and their inverses have tail above \(e^v\) at most \(w e^{-c v^2/n}\) for \(v\ge0\), uniformly in the sample.
Thus their positive logarithms have squared trace \(O(wn)\).
For a product of a fixed number \(q\) of factors the tail above \(e^v\) is at most the sum of their tails above \(e^{v/q}\), by the low space intersection proof in [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
This proof uses only a finite trace.
Integration against \(2v\,dv\) bounds the positive logarithmic second moment by \(q^2\) times the sum of the corresponding moments.
Apply also to the inverse product to control negative logarithms.
This proves (9).

If \(F_D(t)=\mathrm t\mathbf1_{(t,\infty)}(|D|)\), then
\[
           F_{X_z}(t)\le F_{Z_z}(t)+\min(d,F_{X_z}(t)).
\]
Indeed intersect the low right space of \(Z_z\) with the kernel of the difference.
Integrating at \(t=e^v\) for \(v>0\), the additional term integrates to at most
\(\sqrt{d\,\mathrm t(\log|X_z|)^2}\), by Cauchy–Schwarz on the largest \(d\) units of positive logarithms, padding by zero as needed.
Combine (7)–(9) using \(\mathcal P(X_z)\le L_+(X_z)\) and Jensen for the square root.
This gives (3) and hence (4) and the stated converse by (1).

### Keeping distinct labels

The new input is obtained by multiplying the old one by diagonal unitaries on the left and right.
Its first pivot changes by conjugation by the diagonal \(Q\) with entries \(u_i,v_j^{-1}\) on the first and second halves.
In the block order of \(V(0)\) extend this diagonal as \(Q,Q,Q_0,Q\), with \(Q_0\) repeating the entries selected by \(C\).
As \(Q_0 C=CQ\), it commutes with \(V(0)\) and changes \(D_0\) by exactly the required conjugation.
Its tensor commutes with the coordinate selection, giving the asserted change from \(X\) to \(X'\).
In particular the regular and tracial input bounds of C2382 persist, by restriction of any tracial representation and the same diagonal equivalence.

The forward labels \(u_i g v_j\) are distinct and disjoint from their inverses and from the identity by their new coordinates.
Thus on using independent uniform phases in every position and evaluating every position at the identity after the phase change, we get
\[
                        X_z=\sum_x X'_x \chi_x(z)
\]
with distinct torus monomials \(\chi_x\), hence orthonormal images of the labels.
The entry and total label determine the old weight as before, and now the label alone suffices.
Put
\[
                P=\sum_g R_g^* R_g,\qquad Q_1=\sum_y S_y S_y^* .
\]
They are positive definite integral matrices.
A scalar kernel vector for \(P\) would give a kernel vector of \(R\), and similarly for \(Q_1\) and \(S^*\), which is injective by dense range of \(S\).
Both determinants are at least one.
Let \(D_z\) be the tall scalar matrix stacking
\(R_g X_z Q_1^{1/2}\) vertically.
Then
\[
       \det(D_z^* D_z)=\det(P)\det(Q_1)|\det X_z|^2 .
\]
By (8) the mean logarithm is at least \(2\lambda\Gamma\).
By orthogonality the expectation of the trace of this Gram is \(\sum_{g,x,y}\|R_g X'_x S_y\|_{\rm F}^2\).
Jensen on the \(w\) eigenvalues and the samples proves the first inequality in (5).

Equivalently take the rectangular block matrix \(M_z=(R_g X_z S_y)_{g,y}\).
Its product with its adjoint is \(D_z D_z^*\) by summing in \(y\).
At almost every sample it therefore has \(w\) positive singular values with product at least \(|\det X_z|\).
Their sum is the trace norm, bounded by the sum of absolute values of its entries by expansion in matrix units.
The latter is at most \(\sum_{g,x,y}\|R_g X'_x S_y\|_{\ell^1}\).
The largest possible geometric mean is at least the exponential of the expected mean logarithm, proving the second bound.

### A finite orthogonal substitution

Take one independent uniform third root of unity for each member of \(\Lambda\) and multiply each by a fixed unit phase.
There is a choice of these fixed phases such that all the resulting scalar matrices \(A(z)\) are invertible and the average logarithmic determinant is at least \(\lambda\).
Indeed averaging the fixed phases over their full torus gives back (2), and almost every choice has no singular sample by finiteness of the grid.
Use this same choice with independent grids at the \(n\) positions.
The labels including inverses remain orthonormal, since the exponents \(0,1,-1\) in each variable are distinct modulo three.
The identity and adjoint rules follow from construction.
The computation of (8) gives the first assertion of (6).

In this finite list the two pivots and their inverses have uniform bounds.
Given the set \(S\) of first-block positions the logarithms for the middle product, now including the sample in the trace, are sums of independent uniformly bounded variables of mean sum at least
\[
                        \beta h,\qquad
                   \beta=\frac{2c_0}{mp(1-p)}>0 .
\]
The lower tail at distance \(v\) below that mean has probability at most \(C e^{-c v^2/n}\), as in C2382.
Indeed the centered summands have exponential moments at most \(\exp(C t^2)\) for \(|t|\le1\) by Taylor expansion.
Use a negative parameter of magnitude a small constant times \(v/n\) on the possible range \(v=O(n)\).
Apply the product tail bound to the inverse with this estimate and (6) of C2382 for the two inverse shears.
For \(h>0\), allow \(\beta h/6\) in each of the three upper tails relative to the bounds \(0,-\beta h,0\) on the logarithmic scale.
This gives (6) with \(c_1=\beta/2\), using limits from below for closed thresholds.
The case \(h=0\) is immediate with \(C\ge1\).

When \(h/\sqrt n\to\infty\), (7) for any comparison circuit of cost \(o(wh)\) gives \(o(w)\) mass above \(\exp(c_1 h)/2\).
Use the sum tail bound at two copies of this threshold for that output and its difference from \(X^\sharp\).
This proves the last assertion.

For the comparison on 30 December 2026 UTC I checked the local work on signed addition costs, optimal matchings, tracial substitutions and the [Lok08 overview](../audits/literature/Lok08/readme.md#unaudited-discovery-overview).
After the public ACME discovery check in [C2516](Yin_C_A2516_v1.md#argument), I searched for bounded-coefficient linear circuit bounds, cancellation, phase substitutions and rigidity.
I used the project trace estimate (7).
The aggregate estimate on the allowed phases uses the simultaneous rows of the given circuit, and the proof is above.

## Current assessment

[Selected decision](#decision-reviewed-phase-constraints)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weights at collected entries, the cost and codimension estimates (3)–(4) with exceptional rows, (5) after the stated changes of labels, and the substitution and error tests in (6). |
| argument | [Argument](#argument) | Matching mean, linear equations, role of the group evaluations, estimates with dependent lists, positive logarithmic moments, coefficient sums and finite grids. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | The four blocks, increasing selections, the two pivots and the logarithm in the constant case. |
| dependency | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Signed binary addition estimate (8) including the final outputs. |
| dependency | [C2382](Yin_C_A2382_v1.md#decision-reviewed-all-traces) | Selection and tail conventions, compressed shear estimate (6), conditional binomial tails and application to the sparse thresholds. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Elimination of the diagonal cycle after choosing a matching, with the finite order case addressed here. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and vanishing logarithms of shears. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Low space proofs of the spectral tail comparisons. |

### Decision reviewed-phase-constraints

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:35 |
| status | proved |
| reason | I accept the bounds with the actual weight equations and the stated hypotheses on the input. The converse after (4) retains the lower bound on h and a fixed gap for the codimension ratio, with d divided by w sufficiently small. I checked the attribution for the elementary matching argument on the printed page 27 of Hall, also as cited in C607. The substitution need not be multiplicative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weights at collected entries, the cost and codimension estimates (3)–(4) with exceptional rows, (5) after the stated changes of labels, and the substitution and error tests in (6). |
| argument | [Argument](#argument) | Matching mean, linear equations, role of the group evaluations, estimates with dependent lists, positive logarithmic moments, coefficient sums and finite grids. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | The four blocks, increasing selections, the two pivots and the logarithm in the constant case. |
| dependency | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Signed binary addition estimate (8) including the final outputs. |
| dependency | [C2382](Yin_C_A2382_v1.md#decision-reviewed-all-traces) | Selection and tail conventions, compressed shear estimate (6), conditional binomial tails and application to the sparse thresholds. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Elimination of the diagonal cycle after choosing a matching, with the finite order case addressed here. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and vanishing logarithms of shears. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Low space proofs of the spectral tail comparisons. |
| support | [Hall, Theorem 1](../literature/pdf/Hal35.pdf#page=2) | Attribution for the finite matching criterion proved here. The sets are the row neighbor sets of the columns, including formal repetitions. |
| review | [R2506](../audits/reviews/Yin_R_A2506_v1.md#finding) | Independent review of the circuit equations, the conditional second moments, both comparisons with distinct labels, and their scope. The separate attribution check is accounted for here. |
