---
author: Yin
---

# All coarse affiliated derivations of a group ring extend through singular inverses

The two-sided Fox equations at the regular trace are diagonal copies of the one-sided equations in cocycle coordinates.
A family of bounded columns in those equations gives closable derivations into the coarse Hilbert space.
This suffices to control the block from kernel to cokernel for every affiliated solution, whether or not its values lie in that Hilbert space.

## Statement

### Extension

Let \(G\) be any discrete group, \(M=\mathcal N(G)\) with its canonical trace \(\tau\), \(U=L^0(M)\), and \(R\) the actual star-regular closure of \(\mathbb C G\) in \(U\).
Write
\[
           M^e=M\bar\otimes M^{\rm op},\qquad V=L^0(M^e),
       \qquad a\cdot\xi\cdot b=(a\otimes b^{\rm op})\xi .
\]
These actions of \(U\) use the two separate inclusions into the affiliated algebra, with the opposite multiplication on the second side.
They commute with right multiplication by \(V\).
Restriction gives a bijection of right \(V\)-modules
\[
         \operatorname{Der}_{\mathbb C}(R,V)
                  \longrightarrow \operatorname{Der}_{\mathbb C}(\mathbb C G,V).
                                                                    \tag{1}
\]
It induces the same assertion modulo inner derivations.
In particular, for every such derivation \(\partial\) on the group ring and every rectangular matrix \(B\) over it,
\[
                 Q\cdot\partial(B)\cdot P=0,\qquad
              P=\pi_{\ker B},\qquad Q=\pi_{\ker B^*}.                \tag{2}
\]
The same equation holds on the extension for every matrix over \(R\).
The actions in (2) include ordinary contraction of matrix indices.
No torsion, integrality, denominator or approximation hypothesis on \(G\) is used.

### The relations of a finite presentation

