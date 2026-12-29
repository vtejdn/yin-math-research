---
author: Yin
---

# Rates of decay in a joint kernel and exact norm distance for a join of projections

On 29 December 2026 UTC a delegated strategy researcher for Yin suggested using cylinders supported farther and farther out to exclude finite vectors in the complement of the join in [C2213](Yin_C_A2213_v1.md#statement).
I developed a construction with independent columns for quantitative exclusion, a word problem test on **every** nonzero vector, and the sharp distance in operator norm.
It concerns the integer rank and domain questions on [S3](../strategies/Yin_S_A0003.md#route), [S13](../strategies/Yin_S_A0013.md#route) and [S10](../strategies/Yin_S_A0010.md#route).
In the amenable case the obstruction persists for all bounded regular expressions after norm closure and passage to any countable amenable overgroup.

## Statement

### Vector tests

Use one row of [C2213](Yin_C_A2213_v1.md#scalar-tests-on-one-group).

| Assertion | Groups \(J\) |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Just its universal finitely presented torsion-free \(U\) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Finitely generated torsion-free |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | Finitely generated torsion-free amenable |

Use left convolution, \(M_J=\mathcal N(J)\), the actual \(*\)-regular closures \(R_{\mathbb Q}(J)\) and \(R_J=R_{\mathbb C}(J)\) in the affiliated ring and the regular trace \(\tau\).
Take any projection \(e\in R_{\mathbb Q}(J)\) and infinite-order \(t\in J\) with all \(e_n=t^n e t^{-n}\), \(n\in\mathbb Z\), commuting.
Write
\[
  Q=\bigvee_{n\ge0}e_n,\qquad
  \mathcal K=(1-Q)\ell^2(J)=\bigcap_{n\ge0}\ker e_n,\qquad
  D=\mathbb E_{C_J(t)}e,\qquad B=\sum_{n\ge0}4^{-n}e_n .
\]
Here \(\mathbb E\) denotes trace-preserving expectation.
Use the word problem \(W_J\) in a fixed finite marking and its Turing jump \(W_J'\).
Call a function \(L\) a rate for a vector \(\xi\) if
\[
                 \sum_{|g|>L(m)}|\xi(g)|^2\le 2^{-2m}
                        \qquad(m\ge1)
\]
for the corresponding word length.

In each row the assertion on the left is equivalent to each of the following tests whenever \(\mathcal K\ne0\).

1. \(\mathcal K\) has a nonzero vector in some \(\ell^p(J)\), \(1\le p<2\).
2. Some nonzero vector in \(\mathcal K\) has a rate computable in \(W_J\).
3. \(Q\) is at operator norm distance strictly less than \(1/2\) from \(C_r^*(J)\).

One can restrict to \(s(D)=Q\) and to \(\tau(Q)<\epsilon\) for any prescribed \(\epsilon>0\), where \(s\) denotes support.
Under failure in the chosen row there is a **single** such test with \(0<\tau(Q)<\min(\epsilon,1/2)\) for which all three tests fail.
More precisely,

* In every countable overgroup \(H\), \((1-Q)\ell^2(H)\) has no nonzero vector in any \(\ell^p(H)\) with \(1\le p<2\).
* For every nonzero vector in \(\mathcal K\), every rate \(L\) satisfies \(W_J'\le_T W_J\oplus L\).
  In particular every such vector has infinite squared norm with any unbounded nondecreasing positive integer weight on word length computable in \(W_J\).
* \(Q\notin R_H\) for every allowed overgroup in the corresponding row of C2213.
  For \(D,B\) every positive moment of the absolute logarithm off zero diverges, as in C2213 (1).

### The distance and upper bounds

For any countable \(H\ge J\), use \(\mathcal A_H=C_r^*(H)\).
When \(H\) is amenable enlarge it to
\[
                 \mathcal A_H=\overline{R_H\cap M_H}^{\,\|\cdot\|}.
\]
On the example above,
\[
 \operatorname{dist}(Q,\mathcal A_H)=1/2,\qquad
                 a\in\mathcal A_H,\quad a\ge Q
                     \quad\Longrightarrow\quad \tau(a)\ge1.         \tag{1}
\]
In particular the only projection majorant in this algebra is the identity.
For amenable overgroups this conclusion has no restriction on the word problem or torsion.
In the amenable row on \(J\) itself every such majorant satisfies \(a\ge1\).

The same exclusions and distance hold for the kernel and support obtained using the single central entry in [C2213](Yin_C_A2213_v1.md#one-central-letter-and-two-tensor-tests), in the sense that \(Q=s(\mathbb E_J P_{ss})\) for a system of that form.
No failure of a Task is asserted.

## Argument

### Adding independent columns

When the assertion holds the scalar rational regular projections are zero and one by [C2213](Yin_C_A2213_v1.md#the-equation-and-the-central-letter).
For a nonzero common kernel take the identity vector \(\delta_1\) and \(Q=0\).

Now assume failure.
Use the actual example \(J_0,e_0,t,Q_0,D_0,B_0\) constructed in C2213, where subscript zero denotes the original data throughout the argument.
In particular \(t\) shifts independent bits in a stream of lamps with group \(K_0\) and rational regular bit \(b\) of trace \(1/2\).
At that stream write \(E_j\) for the cylinder starting with a one, then \(j\) zeros and a one at position \(j+1\).
In the example these are the cylinders of the stream shifted in the **selected** support, whether it is the first or the second support.
The other factors in the description of \(e_0\) by [C2213 (4)](Yin_C_A2213_v1.md#invariant-support-in-a-marker-stream) are independent of this stream.
Even after an embedding the same commuting projections describe the actual operator.

Set \(Y=0'\) in the first row and use the degree \(Y\) chosen in C2213 in the other two, so \(W_{J_0}\equiv_T Y\) there.
Fix a positive integer \(a\) large enough that
\[
                        2^{1-a}<\min(\epsilon,1/2).
\]
We need a table of pairs \((l,j)\) of nonnegative integers with at most one \(l\) in each column \(j\).
Use a computable pairing with computable inverse, at least as large as each input.

* On row \(l\) include the columns \(j=2\langle l,i\rangle\) for \(0\le i<n_l=\lfloor 2^l/(l+1)^2\rfloor\).
* Include one additional column \(j=2\langle l,i\rangle+1\) exactly when machine \(l\) with oracle \(Y\) halts on input \(l\).
  In the last two rows take \(i\) to be the first halting time.
  In the first row take \(i\) to encode the unique transcript through first halting with all answers to the \(0'\) queries and the first ordinary halting times justifying the positive answers.
  Use canonical finite codes, checking the computation including those times and requiring nonhalting at every negative answer.

The table is decidable in \(Y\).
In the first row it has computably enumerable complement because a wrong negative answer has a finite witness.
Write \(l(j)\) for the row of a selected column, using \(j\) in sums over selected columns only.

Form \(\Lambda=K_0\wr\mathbb Z^2\) with restricted lamps.
Use the horizontal shift \(s\) taking column zero to column \(j\) by conjugation by \(s^{-j}\).
In column zero let \(C_i\) be the vertical cylinder of the same form as \(E_i\).
Set
\[
       f_j=s^{-j}C_{l(j)+a}s^j,\qquad
       w_j=\tau(f_j)=2^{-l(j)-a-2},\qquad
       V=\bigvee_j f_j,\qquad e_*=\sum_j E_j f_j .                    \tag{2}
\]
The column subgroups \(\Gamma_j\) are the direct sums of lamp groups in the respective columns.
They intersect pairwise only at one and carry the independent \(f_j\).
Thus
\[
       0<\tau(V)\le\sum_j w_j
       \le 2^{-a-2}\sum_{l\ge0}\big((l+1)^{-2}+2^{-l}\big)
       \le 2^{-a} .                                                   \tag{3}
\]

Here \(e_*\) belongs to the rational regular closure after a finite enlargement of the marking.
Indeed first realize \(\sum_j E_j C_{l(j)+a}\) by [the table procedure of C2213](Yin_C_A2213_v1.md#selecting-the-table-before-the-first-support).
Use the two indices \(j,l+a\) and declare the other entries false.
In the first row use the two lists of vertices with difference of indices encoding this pair and impose the trivializing relation when a false entry is enumerated.
In the last two rows use the solvable array of [C2197 (5)](Yin_C_A2197_v1.md#two-independent-readings) with the third coordinate fixed at zero.
These coding groups are independent direct factors.
In each case the independent shifts of the coding group raised to the two cylinder lengths give the marked word on each pair.
The support of its difference from one, cut by both initial markers, selects exactly the table.
Conjugate the result by the unitary acting as \(s^{-j}\) on \(E_j\), identity off the starting marker.
All variable powers here use [C2196](Yin_C_A2196_v1.md#two-uses-of-the-next-marked-site) on streams independent of the respective powered letters.
This gives (2) even though \(s\) itself moves the vertical cylinders.

In another independent factor \(K_0^a\) let \(b_*\) be the product of the bits in its \(a\) copies.
In the first two rows take a free product with an infinite cyclic group separately on each of the factors \(K_0^a,\Lambda\).
Keep the resulting factors independent in the direct product with \(J_0\) and the coding group.
In the last row use just the direct product.
These operations preserve torsion-freeness by normal forms and projection to the shift group, and in the last row preserve amenability by the extension and directed union properties.
All groups are finitely generated.
In the last two rows take this product as \(J\).
Its word problem still has degree \(Y\), by the finite lamp lists, the table multiplication of C2197 and free product normal form where used.
In the first row the product is recursively presented by the construction, the lamp relations and commutation of distinct lamps and factors.
Embed it in \(J=U\) as in C2213.
In this row \(W_J\equiv_T 0'\).
For the lower bound one may use the same two-list construction inside \(U\) with the marks trivial exactly on the ordinary halting set, since triviality then has enumerable witnesses.
For the upper bound enumerate proofs of relations.

### The two supports and their logarithms

Use the projection \(e=b_* e_0\vee e_*\).
It is rational regular since the two projections commute.
All its translates commute by the stream description, and
\[
                       Q=b_*Q_0\vee V,\qquad s(D)=Q .                \tag{4}
\]
Indeed the translates of each \(E_j\) cover the identity, using infinitely many disjoint independent blocks of that fixed length.
Expectation onto the centralizer of \(t\) sends \(e_*\) to \(\sum_j 2^{-j-2} f_j\) by [C2213 (4)](Yin_C_A2213_v1.md#invariant-support-in-a-marker-stream).
The original expectation still gives \(D_0\) because an embedding preserves exactly which of the original labels commute with \(t\).
Thus \(D\) dominates both \(b_*D_0\) and the displayed expectation, and \(Q\) itself belongs to the centralizer algebra and dominates \(e\).
This proves (4), with the trace bound by (3).

The projection \(b_*(1-V)\) reduces \(e_n\), \(D\) and \(B\).
On it the last two operators agree with the originals, with their traces multiplied by \(2^{-a}(1-\tau(V))>0\), by independence and the expectation bimodule property.
This gives the positive logarithmic moment divergences asserted, including the small spectral cuts used in [C2213 (5)](Yin_C_A2213_v1.md#invariant-support-in-a-marker-stream).
For \(Q=s(\mathbb E_J P_{ss})\) use the [central letter construction of C2213](Yin_C_A2213_v1.md#the-equation-and-the-central-letter) on the new \(e,t\).
It uses only the finite graph for \(e\), the inverse of \(1-tz/2\) and the coordinate support computation there.
In particular the resulting \(Q\) is the same projection in \(M_J\).

In the first two rows the two free letters retain the exclusion from every allowed regular closure.
We use the following elementary fact about a projection \(p\) of trace \(u>0\) over a group \(L\) inside \(L*\langle r\rangle\).
The join of \(N\) conjugates by distinct powers of \(r\) is one if \(Nu>1\).
The corresponding conjugate subgroups generate their free product by reduced words.
In this product take a vector killed by every conjugated projection.
For a given factor partition words into right cosets with representative not beginning in that factor, including the empty representative.
On each coset the squared modulus of the coordinate at the representative is at most \(1-u\) times the squared norm there, by projecting that coordinate vector into the kernel.
Thus at least fraction \(u\) of the squared norm must begin in each factor.
The sets of such words are disjoint, forcing zero.
The result persists in every overgroup by right cosets.

If \(Q\in R_H\), join two conjugates of \(1-Q\) by the free letter on \(\Lambda\).
By the fact just proved for \(1-V\), and (4), this gives \(1-b_* Q_0\).
Take the complement and join more than \(2^a\) conjugates by the other free letter to obtain \(Q_0\).
All finite joins are regular by taking the support of a sum.
The overgroup \(H\) is still allowed for the embedded original group \(J_0\), contradicting C2213.
In the amenable row the stronger obstruction (1) below suffices.

### How much mass a column requires

Take \(H\) as in the statement, and a nonzero \(\xi\in(1-Q)\ell^2(H)\).
By right translation suppose \(\xi(1)\ne0\).
Every \(f_j\) kills \(\xi\).
The identity coordinate of \(f_j\xi\) gives
\[
             w_j|\xi(1)|
              \le\sum_{g\in\Gamma_j\setminus\{1\}}
                             |(f_j)_g|\,|\xi(g^{-1})| .             \tag{5}
\]
Each Fourier coefficient of the projection has modulus at most \(w_j\) by tracial Cauchy–Schwarz, and their squared sum is \(w_j\).
Hence for \(1\le p\le2\) their \(\ell^{p'}\)-norm is at most \(w_j^{1/p}\), including the supremum for \(p=1\).
Hölder gives
\[
       \sum_{g\in\Gamma_j\setminus\{1\}} |\xi(g)|^p
                        \ge |\xi(1)|^p w_j^{p-1}.                   \tag{6}
\]
The left sets are disjoint.
For \(p<2\), the deterministic columns alone give divergence since \(n_l 2^{-(p-1)l}\) tends to infinity.
This proves the assertion even on overgroups.

On \(J\), \(Y\) computes a bound for the indices of all columns whose nonidentity lamps meet any given word ball.
In the product cases evaluate the words by the normal forms, using \(Y\) for the lamp word problem.
In the first row membership of a word in the union of the column subgroups is enumerable by listing the lamp words and proofs of equality in \(U\).
This question and equality to one are decidable by \(0'\).
Upon positive membership for a nonidentity word, search for its unique column index, using the fixed embedding of the finitely generated lamp and shift group.

Given any rate, fix the right translation above and a positive rational lower bound on \(|\xi(1)|\) after translation.
The length of the translating element can be added to each radius.
Both fixed constants are allowed in the reduction for the given vector.
On input \(l\) choose \(m\) making \(2^{-2m}\) smaller than the square of that lower bound times \(2^{-l-a-2}\).
By (6) at \(p=2\), if the additional odd column on row \(l\) exists it must meet this enlarged ball off the identity.
Use the computed bound on column indices and test the finite list by the table with \(Y\).
This decides \(Y'\), proving the rate assertion.
A finite squared norm weighted as in the statement would give a rate by using any integer upper bound for that norm squared and searching for a sufficiently large value of the weight.

### Limits of the normalized traces

For the selected indices tending to infinity put
\[
                   \varphi_j(x)=\tau(f_j x)/w_j .
\]
These states converge pointwise on \(\mathcal A_H\) to \(\tau\).
Indeed each finite group-ring element has exact equality eventually by the column supports.
This gives convergence on \(C_r^*(H)\) by norm approximation.

For amenable \(H\), every \(z\in R_H\cap M_H\) has a dense subspace of inputs \(x\in\mathbb CH\) with \(zx\in\mathbb CH\), in the Hilbert space norm.
To see this take the [finite graph equations of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) for \(z\).
The projection on the input has full support by the affiliated graph property, hence the Hilbert inputs are dense by the coordinate support calculation there.
The [finite solutions are dense by C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), and their input-output coordinates satisfy the graph equality.
For such \(x\) approximating one,
\[
  |\varphi_j(z-zx)|
        \le\|z\|\,\varphi_j((1-x)^*(1-x))^{1/2}
        =\|z\|\,\|1-x\|_2
\]
eventually.
Together with eventual equality for \(zx\) this proves convergence at \(z\), then on the norm closure.
In particular \(a\ge Q\) there implies \(\tau(a)\ge1\) since \(Qf_j=f_j\).

To prove the distance in (1), suppose some element is closer than \(1/2\).
Replacing it by its selfadjoint part \(a\) preserves the strict inequality.
Set \(Z=2Q-1,\ X=2a-1\).
Then \(\|X-Z\|<1\), so \(X\) is invertible, \(XZ+ZX\ge 2(1-\|X-Z\|)I\) and \(p=\mathbf1_{(0,\infty)}(X)\in\mathcal A_H\).
We have \(\tau(p)\le\tau(Q)\) since \(p\wedge(1-Q)=0\) by the norm bound.
On \(r=1-p\) put \(D_r=-rXr,\ W=-rZr\).
There \(D_r\) is positive invertible and \(D_r W+W D_r\) is bounded below by a strictly positive constant.
Consequently \(W\) has a strictly positive lower bound by integrating
\[
           W=\int_0^\infty e^{-uD_r}(D_r W+W D_r)e^{-uD_r}\,du
\]
in this corner, as seen by differentiation.
Hence \(\|rQr\|<1/2\).
But then \(\varphi_j(r)\le\|QrQ\|=\|rQr\|<1/2\), contradicting \(\tau(r)>1/2\).
The constant \(1/2\) gives the upper bound.

### Order on the amenable base

In the amenable row on \(J\) let \(a\in R_J\cap M_J\) satisfy \(a\ge Q\).
Use \(x\in\mathbb CJ\) with \(ax\in\mathbb CJ\), as in the density argument above.
For each \(h\) in the finite support of \(x\) choose a selected index \(j_h\) such that the projections \(h^{-1}f_{j_h}h\) are supported in distinct column subgroups far from the finitely many lamps used by \(x^*(a-1)x\).
Indeed the component of \(h\) in \(\Lambda\) only translates columns and sites and conjugates by a finitely supported lamp configuration, which can be avoided.
One may do this successively avoiding all previously chosen translated columns.
The direct product of these column subgroups meets the support of \(x^*(a-1)x\) at most at the identity.

The product \(g\) of the conjugated projections has strictly positive trace by independence.
Since \(Q h g=h g\) for each term, \(Qxg=xg\).
Testing on \(xg\) gives
\[
  0\le\tau(g x^*(a-1)x g)
       =\tau(g)\,\tau(x^*(a-1)x)
\]
by the support separation just imposed.
This proves \(a\ge1\) by density.
For an arbitrary majorant in \(\mathcal A_J\) take selfadjoint norm approximants in \(R_J\cap M_J\), adding a scalar bound for the error before taking the limit.

Thus even arbitrarily small joins can preclude upper approximations by regular majorants.
This conclusion leaves open other ways of bounding the numerical trace.

## Current assessment

[Selected decision](#decision-reviewed-joint-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:14 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalent vector and norm tests in three scopes, simultaneous failures, and stronger assertions under amenability. |
| argument | [Argument](#argument) | Selection of columns, retention of the old support obstruction, lower bounds on remote mass, convergence of states, distance and order. |
| dependency | [C2213](Yin_C_A2213_v1.md#decision-reviewed-centralizer-support) | Three scopes, both directions for regularity, the actual stream examples, permitted tables, embedding and the central letter system. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Weighted first returns giving conditional powers on the cylinders. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The solvable array and its multiplication law for the decidable tables. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite equations for a regular graph and passage to the coordinate support. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite solutions in the amenable case. |

### Decision reviewed-joint-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:18 |
| status | proved |
| reason | The independent columns force the stated tail mass in every nonzero vector. The two free joins recover the prior obstruction in the nonamenable construction. R2182 verifies the sharp norm separation and the different scopes of the trace and order bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalent vector and norm tests in three scopes, simultaneous failures, and stronger assertions under amenability. |
| argument | [Argument](#argument) | Selection of columns, retention of the old support obstruction, lower bounds on remote mass, convergence of states, distance and order. |
| dependency | [C2213](Yin_C_A2213_v1.md#decision-reviewed-centralizer-support) | Three scopes, both directions for regularity, the actual stream examples, permitted tables, embedding and the central letter system. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Weighted first returns giving conditional powers on the cylinders. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The solvable array and its multiplication law for the decidable tables. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite equations for a regular graph and passage to the coordinate support. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite solutions in the amenable case. |
| review | [R2182](../audits/reviews/Yin_R_A2182_v1.md#finding) | Independent inspection of the full statement and argument at the five input interfaces. |
