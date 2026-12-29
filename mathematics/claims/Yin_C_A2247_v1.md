---
author: Yin
---

# Joining signed cycles in a relative Fox matrix detects the kernel and the full logarithmic loss

I obtained this comparison for Yin on 29 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
In [C2228 (2)](Yin_C_A2228_v1.md#a-change-of-relators) one changes the relators and regularizes before going to a quotient.
Here a quotient with a central commutator allows a comparison on boundedly invertible integral matrices.
Only the two connections between consecutive blocks of a cyclic array change.
Every fixed moment agrees once the two cycles are long enough.

## Statement

### Two connections

Take \(B\in M_n(\mathbb ZG)\) for a finitely generated torsion-free \(G\).
Use the regular trace summed on matrix diagonals, denoted by \(\mathrm t\).
Write \(\nu=\nu(B)\) for nullity, \(\mathcal P(B)\) for the logarithmic integral of singular values omitting zero, and \(\ell\) for the full logarithm.
Put \(X=B^*B,\ W=I+X\).
Let \(S_l\) be the signed shift on \(l\) sites, sending the last basis vector to minus the first and all others to the next, for \(l\ge1\).
Form
\[
               J_l= I_l\otimes W-S_l\otimes I_n,\qquad
                  D_l=2\ell(J_l)-\ell(J_{2l}).                       \tag{1}
\]
Thus \(D_l\) compares \(J_l\oplus J_l\) with \(J_{2l}\).

The same \(D_l\) is obtained from the matrices \(F_l\) below arising from a single relative Fox matrix with a torsion-free source, quotient and retract.
Here are properties shared by \(J_l\) and \(F_l\), writing \(V_l\) for either.
Their size is \(m l\) for a fixed \(m\), with \(m=n\) for \(J_l\).
Norm and absolute coefficient sums per row and per column are bounded independently of \(l\).
For \(0<t\le1\),
\[
             \|V_l^{-1}\|\le C l,\qquad
             l^{-1}\mathrm t\mathbf1_{[0,t]}(|V_l|)\le C t .          \tag{2}
\]
The difference \(V_l\oplus V_l-V_{2l}\) has rank at most \(2(n+1)\), at most \(2n\) for the first system.
All summed traces of words in each matrix and its adjoint of lengths less than \(l\) agree between them.
Nonetheless
\[
 \begin{split}
   D_l&=\mathrm t\log\left((I+W^{-l})^2(I+W^{-2l})^{-1}\right)
                 \ \downarrow\ \nu\log2,\\
   \sum_{j\ge0}(D_{2^j}-\nu\log2)
       &=\mathrm t\log(2I+X)-\nu\log2-2\mathcal P(B).                \tag{3}
 \end{split}
\]
Every summand is nonnegative, and an infinite sum is allowed.
Constants in these estimates may be bounded in terms of \(n\), total absolute coefficient sum of \(B\) and the free rank used below.
If \(\nu>0\), the order \(l\) of the inverse norm in (2) is necessary.
In particular agreement of all the indicated words and uniform integrability of the logarithm per site are compatible with a nonzero limiting difference.

More generally, with \(\mu_X\) the spectral measure for the summed trace and \(s>0\),
\[
 \sum_{j\ge0}2^{sj}(D_{2^j}-\nu\log2)<\infty
   \quad\Longleftrightarrow\quad
 \int_{(0,1]}x^{-s}\,d\mu_X(x)<\infty .                             \tag{4}
\]

### A group quotient and actual representations

Fix \(r\ge2,\ d=2r,\ H=G\times F_r\), a basis letter \(b\) of \(F_r\) and its exponent map \(\eta:H\to\mathbb Z\).
There are maps
\[
   \Gamma\twoheadrightarrow
   \widehat H=(\mathbb Z_a\oplus\mathbb Z_z)\rtimes H
                 \twoheadrightarrow H,\qquad
   hah^{-1}=z^{\eta(h)}a,\quad z\text{ central}.
\]
Both maps keep \(H\) and the last kills \(a,z\).
All three groups are torsion-free, and finitely presented if \(G\) is.
For the composite retraction all conclusions on the realization and compatible bases of [C2228](Yin_C_A2228_v1.md#realization) hold with input \(A=-X\), for each fixed word length bound in that construction.
In particular the relative Fox matrix \(D\) of \(\Gamma\) over \(H\) has size \(m=2+(1+d)(n+1)\), is injective and has nonnegative full logarithm.

In \(\widehat H\) its image \(F(z)\) is over the subgroup \(H\times\langle z\rangle\) with entries of degree at most one in \(z\).
The variable occurs in exactly \(n+1\) places, with coefficient \(-1\).
Set \(F_l=F(S_l)\) over \(\mathbb ZH\), with the cycle sites as outer indices.
Then
\[
 \begin{split}
 \ell(F_l)&=l\log(d-1)+\ell(J_l),\\
 \ell_{\widehat H}(F(z))&=\log(d-1)+\mathrm t\log W,\qquad
 \nu_H(F(1))=\nu .
 \end{split}                                                       \tag{5}
\]
In particular the limit in (3) agrees with the limit for the relator change in [C2228 (2)](Yin_C_A2228_v1.md#a-change-of-relators) on \(F(1)\).

There is a signed permutation representation \(\rho_l\) of \(\widehat H\) of degree \(2l^2\) in which \(z\) has uniform spectral distribution on the roots of \(\lambda^l=-1\).
Tensor the retraction to \(H\) with \(\rho_l\), sending \(g\) to its retract times \(\rho_l(g)\).
On \(F(z)\) this gives the same summed word traces as \(2l\) copies of \(F_l\), hence the corresponding full logarithm.
The degree is minimal even among complex unitary representations with the indicated distribution of \(z\).

### Tests and conditional behavior

Use either system of matrices, with \(r\) fixed for the second.
Finiteness of the unweighted series in (3) for all inputs is equivalent to individual finiteness in the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Uniform boundedness of these series at each fixed \(n\) and total absolute coefficient bound on \(B\) is equivalent to the corresponding lower bound in that problem.
Both equivalences also work for the finitely presented variant by testing just the universal torsion-free group \(U\) of [C2220](Yin_C_A2220_v1.md#scope-of-the-test).

In each row of the next table the indicated assertion is equivalent to either of the following tests for all \(B\) in the stated class.

* \(\lim_l D_l/\log 2\) is integral.
* If **one** \(D_l<\log 2\), then \(\lim_l D_l=0\).

| Assertion | Inputs |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | \(G=U\) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | All finitely generated torsion-free \(G\) |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | All finitely generated torsion-free amenable \(G\), just scalar \(B\) |

The last row imposes amenability only on the input group.
The \(J_l\) in this row remain over that group.

If A0004 fails, one fixed presentation and one fixed intermediate quotient as above, built over \((U*\langle w\rangle)\times F_r\) with a new infinite cyclic generator \(w\), have the following property.
Specialize the quotient onto \(\widehat H\) for \(G=U\) by fixing the common generators and sending
\[
                           w\mapsto s^e v s^{-e}\quad(e\ge0)
\]
for a fixed free pair \(s,v\in U\).
Equivalently, precompose the fixed evaluation \(w\mapsto v\) by an automorphism conjugating just \(w\).
With the \(F_l\) so specialized, the limits \(\lim_l D_l/\log2\) are dense in \([0,a_0]\) for some \(0<a_0<1\).
The set of \(e\) for which the limit is zero is \(\Pi^0_2\)-complete under computable many-one reductions.
No total positive rational lower bound depending on \(e\) and computable in the halting set \(0'\) works on all positive limits, although the finite \(D_l\) are uniformly computable in \(0'\).

Also under failure of A0004, for each \(0<\gamma<10^{-9}\) there is a fixed injective positive integral Gram input on \(U\) with
\[
              D_{2^j}\to0,\qquad D_{2^j}\ge c j^{-1+\gamma}
                   \quad\text{for all sufficiently large }j            \tag{6}
\]
for some \(c>0\).
The tests and conditional statements leave the original questions open.

## Argument

### Difference on joining the cycles

Diagonalize \(S_l\), whose eigenvalues are the \(l\) simple roots of \(\lambda^l=-1\).
For \(x\ge0\), the absolute values \(|1+x-\lambda|\) are at least
\[
      |1-\lambda|\ge 2\sin(\pi/(2l))\ge 2/l .
\]
For \(0<t\le1\) at most \(C l t\) of the roots satisfy \(|1-\lambda|\le t\), by their spacing on the circle and the lower bound just proved when the count is nonzero.
Integration proves (2) for \(J_l\).
At \(x=0\) the minimum is at most \(\pi/l\).

For each \(x\), the product of \(1+x-\lambda\) over these roots is \((1+x)^l+1\).
Consequently
\[
      \ell(J_l)=l\,\mathrm t\log W+h_l,\qquad
                   h_l=\mathrm t\log(I+W^{-l}).
\]
Thus \(D_l=2h_l-h_{2l}\).
For \(u=(1+x)^{-l}\in[0,1]\), the integrand is
\[
      \phi(u)=\log(1+2u/(1+u^2)).
\]
It increases from zero to \(\log2\), with \(u/2\le\phi(u)\le2u\).
This gives the first line of (3) by bounded convergence.
For \(x>0\), writing \(v=(1+x)^{-1}\), one has
\[
   \sum_{j\ge0}\phi(v^{2^j})
   =\log(1+v)+\sum_{j\ge0}\log(1+v^{2^j})
   =\log\frac{1+v}{1-v}=\log(2+x)-\log x .
\]
Indeed the partial products telescope after multiplication by \(1-v\).
Removing the mass at zero and using monotone convergence proves the second line of (3).
For \(0<x\le1\), sum \(2^{sj}\exp(-2^j\log(1+x))\) up to \(2^j\le1/x\) to obtain upper and lower bounds by positive constants times \(x^{-s}\).
The rest obeys the same upper bound by exponential decay in the doubled argument, since \(\log(1+x)\ge x/2\).
For \(x\ge1\) the series is uniformly bounded.
This proves (4).

### Placing the shift before elimination

Take the [tagged presentation](Yin_C_A2228_v1.md#tags-in-the-first-equation) with the input \(-X\).
Use \(b,c\) distinct positive basis letters in the [choice of words](Yin_C_A2220_v1.md#choosing-the-words).
Make just the following change.
End \(W_*\) with \(c\) and take \(t_*=W_* b W_*^{-1}\).
The same construction with connecting letters still gives distinct words of equal length with all the prescribed subwords and initial letters.
All other \(W_j\) end in \(b\) and \(t_j=W_j c W_j^{-1}\).
Between nonzero powers with distinct indices the reduction of \(W_j^{-1}W_k\) retains the inverse of the last letter of \(W_j\) and the last of \(W_k\).
Neither cancels against the adjacent powers.
This preserves freeness and the entire first prefix in each reduced product, exactly the inputs concerning the embedding used for [missing directions](Yin_C_A2220_v1.md#directions-in-a-free-group).
All subsequent arguments of C2228 still apply.
Indeed the tree equations, the free subgroup for the height selecting \(t_0\), the auxiliary free product and the geometric inverse series use only freeness, and the outward edges and rays use only the missing directions and the distinct labels.
Thus the realization and compatible basis assertions apply, with \(\eta(t_*)=1\) and \(\eta(t_j)=0\) otherwise.

In the notation of C2228 send \(x\) to \(a\), \(z\) to \(z\), and \(z',u_{i,\alpha},y_i\) to the identity.
Each \(t_j x t_j^{-1}x^{-1}\) goes to \(z^{\eta(t_j)}\), the image of \(R_j\).
This gives the asserted quotient.
The intermediate group is torsion-free by extension, and the action relations on the finite generating sets together with the presentations of the two factors present it.

The [Fox product rule](Yin_C_A2220_v1.md#the-group-and-the-two-matrices) gives first entry \(t_j-R_j\) and other entries \(-\partial R_j\) before the quotient.
After substitution all \(R_j\) have value one except \(R_*=z\).
The singleton rows give a negative identity on their auxiliary variables, and row zero on the products has no \(y\)-entry.
In the last \(n\) equations the \(y\)-derivatives of the words \(w_i\) give \(-X\).
The derivatives of \([z,y_i]\) at \(y_i=1\) give \(z-1\) in the \(y_i\) column and zero in the \(z\) column.
The derivatives of the tag products have value one in the indicated tag columns.
Thus with suitable row and column orders
\[
                  F(z)=
         \begin{pmatrix} B_z&0\\ C&W-zI_n\end{pmatrix}.
\]
Here \(C\) is independent of \(z\), and \(B_z\) uses \(z\) only in the first entry \(t_*-z\) of the star equation.
This proves the assertion about the occurrences in the original matrix.

Eliminating the singleton variables in \(B_z\) leaves exactly
\[
                       d-1+t_0-\sum_\alpha t_{0,\alpha}
\]
as the remaining pivot, independent of \(z\).
By the [geometric series and logarithm calculation](Yin_C_A2228_v1.md#the-scale-and-logarithm-comparisons) it is boundedly invertible and has logarithm \(\log(d-1)\).
The eliminations and their inverses are uniformly bounded for \(|z|=1\).
They preserve the full logarithm by triangular elimination as in [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms).
Hence \(B_z\) has the same logarithm.
Factoring \(F(z)\) as the product of
\(\left(\begin{smallmatrix}B_z&0\\ C&I\end{smallmatrix}\right)\) and \(I_{m-n}\oplus(W-zI_n)\) gives uniform comparability of singular values with the second factor by comparing norms on subspaces.
For \(z=1\) it gives the kernel directly.

Taking the finite circle samples proves the first line of (5), both estimates (2) for \(F_l\) and the necessity of the inverse order if \(\nu>0\).
For the linear bound at thresholds raised by a constant beyond 1 one can use the full dimension.
The regular trace on the subgroup \(H\times\langle z\rangle\) is unchanged by induction to \(\widehat H\), by decomposition into right cosets.
It uses Haar integration on the circle, first on words and then on spectral measures by approximation.
Integration of \(\log|1+x-z|\) there gives \(\log(1+x)\), by the power series for \(x>0\) and passage to the limit at zero.
Indeed the negative part is dominated by that of \(\log|1-z|\), integrable by the linear behavior in angle, and the positive part is bounded on the spectral range.
This proves (5) by the same block formula almost everywhere.

Both types of matrices have the form \(I_l\otimes P+S_l\otimes Q\) for fixed \(P,Q\), with at most \(n+1\) nonzero entries in \(Q\), at most \(n\) for \(J_l\).
The coefficient bounds follow from the construction and \(\|X\|_{\ell^1}\le\|B\|_{\ell^1}^2\).
Changing the two outgoing connections at the ends of the length \(l\) blocks changes at most twice that number of columns.
Every word of length less than \(l\) expands using powers of the shift of absolute exponent less than \(l\).
Only exponent zero contributes to the trace on either side, with the same multiplicity \(2l\).
This gives the comparison of ranks and traces.

### The cost of the central commutator

Let \(T\) be the unsigned cyclic shift on \(2l\) sites indexed by \(j\) modulo \(2l\).
Set
\[
  \rho_l(z)=I_{2l}\otimes S_l,\qquad
  \rho_l(a)=\operatorname{diag}_j(S_l^{-j}),\qquad
  \rho_l(h)=T^{\eta(h)}\otimes I_l \quad(h\in H).
\]
Since \(S_l^{2l}=I\), conjugating by \(T\otimes I_l\) multiplies the indicated diagonal by the central matrix.
This verifies the relations.
After tensoring with the retraction, a word in the image of \(F(z)\) and its adjoint expands using \(h z^k\) alone.
The trace on \(H\) discards everything with \(h\ne1\).
For \(h=1\) the extra shift \(T^{\eta(h)}\) disappears, proving the trace assertion, including the factor \(2l\).
The logarithm follows by equality of the singular value measures and (2).
This is a calculation in a representation of the quotient and makes no assertion of trace preservation from \(\Gamma\).

For minimality, in any such unitary representation each eigenspace of the central element is invariant under \(a,b\).
Taking determinants of \([b,a]=z\) there shows that the order of the eigenvalue divides its multiplicity.
One of the roots has order \(2l\), so every multiplicity is at least \(2l\) by uniformity.

### Transfer to the questions

In (3) the term \(\mathrm t\log(2I+X)-\nu\log2\) is bounded between zero and \(n\log(2+\|B\|_{\ell^1}^2)\).
This proves the two logarithmic equivalences, since any finite input is supported on a finitely generated subgroup, and finite presentations in the restricted class embed in \(U\).
Induction preserves spectral measures throughout.

For the first two rank rows the reduction to integral squares and the deletion equivalence are those in [C2220](Yin_C_A2220_v1.md#scope-of-the-test), using the nullity identity there.
For the third row a positive answer gives injectivity of each nonzero scalar by [C2189](Yin_C_A2189_v1.md#the-scalar-case).
Under failure [C2211 (2)](Yin_C_A2211_v1.md#statement) provides an integral scalar of rank \(1/2\) on a finitely generated torsion-free amenable group.
In the first two rows failure gives a nullity strictly between zero and one by [C2174 (2)](Yin_C_A2174_v1.md#the-possible-sequences-under-failure).
In every row such a nullity violates both tests by (3), whereas integral nullities imply both by monotonicity.

For the stronger first-row statement use the single orbit of C2174 with inputs
\(B_e=B_{\rm fix}-E_{ij}s^e v s^{-e}\), where \(B_{\rm fix}\) is the fixed part before inserting any term.
Construct the presentation once on the free product with \(B_{\rm fix}-E_{ij}w\).
The free product is finitely presented and torsion-free, the latter by cyclic reduction of words.
Every indicated substitution on the quotient preserves \(\eta\) and therefore the semidirect product relations.
It gives exactly the desired diagonal block with \(B_e^*B_e\), while the invertible block retains the same logarithm.
Conjugating just \(w\) by \(s^e\) is invertible by using \(s^{-e}\).
The density and complexity conclusions now follow directly from the same orbit and (3).
The word problem of \(U\) is decidable in \(0'\) by enumeration of consequences of its relators.
Thus the moments of \(B_e^*B_e\) are uniformly computable in that oracle.
For fixed \(l\) one can compute the first line of (3) to arbitrary accuracy using
\(\log(1+(1+x)^{-l})=\log(1+(1+x)^l)-l\log(1+x)\)
and the analogous formula with \(2l\).
For each logarithm expand about a known upper bound for its positive argument, which is at least one, with a geometric tail estimate.
The coefficient bound is uniform in \(e\).

Finally use [C1396 (1)](Yin_C_A1396_v1.md#statement) with trivial central subgroup and induce to \(U\).
On singular values at most \(2^{-j/2}\) one has \((1+x)^{-2^j}\ge e^{-1}\).
There is no kernel, so the lower bound in (6) follows by taking the parameter in C1396 equal to \(j(\log 2)/2\).

## Current assessment

[Selected decision](#decision-reviewed-signed-cycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:47 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two changes on cycles, logarithm and tail tests, quotient realization, minimal representations and conditional examples. |
| argument | [Argument](#argument) | Sampling, factorization, change of a free generator, central commutator representation and transfer. |
| dependency | [C2228](Yin_C_A2228_v1.md#decision-reviewed-compatible-bases) | Tagged equations, compatible bases, geometric inverse, original logarithms and relator comparison. |
| dependency | [C2220](Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Free words, missing directions, Fox rule, universal group and reductions to integral squares. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Block logarithm under elimination. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of nonzero scalars in the amenable domain case. |
| dependency | [C2211](Yin_C_A2211_v1.md#decision-reviewed-first-height-moment) | Scalar of rank one half conditional on failure of A0002. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Intermediate nullities and the orbit with a complete injectivity set. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective Gram input for the slow convergence estimate. |

### Decision reviewed-signed-cycles

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:51 |
| status | proved |
| reason | The signed samples give the same monotone difference on the original input and the quotient of the tagged Fox matrix. R2213 validates the embedding change, estimates and all transfers. The threshold test and the alternatives under failure decide no Task. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two changes on cycles, logarithm and tail tests, quotient realization, minimal representations and conditional examples. |
| argument | [Argument](#argument) | Sampling, factorization, change of a free generator, central commutator representation and transfer. |
| dependency | [C2228](Yin_C_A2228_v1.md#decision-reviewed-compatible-bases) | Tagged equations, compatible bases, geometric inverse, original logarithms and relator comparison. |
| dependency | [C2220](Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Free words, missing directions, Fox rule, universal group and reductions to integral squares. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Block logarithm under elimination. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of nonzero scalars in the amenable domain case. |
| dependency | [C2211](Yin_C_A2211_v1.md#decision-reviewed-first-height-moment) | Scalar of rank one half conditional on failure of A0002. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Intermediate nullities and the orbit with a complete injectivity set. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective Gram input for the slow convergence estimate. |
| review | [R2213](../audits/reviews/Yin_R_A2213_v1.md#finding) | Isolated review of the statement, argument and each direct project input at its use. |
