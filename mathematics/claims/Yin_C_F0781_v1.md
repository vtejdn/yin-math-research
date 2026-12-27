---
author: Yin
---

# Ordered derivative tests on different site subspaces

<a id="statement"></a>
## A determinant bound with two restricted endpoints per insertion

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the [coupled determinant comparison](Yin_C_F0690_v1.md#statement).
A test for a marked letter may use a site set chosen after the preceding letters have been sampled.
A difficulty is then to evaluate the derivatives without knowing all the later choices.
We give a deterministic criterion with this order of the variables.

Fix positive integers \(m,l,b\).
On \(m\) channels and \(N\) sites take an arbitrary square matrix \(X\) of order \(mN\).
For \(1\le j\le l\) take arbitrary complex \(m\)-square matrices \(A_j,B_j\), weights \(0\le \rho_j\le1\) and conjugation-invariant site subspaces \(U_j\subset\mathbb C^N\).
Use ordinary transpose and put
\[
 \begin{split}
   I(u)&=I_m\otimes u,\qquad
   S_j(u,w)=I(u)A_j I(w)^{\mathsf T}
                        +I(w) B_j I(u)^{\mathsf T},\\
   V_j(u,w)&=\rho_j S_j(u,w),\\
   D(F)&=\sum_{j=1}^l\rho_j
               (A_j\otimes F_j+B_j\otimes F_j^{\mathsf T}).
 \end{split}
\]
The two endpoints in \(V_j\) independently range over the unit ball of \(U_j\).
Let \(X_j\) denote the compression of \(X\) to channels on \(U_j\), using a real orthonormal basis there.
Assume
\[
              \dim\ker X_j<\dim U_j,\qquad
                            \operatorname{rank}X_j\ge2m .             \tag{1}
\]
No nesting is required among the \(U_j\)'s.

Use polynomials \(p_X(\xi)\) of the physical pairings \(x_a^{\mathsf T} X_{\alpha\beta} x_c\) in the \(N\)-square blocks of \(X\), with identifications of variables allowed.
Every vector argument ranges over the unit ball of a specified \(U_i\).
Write \(\|p\|_X\) for the maximum modulus with those domains.
For a fixed matrix \(V\) put \(\partial_V p_X= Dp_X[X V X]\), holding all arguments, subspaces and coefficient matrices fixed.
There is a finite list of tests at each step \(j\) in the order \(1,\ldots,l\).
The following properties hold.

* For step \(j\) the polynomials use only vector domains \(U_i\) with \(i\le j\).
  Their coefficients are polynomials in the entries of \(A_i,B_i\) with \(i\le j\), independent of the weights.
  The list has bounded length, number of arguments and degrees in terms of \(m,l,b\) only.
* Suppose for a given \(H\ge1\) each test satisfies
  \[
       \max_{\xi,\,u,w\in U_j,\ \|u\|,\|w\|\le1}
            |\partial_{V_j(u,w)} p_X(\xi)|
                             \le H\|p\|_X ,                         \tag{2}
  \]
  where \(\xi\) ranges over its own specified balls.
  Then
  \[
         \max_F|\det(I+D(F)X)|\le C H^C,\qquad
         F_j=\pi_{U_j}F_j\pi_{U_j},\quad
                    \|F_j\|\le1,\quad \operatorname{rank}F_j\le b,     \tag{3}
  \]
  with \(C\) depending only on \(m,l,b\).
  If a test polynomial has zero norm, (2) requires its indicated derivatives to vanish on the tested arguments.

Earlier arguments can be retained as additional independent probe variables in the next test.
Thus (3) will also apply on a common smaller subspace selected at the end.
The proof gives [a version for sums of directions with shared site variables](#compression).
The criterion assumes (2), without any probability assertion that a particular random array satisfies the tests.

<a id="argument"></a>
## The finite list and the order of mixed derivatives

For fixed \(V\), differentiation along \(X V X\) is obtained at zero on the local map \(X[R]=X(I-R X)^{-1}\) for \(R=t V\).
These derivatives commute.
Indeed \(X[R][S]=X[R+S]\) wherever defined near zero by multiplication of the inverse factors.
In particular, for a sequence \(V_1',\ldots,V_r'\), applying these derivatives once in each variable gives the mixed derivative on \(X[\sum_k t_k V_k']\).
This identity uses no inverse of \(X\).

At each step \(i\) use the [completion determinant](Yin_C_F0690_v1.md#trace)
\[
     p^{(i)}_X(u,Y,W)=\det(L X R),\qquad
                  R=[I(u),Y],\qquad L^{\mathsf T}=[W,I(u)].        \tag{4}
\]
Here \(Y,W\) have \(m\) columns each in the \(mN\)-space, and \(u\) and the site vector in every channel of every such column are independent arguments in the unit ball of \(U_i\).
This is a fixed polynomial of pairings, including the repeated uses of \(u\).
Its norm is positive by (1).
In detail use the real coordinates on \(U_i\).
There is a \(u\) with \(X_i I(u)\) of full column rank, since otherwise the coordinate vectors in the site space give \(\dim U_i\) independent null vectors supported on individual sites.
Apply the same argument to the transpose.
The product of two nonzero minor polynomials gives one \(u\) working for both, after rescaling.
The map \(I(u)^{\mathsf T}\) has rank \(m\) on the range of \(X_i\).
Extend the span of \(X_i I(u)\) there to dimension \(2m\) so that this map has rank \(m\) on the extension, first adjoining preimages for a complement of the existing image.
Choose preimages in \(Y\) for the additional columns and complete the rows with \(W^{\mathsf T}\).
Rescaling the free columns preserves nonsingularity.

Set \(q_0=2lmb\).
For every nondecreasing string \(j_1,\ldots,j_r\) of length \(0\le r<q_0\) with \(i\le j_1\) when nonempty, use the polynomial
\[
        \partial_{S_{j_r}(u_r,w_r)}\cdots
           \partial_{S_{j_1}(u_1,w_1)}p^{(i)}_X .                   \tag{5}
\]
For \(r=0\) it is just (4).
The \(2r\) additional arguments are independent, with \(u_k,w_k\) in the unit ball of \(U_{j_k}\).
Include (5) at step \(j\) whenever \(j\ge j_r\), or \(j\ge i\) for the empty string.
This gives the lists in (2).
Indeed on a physical pairing differentiation inserts two pairings through the fixed channel coefficient with the two new endpoints, summed over channel indices and over the two orders of the endpoints.
The product rule preserves the prescribed polynomial form.
The weights do not enter these unweighted polynomials.

For a nondecreasing string of length \(r\le q_0\) starting at or after \(i\) it follows that
\[
       \left\|\partial_{V_{j_r}(u_r,w_r)}\cdots
           \partial_{V_{j_1}(u_1,w_1)}p^{(i)}
                          \right\|_X\le H^r\|p^{(i)}\|_X .          \tag{6}
\]
Here the norm on the left includes all the newly inserted endpoints in their own domains.
For the induction apply (2) at the next step to (5) for the previous string and multiply by the product of the preceding weights.
This requires no division by a weight or a norm.
The domains of every earlier endpoint are kept in the next polynomial norm, even when they differ from the new endpoint domain.
Commutation allows any rearrangement of the inserted directions together with their arguments when applying (6).

<a id="trace"></a>
## Starting each trace with its earliest direction

For \(1\le r\le q_0\) take any \(r\) actual insertions \(V'_k=V_{i_k}(u_k,w_k)\) with their indicated endpoints.
We claim that
\[
        \left|\operatorname{Tr}
                (V'_1\partial_{V'_2}\cdots\partial_{V'_r}X)\right|
                                    \le C_r H^r .                   \tag{7}
\]
The trace on the left before taking the absolute value is symmetric in all the labeled insertions.
Indeed the local inverse expansion gives the sum of
\(\operatorname{Tr}(V'_1 X V'_{\sigma(2)}X\cdots V'_{\sigma(r)}X)\)
over permutations of the other labels.
These are exactly the cyclic orders with a fixed first label, independently of which label is used first by cyclicity.
This remains true for repeated directions with distinct labels.
Use the earliest index \(i=\min_k i_k\) first, so that \(V'_1=V_i(u,w)\) with \(u,w\) in the unit ball of \(U_i\).

Write \(p=p^{(i)}\), with the argument \(u\) of (4) the first endpoint of \(V'_1\).
We have
\[
          \partial_{V'_1}p_X=p_X\operatorname{Tr}(V'_1 X).           \tag{8}
\]
In fact write \(V'_1=R P+Q L\), taking the first \(m\) rows of \(P\) to be \(\rho_i A_i I(w)^{\mathsf T}\), the last \(m\) columns of \(Q\) to be \(\rho_i I(w)B_i\) and the other rows and columns zero.
Modulo \(t^2\) one has
\[
       L X[t V'_1]R=(I+t L X Q)(LXR)(I+t P X R).
\]
Taking determinants and using trace cyclicity gives (8) even if \(p_X=0\) at that argument.

Differentiate (8) in all the remaining labeled insertions.
All mixed derivatives of \(p_X\) here obey (6), because their insertion indices are at least \(i\).
The repetition of \(u\) is imposed only after applying the estimate on independent endpoints, and it is an admissible specialization.
For every product rule term having at least one of the \(r-1\) derivatives on \(p_X\), use (6) on that factor and (7) for a shorter list on the trace.
The left hand side costs at most \(H^r\|p\|_X\) by (6).
Thus by induction, including \(r=1\) with no product rule terms to move,
\[
            \big|p_X(u,Y,W)
                 \operatorname{Tr}(V_i(u,w)
                       \partial_{V'_2}\cdots\partial_{V'_r}X)\big|
                              \le C'_r H^r\|p\|_X                 \tag{9}
\]
uniformly on those balls.

To cancel the positive norm, fix \(w\) and all the remaining insertions.
On the product of the balls for \(u,Y,W\) join a maximizer of \(|p_X|\) to a maximizer of the absolute trace in (9) by the real line segment.
The restricted factors are complex polynomials of bounded degree on \([0,1]\), with sup norms equal to the respective maxima.
For any two polynomials of these degrees the sup norm of their product is bounded below by a fixed positive multiple of the product of their sup norms.
Normalize the two nonzero polynomials and minimize on the compact product of unit spheres in their finite-dimensional spaces.
The minimum is positive since the polynomial ring has no zero divisors.
This proves (7) from (9), also when the trace vanishes identically.
This use of the earliest index is what permits the completion determinant to use just one known site subspace for its initial arguments.

For admissible \(F_j\) in (3), singular decomposition gives \(D=D(F)\) as a sum of at most \(lb\) actual insertions times scalars of absolute value at most one.
Conjugation invariance puts the conjugates of the right singular vectors in the same site subspace.
Since \(\partial_D^{r-1}X=(r-1)!\,X(DX)^{r-1}\), expanding by multilinearity in (7) gives
\[
          |\operatorname{Tr}((DX)^r)|\le C''_r H^r,\qquad
                                             1\le r\le q_0 .
\]
The coefficient of \(t^r\) in \(\det(I+tDX)\) is therefore bounded by \(C'''_r H^r\) by Newton's identities, inducting on \(r\).
There are no further terms because the rank is at most \(2lmb\).
This gives (3).

<a id="compression"></a>
## A common compression selected after the tests

Let \(U\subset\bigcap_j U_j\) be conjugation-invariant and \(Q\) a real isometry onto \(U\).
Write
\[
           \mathcal Q=I_m\otimes Q,\qquad
                   Z=\mathcal Q^{\mathsf T}X\mathcal Q .
\]
For \(F_j=Q G_j Q^{\mathsf T}\), (3) bounds the same determinant computed with \(Z\) and \(G_j\) on the smaller site space.
Indeed use \(D(F)=\mathcal Q D(G)\mathcal Q^{\mathsf T}\) and \(\det(I+AB)=\det(I+BA)\).
This also permits setting several \(G_j\)'s equal, one group for each desired sum of coefficient directions.
Thus one may assign distinct terms of a fixed summed direction to separate derivative tests.
Fixed bounded scalar factors in a sum can be included in the channel matrices.

For an asymptotic application with \(N\to\infty\), \(\dim U=N-o(N)\) and \(\dim\ker Z=o(N)\) suffice for (1) at large sizes.
Indeed the compression gives \(\operatorname{rank}X_j\ge\operatorname{rank}Z=mN-o(N)\), while \(\dim U_j\ge\dim U\).
One can check (1) this way after the smaller compression has been found.
For \(b=2m\), (3) then supplies the fixed-rank bound for the summed directions on \(Z\).
Under [the larger-rank stack hypothesis (7)](Yin_C_F0690_v1.md#statement) for these **summed** directions the [successive rank reductions](Yin_C_F0690_v1.md#sequence) give logarithmic cost \(o(N)\) at sublinear rank when \(\log H=o(N/\log N)\) with the corresponding size convention.
No stack hypothesis on the separate summands is needed for this implication.

For example, one can partition the tests into finitely many ordered groups, using the same domain within a group.
A comparison in group \(j\) need hold fixed only the coefficient data and domains through that group when verifying (2).
It can use a separate domain for each earlier pair of endpoints in (5).
The matrix \(X\) at the sampled member must be the same throughout.
All tests and ranks must hold there before applying the deterministic result.
The ordering does not assert these requirements on any particular sequence of random choices.

## Current assessment

[Selected decision](#decision-ordered-tests-reviewed)

## Assessment history

### Decision ordered-tests-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:22 |
| status | open |
| reason | The partial derivatives of earlier tests become polynomials with the earlier endpoint domains retained. Symmetry of the mixed trace permits choosing its earliest insertion first. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered tests](#statement) | Distinct conjugation-invariant site sets with both inserted endpoints restricted at each step. |
| argument | [Derivative polynomials](#argument) | Completion on each space and norm induction with preceding variables. |
| argument | [Symmetric traces](#trace) | Starting the mixed trace at its earliest index, cancellation and all bounded ranks. |
| argument | [Common compression](#compression) | Summed directions on a later subspace and use of their own stack estimate. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the larger-rank stack hypothesis (7)](Yin_C_F0690_v1.md#statement) | Coupled directions, rank bounds and stack assumption for the summed terms. |
| dependency | [completion determinant](Yin_C_F0690_v1.md#trace) | Completion determinant and identity, here on one site subspace at a time. |
| dependency | [successive rank reductions](Yin_C_F0690_v1.md#sequence) | Fixed rank to sublinear rank using the stack on the smaller space. |

### Decision ordered-tests-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:26 |
| status | proved |
| reason | Independent review verifies mixed derivative induction with the original argument domains, cyclic order in the trace and compression with shared directions. I adopt this deterministic criterion. All tests must still hold on a single underlying matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered tests](#statement) | Distinct conjugation-invariant site sets with both inserted endpoints restricted at each step. |
| argument | [Derivative polynomials](#argument) | Completion on each space and norm induction with preceding variables. |
| argument | [Symmetric traces](#trace) | Starting the mixed trace at its earliest index, cancellation and all bounded ranks. |
| argument | [Common compression](#compression) | Summed directions on a later subspace and use of their own stack estimate. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the larger-rank stack hypothesis (7)](Yin_C_F0690_v1.md#statement) | Coupled directions, rank bounds and stack assumption for the summed terms. |
| dependency | [completion determinant](Yin_C_F0690_v1.md#trace) | Completion determinant and identity, here on one site subspace at a time. |
| dependency | [successive rank reductions](Yin_C_F0690_v1.md#sequence) | Fixed rank to sublinear rank using the stack on the smaller space. |
| review | [Independent review](../audits/reviews/Yin_R_F0785_v1.md#finding) | Independent review of the ordered derivative tests and determinant bound on different site subspaces. |
