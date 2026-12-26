---
author: Yin
---

# Generic invertibility with a separate direction on every edge

<a id="statement"></a>
## A finite criterion for a strictly expanding block

Let \(D,B_1,\ldots,B_g\) be complex \(q\)-square matrices with \(g\ge1\), all \(B_j\ne0\), satisfying [strict expansion](Yin_C_F0424_v1.md#statement).
Thus the span of their images of \(\mathbb C^q\) is \(\mathbb C^q\), and for each nonzero proper subspace the span of the images has strictly larger dimension than the subspace.
For \(n\ge 7q^2+q+3\), form the \(n\)-by-\(n\) block matrix
\[
  M_{ii}=D_i=D+\sum_j y_{ij} B_j,\qquad
  M_{il}=\sum_j \alpha_{il,j} t_{\{i,l\},j} B_j\quad(i\ne l).            \tag{1}
\]
The scalar diagonal data \(y_{ij}\) are arbitrary, all \(\alpha_{il,j}\) are nonzero complex numbers, and there is a separate scalar variable \(t_{\{i,l\},j}\) for each unordered edge and color.
Write \(a_{il,j}=\alpha_{li,j}/\alpha_{il,j}\), so \(a_{li,j}=a_{il,j}^{-1}\).
In particular one may take \(\alpha_{li,j}=\bar\alpha_{il,j}\) for Hermitian inputs on arbitrary lines through zero, one line per position.

The determinant in (1) vanishes identically in all the variables if and only if \(qn\) is odd and the following homogeneous linear equations admit a nonzero family of complex \(q\)-square matrices \(S_i\),
\[
 \begin{split}
        S_iD_i+(S_iD_i)^{\mathsf T}&=0,\\
        S_i B_j+a_{il,j}(S_l B_j)^{\mathsf T}&=0
                                    \qquad(i\ne l,\ 1\le j\le g).
 \end{split}                                                          \tag{2}
\]
Every nonzero solution has every \(S_i\) invertible, and the solution space has dimension at most one.
In the identically singular case the nullity over the rational function field in the variables is **exactly one**.
In particular its generic rank is \(qn-1\).
There is no uniformity requirement on the sizes of the nonzero edge multipliers, or boundedness requirement on the diagonal data.

The argument works by estimating the number of independent differentials of a generic kernel vector.
All but a bounded number of site vectors have enough free coordinates for testing polynomial relations on pairs.
The diagonal equations then enter through a second rank count, which forces the remaining pairs to be free as well.

<a id="laws"></a>
## A denominator with heterogeneous directions

For the [rational denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) let \(Q\) be a fixed affine pencil of order \(h\) with \(Q(s)\) injective at a standard free semicircular tuple in a finite tracial von Neumann algebra with faithful normal trace.
Take [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) and the [strict decomposition](Yin_C_F0385_v15.md#blocks) of the nonshrunk coefficient tuple.
Assume that conditionally on the directions of the strict upper entries, their signed real coordinates on the lines through zero are independent and atomless, also independent of the diagonals.
More explicitly each entry may use its own random unit phase, with the opposite orientation using its conjugate, and a real coordinate conditionally atomless given the phases.
The phases may be deterministic.
One can also condition on the diagonals if the product and atomlessness requirements hold given these data.

Use a strict flag of the denominator, discard inactive colors in each block and use (2) for each noisy block, with the actual diagonals and phases.
Let \(p_n\) denote the probability over the diagonal and phase data that **some** such block has odd \(qn\) and a nonzero solution.
Then for all \(n\ge7h^2+h+3\),
\[
                        \mathbb P\{\det Q(W)=0\}=p_n .                \tag{3}
\]
In particular even sizes are exact almost surely there.
These conclusions require no quantitative moment bounds on the line coordinates.

Eventual invertibility almost surely under **every** coupling is equivalent to \(\sum_n p_n<\infty\).
It is equivalent to the same assertion under independent sizes.
Some coupling gives eventual invertibility almost surely exactly when \(p_n\to0\).
If \(Q(s)^{-1}\) is bounded and (D-trunc) holds, then \(p_n\) decays at least exponentially for large \(n\).
In particular eventual invertibility holds almost surely in every coupling in this class, including when some finite Hermitian evaluations are singular.
Under (L-off) with the stipulated centered unit-variance raw uppers and (D-trunc), the [planar theorem](Yin_C_F0592_v1.md#statement) then gives the full-sequence almost-sure weak Brown limit for every fixed affine realization with this denominator.
Under the same array assumptions with just free injectivity for the denominator the corresponding comparison holds on the exact events, in particular on all large even sizes.

<a id="argument"></a>
## Consequences of strict expansion for the linear system

We use \(\sum_j\operatorname{ran} B_j=\mathbb C^q\), or equivalently that \(w\mapsto(B_j^{\mathsf T}w)_j\) is injective.
Indeed take the preimage under \(D\) of the noise image span.
If the span is proper and nonzero, the preimage has at least its dimension, and the tuple sends the preimage into the span, contradicting strict expansion or fullness.
The same strict expansion holds with \(D_i\) in place of \(D\), by the definition using image spans.
These facts also hold after extension to a field of rational functions over \(\mathbb C\).
For a proposed violation, specialize a rational basis of the subspace at complex values preserving independence and avoiding the finitely many denominators.
All identically zero minors of the image list stay zero, giving a complex violation.
The specialization is possible since finitely many nonzero polynomial conditions can be imposed simultaneously over an infinite field.

Consider (2) on any subset of at least three sites, first over \(\mathbb C\).
For a fixed \(j\) and distinct \(i,l,b\), the equations through \(b\) show that \(S_i B_j\) and \(S_l B_j\) are related by a fixed nonzero scalar, independent of the solution.
The direct equation therefore imposes on \(S_i B_j\) a fixed proportionality with its transpose.
If \(S_i B_j\) is nonzero this scalar is a sign, by transposing twice.
If the scalar is not a sign then all solutions have zero there, and either transpose sign may be imposed.
At each \(i\) we thus have a fixed signed transpose condition on every \(S_i B_j\), together with skew symmetry of \(S_iD_i\).

If \(S_i\) were nonzero and singular, each \(A\) among \(D_i,B_1,\ldots,B_g\) would send \(\ker S_i^{\mathsf T}\) into \(\ker S_i\), since \(S_i A=\pm A^{\mathsf T} S_i^{\mathsf T}\).
The two kernels have the same dimension, which contradicts strict expansion.
If \(S_i=0\), the pair equations give \(S_l B_j=0\) for all colors at every other site, hence \(S_l=0\).
Thus the solution space maps injectively to its \(i\)-th matrix, with every nonzero image invertible.
Two independent images would have a nontrivial singular combination, by taking a root of the determinant of their pencil.
Hence the dimension is at most one.
Over a rational function field the solution space is its scalar extension, by elimination in linear equations with constant coefficients.

A nonzero solution makes \(\operatorname{diag}(S_i)M\) alternating by (1)–(2).
Such a matrix has even rank in characteristic zero, by splitting off an invertible alternating two-dimensional block at a nonzero entry and continuing on its orthogonal complement for the bilinear pairing.
In odd order this proves sufficiency.

<a id="first"></a>
## A kernel vector with many independent differentials

Suppose now that \(M\) has nullity \(r\ge1\) over the field of rational functions in its \(N=g n(n-1)/2\) variables \(t\).
Adjoin \(r\) further independent scalar variables \(u\) and denote the resulting field by \(F\).
Take \(x=(x_i)_{i=1}^n\in F^{qn}\) in the kernel of \(M\) by using \(u\) as free coordinates in linear elimination.
Write \(d\) for the ordinary differential in \(t,u\), using formal partial derivatives, so \(dx\) is a \(qn\)-by-\((N+r)\) matrix over \(F\).
In particular \(d(t,x)\) has rank \(N+r\).
Define the linear map
\[
           A_x:F^N\to F^{qn},\qquad A_x v=(M(v)-M(0))x ,
\]
where \(v\) replaces the edge variables.
Then
\[
                       M\,dx+A_x\,dt=0.                               \tag{4}
\]
On the kernel of \(dx\), projection to \(dt\) is injective and has image in \(\ker A_x\).
It follows that
\[
                   \operatorname{rank}dx\ge \operatorname{rank} A_x+r . \tag{5}
\]
Also every \(z\in\ker M^{\mathsf T}\) belongs to \(\ker A_x^{\mathsf T}\) by (4), since \(dt\) is surjective.

Let \(U\subset F^q\) span the \(x_i\), with dimension \(s\ge1\), and let \(V=\sum_j B_j U\) have dimension \(b\).
Equation (1) on \(x\) gives \(DU\subseteq V\).
If \(s<q\), then \(b>s\) by strict expansion.
We claim \(\operatorname{rank} A_x\ge nb-sb\).
Its image is in \(V^n\).
A functional on \(V^n\) killing that image is a list of rows on \(V\), written \(z_i^{\mathsf T}\), satisfying
\[
              z_i^{\mathsf T}B_j x_l+
                     a_{il,j}z_l^{\mathsf T} B_j x_i=0
                            \qquad(i\ne l,\ 1\le j\le g).              \tag{6}
\]
Choose \(s\) reference sites \(S\) whose \(x_l\)'s form a basis of \(U\).
For \(i\notin S\), (6) determines the values of \(z_i^{\mathsf T}\) on the spanning list \(B_j x_l,\ l\in S\), from the \(s\) reference rows.
Thus there are at most \(sb\) free coefficients in the annihilator, proving the claim.

On the other hand, all \(x_i\) are linear combinations of the reference columns with rational coefficients.
Differentiating these formulas gives
\[
                     \operatorname{rank} dx\le sq+(n-s)s .
\]
This and (5) would imply \(n(b-s)\le s(q-s)+sb-r\) if \(s<q\), contradicting our size bound.
Consequently \(s=b=q\).
With \(S\) now of size \(q\), put
\[
      \mathcal Z=\ker A_x^{\mathsf T},\qquad
       c=\dim_F\mathcal Z\le q^2,\qquad
       a=qn-\operatorname{rank}dx\le c-r .                            \tag{7}
\]

<a id="parameters"></a>
## Restricting the free parameters to a bounded list of sites

Choose \(q\) columns \(B_j x_l,\ l\in S\), forming a basis of \(F^q\).
For \(z\in\mathcal Z\) and \(i\notin S\), the equations (6) on these columns give
\[
                            z_i=T_i x_i .                              \tag{8}
\]
The matrix \(T_i\) depends linearly on the reference entries \(z_S\) with coefficients rational in \(x_S\).
Indeed each required value of the row in (6) is linear in \(x_i\), and the column basis is the same at every such site.
Substitute (8) into all the equations (6).
The remaining system on \(z_S\) has \(q^2\) scalar unknowns.
Keep a maximal independent list of equations over \(F\), involving at most \(2q^2\) sites beyond \(S\).
With \(E_0\) the union of those sites and \(S\), there is a basis \(z^1,\ldots,z^c\) of \(\mathcal Z\) whose reference entries and all the corresponding matrices \(T_i^k\) in (8) have entries rational in \(x_{E_0}\).
This follows by solving just the independent equations, whose coefficients use only these coordinates.

We describe the independence needed in (8).
For a site set \(E\) put \(a_E=q|E|-\operatorname{rank}d x_E\).
It is nondecreasing under inclusion and bounded by \(a\).
Starting from any \(E_0\), if a set of one or two outside sites has differentials dependent modulo the rows of \(d x_{E_0}\), add those sites to the current set.
Repeat using the enlarged set each time.
Every addition strictly increases the integer deficit, so at most \(2a\) more sites are needed to get a set \(E\) where every one or two remaining sites have independent differentials modulo \(d x_E\).
Their coordinates are algebraically independent over \(\mathbb C(x_E)\).
Indeed if there were a polynomial relation, take a nonzero polynomial of least total degree giving one.
Its coefficients are rational in the entries on \(E\), so their differentials belong to the span factored out.
Differentiation therefore makes every partial derivative of that polynomial vanish at the tested coordinates.
A nonconstant polynomial in characteristic zero has some nonzero partial derivative of smaller degree, a contradiction.
This argument includes \(E=\varnothing\) when the selected differentials are simply independent.

Take this enlargement of our chosen \(E_0\), so \(|E|\le q+4q^2\).
For every basis vector \(z^k\), take \(i\notin E\) and use (8) in (6).
If \(l\notin E\) is distinct, the resulting bilinear polynomial in \(x_i,x_l\) vanishes with coefficients in \(\mathbb C(x_E)\).
When \(l\in E\) one has instead a linear polynomial in \(x_i\).
Thus for the basis, and by linear combination for every \(z\in\mathcal Z\) with its corresponding \(T_i\),
\[
 \begin{split}
        T_i^{\mathsf T}B_j+a_{il,j} B_j^{\mathsf T}T_l&=0
                                              &&(i,l\notin E,\ i\ne l),\\
        T_i^{\mathsf T} B_j x_l+a_{il,j} B_j^{\mathsf T}z_l&=0
                                              &&(i\notin E,\ l\ne i).
 \end{split}                                                          \tag{9}
\]
In the second line the equation for \(l\notin E\) follows by applying the first line to \(x_l\).
The passage to arbitrary coefficients in \(F\) is made only after obtaining the identities on the basis.

<a id="second"></a>
## The diagonal equations and the last dimension count

For \(z\in\mathcal Z\), the identity \(z^{\mathsf T} Mx=0\) gives
\[
                        \sum_i z_i^{\mathsf T}D_i x_i=0               \tag{10}
\]
since the edge contributions vanish by (6).
Define the \(c\)-column matrix \(G\) with block rows on \(i\notin E\) by
\[
                 G_{ik}=\big((T_i^k)^{\mathsf T}D_i+
                                    D_i^{\mathsf T}T_i^k\big)x_i .
\]
This is the gradient in the outside coordinates of (10) on each chosen basis vector when \(x_E\) is fixed.
Indeed \(z_i^k\) on \(E\) and \(T_i^k\) outside \(E\) are rational in \(x_E\).
Differentiate (10) on variations in \(\ker d x_E\).
The resulting outside variations are killed by \(G^{\mathsf T}\), and their dimension is \(\operatorname{rank}dx-\operatorname{rank}d x_E\), by projecting the image of \(dx\) onto its \(E\)-coordinates.
Writing \(b_0=\operatorname{rank}G\), we have
\[
                  b_0\le a-a_E,\qquad c-b_0\ge r+a_E.                \tag{11}
\]

There is also a direct description on actual left kernel vectors.
For \(z\in\ker M^{\mathsf T}\), write \(z=\sum_k v_k z^k\) as allowed by (4).
For each \(i\notin E\) the off-diagonal terms of \((M^{\mathsf T}z)_i\) are by (9)
\[
 \sum_j\sum_{l\ne i} \alpha_{li,j} t_{\{i,l\},j} B_j^{\mathsf T}z_l
          =-T_i^{\mathsf T}\sum_j\sum_{l\ne i}
                         \alpha_{il,j} t_{\{i,l\},j} B_j x_l
          =T_i^{\mathsf T} D_i x_i .
\]
Adding \(D_i^{\mathsf T}z_i\) gives \((Gv)_i=0\).
Thus all such left kernel vectors correspond to coefficients \(v\in\ker G\).

Keep \(b_0\) independent scalar rows of \(G\), adding their sites to \(E\).
Enlarge the resulting set once more by the differential procedure, calling the result \(E'\).
Its size is at most \(q+4q^2+q^2+2q^2=q+7q^2\), leaving at least three sites.
A basis of \(\ker G\) is rational in \(x_{E'}\), by solving the retained rows.
For each such basis element, \(Gv=0\) gives
\[
                     (T_i^{\mathsf T}D_i+D_i^{\mathsf T}T_i)x_i=0
                                                   \quad(i\notin E').
\]
The coefficient matrix is rational in \(x_{E'}\), and the free coordinates of \(x_i\) force that matrix to be zero.
Hence by (9) every \(v\in\ker G\) gives a solution of (2) on the complement of \(E'\), taking \(S_i=T_i^{\mathsf T}\).
The map to this solution space is injective.
In fact, if all these \(T_i\) vanish, fix any one such \(i\) in the second line of (9).
It gives \(B_j^{\mathsf T}z_l=0\) for all colors and every \(l\ne i\), so all these \(z_l\) vanish, and \(z_i=0\) by (8).
Then \(v=0\).

By the one-dimensional bound for (2) and (11),
\[
                         1\ge c-b_0\ge r+a_E\ge1 .
\]
It follows that \(r=1\), \(a_E=0\), and **every pair** \(x_i,x_l,\ i\ne l\), has algebraically independent coordinates over \(\mathbb C\).
Indeed the differentials on \(E\) are independent, and any one or two outside \(E\) have independent differentials modulo those on \(E\).
This concerns \(E\) from the first enlargement, even though we used the larger \(E'\) to bound \(c-b_0\).

<a id="restore"></a>
## Restoring the excluded sites

Take a nonzero \(z\in\ker M^{\mathsf T}\).
On the complement of \(E'\) its matrices \(T_i\) are a common nonzero multiple of a fixed complex family, since (2) on this complement has constant coefficients and a one-dimensional solution space.
Rescale \(z\) to use those complex matrices in (8).
For \(l\in E'\), fix one \(i\notin E'\).
The second line of (9) determines \(z_l\) by
\[
                B_j^{\mathsf T}z_l
                       =-a_{il,j}^{-1}T_i^{\mathsf T} B_j x_l
                            \qquad(1\le j\le g).
\]
Using a fixed complex left inverse of \(w\mapsto(B_j^{\mathsf T}w)_j\) gives \(z_l=T_l x_l\) for a complex matrix \(T_l\) also at these sites.
Now (6) on each pair has constant bilinear coefficients, so pair independence gives the first line of (9) on **every** pair.
Use the calculation of \((M^{\mathsf T}z)_i\) once more, now on every site and with those constant matrices.
It gives \((T_i^{\mathsf T}D_i+D_i^{\mathsf T}T_i)x_i=0\), forcing the coefficient matrix to vanish by independence of the coordinates at that site.
Thus (2) holds everywhere with \(S_i=T_i^{\mathsf T}\).
All are invertible, so \(M\) has even rank.
Since its nullity is one, \(qn\) is odd as asserted.

<a id="probability"></a>
## Conditional laws and the bounded free inverse

A nonzero complex polynomial in independent atomless real variables has probability zero of vanishing.
Indeed keep a nonzero coefficient polynomial in the preceding variables, use induction to see that this coefficient is nonzero almost surely and apply the finite root test in the last variable.
Given the diagonal and phase data, use this fact on the determinant in (1).
The strict flag exists because a shrunk subspace would contradict free injectivity, and the noiseless diagonal blocks are invertible scalar blocks.
The determinant factors into the fixed changes of basis and the finitely many block determinants.
Consequently conditional singularity has probability either zero or one and (2) gives exactly (3).
The event is measurable by a finite linear rank test.

Summability of (3) gives eventual invertibility in every coupling by the first Borel–Cantelli lemma, and divergence gives infinitely many singular sizes almost surely with independent sizes by the second lemma.
For some coupling, eventual invertibility requires \(p_n\to0\) by bounded convergence.
Conversely use a single uniform variable on \((0,1)\) to prescribe singularity at size \(n\) when the variable is at most \(p_n\).
Sample from the one-size law restricted to the indicated event and normalized, omitting any zero-probability choices.
This preserves the one-size laws and gives eventual invertibility almost surely when \(p_n\to0\).

Suppose now that \(Q(s)\) has bounded inverse.
For any odd strict block a solution of (2) forces at every site
\[
                   (S_iD_i)^{\mathsf T}=-S_iD_i,\qquad
                   (S_i B_j)^{\mathsf T}=\epsilon_j S_i B_j
                                     \quad(\epsilon_j=\pm1)
\]
by the three-site argument.
If this were possible at sites with diagonal vectors tending to zero, normalize \(S_i\) to Hilbert–Schmidt norm one and pass to a subsequence with fixed signs and convergent matrices.
The nonzero limit \(S\) gives the same equations with \(D\) in place of \(D_i\), and is invertible by the kernel argument.
Assign auxiliary real symmetric inputs at signs \(\epsilon_j=-1\) and purely imaginary skew inputs with zero diagonal at signs \(\epsilon_j=1\).
Then this odd block is obstructed for the [fixed-law test](Yin_C_F0385_v17.md#statement), contradicting the [bounded-inverse exclusion](Yin_C_F0394_v1.md#parity) for the full pencil.
No choice across different blocks is needed since just one obstructed block would suffice.

There are only finitely many blocks, so a fixed \(\delta>0\) exists such that one site with \(\max_j |W_{j,ii}|\le\delta\) rules out every obstruction.
By (D-trunc) the sum of the probabilities of the complementary site events is \(o(n)\).
Independence gives probability at most \((o(n)/n)^n\) that every site is exceptional, by the arithmetic-geometric mean inequality.
This proves the claimed bound on \(p_n\).
Combining eventual exactness or the indicated event restriction with the planar theorem gives the weak assertions.

## Current assessment

[Selected decision](#decision-lines-reviewed)

## Assessment history

### Decision lines-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:46 |
| status | open |
| reason | Two differential rank counts reduce generic singularity to a global family of alternating forms. Independent verification of the algebraic and probabilistic conclusions is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Generic rank criterion](#statement) | All nonzero directed edge multipliers, unrestricted diagonal data in (1), the size bound, skew form system, parity and exact nullity. |
| support | [Conditional laws](#laws) | Atomless coordinates, direction and diagonal conditioning, couplings, even sizes and the bounded-inverse implication. |
| argument | [Skew systems](#argument) | Whole proof, starting with the field extension and uniqueness on any set of at least three sites. |
| support | [First dimension bound](#first) | Differential ranks, reference sites and spanning all channels. |
| support | [Parameters](#parameters) | Rational dependence on finitely many sites and independence over the resulting field. |
| support | [Second count](#second) | Gradient constraints, two enlargements and the surviving solution space. |
| support | [Restoration](#restore) | All excluded sites, constant family, pair independence and even rank. |
| support | [Probabilities](#probability) | Conditional rank test, attainable couplings and exclusion of obstructions by bounded free inversion. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#statement) | Definition and duality for a tuple including its drift. |
| support | [rational denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite domain and eventual exactness in the denominator tiers. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array independence, diagonal truncation and the additional assumptions at the weak conclusion. |
| dependency | [strict decomposition](Yin_C_F0385_v15.md#blocks) | Tight flags at a nonshrunk numerical tuple. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Use on actual exact events under both qualitative conditions. |
| dependency | [fixed-law test](Yin_C_F0385_v17.md#statement) | Meaning of an obstructed block for the auxiliary input signs. |
| dependency | [bounded-inverse exclusion](Yin_C_F0394_v1.md#parity) | Incompatibility with bounded free inversion of the entire denominator. |

### Decision lines-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:58 |
| status | proved |
| reason | The two rank counts force nullity one and pair independence even at the excluded sites. The source and target kernels in the strict expansion step now have the labels checked explicitly in the independent review. This proves the parity criterion and the stated exact-domain consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Generic rank criterion](#statement) | All nonzero directed edge multipliers, unrestricted diagonal data in (1), the size bound, skew form system, parity and exact nullity. |
| support | [Conditional laws](#laws) | Atomless coordinates, direction and diagonal conditioning, couplings, even sizes and the bounded-inverse implication. |
| argument | [Skew systems](#argument) | Whole proof, starting with the field extension and uniqueness on any set of at least three sites. |
| support | [First dimension bound](#first) | Differential ranks, reference sites and spanning all channels. |
| support | [Parameters](#parameters) | Rational dependence on finitely many sites and independence over the resulting field. |
| support | [Second count](#second) | Gradient constraints, two enlargements and the surviving solution space. |
| support | [Restoration](#restore) | All excluded sites, constant family, pair independence and even rank. |
| support | [Probabilities](#probability) | Conditional rank test, attainable couplings and exclusion of obstructions by bounded free inversion. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#statement) | Definition and duality for a tuple including its drift. |
| support | [rational denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite domain and eventual exactness in the denominator tiers. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array independence, diagonal truncation and the additional assumptions at the weak conclusion. |
| dependency | [strict decomposition](Yin_C_F0385_v15.md#blocks) | Tight flags at a nonshrunk numerical tuple. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Use on actual exact events under both qualitative conditions. |
| dependency | [fixed-law test](Yin_C_F0385_v17.md#statement) | Meaning of an obstructed block for the auxiliary input signs. |
| dependency | [bounded-inverse exclusion](Yin_C_F0394_v1.md#parity) | Incompatibility with bounded free inversion of the entire denominator. |
| review | [Independent review](../audits/reviews/Yin_R_F0599_v1.md#finding) | Generic rank, sitewise alternating forms, kernel labels, conditional probabilities and bounded free inversion. |