Let \(G\) have a fixed finite presentation with \(d\) generators.
Use the relation Jacobian \(J\) of [C841](Yin_C_A0841_v1.md#statement), before any change of tangent coordinates.
Write \(J_B\) for the corresponding derivative matrix of the entries of a chosen free lift of \(B\), with one row per entry in order \((i,j)\).
Then as matrices over \(V\),
\[
          \mathcal P J_B=Y J,\qquad
          \mathcal P_{(i,j),(a,b)}=Q_{ia}\otimes P_{bj}^{\rm op},
          \qquad Y=\mathcal P J_B J^\dagger .                        \tag{3}
\]
Every coefficient of \(Y\) belongs to the actual star-regular closure of the group algebra of \(G\times G^{\rm op}\).
This is an exact factorization.
It does not say that the entries are finite sums of elementary tensors.

For example, use the displayed linear lift if \(B=A_0+\sum_{s=1}^d A_s g_s\) is given as a linear pencil in the chosen marks, with constant complex matrices of size \(l\)-by-\(k\).
Let \(D\) be the orthogonal projection in \(\mathbb C^{lk}\) onto the span of the vectorized \(A_s\), \(1\le s\le d\), in the indicated order.
Put \(Q_e=({\rm id}\otimes\tau)(Q)\), \(P_e=({\rm id}\otimes\tau)(P)\).
In summed trace,
\[
   \operatorname{rk}_{M^e}J\ \ge\ \operatorname{rk}_{M^e}(\mathcal P J_B)
       \ \ge\ \operatorname{Tr}_{lk}\big(D(Q_e\otimes P_e^{\mathsf T})\big).
                                                                    \tag{4}
\]
For a smallest fractional matrix of [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) the two constant matrices \(Q_e,P_e\) are positive definite.
If the coefficient span is full, the lower bound is the square of the nullity.

### What changes from the augmented derivative

For finitely generated \(G\), take a one-sided cocycle \(b:G\to L^2(M)\) with \(b(gh)=b(g)+g b(h)\).
Use the normal trace-preserving diagonal embedding
\[
                 \Delta(g)=g\otimes (g^{-1})^{\rm op}
\]
and its extension to the trace Hilbert spaces.
The corresponding two-sided derivation on a group element is
\[
                 \partial^\Delta(g)=(I\otimes g^{\rm op})\Delta(b(g)).
\]
For any finite fixed symmetric generating set, one has
\[
       \sup_{\substack{\operatorname{supp} X\subseteq B_n\\
                        \|X\|_{M}\le1}}
                 \frac{\|\partial^\Delta(X)\|_2}{n}\longrightarrow0 , \tag{5}
\]
where \(B_n\) is the word ball.
The same bound for the supremum also holds over rectangular matrices of arbitrary sizes with the \(L^2\) norm on the output of the derivative divided by the square root of the number of input columns.
The input norm is the regular operator norm.
Consequently on the **same column** \(Y_n\) of [C921](Yin_C_A0921_v1.md#a-fixed-universal-column) the two-sided derivative divided by \(n\) tends to zero in \(L^2\), while the one-sided derivative divided by \(n\) tends to the harmonic projection of the weighted generator values in \(L^2\).
A nonzero harmonic class separates the two limits.

## Argument

### The two kernel projections

We use the kernel argument of [C_F0216](Yin_C_F0216_v1.md#a-closable-derivation-respects-the-two-kernel-projections), spelling out its rectangular and bimodule scope.
Suppose \(A\subseteq M\) is a weakly dense unital star algebra, \(\mathcal H\) a Hilbert space with commuting normal unital left and right actions of \(M\), and \(\delta:A\to\mathcal H\) a derivation closable from \(L^2(M)\) to \(\mathcal H\).
For \(B\) over \(A\) the entrywise derivation is closable by testing each entry.
At \(t>0\) put \(r_t=(I+t B^*B)^{-1}\), \(h_t=(I+t B B^*)^{-1}\), \(f_t=B r_t\).
For the closed derivation one has
\[
             \bar\delta f_t=h_t\cdot\delta(B)\cdot r_t
                           -t f_t\cdot\delta(B^*)\cdot f_t.          \tag{6}
\]
To see this take \(c>1+t\|B\|^2\), \(a=I-(I+t B^*B)/c\) and approximate \(r_t\) by \(c^{-1}\sum_{j=0}^N a^j\).
The derivative norms of the nonconstant terms before division are bounded by \(j\|a\|^{j-1}\|\delta(a)\|_2\), with \(\|a\|<1\).
Thus the derivatives converge.
The product with \(I+t B^*B\) is \(I-a^{N+1}\) and the last power has derivative tending to zero.
Differentiating first at finite \(N\) gives the inverse rule in the limit.
Left multiplication by \(B\) and the identity \(I-t B r_t B^*=h_t\) give (6), without differentiating an adjoint by a star rule.

The inputs \(f_t\) tend to zero in norm as \(t\to\infty\), since \(\|f_t\|\le1/(2\sqrt t)\).
Both terms on the right of (6) are bounded in Hilbert norm.
Along integers every weak cluster point therefore lies in the weakly closed graph over zero, and must be zero.
Multiplying (6) by \(Q,P\) on the two sides gives the constant \(Q\cdot\delta(B)\cdot P\), since \(Qh_t=Q\), \(r_tP=P\) and \(Qf_t=f_tP=0\).
This proves its vanishing.

### Orthogonal Fourier spaces

For the group law the diagonal embedding is normal and trace preserving by the [tracial Hilbert space identification of C841](Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix).
The formula for \(\partial^\Delta\) is a derivation by the cocycle rule, using that \((ab)^{\rm op}=b^{\rm op}a^{\rm op}\).
Its value at \(g\) is supported on the orthonormal family
\[
                     h\otimes(h^{-1}g)^{\rm op}\quad(h\in G).
\]
The families for distinct \(g\) are disjoint.
If group polynomials tend to zero in \(L^2\), each coefficient tends to zero.
Any Hilbert norm limit of their derivatives therefore has zero projection onto each of these spaces and vanishes, since all the spaces together span \(L^2(M^e)\).
This is closability with the two regular actions.
Hence (2) holds for each such derivative.

### Generating all affiliated derivations

First suppose \(G\) is finitely generated.
Take a list of generators and the one-sided, unweighted Fox matrix of all relators in this list, interpreted as separate finite rows.
Let \(K\) be the intersection of their kernel projections.
The columns of \(K\) are the generator values of bounded-on-each-word cocycles \(b_j\) in \(M\), by [the word rule](Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix).
They are in particular square integrable for the finite trace.

For an arbitrary affiliated derivation put \(c(g)=(I\otimes(g^{-1})^{\rm op})\partial(g)\).
It satisfies \(c(gh)=c(g)+\Delta(g)c(h)\).
Its generator column therefore lies under \(\Delta(K)\), since the normal embedding carries the kernel projections and their meet to the corresponding ones and the affiliated equations place the left support under the meet.
Concretely, for each row \(F\) one has \(\Delta(F)c=0\) if and only if \(\Delta(F)c c^\dagger=0\).
It follows that
\[
                  \partial(g)=\sum_j \partial^\Delta_{b_j}(g)c_j
\]
where \(c_j\) are the entries of the generator column of \(c\).
The equality follows first on the generators from \(\Delta(K)c=c\), then on every word.
Since the outer actions commute with the right coefficients \(c_j\), (2) passes to all such derivations.

For arbitrary \(G\) and one fixed \(B\), restrict to the finitely generated subgroup containing its coefficients' group labels.
In the preceding argument its diagonal embedding takes values in the original \(M^e\).
The same generator decomposition works for the restricted derivation with coefficients in \(V\).
The Hilbert space argument for the bounded columns takes place first in the subgroup, and both kernel projections are unchanged under the normal subgroup embeddings by right cosets.
This proves (2) without a countability restriction on \(G\).
Apply [C922](Yin_C_A0922_v1.md#the-derivative) with the inclusion into \(U\) and the \(U\)-bimodule \(V\).
It proves (1), including uniqueness, and its necessity argument gives (2) over \(R\).
Inner derivations on either algebra use exactly the same elements of \(V\), proving the assertion on the quotient.

### Factoring the compressed row equations

Use [C841 on the conormal sequence](Yin_C_A0841_v1.md#the-conormal-sequence) with the bimodule \(V\).
Every column in the kernel of \(J\) over \(V\) gives the generator values of a derivation, and its image under \(J_B\) is the corresponding derivative of \(B\).
Vectorization of the two outer actions by \(Q,P\) gives exactly \(\mathcal P\).
In particular \(\mathcal P\) is an orthogonal projection, using transposition on the second matrix before passing to the opposite algebra.
Equation (2) therefore gives
\[
                        \mathcal P J_B (I-J^\dagger J)=0 .
\]
This proves (3).
The projections \(Q,P\) are in matrices over \(R\).
The separate embeddings into the product preserve their relative inverse constructions.
Both Jacobians have group-ring coefficients in the two factors, so the [matrix closure rule of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) places \(Y\) in the indicated ring.

For the indicated linear lift of a linear pencil the columns of \(J_B\) are the constant coefficient vectors.
Thus \(\mathcal P J_B\) and \(\mathcal P D\) have the same closed range.
Since \(\mathcal P D\) is a contraction, its rank bounds the summed trace of \(D\mathcal P D\) from above.
The product trace gives the displayed last term of (4).
The first inequality follows from (3).
At a smallest fractional witness both diagonal expectations are positive definite by [C912](Yin_C_A0912_v1.md#finite-relations-for-matrices), whose proof of that fact uses only the proper scalar subspace exclusion of C892 and right translations, independently of torsion.
For \(D=I\) the trace factors as the product of the two nullities, equal for a square matrix.

### Growth on common word balls

For a fixed one-sided Hilbert cocycle and a finite symmetric generating set,
\[
                  \max_{|g|\le n}\|b(g)\|_2=o(n).
\]
Indeed approximate its finitely many step vectors within \(\epsilon>0\) in \(\ell^2(G)\) by vectors supported in one finite ball of radius \(r\).
Along a shortest word of length \(h\) the sum of the left translates of these step vectors by the preceding prefixes differs from \(b(g)\) by at most \(h\epsilon\) in norm.
The supports of terms with prefix lengths differing by more than \(2r\) are disjoint, since those prefixes are at distance equal to the difference of lengths in the left invariant word metric.
If the approximating norms are at most \(C\), the squared norm of the approximating sum is at most \(h(4r+1)C^2\).
Divide by \(n\), after taking square roots, and let \(n\) tend to infinity before decreasing \(\epsilon\).

For a matrix with \(k\) input columns write \(X=\sum X_g g\).
The disjoint Fourier spaces give
\[
     \frac{\|\partial^\Delta(X)\|_2^2}{k}
        =\frac1k\sum_g \operatorname{Tr}(X_g^* X_g)\|b(g)\|_2^2
        \le \max_{|g|\le n}\|b(g)\|_2^2
\]
when \(\|X\|\le1\) and the support lies in the ball.
Here the norm on the left before division uses the summed trace.
This proves (5).
On the augmented side the proof of [C921 (1)](Yin_C_A0921_v1.md#differentiating-the-filter) gives \(L^2\) convergence also for square-integrable \(B\).
Indeed the normalized polynomial multipliers on \(B\) are contractions converging in measure to the projection off the inner column, so truncate \(B\) in \(L^2\) and use first the bounded case.
Since the full free norm bounds the regular norm, both conclusions apply to the same inputs.

## Current assessment

[Selected decision](#decision-reviewed-coarse-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:19 |
| status | open |
| reason | Verify extension of all two-sided affiliated derivations in the regular group representation and distinguish their behavior from one-sided tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary discrete groups, all coarse affiliated derivations, factorization of the compressed Jacobian for a finite presentation and the two growth tests at finite generation. |
| argument | [Argument](#argument) | Rectangular kernel argument in Hilbert bimodules, Fourier orthogonality, diagonal generation over affiliated coefficients, quotient factorization and support approximations along shortest words. |
| dependency | [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Necessary and sufficient conditions for extension through all relative inverses with values in an arbitrary unital bimodule. |
| dependency | [C_F0216](Yin_C_F0216_v1.md#a-closable-derivation-respects-the-two-kernel-projections) | Scalar kernel argument for closable coarse derivations, adapted here to rectangular matrices and general Hilbert bimodules. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | The two-sided Fox Jacobian, the diagonal representation with tracial embedding and the normalized word rule. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular and affiliated matrix inverses, and supports. |
| dependency | [C836](Yin_C_A0836_v1.md#inclusions) | Preservation of relative inverses and projections under the subgroup and tensor inclusions. |
| dependency | [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) | Proper scalar subspace exclusion and the common nullity for the minimal case of (4). |
| dependency | [C912](Yin_C_A0912_v1.md#finite-relations-for-matrices) | Positivity of the two expectations using only right translations and the scalar subspace assertion. |
| dependency | [C921](Yin_C_A0921_v1.md#decision-reviewed-linear-fox) | Exact column rule and bounded-input convergence, here extended by square-norm approximation. |
| support | [MSW17, Corollary 3.10](../literature/pdf/MSW17--arxiv-v2.pdf#page=19) | Comparison with kernel vanishing for free difference quotients at the maximal dimension hypothesis there. The proof here uses the separate closability argument of C_F0216. |

### Decision reviewed-coarse-extension

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:24 |
| status | proved |
| reason | Fourier orthogonality makes a set of generating derivatives closable. The kernel identity survives multiplication by arbitrary affiliated coefficients on the right, and the graph test gives extension including all singular inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary discrete groups, all coarse affiliated derivations, factorization of the compressed Jacobian for a finite presentation and the two growth tests at finite generation. |
| argument | [Argument](#argument) | Rectangular kernel argument in Hilbert bimodules, Fourier orthogonality, diagonal generation over affiliated coefficients, quotient factorization and support approximations along shortest words. |
| dependency | [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Necessary and sufficient conditions for extension through all relative inverses with values in an arbitrary unital bimodule. |
| dependency | [C_F0216](Yin_C_F0216_v1.md#a-closable-derivation-respects-the-two-kernel-projections) | Scalar kernel argument for closable coarse derivations, adapted here to rectangular matrices and general Hilbert bimodules. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | The two-sided Fox Jacobian, the diagonal representation with tracial embedding and the normalized word rule. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular and affiliated matrix inverses, and supports. |
| dependency | [C836](Yin_C_A0836_v1.md#inclusions) | Preservation of relative inverses and projections under the subgroup and tensor inclusions. |
| dependency | [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) | Proper scalar subspace exclusion and the common nullity for the minimal case of (4). |
| dependency | [C912](Yin_C_A0912_v1.md#finite-relations-for-matrices) | Positivity of the two expectations using only right translations and the scalar subspace assertion. |
| dependency | [C921](Yin_C_A0921_v1.md#decision-reviewed-linear-fox) | Exact column rule and bounded-input convergence, here extended by square-norm approximation. |
| support | [MSW17, Corollary 3.10](../literature/pdf/MSW17--arxiv-v2.pdf#page=19) | Comparison with kernel vanishing for free difference quotients at the maximal dimension hypothesis there. The proof here uses the separate closability argument of C_F0216. |
| review | [R881](../audits/reviews/Yin_R_A0881_v1.md#finding) | Independent verification of all groups and affiliated solutions, exact factorization, the product of nullities in full span and its square in the preceding smallest fractional case, and the two growth tests. |
