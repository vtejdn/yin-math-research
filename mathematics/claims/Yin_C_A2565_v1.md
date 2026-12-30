---
author: Yin
---

# Short replacements of long words in free products would imply the determinant sign

At 2026-12-30T15:06 UTC a delegated researcher for Yin investigated [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route).
The question was whether one could apply [C736 (5)](Yin_C_A0736_v1.md#eliminating-the-word-variables) after changing the marked group or the monomial models.
I checked the recovery of the power constraints from the singular law and the repair of the vertex actions.
The following obstruction concerns even the singular law of one matrix when the replacement keeps its coefficient matrices.
The argument uses a field of vertices as in [C708](Yin_C_A0708_v1.md#passing-to-a-vertex), here obtained by testing powers of a word and products of its conjugates.
It requires no Kazhdan hypothesis.

## Statement

For a discrete group \(G\) use left convolution, regular trace summed on matrix diagonals, and the singular measure of \(|A|\) on its full domain.
Let \(D(G)\) mean nonnegativity of the integral of the logarithm on the positive part of this measure for every square integral group matrix.
Use the convention that this integral is zero on the zero matrix.

Given \(A=\sum_{g\in E}A_g g\) with \(E\) its actual support, allow approximations
\[
                \sum_{g\in E} A_g\otimes U_g,\qquad
            U_g\in M_{|X|}(\mathbb Z H),\qquad H=*_{j}V_j,\qquad D(V_j).
\]
Here \(X\) is any nonempty finite set and the matrices are signed monomials over \(H\).
Write \(U_g=(\sigma_g,\xi_g,c_g)\) where the entry in column \(x\) is \(\xi_g(x)c_g(x)\) in row \(\sigma_g x\), with \(\xi_g(x)\in\{\pm1\}\) a scalar and \(c_g(x)\in H\).
Use the normalized trace on \(X\) and the group trace on \(H\), so a negative identity entry contributes \(-1/|X|\).
The assignments need satisfy no relations.
Even \(U_e\) can be arbitrary when \(e\in E\).
Only weak convergence of the singular measures to that of \(A\) is required.
Both \(X\) and the factors can vary along the approximation.
Write \(|h|_*\) for reduced syllable length in the indicated free product.

Suppose \(G\) is finitely generated and \(D(G)\) fails.
Then one can choose a fixed integral word matrix, evaluations \(A_N\) in \(G\) for \(N\ge2\), and \(\eta>0\) such that at each fixed \(N\) every approximating sequence as above satisfies
\[
       \liminf \sum_{g\in E_N}
               \Pr_{x\in X}\{|c_g(x)|_*\ge N\}\ \ge\ \eta ,
       \qquad E_N=\operatorname{supp} A_N.                         \tag{1}
\]
The order and the sum of absolute coefficients are bounded independently of \(N\).
The only varying marks are \(N\)-th powers of a fixed finite list of elements.
In particular (1) forces a mean total syllable length at least \(\eta N\) in the limit.
When \(G\) is a subgroup of a free product of groups with the sign, the original one-site model already gives total length \(O(N)\).
No assertion of failure of \(D\) on such a subgroup is made here.

Conversely if \(D(G)\) holds, use one site and \(G\) itself as a factor, with all labels of length at most one.
Thus on the class of free products in C736, universal bounded-cost replacement of this kind would give the full determinant sign.
Indeed a failure of the sign occurs on a finitely generated support subgroup by right coset decomposition, with the same singular measures in the ambient group.
The same reasoning applies within the torsion-free class.
In particular consider the property that for every fixed order and coefficient bound, all matrices on the free products under consideration admit the stated approximation with a common upper bound on the limiting upper mean total syllable length.
This property is equivalent to the determinant sign on all those free products.
The target free products may even be changed at every stage, retaining only the sign assumption on their factors.

## Argument

### Detecting a nontrivial word with almost trivial permutations

Fix generators \(a_1,\ldots,a_d\) of \(G\), and a square integral word matrix \(B(a)\) with negative omitted-zero logarithm.
For monomial matrices use the distance equal to the fraction of differing columns, as in [C708](Yin_C_A0708_v1.md#column-distance).
It is bi-invariant and one minus the normalized trace of a monomial lies between its distance to the identity and twice that distance.
Small column errors on the generators give small errors on every fixed word by telescoping.

There are finitely many positive integers \(p\) and a tolerance \(\beta>0\) such that agreement of the traces of \((B^*B)^p\) to within \(\beta\) of those on \(G\) excludes a nonnegative omitted-zero logarithm for \(B\).
Here the substitutions are unitary and the trace normalization is as above.
Otherwise take successively more moments and errors tending to zero.
The uniform norm bound from the coefficient sum and polynomial approximation on the squared spectral interval give weak convergence of the singular measures, contrary to [C641 (a)](Yin_C_A0641_v1.md#singular-limits).
Fix \(\delta>0\) so small that changing at most a fraction \(\delta\) of columns in each generator changes every selected trace by less than \(\beta/2\).
Indeed each trace expands into a fixed finite sum of word traces, and a word of length \(l\) changes its trace by at most \(2l\delta\).

There is a word \(s\ne e\) in \(G\) such that on every sequence of permutation assignments with all relators tending to the identity in column distance, the moved fraction of \(s\) tends to zero.
Otherwise for each nonidentity word there is a sequence with moved fraction bounded below by a positive constant on a subsequence.
For a finite list of nonidentity words choose a sufficiently large fixed Cartesian power of each corresponding action to make its word's fixed fraction arbitrarily small.
Take the Cartesian product for the different words.
The error in each relator is bounded by the sum of the errors over the copies, so the finitely many chosen relators can still be approximated arbitrarily well.
Exhausting the words gives permutation assignments converging in all word traces to the regular trace.
This contradicts the preceding finite moment test, since an integral matrix on finite permutation coordinates has nonnegative omitted-zero logarithm.
The product of its positive squared singular values is the absolute value of the lowest nonzero coefficient of its Gram characteristic polynomial.

Fix \(\epsilon=\delta/32\).
There are finitely many relators \(\mathcal R\) and a positive tolerance such that satisfying these relators to that tolerance in permutations forces the moved fraction of \(s\) below \(\epsilon\).
Otherwise exhausting the countable set of relators contradicts the choice of \(s\).
Use the indexed list
\[
           t_0=s,\qquad t_i=s a_i s a_i^{-1}\quad(1\le i\le d).
\]
For each infinite-order \(t_i\) introduce the mark \(z_i=t_i^N\).
For finite order \(m_i\) retain the fixed relation \(t_i^{m_i}=e\).

### Encoding the powers in a single singular measure

We specify the word matrix giving \(A_N\).
Its first block is \(B(a)\).
Every other square block is of the form \(\lambda I+K\) with a positive integer \(\lambda\).
Choose these integers successively so that the closed intervals \([\lambda-R,\lambda+R]\) are disjoint and above \([0,R]\), where \(R\ge1\) bounds all norms of the unshifted blocks including \(B\) under arbitrary label substitutions.
The coefficient sums give such a common \(R\) independent of \(N\).
Singular measures restrict to these intervals block by block, since the shifts are unitary multiples of \(\lambda\) even under the allowed substitutions.
One can first multiply all models on the right by \(I\otimes U_e^*\).
This preserves their singular measures and replaces the marks by \(V_g=U_gU_e^*\), with \(V_e=I\).
The identity coefficient occurs in the shifted blocks.

Use the following two kinds of blocks.

* For a desired relation \(uv=w\) among labels in \(G\), include
  \[
                \begin{pmatrix}
                 \lambda&u&w\\0&\lambda&v\\0&0&\lambda
                \end{pmatrix}.                                      \tag{2}
  \]
  The fourth singular moment of this block forces \(V_uV_v=V_w\) up to vanishing column error.
  In the Gram matrix the diagonal is scalar and two upper off-diagonal entries are \(\lambda V_u,\lambda V_w\).
  The third is \(\lambda V_v+V_u^*V_w\).
  Its squared norm in the trace Hilbert space is \(\lambda^2+1+2\lambda\operatorname{Re}\tau((V_uV_v)^*V_w)\), with \(\tau\) the normalized site and group trace.
  Thus convergence of the fourth moment forces the displayed word trace to tend to one.
* Use shifted selfadjoint blocks with unshifted parts \(s+s^{-1}\) and, for each infinite-order \(t=t_i\) with \(z=z_i\),
  \[
             t+t^{-1},\qquad
             t+t^{-1}+c(z+z^{-1})\quad(c=1,2,3).                    \tag{3}
  \]

Include (2) for every generator and its inverse, and for inverse pairs and successive prefix products so that all fixed words used in \(B,s,t_i,\mathcal R\) agree up to vanishing column error with evaluations in the \(V_{a_j}\).
Use the actual identity for the final value of every relator, including the finite-order relations.
For every varying \(z_i\) enforce the inverse relation and use (2) twice with the same output \(t_i z_i=z_i t_i\).
All auxiliary labels are fixed words in the original and new marks, without expanding the \(N\)-th powers.
This finite construction is independent of \(N\) as a word matrix.
If labels coincide in an evaluation their coefficients are collected, and their replacements automatically agree.
The triangular blocks use positive entries at their designated positions, so no tested label disappears by cancellation.

After these checks we may use the actual evaluated words, adjoints for inverses and the normalized new marks in the moments of the other blocks.
Indeed the changes have vanishing trace norm of order two since the matrices have uniformly bounded norm and only a vanishing fraction of columns change in each word.
Telescoping preserves all fixed Gram moments and hence the singular measures in the limit.
The shifted blocks in (3) are now positive, so their singular measures give all moments of their unshifted parts by translation.
In particular \(\tau(s)\rightarrow0\) in the models.
For an infinite-order \(t\), \(\tau(t^p)\rightarrow0\) for every fixed \(p\ne0\).
Indeed the trace is real and \(t^p+t^{-p}\) is a polynomial in \(t+t^{-1}\) by the two-step recurrence from multiplication by \(t+t^{-1}\).
Here and below the same letters denote the evaluated monomials.

### Recovering an unsigned exponent from three upper spectral edges

Fix \(N\) throughout the approximation.
We show that on all but a vanishing fraction of columns \(z\) agrees with \(t^N\) or \(t^{-N}\), including the scalar sign.
The choice between the two powers can depend on the column.

On a random uniform site \(x\) let \(f_x(a,b)\) be the coefficient of the group identity in the \(x,x\) entry of \(t^a z^b\), for \((a,b)\in\mathbb Z^2\).
From any subsequence take a further subsequence on which the distributions on all finite lists of these values in \(\{0,\pm1\}\) converge.
The consistent limits give a random function \(f\), for example by enumerating the pairs and subdividing the unit interval at each step according to the probabilities of the successive finite strings.
Almost surely
\[
            f=\chi\,\mathbf 1_K,\qquad K\le\mathbb Z^2,\qquad
                           \chi:K\longrightarrow\{\pm1\}             \tag{4}
\]
with \(\chi\) a homomorphism.
Indeed every fixed product or inverse of the ordered monomials agrees with the monomial of the sum or negative pair up to vanishing column error by approximate commutation.
If two monomials preserve a column up to scalar signs then their product does so with the product sign, and the inverse has the same sign.
Apply these implications to countably many pairs in the limit.
Since \(\mathbb E f(m!,0)=0\) for every \(m\ge1\), the subgroup \(K\) almost surely contains no nonzero horizontal pair.
In fact \(f(m!,0)\) tends to the indicator of having such a pair, since every nonzero integer divides \(m!\) with even quotient eventually, and bounded convergence applies.

Projection onto the second coordinate is therefore injective on \(K\).
Either \(K=0\) or \(K=\mathbb Z(a,b)\) with \(b\ge1\).
For each outcome define a law on two angles \(\theta,\phi\) modulo \(2\pi\).
Take \(\theta\) uniform and, for \(K=0\), take \(\phi\) independent uniform.
In the cyclic case choose \(\phi\) uniformly among the \(b\) solutions of
\[
                  e^{\mathrm i(a\theta+b\phi)}=\chi(a,b).
\]
The Fourier moment of index \((u,v)\) equals \(f(u,v)\).
Indeed averaging over the \(b\) roots requires \(v=kb\) and then averaging over \(\theta\) requires \(u=ka\), leaving the value \(\chi(a,b)^k\).
Consequently the mixture over (4) gives the limiting law of the unshifted sum in (3) as that of \(2\cos\theta+2c\cos\phi\).
This follows by expanding each moment, commuting up to vanishing column error, and using polynomial approximation on a common compact interval.
The required original law is given by uniform \(\theta\) and \(\phi=N\theta\), as seen by the same moment calculation in the infinite cyclic group.

For each of \(c=1,2,3\) take the probability that \(2\cos\theta+2c\cos\phi\) lies within \(u\) of \(2+2c\), multiply by \(\pi/\sqrt{u}\), and let \(u\downarrow0\).
This expression stays uniformly bounded over the components since the event requires \(2-2\cos\theta\le u\).
The limit is zero for the independent uniform law and for a fixed cyclic component with negative sign, the latter by compactness since its curve omits \((0,0)\).
For positive sign only the root through \((0,0)\) contributes near the maximum, with local expression \(\phi=-a\theta/b\) and weight \(1/b\).
The deficit from the maximum is \((1+ca^2/b^2)\theta^2+O(\theta^4)\) there.
Dominated convergence thus gives, writing \(+\) for the positive cyclic components,
\[
            \mathbb E\frac{\mathbf 1_+}{\sqrt{b^2+c a^2}}
                   =\frac{1}{\sqrt{1+cN^2}}\qquad(c=1,2,3),          \tag{5}
\]
where the integrand is zero off those components.

Weight the probability law by the integrand for \(c=2\) divided by its mean.
Set \(x=a^2/(b^2+2a^2)\) and \(x_0=N^2/(1+2N^2)\).
The other two equations give the means of \((1-x)^{-1/2}\) and \((1+x)^{-1/2}\) equal to their values at \(x_0\).
Multiply them respectively by \((1-x_0)^{3/2}\) and \((1+x_0)^{3/2}\) and add.
The resulting function is strictly convex on \([0,1/2]\) and its derivative vanishes at \(x_0\).
Thus \(x=x_0\) almost surely for the weighted law, giving \(|a|=Nb\) on the positive cyclic components.
Equation (5) now says \(\mathbb E(\mathbf 1_+/b)=1\).
Hence \(b=1\) and the sign is positive almost surely for the original law.
In (4) this gives \(f(N,1)=1\) or \(f(-N,1)=1\).
The asserted column agreement follows since this event depends on just two entries and the argument applies to every subsequence.

### The vertex forced at the sites

In the free product \(H\), call an element elliptic if it is conjugate into a factor, including the identity.
An element that is not elliptic has \(|h^{\pm N}|_*\ge2N\).
Indeed cyclic reduction gives a conjugate of a cyclically reduced word of length at least two.
Its \(k\)-th power has length \(k\) times that length, and conjugation changes lengths by a bounded amount independent of \(k\).
Apply this to \(k\) a multiple of \(N\) and use subadditivity.
In particular all finite-order elements are elliptic.

Use the tree with central vertices \(h\in H\), outer vertices \(hV_j\) with their factor types, and edges from \(h\) to \(hV_j\).
It is connected and has no reduced circuit by the free product normal form.
Edge stabilizers are trivial, so a nonidentity elliptic element fixes exactly one vertex.
Two such elements with elliptic product fix the same vertex.
Indeed if \(bc\) fixes \(p\), the midpoint of \([p,cp]=[p,b^{-1}p]\) is fixed by both \(b,c\).
For an elliptic tree isometry this midpoint is the closest fixed vertex to \(p\), since the paths from that vertex to \(p\) and its translate start in distinct directions unless \(p\) is fixed.

Write \(q=\sum_{g\in E_N}\Pr\{|c_g|_*\ge N\}\) for each assignment before normalization by \(U_e^*\).
The label of any \(V_g\) has length at least \(2N\) on a fraction at most \(2q\), by subadditivity and invariance of uniform measure under permutations.
For each \(t_i\), on sites fixed by its permutation the fraction of all sites with nonelliptic label is at most \(2q+o(1)\).
For infinite order this follows from the column agreement just proved and the length of powers on a fixed site.
For finite order the relation test already gives \(o(1)\).

Forget the \(H\)-labels and act by the signed permutations on \(X\times\{\pm1\}\), multiplying the second coordinate by the sign.
This homomorphism does not increase column distance.
The resulting permutation of \(s\) moves at most \(\epsilon\) of those points eventually, by \(\mathcal R\).
Thus on all but a fraction \(\epsilon\) of sites its site permutation fixes the site and its scalar sign is positive.
As \(\tau(s)\rightarrow0\), the fraction of sites with positive identity entry is at most \(\epsilon+o(1)\) as well.
Thus except on a fraction \(2\epsilon+2q+o(1)\) we have a nonidentity elliptic label of \(s\) fixing a unique vertex \(v(x)\), with the site itself fixed by the permutation of \(s\).
Write \(\sigma_i,b_i\) for the permutation and \(H\)-label of the evaluated generator \(a_i\), suppressing the scalar sign.
Take a site \(x\) and its image \(y=\sigma_i x\) both satisfying this condition.
The label of \(a_i s a_i^{-1}\) at \(y\) then fixes \(b_i(x)v(x)\), and its permutation fixes \(y\).
The product \(t_i\) fixes the site \(y\) and has elliptic label outside a further fraction \(2q+o(1)\).
The midpoint calculation gives
\[
                   v(\sigma_i x)=b_i(x)v(x)
\]
except on a fraction at most \(4\epsilon+6q+o(1)\) for each generator.

Extend the field arbitrarily by outer vertices on the excluded sites, adding a trivial factor if needed.
Write \(v(x)=h_x V_{j(x)}\).
Conjugate every monomial by the diagonal change of coordinates with entries \(h_x\), so the new labels are \(h_{\sigma_i x}^{-1}b_i(x)h_x\).
On each good arrow the type \(j\) is preserved and the new label belongs to \(V_j\).
Keep these arrows and complete each partial permutation within each type by an arbitrary bijection of the unused sources and targets with identity labels.
The two unused sets have equal sizes because the retained arrows are injective inside each type.
Keep the scalar signs on retained arrows and take positive signs on new arrows.
This changes at most \(4\epsilon+6q+o(1)\) of the columns per generator.
The repaired \(B\) has nonnegative logarithm, being block diagonal by types with integral matrices over the respective factors and the site trace divided by \(|X|\).
The trace on each factor agrees with its own regular trace by the identity coefficient.

If \(\liminf q<\delta/16\), pass to a subsequence with \(q<\delta/16\).
The error per generator is eventually below \(\delta\).
Before repair the selected traces for \(B\) are within \(\beta/2\) by the first block and are unchanged by the common conjugation.
After repair they are within \(\beta\), contradicting the finite moment test.
This proves (1) with \(\eta=\delta/16\).

### Scope for the length question

For the models in [C736 (5)](Yin_C_A0736_v1.md#eliminating-the-word-variables), each product of \(L_g\) unitary integral matrices over individual factors has every label of length at most \(L_g\).
Indeed the squared integral coefficient sum in a unit column is one, forcing a single signed group entry, and the same holds for rows.
This gives \(\sum_g\operatorname{rank}_{\mathbb Q}(A_g)L_g\ge N\) eventually on the tests in (1), since every displayed coefficient matrix has positive rank.
The marked-group case is included by taking one site.
The obstruction uses the same replacement for all appearances of a group element.
It leaves open changing the coefficient matrices, using unrelated operators with a prescribed singular law, and estimating the original path equations without replacing their labels.
In fact \(\mathcal P_G(A_N)\ge\mathcal P_G(B)\) for the omitted-zero logarithms, since each shifted block has all singular values above one.
For a subgroup of a free product in C736 the right side is finite by [its individual estimate](Yin_C_A0736_v1.md#statement).
The linear cost in (1) can therefore be necessary for this replacement method even on a family already bounded below.
In particular the uniform bound asked for in A0006 could hold on this class even if replacement fails.

## Current assessment

[Selected decision](#decision-reviewed-word-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:21 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The linear cost obstruction (1) with a single integral test matrix at each exponent, even with arbitrary signed monomial approximations of its singular law, and the equivalence on free products retaining the coefficient matrices. |
| argument | [Argument](#argument) | Finite trace constraints, detecting an invisible word, triangular blocks, three spectral edges for each power, the field of fixed vertices, repair and the actual scope of the obstruction. |
| dependency | [C641](Yin_C_A0641_v1.md#decision-reviewed-model-congruences) | Upper semicontinuity of the logarithm on the positive singular spectrum for uniformly bounded models. |
| support | [C708](Yin_C_A0708_v1.md#decision-reviewed-vertex-stabilizers) | Column distance and the method of retaining one factor using vertices of the free product tree, adapted here without any fixed point hypothesis. |
| dependency | [C736](Yin_C_A0736_v1.md#decision-reviewed-path-bound) | The path length bound (5) for products of integral unitaries over factors and the individual lower bound on the resulting free product. |

### Decision reviewed-word-powers

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:28 |
| status | proved |
| reason | R2544 checked recovery of all power constraints from a single singular law, the uniform fraction, the vertex repair and both directions of the equivalence. Convergence is required separately for each fixed power and an unchanged family of coefficient matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The linear cost obstruction (1) with a single integral test matrix at each exponent, even with arbitrary signed monomial approximations of its singular law, and the equivalence on free products retaining the coefficient matrices. |
| argument | [Argument](#argument) | Finite trace constraints, detecting an invisible word, triangular blocks, three spectral edges for each power, the field of fixed vertices, repair and the actual scope of the obstruction. |
| dependency | [C641](Yin_C_A0641_v1.md#decision-reviewed-model-congruences) | Upper semicontinuity of the logarithm on the positive singular spectrum for uniformly bounded models. |
| support | [C708](Yin_C_A0708_v1.md#decision-reviewed-vertex-stabilizers) | Column distance and the method of retaining one factor using vertices of the free product tree, adapted here without any fixed point hypothesis. |
| dependency | [C736](Yin_C_A0736_v1.md#decision-reviewed-path-bound) | The path length bound (5) for products of integral unitaries over factors and the individual lower bound on the resulting free product. |
| review | [R2544](../audits/reviews/Yin_R_A2544_v1.md#finding) | All statements, the witness, the spectral edge calculations and the length obstruction. |
