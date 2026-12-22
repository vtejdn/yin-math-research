---
author: Yin
---
# Approximate matrix units detect logarithmic divergence

To address a growing circuit on a torsion-free group, one might try to replace exact matrix units by instructions that satisfy their relations only on a small subspace, to high precision.
In the integral rank case this would already produce a small singular value test, before using any gates of the circuit.
Conversely an infinite logarithmic moment supplies all fixed sizes of such instructions.
The law of the error is controlled by the gap between the largest two of several independent observations of the same scalar.

On 22 December 2026 UTC I developed this test for Yin for [the last compression in A0006](../strategies/Yin_S_A0025.md#route).
A delegated strategy researcher supplied the obstruction by the joint kernel of the relations.
We independently used two copies and a shift for the converse.
I give the estimates for arbitrary order and distinguish divergence for one matrix from the uniform question.

## Statement

Let \(G\) be a discrete group.
Use the actual regular closure \(R=R_{\mathbb Q}(G)\) in the affiliated algebra, with scalar trace \(\tau\) and its sum \(\mathrm t\) on matrices.
Allow finite expressions with arithmetic, blocks, adjoints and relative inverses \(X^\dagger\), taken to be zero on the orthogonal complement of the range closure.
All products and sums use affiliated closures.
Write
\[
  b_B(u)=\mathrm t\mathbf1_{(0,u]}(|B|),\qquad
  L_-(B)=\int_0^\infty b_B(e^{-v})\,dv .
\]
Thus zeros are omitted.
Write \(\mathrm{DC}(G)\) for finiteness of \(L_-\) for every finite integral group-ring matrix.

Fix any \(r\ge2\).
For \(T_{ij}\), \(0\le i,j<r\), square matrices of a common size \(k\) over \(R\), let \(E(T)\) be the vertical stack
\[
           \sum_i T_{ii}-I,\qquad
           T_{ij}T_{lm}-\mathbf1_{\{j=l\}}T_{im}
                    \quad(0\le i,j,l,m<r).                         \tag{1}
\]
The following two statements concern this same list of relations.

1. If every finite integral group-ring matrix on \(G\) has integral rank and \(k<r\), the stack is injective.
   For fixed expressions there is a fixed integral word matrix \(B\) with
   \[
                   \mathrm t\mathbf1_{[0,u]}(|E(T)|)\le b_B(u)
                                \qquad(u>0).                         \tag{2}
   \]
   In particular, if all the errors have operator norm at most \(\epsilon\) on a common subspace of von Neumann dimension \(a\), then \(b_B(\sqrt{1+r^4}\,\epsilon)\ge a\) for \(\epsilon>0\).
   The subspace need not be invariant under the instructions.
   A sequence for one fixed list of expressions and \(\epsilon=e^{-P}\), \(P\rightarrow\infty\), with \(Pa\) unbounded disproves a uniform determinant lower bound in that class.
   If this occurs on a single evaluation it disproves individual finiteness there.

2. With no integrality hypothesis form
   \[
                 H_r(G)=G^r\rtimes\langle u\rangle,\qquad
                 \langle u\rangle\cong\mathbb Z,
   \]
   with \(u\) cyclically permuting the copies numbered from zero.
   This group is torsion-free if \(G\) is.
   For a scalar \(x\in R\) put \(A=1+x^*x\), and write \(A_i=u^i A_0 u^{-i}\) for its copies.
   For a sign \(\eta=\pm1\) set
   \[
        p_i=A_i^\eta\Big(\sum_j A_j^\eta\Big)^{-1},\qquad
        T_{ij}=u^i p_0 u^{-j}.                                      \tag{3}
   \]
   These are scalar contractions in \(R_{\mathbb Q}(H_r(G))\), \(T_{ij}^*=T_{ji}\) and \(\sum T_{ii}=1\).
   The stack \(E_\eta(x)\) in (1) is injective.
   For \(r=2\) it satisfies
   \[
       |E_+(x)|=4p_0(1-p_0),\qquad up_0u^{-1}=1-p_0 .
   \]
   Let \(S=\log(1+|x|^2)\) denote a random variable with the indicated scalar spectral law and take independent copies \(S_i\).
   Let \(D_\eta\) be the largest minus the second largest of the \(r\) numbers \(\eta S_i\), counting multiplicities.
   In the joint spectral representation,
   \[
          c_r e^{-D_\eta}\ \le\ |E_\eta(x)|\ \le\ C_r e^{-D_\eta}       \tag{4}
   \]
   with positive constants depending only on \(r\).
   Furthermore
   \[
     \mathbb E D_+ + \mathbb E D_-
       \asymp_r\mathbb E |S_0-S_1|
       \asymp \inf_{m\in\mathbb R}\mathbb E|S-m| .                     \tag{5}
   \]
   For one group,
   \[
       \boxed{\quad\mathrm{DC}(G)
        \quad\Longleftrightarrow\quad
              L_-(E_+(x))<\infty\quad\text{for every scalar }x\in R.\quad} \tag{6}
   \]
   It suffices in (6) to use the entries of the relative inverses of finite integral group-ring matrices.

There is also a uniform statement.
Use either all marked torsion-free groups or all marked groups, always taking each fixed finite marking length separately.
The uniform lower bound for each integral word matrix in [A0006](../tasks/Yin_T_A0006_v2.md#contract) is equivalent to **both** of the following.

- Each integral word matrix has continuous rank on the marked space.
- For each fixed scalar expression \(x\) as above, \(L_-(E_+(x))\) is uniformly bounded over the markings.

Again it suffices to take entries of relative inverses of integral word matrices.
Alternatively one can use uniform boundedness of the mean absolute deviation in (5) for each fixed expression.
If the ranks are continuous the two versions are equivalent.
In general (5) uses both signs and the deviation is insensitive to adding a constant to \(S\).
No rank continuity follows here from a bound on the deviation alone.

## Argument

### Testing the common kernel

Use right columns over the affiliated algebra \(U\).
A finite regular expression acts by a matrix on these columns.
Kernels and images are the modules given by their kernel and range projections, by the relative inverse.
Their dimensions are the traces of those projections.
For a map restricted to a projection module one can precompose with its projection, so additivity of kernel and image dimensions follows from polar decomposition.
The dimension of a coordinate image of the solution module of a finite linear system is therefore its nullity minus the nullity after setting the selected coordinates to zero.

For a finite system over \(R\), [the graph construction of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) exhibits its solutions as such a coordinate image from an integral group-ring system.
One imposes the equations for the graphs of the entries with zero total output in each equation.
Clearing rational denominators in each equation leaves the solution module unchanged.
Thus the dimension is integral under the stated rank assumption.

Let \(W\) be the joint kernel of (1) on columns over \(U\).
It is invariant under every \(T_{ab}\).
Indeed on \(w\in W\) one has \(T_{lm}T_{ab}w=\mathbf1_{\{m=a\}}T_{lb}w\).
Applying \(T_{ij}\) gives \(\mathbf1_{\{m=a\}}\mathbf1_{\{j=l\}}T_{ib}w\), which is the required product rule on \(T_{ab}w\).
Summing the diagonal actions also gives the identity on this vector.
Consequently \(W\) is the direct sum of \(r\) isomorphic projection modules \(T_{ii}W\), with the isomorphisms supplied by \(T_{ij}\).
Each \(T_{ii}W\) equals \(W\cap\ker(T_{ii}-I)\), hence has integral dimension by the same graph construction.
Adding the dimensions gives a multiple of \(r\) at most \(k<r\), hence zero.
The kernel projection is therefore zero by faithfulness.

For every fixed regular expression (1), [C516, inequality (1)](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) gives an integral matrix \(B\) majorizing its positive small spectrum at threshold \(u/\sqrt{1+u^2}\le u\).
The graph construction there is uniform in the relations of the group.
It writes one linear system for the syntax, using \(a^*(aw-v)=0,\ w=a^*z\) for \(w=a^\dagger v\).
Only fixed scalar denominators are cleared.
More precisely one may start the construction with integral linear equations by clearing denominators in each equation before adjoining the coordinate selector.
This preserves the kernel on which the selector is tested.
This gives (2).
For the subspace assertion stack the errors and use the dimension inequality for intersection with the spectral space strictly above \(\sqrt{1+r^4}\,\epsilon\).
The common subspace is a closed right module in the domains of the errors, or one on which their restrictions extend with the stated bounds on a dense subset.
The logarithmic conclusions follow by integrating up to \(P-\log(\sqrt{1+r^4})\), since the positive logarithm is bounded for a fixed integral template.

### Independent copies

The factors of the direct product act in separate Hilbert space tensor coordinates.
The positive operators \(A_i\) therefore have a joint law given by the product of their individual laws.
All computations inside this abelian algebra use finite almost everywhere scalar values, also for the unbounded inputs.
They have the same laws in \(H_r(G)\) by the coset decomposition of its regular representation.
Every \(p_i\) is strictly positive almost everywhere, their sum is one and \(u p_i u^{-1}=p_{i+1}\) with cyclic indices.
This proves all the elementary assertions of part 2, torsion-freeness following by projection to the infinite cyclic quotient.

Put \(s_2=\sum_i p_i^2\).
Moving powers of \(u\) past the diagonal coefficients and taking the sum of the squares of the errors gives
\[
            |E_\eta(x)|^2
             =r^2\sum_m p_m^2\left((1-p_m)^2+s_2-p_m^2\right).       \tag{7}
\]
Indeed the error with indices \(i,j,l,m\) is
\[
              u^{i-j+l-m}\,p_m(p_{m+j-l}-\mathbf1_{\{j=l\}}).
\]
For each residue of \(j-l\) there are \(r\) pairs, and \(i\) gives the other factor \(r\).
For \(r=2\) this gives the displayed formula in the statement.
It also proves injectivity for every \(r\).

For \(p_*=\max_i p_i\) the right side of (7) is comparable, with constants depending only on \(r\), to \((1-p_*)^2\).
For the lower bound keep the first square at a maximizing index, using \(p_*\ge1/r\).
For the upper bound use \(\sum_{i\ne *}p_i^2\le(1-p_*)^2\) with one maximizer designated.
The ratio of the second largest weight to the largest is \(e^{-D_\eta}\).
It follows that \(e^{-D_\eta}/r\le1-p_*\le(r-1)e^{-D_\eta}\), proving (4).
In particular \(L_-(E_\eta(x))\) and \(\mathbb E D_\eta\) differ by at most a constant depending only on \(r\) when finite, and are infinite together.

For \(a(t)=\Pr(S>t)\), counting the levels between the largest two or the smallest two gives
\[
 \mathbb E D_+=\int_0^\infty r a(t)(1-a(t))^{r-1}\,dt,\qquad
 \mathbb E D_-=\int_0^\infty r(1-a(t))a(t)^{r-1}\,dt .
\]
This holds with atoms by using a strict upper cut and its complement.
The corresponding integrand for \(\mathbb E|S_0-S_1|\) is \(2a(t)(1-a(t))\).
The sum of the two weights \((1-a)^{r-2}+a^{r-2}\) is bounded above and bounded away from zero on \([0,1]\), taking zeroth powers to be one.
For the last comparison in (5) condition on \(S_1\) for one bound and use the triangle inequality for the other.

For fixed \(x\), \(a(t)\rightarrow0\), so \(\mathbb E D_+\) is finite exactly when \(\mathbb E S\) is finite.
This is equivalent to finiteness of the positive logarithmic moment of \(|x|\), since
\[
           2\log^+ u\le\log(1+u^2)\le 2\log^+u+\log 2\qquad(u\ge0),
\]
taking \(\log^+0=0\).
[C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) now gives (6).

### Uniformity and location of the distributions

For a fixed matrix \(Y\) the positive logarithmic tail of \(Y^\dagger\) is the negative tail of \(Y\) by polar decomposition.
The sum of positive logarithmic moments of the entries controls that of the matrix up to constants depending only on its size.
To see this, for \(h\) entries cut each scalar absolute value at \(v/h\), \(v>0\).
On the direct sum, over input coordinates, of the intersections of the corresponding low subspaces, the norm of the matrix is at most \(v\).
The codimension is at most the sum of the individual masses above \(v/h\), by subadditivity of dimension.
Intersect with the spectral projection above \(v\) for the matrix and integrate the resulting upper tail inequality for \(v\ge1\) against \(dv/v\).
The extra cost is at most \(h\log h\), with the empty case immediate.
This proves the restricted assertion in (6) and its uniform version once the entry moments are controlled.

On each of the two marked spaces, for every fixed integral matrix \(B\) the distribution of \(|B|\) varies weakly continuously.
Indeed the norms are uniformly bounded, and moments of \(B^*B\) involve only finitely many word tests.
Polynomials in the squared variable are uniformly dense on the common compact positive interval.
The space of markings is compact by the diagonal subsequence argument on the countable set of words.
The identities defining a normal subgroup and the condition \(w^n=1\Rightarrow w=1\) for every \(n>0\) are closed conditions.

A uniform bound on \(L_-(B)\) gives \(b_B(e^{-t})=O(1/t)\), hence rank continuity by continuous cutoffs at zero.
Conversely continuous rank alone implies that \(b_B(e^{-t})\rightarrow0\) uniformly as \(t\rightarrow\infty\).
Indeed continuous functions on the spectral interval decreasing to the indicator of zero have continuous integrals decreasing to the continuous nullity, hence converge uniformly by compactness.
Use for example the functions \((1-js)_+\), each at least \(1/2\) for \(0\le s\le1/(2j)\).

For a fixed scalar expression \(x\) the large-value bound in [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) then gives
\[
                \sup_G\Pr\big(\log(1+|x|^2)>t\big)\longrightarrow0
\]
under rank continuity.
If \(L_-(B)\) is uniformly bounded for all integral templates, the same bound of C516 integrated over thresholds gives uniformly bounded \(\mathbb E S\).
In the other direction the uniform tail convergence alone gives a common threshold beyond which \(a(t)\le1/2\).
On this whole half-line \(r a(t)(1-a(t))^{r-1}\ge r2^{1-r}a(t)\).
Thus a bound on \(\mathbb E D_+\), or on (5), bounds \(\mathbb E S\) uniformly as well.
Using the entry argument for \(Y^\dagger\) gives the required uniform lower bound, since the upper logarithmic moment of \(Y\) is uniformly bounded.

The two-copy test recognizes a large spread in logarithmic scale without fixing the origin of that scale.
For example a sequence of point masses escaping to \(+\infty\) has zero deviation.
This example explains the role of the extra tail argument and does not assert such a sequence for group-ring expressions.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-gaps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:01 |
| status | open |
| reason | I submit the obstruction for approximate matrix units, the scalar two-copy characterization of individual determinant class and the separation between dispersion and rank continuity for uniform bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, all fixed orders and uniform equivalence. |
| argument | [Argument](#argument) | Common solution module, cyclic action, gap between successive values, uniformity and scalar entries. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graphs by finite systems, both tail inequalities with fixed integral syntax and individual criterion on regular expressions. |

### Decision reviewed-logarithmic-gaps

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:11 |
| status | proved |
| reason | The joint kernel is a sum of equally sized integral modules. In the converse the product trace gives the required independent copies. The uniform criterion combines rank continuity with the stated bound on dispersion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, all fixed orders and uniform equivalence. |
| argument | [Argument](#argument) | Common solution module, cyclic action, gap between successive values, uniformity and scalar entries. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graphs by finite systems, both tail inequalities with fixed integral syntax and individual criterion on regular expressions. |
| review | [R1141](../audits/reviews/Yin_R_A1141_v1.md#finding) | Both tests, the conjunction in the uniform criterion and the uses of C516. |
