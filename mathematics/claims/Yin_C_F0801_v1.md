---
author: Yin
---

# Dense directions in the sparse propagation test

<a id="statement"></a>
<a id="offset"></a>
## Centered Bernoulli letters and a common direction of the means

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider genuinely centered Bernoulli arrays of arbitrarily slowly growing degree.
The argument uses the actual Gaussian middle forces to relax the condition \(H P=0\) in the earlier finite propagation test.
This permits a fixed direction to occur at all the pairs, provided its output is controlled by the stable ideal.

Use the fixed realization, array independence, trace normalizations, coupling and free injectivity in [the sparse theorem](Yin_C_F0800_v1.md#statement).
Take real symmetric letters with zero diagonal and independent strict upper entries
\[
              \frac{M-p_n}{\sqrt{n p_n(1-p_n)}},\qquad
                   M\sim{\rm Bernoulli}(p_n),\qquad
                     d_n=n p_n\rightarrow\infty,\quad p_n\le 1/2.
\]
Let \(Q_j,M_j\) be the coefficients of letter \(j>0\) in the denominator and numerator.
Choose strict flags over the constants for \(Q\) and over the level field for \(M_z\), and write \(Q_j^\beta,M_j^\alpha\) for the corresponding strict diagonal coefficients, with one index per copy, including all constant types.
Assume
\[
        \operatorname{rank}\Big(\sum_{j>0} Q_j\Big)
            =\sum_\beta\operatorname{rank}\Big(\sum_{j>0}Q_j^\beta\Big),  \tag{A}
\]
\[
        \operatorname{rank}\Big(\sum_{j>0} M_j\Big)
            =\sum_\alpha\operatorname{rank}\Big(\sum_{j>0}M_j^\alpha\Big). \tag{B}
\]
Ranks are taken over the level field.
Then through all dimensions the empirical eigenvalue probabilities of the actual Moore–Penrose output converge weakly almost surely to the Brown probability of its free evaluation.
This includes arbitrary multiplicities and extensions satisfying the two equalities, convergence of the means and the almost sure and moment conclusions for centered potentials in the sparse theorem.
In particular (A) is automatic when the denominator coefficients sum to zero, and (B) is automatic for a single strict numerator.
The mean contributions need not cancel.
The centered inputs still contain the original deterministic mean subtractions when evaluating the pseudoinverse.

A development agent for Yin obtained this criterion using the stable output ideal on 2026-12-27.

<a id="criterion"></a>
## A subspace of dense directions

More generally use [the two orientation options and the concentration and diagonal tests](Yin_C_F0800_v1.md#conditions) for any affine realization as there.
Unqualified numbers (1)–(11) below refer to the [sparse graph calculation](Yin_C_F0800_v1.md#paths).
Keep its stacks, masks, bases, exponents, regular level conventions, sequence \(a_n\) and exceptional diagonal set \(J_n\).
Retain \(\mathcal L_0=N_*\mathcal V\) for each required tuple.
Take a fixed complex subspace \(V\subseteq\mathbb C^d\), where \(d\) counts the active letters, and write \(Z(a)=\sum_{j>0}a_j N_j\).
Use the graph joining \(i\ne h\) if either of the two ordered lists \((W_{j,ih})_{j>0}\), \((W_{j,hi})_{j>0}\) is outside \(V\).
In particular both orientations use the same graph.
Impose (2) for this graph at a fixed depth \(R\).
Replace (4) by
\[
 \begin{split}
 \mathcal L_{r+1}=\mathcal L_r+\big\{H N_0:\ &
            H P\in N_*\mathcal T,\qquad
            H Z(a)=0\ \ (a\in V),\\
            &H N_j\in\mathcal L_r\ \ (j>0)\big\},
                 \qquad N_*\in\mathcal L_R .                          \tag{C}
 \end{split}
\]
One can test \(V\) on a basis.
As before, all channel choices are over the fixed field, with finite exclusions as needed.
For comparison, taking the space of lists vanishing on \(\mathcal S\) and retaining the stronger condition \(H P=0\) recovers the permitted substitutions in (4).

Then the same almost sure and mean conclusions hold.
For a [sufficient rank test](#rank), one can instead check (F) below on all the required channel tuples and use a depth at least the maximum of their stabilization indices for (2).
In this criterion the fixed subspace may be selected on a deterministic subsequence where the corresponding flag and sign choices apply.

<a id="argument"></a>
<a id="projected"></a>
## Recovering the Gaussian forces at every site

The proof through [the common disk estimates (10)](Yin_C_F0800_v1.md#selection) used no graph outside the diagonal exception count, and applies unchanged.
Take a good level in (10), and for any row \(\rho\) acting on the stack put
\[
                   M(\rho)=\max_{1\le k\le r}
                                 |\rho A_{\nu_k}' S_{h_k}|,
\]
using zero in the empty case.
For all \(i\notin E\) and all the basis elements \(A_\nu'\) we have
\[
                   |\rho A_\nu' S_i|\le d_0 e^{g/10^4}M(\rho).
\]
We claim for the basis \(C_\mu'\) of \(N_*\mathcal T\) that at **every** site
\[
                   |\rho C_\mu' b_i'|\le e^{g/7000} M(\rho).            \tag{D}
\]
Use the original masked probes as the definition of \(b_i'\) everywhere, even at any omitted diagonal exceptions.

On the ordinary nonreserved rows \(I=O_1\setminus E\) of [the unprojected slots](Yin_C_F0659_v1.md#slots), the left side before taking modulus is the evaluation of \(G_i a_0\) for a single column \(a_0\) common over the sites, depending on \(\rho,\mu\) and the other data.
By (5) and the inclusion \(C_\mu' N_j\in\mathcal L_0\) for every \(j\ge0\), this vector on \(I\) belongs to
\[
      \sum_{j>0}\operatorname{ran}W_{j,I,E}
          +\big\{v:\ \|v\|\le n^{C_7}e^{g/10^4} M(\rho)\big\}.
\]
Indeed the inputs outside \(E\) satisfy (10), the diagonals on \(O_1\) are bounded by one and all remaining matrix entries are polynomially bounded.
The terms from \(E\) have arbitrary coefficients and the drift uses none of them on \(I\).
Use the transposed rectangles in the separate transpose.

Project off the displayed sum of ranges by the orthogonal projection \(\pi\) onto its orthogonal complement in \(\mathbb C^I\).
As in [the projected Gaussian estimate (5)](Yin_C_F0735_v1.md#exterior), almost surely eventually
\[
                       s_{\min}(\pi G_{I,:})\ge c_6,\qquad
                       \|G\|\le C_8
\]
for the full Gaussian probe matrix \(G\) with rows \(G_i\), with fixed \(c_6>0\).
Here the letter \(G\) refers only to these probes.
The projection has rank at least \(|O_1|-(d+1)|E|=n-o(n)\).
Condition on the arrays at this size and test every set \(E\) of size at most \((2d_0+1)a_n\) before selecting any witnesses.
The number of choices has logarithm \(o(n)\).
For a fixed unit column the projected squared norm times \(n\) is a sum of the indicated number of independent mean-one exponentials, by unitary invariance.
Exponential Markov gives exponentially small lower and upper tails at sufficiently small and large fixed multiples of \(n\), respectively.
The upper bound uses the full probe matrix.
A fixed sufficiently fine net of the unit sphere in the bounded probe width then gives the two bounds by the triangle inequality, also after a union over all these sets and probe lists.
The set \(O_1\) is chosen before the Gaussian probes, and the argument only needs its size to be at least \(3n/4\) eventually.
It does not condition on the primary site choices or on the level-dependent span relations.
For empty probe lists (D) is immediate.
Otherwise the lower bound controls \(a_0\) by \(c_6^{-1} n^{C_7}e^{g/10^4}M(\rho)\).
The upper bound and the common mask yield (D).

In a substitution using (C), the new term is \(H b_i'=H P b_i'\), controlled after applying \(\rho\) by (D) and the bounded expansion of \(H P\) in the \(C_\mu'\).
For an off-diagonal nonedge the term \(\sum_j W_{j,ih}H N_j S_h\) vanishes identically.
For a graph edge or a diagonal term the separate coefficients \(H N_j\) belong to the previous space.
Consequently the finite expansion from (4)–(5) now gives
\[
                  |\rho N_* S_i|\le e^{g/3000} M(\rho)
                              \qquad(i\notin N_R(E\cup J_n)).
\]
The cost of the bounded number of substitutions is \(\exp(O_R(\log n+v_n))\) as before.
By duality \(N_* S_i\) is a linear combination of the selected \(A_{\nu_k}' S_{h_k}\) with sum of absolute coefficients at most \(e^{g/3000}\).
Indeed the row evaluation factors through the vector of the selected evaluations, with this bound in the maximum norm, and extends to the whole finite coordinate space by Hahn–Banach.
This gives [the first matching (11)](Yin_C_F0800_v1.md#matching) by (3), with its original cost and the same exceptions.
The Gaussian test was imposed simultaneously before taking the primary and secondary sections.
It requires no change in their probability arguments or the subsequent compression.
This proves the extension using (C).

<a id="direction"></a>
### A sufficient action on the direction omitted from the graph

Let \(\mathcal V_{\rm out}\) be the channel space of \(U\mathscr I_\infty U^{-1}\), the stable output ideal.
If some \(D'\in\mathcal V_{\rm out}\) satisfies
\[
                         D' Z(a)=Z(a)\qquad(a\in V),                   \tag{E}
\]
then (C) holds with any stabilization index \(R\) of \(\mathscr I\).
In the downward induction after (4) replace \(P\) in the definition of \(H'\) and in the first term of that decomposition by \(D'\).
The first term still has blocks in \(\mathcal L_0\) by membership in the output ideal.
The terms with positive \(j\) still belong at the next power because \(I-U^{-1}(D'\otimes I_b)U\) is in the algebra.
For each block \(H\) of \(H'\) the equality in (E) gives \(H Z(a)=0\).
Moreover
\[
    H'(P\otimes I_b)
         =(N_*\otimes I_b)A U^{-1}\big(((I-D')P)\otimes I_b\big)
\]
has blocks in \(N_*\mathcal T\), since \(P\) belongs to the stable output ideal and the ideal is closed under left multiplication by the output algebra.
These are exactly the additional conditions of (C).
The argument uses the [two ideal identities (S5)](Yin_C_F0653_v1.md#flip).
No such condition as \(D'P=P\) is needed.

<a id="rank"></a>
### Testing the rank of several directions together

Write \(a_1,\ldots,a_k\) for a basis of \(V\), and put \(Z_j=Z(a_j)\) in this paragraph.
Use one strict flag of the whole channel tuple, also separating the two orientations in the doubled case.
With superscripts \(\alpha\) for individual strict diagonal copies, a sufficient condition for (E) is
\[
                  \operatorname{rank}[Z_1\ \cdots\ Z_k]
           =\sum_\alpha\operatorname{rank}
                                [Z_1^\alpha\ \cdots\ Z_k^\alpha].       \tag{F}
\]
There are no restrictions here on transposition between the directions, since these matrices are used only in (C).
The rank comparison must be made on the actual tuple in each application.

To prove this use the output algebra of the substitution, and set
\[
                     T_j=(Z_j\otimes I_b) U^{-1}.
\]
Each \(T_j\) belongs to its noise ideal.
The horizontal concatenation has rank \(b\operatorname{rank}[Z_1\ \cdots\ Z_k]\), since the individual right multipliers are invertible, and the corresponding identity holds on each diagonal block.
Apply [simultaneous density on the strict diagonal actions](Yin_C_F0628_v1.md#actions), as in [the construction on noisy simple factors](Yin_C_F0643_v1.md#actions).
This allows arbitrary output matrices on one representative of each noisy simple type, supported on those types at the diagonal.
Indeed the image of the noise ideal in the product of the simple diagonal algebras contains each such full matrix algebra by the nonzero noise there.
The same is true of its stable power since taking powers commutes with the surjective diagonal map.
Equivalent copies have conjugate output actions, so each \(T_j\) and all their image spaces transform under those same identifications.

On each representative choose \(B_j^\alpha\) so that \(\sum_j T_j^\alpha B_j^\alpha\) is a projection onto \(\sum_j\operatorname{ran}T_j^\alpha\).
Here the superscript now denotes an amplified diagonal block.
For instance choose a linear complement of the sum of the images and a linear right inverse of the concatenation onto that sum, extended by zero on the complement.
On silent blocks use zero.
Lift these choices to \(B_j\) in the stable output ideal at auxiliary order \(b\).
Then \(T=\sum_j T_j B_j\) belongs to that ideal with idempotent diagonal blocks.
If the number of blocks is \(l\), then \((T^2-T)^l=0\) by strict triangularity.
Take a polynomial \(f\) congruent to zero modulo \(x^l\) and one modulo \((x-1)^l\), using coprimality.
Thus \(f(T)\) is idempotent with the same diagonal blocks as \(T\).
Its rank is their total rank by the trace identity for idempotents.
It lies in the stable output ideal and its range is contained in the sum of the images of the \(T_j\), because \(f(0)=0\).
By (F) these two spaces have the same dimension, so \(f(T)\) fixes every \(Z_j\otimes I_b\) on the left.
Take any diagonal auxiliary block of \(f(T)\) for \(D'\) in (E), using the [auxiliary factorization](Yin_C_F0653_v1.md#flip).
If \(V=0\) take \(D'=0\).

<a id="means"></a>
## The common subtraction and the sparse graph

For (A)–(B) take \(V=\mathbb C\mathbf 1\) and \(Z=Z(\mathbf 1)\) in the real signed case.
Before the triangular changes the sum of the physical noise coefficients is block diagonal with two copies of \((\sum_j Q_j)^*\) and one of \(\sum_j M_j\), because the intergroup couplings occur only in the drift.
The other orientation gives its transpose.
Use the reverse adjoint flag on \(Q^*\) and the reverse transpose flags in the opposite orientation.
The ranks of the sums on the strict diagonal copies agree with those of the corresponding original copies.
This uses the constant base field for the denominator and positive transposition signs.
Invertible channel changes respecting the flags preserve the total ranks and the individual diagonal ranks.
Summing (A) and (B) with these multiplicities gives (F).
The changing edges still use individual letters with their original laws.

For \(d_n<8\log n\), the graph for (C) is contained in the graph of the successes.
Indeed at a pair with all indicators zero the entries are identical across the letters.
Use \(v_n=4\log n,\ \lambda_n=\min(\log n,d_n/2),\ t_n=\sqrt{\lambda_n}\) and no exceptions.
The two atoms are separated by at least \(1/\sqrt n\) and the smaller mass is \(p_n\), giving (1).
The success graph satisfies (2) at every fixed depth by the [degree estimate](Yin_C_F0800_v1.md#graph), since the mean degree summed over letters is \(O(d_n)\).
The entries are uniformly \(O(d_n^{-1/2})\), giving (L-off).
For \(d_n\ge8\log n\) use the [older concentration condition](Yin_C_F0659_v1.md#statement) with \(\alpha_n=4\log n/n\).
This proves the centered Bernoulli assertion.

The same proof permits \(\theta_j=1\) or \({\rm i}\) in front of the centered entries and probabilities \(p_{j,ih}\le1/2\) depending on the pair, with \(d_n\le n p_{j,ih}\le C_0d_n\), \(d_n\rightarrow\infty\).
In this case use (F) on the doubled signed tuple for a fixed \(V\) containing all the vectors
\[
           \left(\theta_j\sqrt{p_{j,ih}/(1-p_{j,ih})}\right)_{j>0}
\]
and their conjugates.
Indeed a pair outside the success graph still lies in \(V\) in both orientations, and the same concentration and degree tests apply.
For example probabilities common over letters at each pair allow the span of \((\theta_j)_{j>0}\) and its conjugate, of dimension at most two.
The real case with this pair dependence and all \(\theta_j=1\) uses just (A)–(B).

<a id="centered-example"></a>
### A centered example with nonzero mean contribution in the numerator

In [the thirteen-letter example](Yin_C_F0663_v1.md#obstruction) take \(W_1-W_4\) in the first diagonal slot of \(Q\), \(X=W_2-W_4,\ Z=W_3-W_4\) and
\[
                     Y=\sum_{j\ne4} W_j-12 W_4.
\]
Keep the nine first row and first column units on the last nine letters as before.
The sum of the first four noise coefficients of the numerator is \(-9E_{34}\), so their span recovers \(E_{34},E_{22},E_{23},E_{45}\).
The remaining noise coefficients then recover the first row and first column units.
This proves the same strict expansion and nonconstancy as before.
The sum of **all** noise coefficients is the sum of the nine first row and first column units, nonzero of rank two.
Its denominator block is zero.
The denominator is freely injective by triangularity and the semicircle law of the variance-two difference.
For \(d_n=o(\log n)\) it has growing nullity almost surely, by the [isolation count](Yin_C_F0800_v1.md#example) with no successes in either of letters one and four.
The isolation mean is \(n(1-p_n)^{2(n-1)}=n^{1-o(1)}\) and the same martingale bound uses twice the number of indicators.

The original static matching obstruction still applies at every physical mark.
Indeed in [the polynomial kernel calculation (4)–(5)](Yin_C_F0663_v1.md#obstruction) varying the second letter leaves the new first diagonal slot unchanged and varies \(X\) by the original increment.
The fourth component in the exterior transfer is still \(Z(T)Y(T)\) for these new linear combinations.
Its two successive upper blocks in letters three and \(*\) have product coefficient \(1\) times the nonzero coefficient of \(*\) in \(Y\).
All words there of length three still give zero.
The same contradiction places every marked generator outside the stable power for the first kernel pencil.
Thus the positive conclusion uses the direction of the common subtraction even though none of the individual marks satisfies that static identity.

The rank condition also applies when the sum of the denominator coefficients is nonzero.
For instance adjoin a fifth denominator slot \(W_{14}\) as a direct summand, adding \(E_{66}\) to the numerator coefficient of letter fourteen.
Take \(E_{16},E_{61}\) on new letters fifteen and sixteen respectively, and for this whole example set
\[
                         Y=\sum_{1\le j\le16,\ j\ne4}W_j-15 W_4.
\]
Thus every noise includes its term through \(Y\), also in letters fourteen through sixteen.
The sum of the first four noise coefficients now equals \(-12E_{34}\).
The span recovers every first row and first column unit as well as \(E_{22},E_{66}\).
The same strict expansion test uses the drift plus \(E_{22}+E_{66}\) on the last five channels.
The numerator is still nonconstant and the denominator is freely injective by the extra semicircular slot.
The sum of the denominator coefficients has rank one, entirely on the added diagonal slot, so (A) holds.
The same growing lower bound on nullity is unaffected.
In the original first group \(Q^*\), every stable input action vanishes on the invariant subspace with first and fifth coordinates zero, by the strictly triangular restriction of every noise as in the triangular kernel calculation of the first example above.
Each marked coefficient acts nontrivially there through \(Y\), again excluding the original static identity.

The proof leaves open the case of unrestricted dense contributions to the silent rows.
In particular the auxiliary rank test need not hold for a single direction whose individual components act on several different layers.

## Current assessment

[Selected decision](#decision-dense-directions-reviewed)

## Assessment history

### Decision dense-directions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:05 |
| status | open |
| reason | The proposed propagation rule projects the middle forces and allows a fixed subspace of dense directions. The rank criterion and the centered example require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common subtracted direction](#statement) | Centered real Bernoulli inputs at any diverging degree and the two rank equalities. |
| support | [General criterion](#criterion) | A fixed subspace of dense directions, propagation at sufficient depth and the separate orientation options. |
| argument | [Gaussian forces](#argument) | Projection off arbitrary exceptional inputs and extension to every site. |
| argument | [Output action](#direction) | Removing the specified dense terms using the stable ideal. |
| argument | [Horizontal ranks](#rank) | Simultaneous construction of an idempotent on a sum of images. |
| argument | [Centering](#means) | Real signed application and the version with pair-dependent probabilities and phases. |
| support | [Examples](#centered-example) | Nonconstant numerators, growing kernels and the distinct static matching test. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | All-size Moore–Penrose outputs at singular inputs. |
| dependency | [the sparse theorem](Yin_C_F0800_v1.md#statement) | Model, normalization, underlying hypotheses and conclusions. |
| dependency | [the two orientation options and the concentration and diagonal tests](Yin_C_F0800_v1.md#conditions) | Orientation alternatives, concentration, exceptional diagonal sites and graph test for the new adjacency. |
| dependency | [sparse graph calculation](Yin_C_F0800_v1.md#paths) | Propagation spaces and stable ideal bases before changing the drift substitutions. |
| dependency | [the common disk estimates (10)](Yin_C_F0800_v1.md#selection) | Quantile and common selection estimates through (10). |
| dependency | [the unprojected slots](Yin_C_F0659_v1.md#slots) | Force support, independent Gaussian lists and initial ordinary site sets. |
| dependency | [the projected Gaussian estimate (5)](Yin_C_F0735_v1.md#exterior) | Lower bounds on projected probe matrices with a common ordinary restriction. |
| dependency | [the first matching (11)](Yin_C_F0800_v1.md#matching) | Prescribed coordinate argument after the modified reproduction. |
| dependency | [auxiliary factorization](Yin_C_F0653_v1.md#flip) | Two stable ideals and extraction of channel actions. |
| dependency | [simultaneous density on the strict diagonal actions](Yin_C_F0628_v1.md#actions) | Ability to prescribe the needed diagonal actions. |
| dependency | [the construction on noisy simple factors](Yin_C_F0643_v1.md#actions) | Stable power on noisy simple factors and their equivalent copies. |
| dependency | [degree estimate](Yin_C_F0800_v1.md#graph) | Sparse indicator graph calculation at every fixed depth. |
| dependency | [older concentration condition](Yin_C_F0659_v1.md#statement) | Large-degree case of the original concentration criterion. |
| dependency | [the polynomial kernel calculation (4)–(5)](Yin_C_F0663_v1.md#obstruction) | Comparison with the polynomial kernel obstruction when the sums of coefficients are changed. |
| dependency | [isolation count](Yin_C_F0800_v1.md#example) | Lower bound on the number of isolated sites by a martingale. |

### Decision dense-directions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:11 |
| status | proved |
| reason | The independent review verifies recovery of the Gaussian middle forces, propagation for a common subspace of dense directions and the sufficient horizontal rank test. Both centered examples satisfy the required restrictions on the directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common subtracted direction](#statement) | Centered real Bernoulli inputs at any diverging degree and the two rank equalities. |
| support | [General criterion](#criterion) | A fixed subspace of dense directions, propagation at sufficient depth and the separate orientation options. |
| argument | [Gaussian forces](#argument) | Projection off arbitrary exceptional inputs and extension to every site. |
| argument | [Output action](#direction) | Removing the specified dense terms using the stable ideal. |
| argument | [Horizontal ranks](#rank) | Simultaneous construction of an idempotent on a sum of images. |
| argument | [Centering](#means) | Real signed application and the version with pair-dependent probabilities and phases. |
| support | [Examples](#centered-example) | Nonconstant numerators, growing kernels and the distinct static matching test. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | All-size Moore–Penrose outputs at singular inputs. |
| dependency | [the sparse theorem](Yin_C_F0800_v1.md#statement) | Model, normalization, underlying hypotheses and conclusions. |
| dependency | [the two orientation options and the concentration and diagonal tests](Yin_C_F0800_v1.md#conditions) | Orientation alternatives, concentration, exceptional diagonal sites and graph test for the new adjacency. |
| dependency | [sparse graph calculation](Yin_C_F0800_v1.md#paths) | Propagation spaces and stable ideal bases before changing the drift substitutions. |
| dependency | [the common disk estimates (10)](Yin_C_F0800_v1.md#selection) | Quantile and common selection estimates through (10). |
| dependency | [the unprojected slots](Yin_C_F0659_v1.md#slots) | Force support, independent Gaussian lists and initial ordinary site sets. |
| dependency | [the projected Gaussian estimate (5)](Yin_C_F0735_v1.md#exterior) | Lower bounds on projected probe matrices with a common ordinary restriction. |
| dependency | [the first matching (11)](Yin_C_F0800_v1.md#matching) | Prescribed coordinate argument after the modified reproduction. |
| dependency | [auxiliary factorization](Yin_C_F0653_v1.md#flip) | Two stable ideals and extraction of channel actions. |
| dependency | [simultaneous density on the strict diagonal actions](Yin_C_F0628_v1.md#actions) | Ability to prescribe the needed diagonal actions. |
| dependency | [the construction on noisy simple factors](Yin_C_F0643_v1.md#actions) | Stable power on noisy simple factors and their equivalent copies. |
| dependency | [degree estimate](Yin_C_F0800_v1.md#graph) | Sparse indicator graph calculation at every fixed depth. |
| dependency | [older concentration condition](Yin_C_F0659_v1.md#statement) | Large-degree case of the original concentration criterion. |
| dependency | [the polynomial kernel calculation (4)–(5)](Yin_C_F0663_v1.md#obstruction) | Comparison with the polynomial kernel obstruction when the sums of coefficients are changed. |
| dependency | [isolation count](Yin_C_F0800_v1.md#example) | Lower bound on the number of isolated sites by a martingale. |
| review | [Independent review](../audits/reviews/Yin_R_F0805_v1.md#finding) | Independent review of dense directions, simultaneous rank tests and centered Bernoulli applications. |
