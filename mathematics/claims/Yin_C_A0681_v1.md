---
author: Yin
---

# Faithful modular ranks and evaluation at two on a hyperlinear nonsofic group and all its powers

A delegated researcher for Yin constructed the finite central covers and compatible ranks on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S22](../strategies/Yin_S_A0022.md#heights-on-the-normal-subgroup).
I use the [extension theorem of C679](Yin_C_A0679_v1.md#statement) independently in the free factors and apply the bordered matrix argument of [C663](Yin_C_A0663_v1.md#completed-rational-evaluations) to [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
This application uses convergence without the summed inequality.
The distinction is important since even a single negative determinant has not been excluded on this group.

## Statement

Let \(P=\Gamma\rtimes F_2\) be [the explicit hyperlinear nonsofic group of C467](Yin_C_A0467_v1.md#the-group).
Use its central involution \(j\) and its two automorphisms given by \(Y,\Delta\), with \(\Delta\) denoting the matrix called \(D\) there.
For every integer \(r\ge1\) set \(G=P^r\) and use either the whole group or, for \(r=1\), the additional choice of its negative central summand.
Write \(e=1\) or \(e=(1-j)/2\) respectively.
On \(e\mathcal N(G)\) and on the corresponding algebra for \(\Gamma^r\), use the regular group trace normalized by the trace of \(e\), summed on matrix diagonals.
Use left convolution and let \(\operatorname{rk}_e(X)\) be the resulting trace of the range projection of \(eX\).

At each \(a\ge1\) use the coefficient ring \((\mathbb Z/2^a\mathbb Z)G\) in the full case and its quotient by \(1+j\) in the negative case.
There are faithful, adjoint-invariant Sylvester matrix ranks \(r_a\) on these rings with the following properties for every rectangular integral group-ring matrix \(X\).
We write \(r_a(X)\) for the value on its reduction in the corresponding ring.
\[
 \begin{split}
       b\,r_b(2^{b-a}X)&=a\,r_a(X) \qquad(b\ge a),\\
       r_a(X)&\uparrow\operatorname{rk}_e(X),\\
       a r_a(X)-(a-1)r_{a-1}(X)&\uparrow\operatorname{rk}_e(X).
 \end{split}                                                        \tag{1}
\]
The term at zero is taken to be zero.
In particular, on **every** finite power \(G=P^r\),
\[
                     \mathrm{EF}_2(G) \text{ holds},\qquad
                  \mathbb F_2 G\text{ is stably finite}.              \tag{2}
\]
Here \(\mathrm{EF}_2\) includes analytic invertibility of every integral square pivot invertible modulo two and equivalence of the two zero tests in A0008.
There is no determinant hypothesis on \(P\) or on its powers.
We give no implication at odd primes.

## Argument

### Models of the kernel

First use \(r=1\).
A model \(\rho\) assigns signed permutation matrices of a common size \(N\) to \(\Gamma\), with \(\rho(1)=I\), and is extended linearly entrywise.
In the full case use permutation matrices.
The models will be local embeddings in finite groups on an increasing sequence of finite sets exhausting \(\Gamma\), followed by the full regular representation or its negative summand at the image of \(j\).
In the negative case the basis consists of normalized differences on the two-element cosets.
In each case every fixed multiplication holds eventually and the normalized matrix traces of the group labels eventually agree with the trace on \(e\).
Write \(T_s\rho=\rho\circ\alpha_{s^{-1}}\) for the action of a free generator \(s\) on a model, using the given action \(\alpha\) of the free group.

For an integral matrix \(D\) over the kernel we seek convergence of all the numbers
\[
        r_{a,\rho}(D)
             =\frac{\log_2|\operatorname{im}(\rho(D)\bmod 2^a)|}{aN}  \tag{3}
\]
and invariance of the limits under \(T_y,T_d\).
Images here and below are on column vectors over the residue ring.

### A double cover

For an integer matrix \(M\), possibly rectangular, write
\[
 u_a(M)=\log_2|\operatorname{im}(M\bmod 2^a)|,\qquad
 u_0(M)=0,\qquad
 R_a(M)=u_a(M)+\sum_{b=1}^{a-1}2^{a-1-b}u_b(M)
 \quad(a\ge1).
\]
Here none of these numbers is divided by the model size.
For any two integer matrices \(C,E\) of the same shape put
\[
       \widetilde M=\begin{pmatrix} C&E\\ E&C\end{pmatrix},
       \qquad U=C+E,\qquad V=C-E.
\]
Then
\[
                       R_a(\widetilde M)\ge2R_a(U).
                       \tag{4}
\]
To prove this, use the integral coordinate change \((x,y)\mapsto(x+y,y)\) on inputs and outputs, or use \((x,y)\mapsto(x-y,y)\).
These give, respectively,
\[
           \begin{pmatrix}U&0\\ E&V\end{pmatrix},
             \qquad \begin{pmatrix}V&0\\ E&U\end{pmatrix}.
\]
Thus
\[
            e_a=u_a(\widetilde M)-u_a(U)-u_a(V)
\]
is the base-two logarithm of the image size of the map from the kernel of \(U\) to the cokernel of \(V\) given by \(E\), all modulo \(2^a\).
Indeed the projection of the triangular image onto its first component has image \(\operatorname{im}U\), and the fiber over zero in the second component is \(E(\ker U)+\operatorname{im}V\).
The same description applies with \(U,V\) exchanged.
In particular \(e_a\ge0\), and the two images are killed by two since \(2E=U-V\).

Let \(K_a(U)\) denote the reduction modulo two of the kernel of \(U\) modulo \(2^a\), a vector space over \(\mathbb F_2\).
If \(U\) has \(m\) columns, then
\[
                \dim K_a(U)=m-u_a(U)+u_{a-1}(U).
\]
Indeed the kernel of reduction on the solution group consists of twice the solutions at level \(a-1\).
We have \(K_1(U)=K_1(V)\).
For \(a\ge2\) take \(x\in\ker(U\bmod 2^a)\) and ask whether
\(Vy=Ex\bmod 2^{a-1}\).
The obstruction takes at most \(2^{e_{a-1}}\) values by the preceding image calculation at level \(a-1\).
On its kernel the vector \(x+2y\) belongs to \(\ker(V\bmod 2^a)\) and has the same reduction modulo two as \(x\).
Thus the codimension of \(K_a(U)\cap K_a(V)\) in \(K_a(U)\) is at most \(e_{a-1}\), since reducing a subgroup cannot increase its index in the image.
The reverse bound in \(K_a(V)\) follows by solving \(Uy=Ex\bmod 2^{a-1}\) and using \(x-2y\).
Consequently
\[
        |u_a(U)-u_a(V)|\le\sum_{b<a}e_b,\qquad
        u_a(\widetilde M)-2u_a(U)\ge e_a-\sum_{b<a}e_b.
\]
The first estimate follows by summing the bounds on the successive differences, taking indices \(b\ge1\).
For each \(b<a\) the coefficient of \(u_b\) in \(R_a\) is the sum of the coefficients at larger indices.
Hence the weighted sum of the second estimates is at least \(e_a\), proving (4).

Apply this to a surjection \(G'\to G\) of finite groups with central kernel \(\{1,z\}\) of order two.
For the negative summand require a central involution \(j'\) mapping to the specified nontrivial involution of \(G\).
In the ordinary regular action choose a lift of each basis element, then the second lift by translation by \(z\).
In the negative action choose the normalized difference at a lift of each represented pair, then its translate by \(z\).
These two differences use distinct pairs since \(j'\) is outside the kernel.
In either case left translation commutes with the swap given by \(z\), and on the sums of paired basis vectors acts by the corresponding matrix on the base.
Thus every integral matrix evaluated above has the form \(\widetilde M\) after grouping the first and second lifts, with \(U\) equal to its evaluation below.
The model size doubles.
It follows from (4) that \(R_a\) divided by the model size cannot decrease on passing to the cover.
This also holds for any finite central kernel of two-power order by factoring it into kernels of order two.
Indeed a nontrivial finite abelian two-group contains an element of order two by taking a power of a nonidentity element, and all intermediate quotients retain the involution whenever its final image is nontrivial.

### A family of central quotients

Use \(E_A,z_A,R,\epsilon,L\) from [the construction of C467](Yin_C_A0467_v1.md#the-group).
Write \(\Delta=\operatorname{diag}(1,t^{-1},1)\) for its dilation matrix, keeping \(D\) for integral coefficient matrices.
For large \(n\) use the finite ring
\[
         A_n=(\mathbb Z/2^n\mathbb Z)[t]/(t^{6n+1}-1)
\]
and its additive map \(\beta_n:A_n\to\mathbb Z/2^n\mathbb Z\) given on the cyclic basis by
\[
       t^k\longmapsto 2^{n+k}\quad(-n\le k<0)
\]
and zero on all other basis elements.
For a Laurent polynomial \(v\) supported on \([-n,n]\) this sends the reduction of \(v\) to \(2^n\epsilon(v)\bmod 2^n\).
For \(B\) an integer with \(\lfloor n/4\rfloor-1\le B\le\lfloor n/2\rfloor+1\), set
\[
\begin{split}
      W_0(B)&=\{x\in A_n:\beta_n(t^k x)=0\text{ for }-B\le k\le B\},\\
      W(B)&=\ker\beta_n\ \oplus W_0(B)\oplus W_0(B),\\
      G_n(B)&=E_{A_n}/z_{A_n}(W(B)).
\end{split}
\]
All three summands in \(W(B)\) are additive subgroups.
The coordinate matrices \(Y,\Delta\) of C467 define automorphisms of \(E_{A_n}\) by reduction of the ring action.
We have
\[
        Y W(B)=W(B),\qquad
        W(B+1)\subseteq\Delta W(B)\subseteq W(B-1)
        \tag{5}
\]
when \(B\) is in the interval \(I_n=[\lfloor n/4\rfloor,\lfloor n/2\rfloor]\cap\mathbb Z\).
Indeed \(Y\) acts by
\((u,v,w)\mapsto(u+t^{-1}w,-w,v-w)\), and \(t^{-1}W_0(B)\subseteq\ker\beta_n\) for \(B\ge1\).
The inclusion is equality for \(Y\) by finiteness and injectivity.
For \(\Delta\), shifting the interval of exponents by one gives (5).

Fix once and for all lifts in \(E_R\) of the elements of \(\Gamma\), using \(I_3\) for \(1\) and \(z_R(t^{-1}e_1)\) for \(j\).
Reduce the lifts and project to \(G_n(B)\).
These assignments are local embeddings on every fixed finite test for all large \(n\), uniformly for the indicated \(B\), including the two extra endpoints.
As in [the finite local embeddings of C467](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel), a fixed matrix outside \(z_R(R^3)\) stays outside \(z_{A_n}(A_n^3)\) because a failed equality has some fixed nonzero coefficient and all occurring exponents are eventually distinct modulo \(6n+1\).
For a fixed \(v\in R^3\), membership of its reduction in \(W(B)\) agrees eventually with \(v\in L\).
For the first coordinate this follows from the evaluation formula for \(\beta_n\).
For the other coordinates, the supports of \(t^k v_i\) stay in \([-n,n]\) throughout \(|k|\le B\).
If \(\epsilon(v_i)=0\) all these tests vanish.
If \(\epsilon(v_i)\ne0\), then \(2^{-B}\epsilon(v_i)\) is nonintegral for all sufficiently large \(n\), so the test at \(k=-B\) fails.
Applying the argument to lift differences and product errors proves the local embedding assertion.
It also shows that the image of \(j\) is a central involution of order two, directly given by the first coordinate with \(\beta_n(t^{-1})=2^{n-1}\).

Let \(\rho_{n,B}\) be the regular model from this projection, using either the full regular action or its negative summand.
For every fixed finite list the models meet the exact tests eventually, by also separating all tested labels from \(1,j\) when distinct.
The same is true with \(\Delta W(B)\) in place of \(W(B)\) by (5).
On that list \(T_y\rho_{n,B}\) agrees, up to simultaneous signed permutation conjugacy, with \(\rho_{n,B}\).
In fact \(Y^{-1}\) is an automorphism of the finite quotient fixing the involution, and applying it to the lift of any fixed label agrees with the chosen lift of the transformed label modulo a fixed element of \(z_R(L)\) before reduction.
That error therefore vanishes in the quotient eventually.
For \(T_d\rho_{n,B}\) the same reasoning identifies the transformed model with the one from the subgroup \(\Delta W(B)\), since \(\Delta^{-1}\) induces an isomorphism from that quotient to \(G_n(B)\).
Both isomorphisms preserve the regular bases up to signs on the negative summand.

### One choice for all levels

For a fixed \(D\) with \(l\) columns and a fixed \(a\), write \(F_{n,B}\) for \(R_a(\rho_{n,B}(D))\) divided by the model size.
It lies between zero and \(l(a+\sum_{b<a}b2^{a-1-b})\).
It is nondecreasing in \(B\) by the double-cover argument, as all the covering kernels are central abelian groups of two-power order.
By (5) the analogous number for \(T_d\rho_{n,B}\) lies between \(F_{n,B-1}\) and \(F_{n,B+1}\) for all sufficiently large \(n\).
For \(T_y\rho_{n,B}\) it equals \(F_{n,B}\).
The uniform mean over \(I_n\) of the absolute changes under either generator thus tends to zero, since
\[
       \sum_{B\in I_n}(F_{n,B+1}-F_{n,B-1})
                  \le 2l\left(a+\sum_{b<a}b2^{a-1-b}\right).
\]
The triangular relation between \(R_a\) and \(u_a\) has leading coefficient one.
For any fixed \(a\), inverting it by subtraction uses only finitely many fixed coefficients.
Thus the same convergence of mean absolute changes holds for (3) at \(2^a\).

Exhaust the countable set of pairs \((D,a)\) by finite lists.
At step \(i\) take an increasing \(n\) large enough for the \(i\)-th exact model test and for the sum of these means on the list and both generators to be less than \(1/i\).
Some \(B\in I_n\) attains at most that sum.
Along this sequence pass to a common convergent subsequence of all the bounded numbers (3) at the prime two.
The limits are invariant under the generators on all matrices, hence also under their inverses by changing the tested matrix, and under the whole action.
In particular the sums and subsequences used here do not require any estimate uniform in \(a\).

The double-cover inequality is specific to the residue characteristic.
For odd \(\ell\), take \(C=E=(1)\).
Then \(U=(2)\) has rank one modulo \(\ell\) and the two-by-two matrix also has rank one, with twice the model size.
The integer entropy can decrease under the same cover.
For binary uniform inputs the base output has entropy \(\log 2\) and the lifted output, two copies of the sum of two independent bits, has entropy \(\tfrac32\log 2\) before division by two.
These calculations prevent direct substitution of those other functions in (4).
They do not give a persistent entropy gap along the particular sequences of local embeddings.

### Direct powers of the kernel

For a fixed \(r>1\) take the direct product of \(r\) of the finite quotients \(G_n(B_i)\), with the same \(n\), separately chosen \(B_i\in I_n\), and use the full regular representation.
Use (3) on the product group with \(N\) equal to the full product size.
Every fixed kernel test holds eventually uniformly in these choices by applying the local assertions to the finitely many coordinates.
For any one generator of the free group in factor \(i\), hold all the other \(B_h\) fixed.
The inclusions (5) for its normal subgroups persist in the product and every kernel in the resulting comparison of finite quotients is still central of two-power order.
Thus the two bounds for the change of \(F_{n,B_i}\) hold for this integral matrix over \(\Gamma^r\) with the same constant depending only on the number of columns and \(a\).
Averaging also in the other \(B_h\) gives convergence to zero of the mean absolute changes over \(I_n^r\).
Apply the same selection and subsequence argument for all \(2r\) generators.
This gives simultaneous invariant limits in (3) with \(D\) now over \(\Gamma^r\).

### Ranks on the kernel

In either construction (3) depends only on the matrices modulo \(2^a\).
Block direct sums add the values by multiplication of cardinalities.
On an upper block triangular matrix the image projects onto the lower diagonal image, and its intersection with the upper coordinates contains the upper diagonal image.
A product has image cardinality at most either image cardinality, and the zero and identity normalizations are immediate.
Every fixed product and adjoint is respected eventually on the models, using transpose on signed permutations.
Transpose preserves image size by the integral diagonalization below.
Thus the limits give adjoint-invariant Sylvester ranks.
On the negative summand these factor through the quotient by \(1+j\) since every prescribed element of the ideal has zero evaluation eventually.

For clarity let \(r_\rho\) denote the real rank of \(\rho(D)\) divided by \(N\), and use
\(s_{a,\rho}=a r_{a,\rho}-(a-1)r_{a-1,\rho}\) with zero second term at \(a=1\).
Diagonalize \(\rho(D)\) over the integers by invertible integer changes of basis.
At each step choose an entry of smallest possible positive absolute value under those operations, move it to the first position and clear its row and column by division, as a smaller nonzero remainder is impossible.
Continue on the remaining block until zero.
Each nonzero diagonal entry \(d_i\) contributes \((a-v_2(d_i))_+\) to the base-two logarithm in (3).
This proves compatibility under multiplying a lift from level \(a\) to \(b\ge a\) by \(2^{b-a}\).
It gives
\[
   \sum_{a\ge1}(r_\rho-s_{a,\rho})\log 2
     \le N^{-1}\sum_{d_i\ne0}\log|d_i|
     \le N^{-1}\sum_{\sigma_i>0}\log\sigma_i ,                      \tag{6}
\]
where \(\sigma_i\) are the singular values of the original matrix.
Indeed the product of the absolute nonzero diagonal entries divides every minor of the full rank size of the original matrix by expanding the two changes of basis.
At least one such minor is nonzero and its modulus is bounded above by the product of those singular values, by taking the exterior power of that rank.
Use empty products at rank zero.

The singular measures have common compact support by the sum of absolute coefficients of the fixed matrix.
They converge weakly to the singular measure in the chosen summand by testing the powers of the Gram matrix, since eventually all products in any fixed moment are exact with the specified traces.
The right side of (6) is nonnegative, so [C641 (a)](Yin_C_A0641_v1.md#singular-limits) gives convergence of ranks to \(\operatorname{rk}_e(D)\) and bounds the upper limit of this right side by the omitted-zero logarithm of \(eD\) on the normalized summand.
Pass first through every finite subsum in (6), then take their supremum.
The increments \(s_a\) in the limit increase to \(\operatorname{rk}_e(D)\) since they increase at each finite stage and the sum of the nonnegative deficits is finite.
Their averages have this limit as well.

On the coefficient group, take a nonzero element at precision \(a\), written using \(t\) nonzero terms at distinct group elements, or at distinct representatives modulo \(\langle j\rangle\) after imposing \(1+j=0\).
In the latter case one has a free basis of representatives over \(\mathbb Z/2^a\mathbb Z\) by setting the partner in each pair equal to the negative of its representative.
In all sufficiently late local regular models each column then has \(t\) distinct positions of nonzero entries, since the finite test distinguishes the elements or their pairs.
Each row meets at most \(t\) columns.
A greedy procedure chooses at least \(N/t^2\) columns of disjoint supports in size \(N\), by discarding at most \(t^2\) columns at each step.
The resulting image has size at least \(2^{N/t^2}\), since each selected column has additive order at least two and the supports are disjoint.
The coefficient rank is therefore at least \(1/(a t^2)\).

### Across the free factors

Start with \(\Gamma^r\) and its invariant family on the full ring, or with the additional negative choice for \(r=1\).
Apply [C679](Yin_C_A0679_v1.md#compatibility-between-precisions) successively to each free group in the quotient.
Before each step the remaining actions commute with the given one and extend by fixing its free letters.
They preserve the new ranks because precomposition with any such automorphism permutes the set of all extensions and therefore preserves its greatest element.
The first lower bound of [C679](Yin_C_A0679_v1.md#statement) gives faithfulness at each step from a nonzero coefficient at a free word.
For the negative choice use the fact that the ideal generated by \(1+j\) after extension is precisely the set of sums with each coefficient in that ideal before extension.
Indeed \(j\) is fixed by the action and central, so one can collect \(1+j\) on the left in any such sum.
A rank vanishing on that ideal factors through its quotient, by subadditivity of matrix rank on sums and expansion into single entries.
Thus equivalently one can extend directly on the quotient.
All adjoints, compatibility formulas, convergence on integral matrices and convergence of the increments in (1) follow at each step from C679, using the corresponding regular rank over the enlarged group.
This proves (1).

### Evaluation at two

Use the full rings and \(G=P^r\).
Let \(A\) be an integral square matrix of size \(l\) invertible modulo two.
The [geometric series in C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) gives its inverse in the completion and at every precision.
Consequently \(r_a(A)=l\) for every \(a\), so its regular rank is \(l\) by (1).
The affiliated matrix is therefore invertible.
For an integral row \(B\) and column \(C\) form the border
\[
                        T=\begin{pmatrix}A&C\\-B&0\end{pmatrix}.
\]
As in [C663](Yin_C_A0663_v1.md#completed-rational-evaluations), elimination by invertible shears now gives
\[
       r_a(T)-l=r_a(B A^{-1} C\bmod 2^a),\qquad
       \operatorname{rk}(T)-l=\operatorname{rk}(B A^{-1} C)
\]
where the second evaluation on the right is in the affiliated algebra.
The left sides of the first formula are nonnegative and nondecreasing to the left side of the second.
Thus vanishing of the affiliated evaluation is equivalent to rank zero at every level, which by the faithfulness proved above is equivalent to vanishing in the completion.
This proves \(\mathrm{EF}_2(G)\).
Faithfulness at height one gives stable finiteness by [the Sylvester product inequality](Yin_C_A0679_v1.md#further-consequences).

The proof gives a summed deficit estimate (6) on the kernel.
Convergence in (1) after extension to \(P^r\) does not give a rate or a bound on
\(\lim_{a\to\infty}a(\operatorname{rk}_e(X)-r_a(X))\).
In particular these tests at two leave the real determinant bound on \(P\) open.

## Current assessment

[Selected decision](#decision-reviewed-dyadic-evaluation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:12 |
| status | open |
| reason | A weighted comparison of image sizes on a central double cover suggests invariant ranks on the kernel at every precision, with consequences on powers after extension. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite direct powers, both normalized summands where specified, faithfulness and convergence at two and both conclusions (2). |
| argument | [Argument](#argument) | Weighted comparison of the two lifts, selection in all coordinates and precisions, ranks on the kernel, free extensions, the border and the limits of the proof. |
| dependency | [C467](Yin_C_A0467_v1.md#statement) | Group and action, explicit model conventions and the hyperlinear nonsofic description. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper limit of omitted-zero logarithms and convergence of nullities under a finite lower bound. |
| dependency | [C679](Yin_C_A0679_v1.md#statement) | Greatest rank extension, lower bound on coefficients, adjoints, regular rank identification on both summands and preservation of (1). |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Geometric series on both sides in the completion. |
| support | [C663](Yin_C_A0663_v1.md#completed-rational-evaluations) | The bordered test, applied here using just convergence and faithfulness at each precision. |

### Decision reviewed-dyadic-evaluation

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:29 |
| status | proved |
| reason | I accept the construction on every finite power at two, its compatibility, the additional negative summand for one copy, and both conclusions for the full rings. The regular rank limit needs no bound on the weighted sum of losses after extension. This gives no determinant conclusion on the group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite direct powers, both normalized summands where specified, faithfulness and convergence at two and both conclusions (2). |
| argument | [Argument](#argument) | Weighted comparison of the two lifts, selection in all coordinates and precisions, ranks on the kernel, free extensions, the border and the limits of the proof. |
| dependency | [C467](Yin_C_A0467_v1.md#statement) | Group and action, explicit model conventions and the hyperlinear nonsofic description. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper limit of omitted-zero logarithms and convergence of nullities under a finite lower bound. |
| dependency | [C679](Yin_C_A0679_v1.md#statement) | Greatest rank extension, lower bound on coefficients, adjoints, regular rank identification on both summands and preservation of (1). |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Geometric series on both sides in the completion. |
| support | [C663](Yin_C_A0663_v1.md#completed-rational-evaluations) | The bordered test, applied here using just convergence and faithfulness at each precision. |
| review | [R632](../audits/reviews/Yin_R_A0632_v1.md#finding) | Independent review of the entire argument, including selection for direct powers, iterated extension, the normalized summands and the two evaluations. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated Sylvester rank, support projections and relative inverses for the analytic pivot and border. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=365) | VII, Proposition 2.11 on integral diagonalization of rectangular matrices. |
