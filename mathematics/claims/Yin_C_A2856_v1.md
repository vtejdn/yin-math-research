---
author: Yin
---

# A fixed nine-term integral element and faithful traces agreeing on arbitrarily large balls

The coefficient algebra in [C2854](Yin_C_A2854_v1.md#statement) can be replaced by the group algebra on two free generators with a faithful tracial law.
A row of one unitary contains all three coefficients after the same invertible change on the left.
A second block of coordinates allows a polynomial in the other generator to select that row.
The regular trace on the two generators gives a nonnegative logarithm, while the nearby traces give minus infinity, even though their entire coefficient algebras have determinant class on all complex matrices.

I obtained the construction on 1 January 2027 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(F=\mathbb F(u,v)\) be free of rank two and put
\[
  K=\mathbb Z[1/2]\rtimes\mathbb Z,\qquad x=(1,0),\quad t=(0,1),\qquad
  g_0=t,\quad g_1=xt,\quad g_2=(txt)^{-1}
\]
with the action by doubling.
In the fixed finitely presented torsion-free locally indicable group \(F\times K\) take
\[
 \begin{split}
        E&=v^4-v^8,\\
        Z(Y)&=1+E u^2+\sum_{j=1}^3 E u v^j u\otimes Y_{j-1},\\
        Z&=Z\big((g_i)_{i=0}^2\big)\in\mathbb Z[F\times K] .
 \end{split}                                                             \tag{1}
\]
Identity tensor factors are suppressed.
The nine terms have distinct group labels, coefficients \(\pm1\), and sum of coefficients one.

Use a faithful normal tracial state in each representing von Neumann algebra, the regular law on \(K\), product traces, and sums over external matrix coordinates.
Denote by \(\mathcal P\) the trace integral of \(\log s\) on the positive singular values, omitting the kernel.

1. With the regular law on \(F\), \(Z\) is injective with \(\mathcal P(Z)\ge0\).
   This holds even with arbitrary bounded \(Y_i\) in an independent finite tracial von Neumann algebra.
2. For every integer \(R\ge1\) there is a tracial unitary law \(\tau_R\) of \(F\), faithful on \(\mathbb CF\), agreeing exactly with the regular law on the whole word ball of radius \(R\), such that
   \[
                         \ker Z=0,\qquad\mathcal P(Z)=-\infty             \tag{2}
   \]
   under \(\tau_R\otimes\tau_K\).
   The law on \(\mathbb C[F\times K]\) is faithful and agrees with the regular law on every element of the form \(f k\) with \(|f|\le R,\ k\in K\).
   For the two traces on the product, the absolute difference at any group-ring element \(a\) is at most \(2^{-R}\|a\|_{\max}\), using the supremum of its norms in all unitary representations.
3. For each of \((\mathbb CF,\tau_R)\) and \((\mathbb CK,\tau_K)\), all finite complex matrices are of determinant class.
   The positive and negative logarithms off zero remain integrable on matrices over the two separate star-regular closures in the affiliated algebras.
   For **every** triple of complex matrices \(Y_i\) of any one finite square size, \(Z(Y)\) under \(\tau_R\) is injective with
   \[
                    \mathrm t(|Z(Y)|^{-\alpha})<\infty
   \]
   for some \(\alpha>0\) allowed to depend on \(Y\) and \(R\).

One fixed representation \(\rho\) giving (2) can be retained as a positive summand of each \(\tau_R\), with weight at least \(\exp(-cR)\) for an absolute \(c\).
Conversely, in any law agreeing with the regular law on the ball, the weight of this particular summand is at most \(2^{-\lfloor R/52\rfloor}\).
In the constructed law \(1-v^{24}\) has strictly fractional rank.
The traces \(\tau_R\) cannot serve as the regular law required in the Task.

## Argument

### Group and regular law

The presentation of \(K\) has generators \(x,t\) and relation \(txt^{-1}=x^2\).
Indeed the conjugates \(t^{-j}\langle x\rangle t^j\), \(j\ge0\), in the presented group are increasing, and their union is normal by the relation.
Every element is thus \(t^{-j}x^a t^j t^l\) with \(a,l\in\mathbb Z\).
Its image \((2^{-j}a,l)\) is zero only when \(a=l=0\), and all dyadic translations occur.
The product presentation adds the four commutations of the two pairs of generators.
Torsion-freeness and local indicability follow from those of the factors by projection onto a nontrivial image of the subgroup for the latter property.
For \(K\) these were checked in C2854.
For \(F\), a nontrivial subgroup is free, as seen by choosing a spanning tree in its coset graph and using the other edges as generators of loops.
The path labels identify the loop group with the subgroup by reduction.
In particular it maps onto the integers.

All nonconstant terms of (1) use only positive letters of \(F\), with empty-word coefficient the identity.
Thus [C2855, (1) and the regular bound](Yin_C_A2855_v1.md#statement) give a nonnegative full logarithm, counting zero, in the regular law.
The assertion follows also for independent bounded substitutions, multiplying the normalized logarithm by the matrix size for external amplifications.

### A single coefficient law with divergent evaluation

Use \(C_i\) in \(M\) from C2854 and write
\[
    A=(C_0,C_1,C_2),\qquad D=(I+AA^*)^{-1},\qquad
    L=\begin{pmatrix}0&A\\-A^*&0\end{pmatrix},\qquad
    U=2(I+L)^{-1}-I .
\]
The bounded skew-adjoint \(L\) gives a boundedly invertible \(I+L\) and a unitary \(U=(I-L)(I+L)^{-1}\).
The top row of \((I+L)^{-1}\) is \((D,-DA)\), by multiplication, so that of \(U\) is
\[
                             (2D-I,-2DA).
\]
On four coordinates numbered \(0,\ldots,3\) take \(W e_j=e_{j+1\bmod4}\) and \(V=\operatorname{diag}(e^{i\pi/12},1,1,1)\).
Use the following two unitaries over \(M\), with normalized trace on the eight coordinates, to define \(\rho\).
\[
                u=\begin{pmatrix}0&U\\I&0\end{pmatrix},
                \qquad
                v=\begin{pmatrix}V&0\\0&W\end{pmatrix}.
\]
Here \(E\) projects onto the very first coordinate since \(e^{i\pi/3}-e^{2i\pi/3}=1\) and \(W^4=I\).
The top four-by-four block of \(u v^j u\) is \(UW^j\).
Consequently (1) is upper triangular in the splitting into the first coordinate and its complement, with identity on the complement and top left entry
\[
                           2D\left(I-\sum_{i=0}^2 C_i\otimes Y_i\right).    \tag{3}
\]
The off-diagonal row can be eliminated by a bounded invertible shear.
The factor \(2D\) is boundedly invertible.
As in C2854 these transformations compare the singular counts with fixed changes of scale, preserving injectivity, the inverse moment condition, and finiteness of the negative logarithm in both directions.
In particular the factor \(1/8\) in the trace does not remove a divergence.
This proves (2) under \(\rho\) and the inverse moment assertion for finite substitutions there.

All entries of the two unitaries lie in the star-regular closure of the coefficient algebra in C2854, using only the actual matrix inverse above.
That result therefore gives determinant class on every matrix of their complex group algebra in this representation.

### Matching the ball and retaining all the tests

Take the law \(\sigma\) and weight \(\epsilon\) of [C2855, (2)](Yin_C_A2855_v1.md#statement) for \(d=2\) and the given \(\rho\).
Put \(\gamma=2^{-R-1}\) and use
\[
           \tau_R=(1-\gamma)\tau_{\rm reg}+
                 \gamma\left(\tfrac12\tau_{\rm reg}+\epsilon\rho+
                                (\tfrac12-\epsilon)\sigma\right).          \tag{4}
\]
The agreement is exact.
It persists on tensoring with the regular law of \(K\), and the positive regular summand gives algebraic faithfulness also on the product.
The difference of the two product traces at \(a\) is bounded by \(2\gamma\|a\|_{\max}\).

Under \(\sigma\), (1) has finite full logarithm by C2855 for every bounded independent substitution, including the regular translations.
Thus it is injective there, and for ordinary matrices it has a finite inverse moment by the Laurent minor assertion there.
Every complex matrix over the coefficient group in this summand is also of determinant class.
For the regular summand we have already proved injectivity of (1).
Every complex matrix \(T\) over the regular free group has some finite inverse moment off zero, as follows from [C1744, (1)](Yin_C_A1744_v1.md#statement).
In detail the function
\[
                   f(s)=\mathrm t\big(s(T^*T+sI)^{-1}\big)-\mathrm t(\ker T)
\]
is semialgebraic for fixed coefficients, with \(\mathrm t(\ker T)\) denoting the trace of the kernel projection.
It tends to zero as \(s\downarrow0\).
If \(T\ne0\) it is positive and satisfies \(f(s)\le C s^\beta\) near zero for some \(\beta>0\).
Indeed its graph lies in the zero set of a nonzero polynomial by writing its quantifier-free description with strict inequalities and equalities.
Every nonempty piece requires a nontrivial equality since the graph has empty interior.
Divide a polynomial relation by the largest common power of \(s\), obtaining \(p(f(s))+s q(s,f(s))=0\) with \(p\ne0\).
The vanishing order \(h\) of \(p\) at zero is positive, and \(f(s)^h=O(s)\).
The mass in \((0,\sqrt s]\) is at most \(2f(s)\) by the spectral theorem, giving the inverse moment by dyadic summation.

Taking a common smaller positive exponent in this finite mixture proves the asserted estimate at each ordinary tuple.
For the group substitution all three laws give injectivity, and the positive weight of \(\rho\) forces (2).
For the coefficient algebra all three laws give determinant class on every complex matrix.
The graph proof in [C2854](Yin_C_A2854_v1.md#both-logarithmic-tails) then gives both tails on its star-regular closure, and the result for \(K\) is already part of C2854.
These assertions can equivalently be read in the tracial von Neumann algebras generated by the indicated letters, since the bounded spectral laws are unchanged on restriction.

### Size of the exceptional summand

For the lower bound on \(\gamma\epsilon\) we may use the permutation graphs in [C2855](Yin_C_A2855_v1.md#isolating-one-cyclic-word) with at most exponentially many vertices in \(R\).
Here is an elementary choice for the auxiliary graph.
Use
\[
                    \begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
                    \begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]
Nonzero powers of the first send \(|a|<|b|\) into \(|a|>|b|\) on column vectors \((a,b)\), and those of the second do the reverse.
Every nonempty reduced word is conjugate either to a single nonzero power or, after cyclic permutation and combining powers, to alternating nonzero powers beginning with the first and ending with the second.
The latter sends \((1,0)\) into \(|a|>|b|\) with second coordinate nonzero, since the last action of the first matrix preserves the nonzero second coordinate.
Thus no nontrivial word acts identically.
Entries of a word of length at most \(2R+2\) have modulus at most \(3^{2R+2}\) by the maximum row sum.
Reduction modulo \(3^{2R+2}+2\) therefore preserves nonidentity for every such word.
Take the right regular action of the generated finite group, of size at most \((3^{2R+2}+2)^4\).

There are at most \(2R\) pairs of slots per marked cycle and at most exponentially many classes.
With the notation of C2855, \(m_w\ge1\) and both \(l,n_w\) are at most exponential, so \(\eta=\min_w m_w/(4l n_w)\ge e^{-c_0R}\) for a fixed \(c_0\).
Taking \(\epsilon=\eta/(2(1+\eta))\) in (4) proves the lower bound with a possibly larger constant.

Finally \(\rho\) sends both \(v^{24}\) and \(u v^{24}u^{-1}\) to the identity.
They freely generate a subgroup, since any alternating product of nonzero powers retains its nonzero \(v\)-blocks in reduced form.
The \(2^n\) positive words of length \(n=\lfloor R/52\rfloor\) in these two elements therefore have distinct group labels, each of length at most \(26n\).
Let \(a\) be their average.
Any law agreeing on the ball gives \(a^*a\) trace \(2^{-n}\), while \(\rho\) gives one.
Positivity bounds the weight by \(2^{-n}\).
In (4) the rank of \(1-v^{24}\) is strictly less than one by that positive summand and strictly positive by the regular one.
This also directly distinguishes the coefficient law from the regular law.

## Current assessment

[Selected decision](#decision-reviewed-nine-terms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One integral element, its regular lower bound, divergent faithful approximants with exact ball agreement, individual coefficient tests, all finite matrix substitutions, and exponential weights. |
| argument | [Argument](#argument) | Unitary row realization, finite mixtures, semialgebraic spectral estimate, explicit finite graphs, and an upper bound by orthogonal words. |
| dependency | [C2854](Yin_C_A2854_v1.md#decision-reviewed-tensor-divergence) | The three operators, both coefficient closures, arbitrary ordinary substitutions and the divergent regular translations. |
| dependency | [C2855](Yin_C_A2855_v1.md#decision-reviewed-phase-prescriptions) | Ball correction by bounded densities, Laurent inverse moments, the full analytic bound and the explicit size formula in its proof. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic regularized spectral integral for finite matrices over a regular free group. |

### Decision reviewed-nine-terms

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:33 |
| status | proved |
| reason | The row of the Cayley transform contributes the common left factor in (3). The independent corrections preserve injectivity and the finite matrix moments, while the singular summand survives. The two size estimates are exponential in the prescribed radius. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One integral element, its regular lower bound, divergent faithful approximants with exact ball agreement, individual coefficient tests, all finite matrix substitutions, and exponential weights. |
| argument | [Argument](#argument) | Unitary row realization, finite mixtures, semialgebraic spectral estimate, explicit finite graphs, and an upper bound by orthogonal words. |
| dependency | [C2854](Yin_C_A2854_v1.md#decision-reviewed-tensor-divergence) | The three operators, both coefficient closures, arbitrary ordinary substitutions and the divergent regular translations. |
| dependency | [C2855](Yin_C_A2855_v1.md#decision-reviewed-phase-prescriptions) | Ball correction by bounded densities, Laurent inverse moments, the full analytic bound and the explicit size formula in its proof. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic regularized spectral integral for finite matrices over a regular free group. |
| review | [R2845](../audits/reviews/Yin_R_A2845_v1.md#finding) | Independent review of the nine terms, both types of evaluations, simultaneous coefficient tests, and the two bounds on the retained weight. |

For the attributions identified in R2845, [Hatcher, Theorem 1A.4, p. 85](../literature/pdf/Hat02--author-electronic.pdf#page=94) gives freeness of subgroups by the same graph construction, with the basis in [Proposition 1A.2](../literature/pdf/Hat02--author-electronic.pdf#page=93).
[Morris, §4.9, Exercises 4–5, p. 76](../literature/pdf/Mor15.pdf#page=92) gives the two-domain test and identifies exactly this pair of integer shears as the Sanov generators.
I checked the two passages on 1 January 2027 UTC for attribution of the local arguments.
No finite-index conclusion about the shears is used.
