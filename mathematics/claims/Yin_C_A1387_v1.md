---
author: Yin
---
# Relative property (T), moving atoms and paths of regular representations

The [moving character criterion](Yin_C_A0807_v1.md#statement) for descending to an abelian subgroup requires an atom that varies along an arc.
Relative property (T) in the corresponding direction obstructs even an uncountable set of atoms in a separable target.
A converse holds for separation of the representations themselves, with their traces kept equal to the regular trace.

For Yin on 23 December 2026 UTC, the main researcher proposed comparing moving atoms by near intertwiners.
I developed this project deduction as the delegated researcher for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S13](../strategies/Yin_S_A0013.md#route).
It distinguishes the range of the character test from that of the [Gaussian argument](Yin_C_A0547_v1.md#statement) for abelian subgroups.

## Statement

Let \(H\le G\) with \(G\) countable discrete.
Use the [finite test definition](Yin_C_A0533_v1.md#statement) of relative property (T), requiring a nonzero \(H\)-fixed vector whenever a unit vector has sufficiently small displacement on a prescribed finite subset of \(G\).
In a finite von Neumann algebra \(N\) with faithful normal tracial state \(\tau\), use \(\|x\|_2^2=\tau(x^*x)\) and let \(\operatorname{rk}x\) be the trace of the range projection, summing over matrix diagonals.
Separability for \(N\) means separability of \(L^2(N,\tau)\).

### Restrictions and their traces

The pair \((G,H)\) has relative property (T) if and only if for every separable \(\mathrm{II}_1\) factor \(N\) the restrictions of unitary representations \(v:G\rightarrow\mathcal U(N)\) form a separable space in the metric
\[
             d_H(v,w)=\sup_{h\in H}\|v(h)-w(h)\|_2 .
\]
It suffices to test representations having the regular trace, even with the pseudometric \(\inf_{u\in\mathcal U(N)}d_H(v,uwu^*)\).

Assume the relative property.
For every \(0<\delta<1\) there are a finite \(F\subset G\) and \(\epsilon>0\) such that
\[
           \max_{g\in F}\|v(g)-w(g)\|_2<\epsilon                        \tag{1}
\]
implies \(d_H(v,w)<2\delta\) and gives a partial isometry in \(N\) intertwining the restrictions with both supports of trace greater than \(1-\delta^2\).
Consequently the traces of the restrictions, viewed as states of the full group \(C^*\)-algebra of \(H\), differ in norm by at most \(2\delta^2\).
These conclusions hold without separability of \(N\).

If the tuples on the test sets are separable in the maximum \(L^2\) metric for a family in one \(N\), then both its restrictions in \(d_H\) and their traces in norm are separable.
For abelian \(H\) the joint spectral probabilities are thus separable in total variation norm and are all absolutely continuous with respect to a single probability for any nonempty family.
Only countably many joint atoms occur in total.
For any \(H\) the same conclusions about measures hold at each fixed \(h\in H\).
For a fixed dimension \(d\), only finitely many unitary equivalence classes of restrictions to \(H\) occur among all \(d\)-dimensional unitary representations of \(G\).
If \(G\) is finitely generated these classes have representatives with all entries in one number field, so every eigenvalue at every \(h\in H\) is algebraic.

### Paths when the relative property fails

Given any nonempty countable list of subgroups \(H_j\le G\) for which \((G,H_j)\) fails relative property (T), there is one separable \(\mathrm{II}_1\) factor \(N\) containing the group von Neumann algebra \(M_G\) with its regular trace and a path of trace-preserving automorphisms \(\alpha_t\) of \(N\), \(0\le t\le1\), starting at the identity.
The path is pointwise continuous in \(L^2\) on \(N\).
Write \(v_t(g)=\alpha_t(g)\) for the images of the group unitaries.
For each \(g\in G\) one has
\[
              \operatorname{rk}(v_s(g)-v_t(g))\le L_g|s-t|,
                       \qquad L_g<\infty .                             \tag{2}
\]
The constants can be made arbitrarily small on any prescribed finite subset of \(G\).
The path is pointwise Lipschitz in rank on the actual \(*\)-regular closure \(R_G\) of \(\mathbb CG\) in the affiliated algebra \(L^0(M_G)\), and pointwise continuous in rank on its rank closure \(E_G\).

For each \(j\) and every \(s\ne t\) there is no nonzero \(X\in L^2(N)\) satisfying \(v_s(h)X=Xv_t(h)\) for all \(h\in H_j\), and
\[
        \inf_{u\in\mathcal U(N)} d_{H_j}(v_s,uv_tu^*)
                         =d_{H_j}(v_s,v_t)=\sqrt2 .                    \tag{3}
\]
In particular the cyclic failures in [C1374](Yin_C_A1374_v1.md#statement) for a nontrivial abelian \(A\le G\) are equivalent to having one such path for all \(H_j=\langle a\rangle\), \(1\ne a\in A\).

### Consequences for characters

Suppose \(A\le J\) is abelian, now allowing arbitrary discrete \(J\).
For every \(1\ne a\in A\) suppose some family of unitary representations of \(J\) in a common finite tracial von Neumann algebra has separable tuples on every finite set and uncountably many distinct atoms at \(a\) in total.
The family and target may depend on \(a\).
Then \((L,\langle a\rangle)\) fails relative property (T) for every countable subgroup \(L\le J\) containing \(a\).
This gives the trivial subgroup \(A_0\) of [C547](Yin_C_A0547_v1.md#statement), including its Haar cut and integral support conclusions, and all the algebraic descent and scalar extension conclusions of [C1374](Yin_C_A1374_v1.md#statement).

This applies to the receiving groups of [C807](Yin_C_A0807_v1.md#statement) and [C808](Yin_C_A0808_v1.md#statement), including the case of infinite rank in C808.
The test by atoms is strictly stronger than failure of relative property (T).
There is a finitely generated torsion-free \(G\) with an infinite cyclic \(H\) failing the relative property in \(G\) for which the spectral laws of a generator in all finite tracial representations lie on the segment between Haar measure and the point mass at \(1\).

## Argument

### Comparison on a finite set

Use the [direct sum argument of C540](Yin_C_A0540_v1.md#relative-property-and-projective-comparison) with distance \(\delta\) in place of \(1/4\).
The same proof works since the first \(r\) coordinates would give distance at least \(\delta\sqrt r\) from the fixed space.
This yields a finite test forcing distance less than \(\delta\) to the \(H\)-fixed space.
Apply it to \(g\cdot x=v(g)xw(g)^*\) on \(L^2(N)\) and the unit vector \(1\).
Its displacement on \(F\) is measured by (1).

The projection \(y\) of \(1\) onto the \(H\)-fixed space has \(\|1-y\|_2<\delta\), giving the asserted displacement bound on \(H\).
It belongs to \(N\), since it is the minimum norm point of the closed convex hull of the \(H\)-orbit, whose elements are contractions.
Indeed the unit ball of \(N\) is closed in \(L^2\) by weak operator compactness on the trace Hilbert space.
The polar part of \(y\) intertwines the restrictions by uniqueness of polar decomposition.
Its initial projection \(p\) commutes with \(w(H)\) and its final projection \(q\) commutes with \(v(H)\).
They satisfy
\[
           1-\tau(q)=1-\tau(p)=\|(1-y)(1-p)\|_2^2<\delta^2 .
\]
The traces on the two corners agree on the group and hence on the full group \(C^*\)-algebra.
The positive remainder on each side has norm less than \(\delta^2\), proving the estimate.
The same intertwiner identifies the spectral measures on the two corners for commuting unitaries.
Thus the total variation norm of the difference is at most \(2\delta^2\), and an atom of mass greater than \(\delta^2\) persists.

Take \(\delta\) tending to zero and choose countably many representatives dense on each corresponding test set.
Their union gives the claimed separability, and a mixture of the corresponding measures with positive weights summing to one dominates every measure by total variation approximation.
Any atom must be an atom of this mixture.
For \(N=M_d(\mathbb C)\) with normalized trace take \(\delta^2<1/d\).
Then \(p=q=1\), and total boundedness of the tuple space in \(\mathcal U(d)^F\) gives finiteness.
For finitely generated \(G\), [the real parameter construction of C808](Yin_C_A0808_v1.md#varying-a-joint-eigencharacter) with trivial abelian subgroup gives arbitrarily close representations with algebraic generator entries.
Indeed every relator persists in its real box and algebraic parameters are dense there.
Choose the approximation close enough on \(F\).
Taking the field generated by the entries and their conjugates on the generators for finitely many representatives proves the assertion.

### An infinite product of coboundaries

Choose increasing finite sets \(F_n\) exhausting \(G\), all containing the prescribed finite set, and positive \(b_n\) with sum as small as desired.
Choose a sequence \(j(n)\) visiting each index infinitely often.
As in [the Gaussian construction of C797](Yin_C_A0797_v1.md#a-single-extension-and-a-dense-set-of-witnesses), take independent probability spaces with measure-preserving \(G\)-actions and events \(D_n\) satisfying
\[
  p_n(g)=\Pr(D_n\triangle gD_n)
        =\frac1\pi\arccos\Re\langle \rho_n(g)\xi_n,\xi_n\rangle ,
       \qquad p_n(g)<b_n\quad(g\in F_n).
\]
Here \(\rho_n\) has no nonzero \(H_{j(n)}\)-fixed vector and \(\xi_n\) is a unit vector chosen sufficiently invariant on \(F_n\), possible by failure of the relative property.
We may use the countable Gaussian coordinates indexed by \(G\).
Adjoin independent uniform variables \(U_n\) on \([0,1]\) fixed by \(G\), independent also of all the Gaussian coordinates.

Let \(G\) act diagonally on the product of copies of this whole probability space indexed by \(\mathbb Z\).
Write \(\Omega\) for this product and use \(D_n,U_n\) from copy zero.
Let \(z\) act by the shift of copies.
This defines an action of \(\Gamma=G*\langle z\rangle\) with \(\langle z\rangle\) infinite cyclic.
Use the [tracial crossed product of C540](Yin_C_A0540_v1.md#crossing-an-event-boundary)
\[
                     N=L^\infty(\Omega)\rtimes\Gamma
\]
with implementing unitaries \(u_k\), so \(u_k f u_k^*=k\cdot f\).
The trace Hilbert space is separable by countability of the coordinates and the group.

Every nonidentity element of \(\Gamma\) has infinitely many conjugates.
Indeed a reduced word containing a \(G\)-letter has infinitely many conjugates by powers of \(z\), by the exponents at the ends.
A nonzero power of \(z\) can first be conjugated by a nonidentity element of \(G\), which exists by the failure assumption.
The \(L^2\) norms of the Fourier coefficients of a central element are constant on conjugacy classes, hence only the identity coefficient can survive.
This coefficient is shift invariant and thus constant, since correlations between functions of finitely many copies factor for sufficiently large shifts and such functions are dense in \(L^2(\Omega)\).
This proves factoriality, and the diffuse probability algebra excludes finite dimension.

For \(t\in[0,1]\) put
\[
  Y_{n,t}=\mathrm i^{1_{D_n}1_{\{U_n\le t\}}},\qquad
  c_t(g)=\prod_{n\ge1}\bigl(Y_{n,t}\,(g\cdot\overline{Y_{n,t}})\bigr)
                  \quad(g\in G).
\]
Each factor can differ from one only on \(D_n\triangle gD_n\).
Since \(L_g=\sum_n p_n(g)<\infty\), almost surely only finitely many factors there are nontrivial, even allowing all \(t\).
Passing from the finite products gives \(c_t(gh)=c_t(g)(g\cdot c_t(h))\).
Extend this cocycle to \(\Gamma\) by setting \(c_t(z)=1\), using the free product to extend \(k\mapsto(c_t(k),k)\) into the semidirect product of the function unitaries by \(\Gamma\).
Fix functions and set \(\alpha_t(u_k)=c_t(k)u_k\).
The cocycle identity gives the product and adjoint laws, and the Fourier formula preserves the trace.
Multiplication by \(c_t(k)\) on each Fourier coordinate implements this automorphism, with conjugate multipliers implementing its inverse.

For \(s<t\) a factor at \(g\in G\) can change only on
\[
              \{s<U_n\le t\}\cap (D_n\triangle gD_n).
\]
Independence gives (2) by summing these probabilities.
This proves the assertion about the constants by the choice of \(F_n,b_n\).
It gives \(L^2\) continuity on group unitaries since a difference of two unitaries has norm at most two.
The shift unitary and functions are fixed, so the same continuity holds throughout \(N\) by density and the trace isometries.
Also \(\alpha_0\) is the identity.
Each \(\alpha_t\) preserves the actual affiliated operations and ranks by spectral calculus.
The [rank estimates of C417](Yin_C_A0417_v1.md#operations-and-limits) propagate (2) through each finite regular expression, since taking a relative inverse costs at most a factor three.
An approximation of \(x\in E_G\) in rank within \(\eta\) by such an expression adds at most \(2\eta\) to its estimate, giving continuity.

### Separation on each subgroup

Fix \(j\).
Among the indices with \(j(n)=j\) choose successive disjoint blocks of lengths \(r=1,2,\ldots\).
For each block choose \(h_r\in H_j\) such that
\[
       \frac1r\sum_{n\ \mathrm{in\ the\ block}}
             \Re\langle\rho_n(h_r)\xi_n,\xi_n\rangle<1/4 .
\]
Indeed the closed convex hull of the orbit of the normalized direct sum of these vectors contains zero by the absence of nonzero fixed vectors.
At least \(r/6\) of the real parts are at most \(1/2\), since each is at least \(-1\).
For these indices \(p_n(h_r)\ge1/3\).
Thus \(h_r\) eventually leaves every finite subset of \(G\), by \(p_n(g)\rightarrow0\) for each fixed \(g\).

For \(s\ne t\) we claim that on \(L^2(N)\) the unitaries
\[
                      X\longmapsto v_s(h_r)Xv_t(h_r)^*
\]
converge weakly to zero.
Test on \(fu_k\) against \(bu_l\) with bounded cylinder functions \(f,b\) depending on finitely many copies and finitely many indices \(n\) in each.
These vectors have dense span.
The coefficient vanishes unless \(l=h_rkh_r^{-1}\).
If \(k\notin G\) at most one element of \(G\) can conjugate \(k\) to \(l\), since \(G\cap kGk^{-1}=\{1\}\) by reduced words.
Thus this case vanishes eventually.

For \(k\in G\) and matching labels the coefficient, up to complex conjugation, is
\[
   \int_\Omega \bar b\, (h_r\cdot f)\, c_s(h_r)
                                  (l\cdot\overline{c_t(h_r)}) .
\]
All indices of a sufficiently late block are absent from \(b,h_r\cdot f\) since \(G\) preserves the individual coordinate spaces.
At each such index the expectation of the product of the two cocycle factors has modulus at most
\[
                       1-|s-t|p_n(h_r).
\]
In fact the two thresholds use the same \(G\)-invariant \(U_n\).
Between them precisely one factor is active and has mean \(1-p_n(h_r)\), also after translation or conjugation, since the two opposite event differences have equal probabilities and phases \(\mathrm i,-\mathrm i\).
Elsewhere the modulus is one before averaging.
Independence thus bounds the coefficient by
\[
              \|b\|_\infty\|f\|_\infty(1-|s-t|/3)^{r/6},
\]
proving weak convergence.

A fixed vector must now vanish.
Testing the weak convergence on a unitary \(u\) against itself gives \(\|v_s(h_r)-u v_t(h_r)u^*\|_2^2\rightarrow2\).
For \(u=1\) and every \(h\in H_j\) the trace of \(v_s(h)v_t(h)^*\) equals \(\prod_n(1-|s-t|p_n(h))\ge0\), by the same calculation with identical translations on the two factors and bounded convergence.
This proves (3).
The copies have the regular trace by the crossed product formula, so (3) contradicts separability even up to conjugacy.
Together with the finite tests this proves the equivalences.

### The scope of the moving atom test

Restricting any witnessing family for \(a\in A\setminus\{1\}\) to a countable \(L\) containing \(a\) preserves the finite tuple hypothesis and all its atoms.
The separability result therefore rules out relative property (T) for \((L,\langle a\rangle)\).
In particular no finitely generated subgroup witnesses membership in \(A_0\) of C547.
For C1374 apply its proof [by countable reduction](Yin_C_A1374_v1.md#arbitrary-cardinalities-and-comparison).
Each expression, sequence of approximants, polynomial or tensor relation there involves only a countable group and a countable abelian subgroup, and the required cyclic failures hold in that group.
Write \(K=\operatorname{Frac}\mathbb CA\) and let \(\mathcal A_A\subset L^0(M_A)\) be the ring of elements algebraic over \(K\).
In particular \((E_J\cap L^0(M_A))\cap\mathcal A_A=K\) and multiplication gives an injection
\[
       E_J\otimes_K\mathcal A_A\longrightarrow L^0(M_J),\qquad
                      x\otimes y\longmapsto xy .
\]
For arbitrary \(J\) we conclude failure of relative property (T) on the indicated countable subgroups only.

For [C807, (1)](Yin_C_A0807_v1.md#statement), write \(a=\prod_i h_i^{m_i}\) and use a coordinate \(j\) with \(m_j\ne0\).
The given joint eigenspace supplies the atom \(z^{m_j}\prod_{i\ne j}\lambda_i^{m_i}\), with uncountably many values.
The tuples on any finite test set use only finitely many fixed coefficients in their regular expressions.
Those coefficients generate a von Neumann algebra with separable trace Hilbert space, since polynomials in the generators and adjoints with rational complex coefficients have dense span there.
Indeed an \(L^2\) vector orthogonal to the polynomials gives a normal functional vanishing on the generated algebra.
Affiliated operations stay in that subalgebra's affiliated algebra by spectral calculus, so bounded outputs belong to the subalgebra.
This proves the finite tuple hypothesis even if the original target is nonseparable.
In [C808](Yin_C_A0808_v1.md#moving-the-eigenvalues-and-descending-to-the-subgroup) varying a single transcendental eigenvalue already supplies a moving atom in fixed finite dimension for each \(a\).
In both tests the given homomorphism on the receiving group preserves the values on \(A\).

### A restriction to two spectral laws and their mixtures

In the direct product over \(\mathbb Z\) of the groups of affine transformations \(x\mapsto qx+b\) of \(\mathbb Q\), \(q>0\) rational and \(b\in\mathbb Q\), take a translation \(a\) by one at coordinate zero only.
Take a diagonal dilation \(d\) with coordinate multipliers listing all positive integers.
In the extension of this product by the shift \(z\), let \(G=\langle a,d,z\rangle\) and \(H=\langle a\rangle\).
The affine group is torsion-free by considering multipliers and then translations, and the product and shift extension preserve torsion-freeness.
The group \(G\) has a normal series with abelian quotients by taking the shift exponent, then the multipliers, then the translations.

Its regular representation has almost invariant unit vectors.
Indeed for each finite test set an abelian group has finitely supported probabilities arbitrarily close in \(\ell^1\) to their translates by the test elements, by pushing forward uniform measures on large integer boxes along the map taking the basis to those elements.
This property passes from a normal subgroup and quotient to the group.
First choose such a probability in the quotient and a section \(\sigma\).
Take the law of \(\sigma(x)y\) with \(x\) distributed according to that quotient probability and \(y\) independent in the normal subgroup.
For each test element \(g\) require near invariance of the law of \(y\) under the finitely many \(\sigma(\bar g x)^{-1}g\sigma(x)\) for \(x\) in the chosen support, with \(\bar g\) the quotient image.
By conditioning on \(x\), the two errors add, proving the assertion.
Square roots give the desired vectors since the squared difference of square roots is bounded by the absolute difference.
No nonzero vector is fixed by the infinite cyclic subgroup, since each of its left orbits is infinite.

For every positive integer \(m\), a shift conjugate of \(d\) conjugates \(a\) to \(a^m\).
Thus the positive moments of any tracial spectral law \(\mu\) of \(a\) all equal a constant \(c\).
Averaging the first \(n\) powers and using bounded convergence gives \(c=\mu(\{1\})\).
The negative moments are their conjugates, so uniqueness by trigonometric approximation gives \(\mu=c\delta_1+(1-c)m_{\mathbb T}\) with \(m_{\mathbb T}\) normalized Haar measure.
All these laws occur by mixing trivial and regular representations.
This example separates the path criterion from motion of atoms even when all finite tracial targets are allowed.
The path by itself gives no rationality conclusion for transcendental elements of the abelian intersection and no decision on complete deletion or rank integrality.

## Current assessment

[Selected decision](#decision-reviewed-restriction-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T09:32 |
| status | open |
| reason | The restriction estimates, simultaneous path, abelian applications and example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The separability criterion, fixed dimension, paths, cyclic implications and example. |
| argument | [Argument](#argument) | Near intertwiners, the infinite product, weak convergence, countable reduction and the affine example. |
| dependency | [C533](Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity) | Finite test convention for the relative property. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Direct sum argument for proximity to fixed vectors and the tracial crossed product. |
| dependency | [C797](Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Product of Gaussian actions and the half-space angle calculation in the converse. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank estimates for regular operations, including relative inverses. |
| dependency | [C808](Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Real parameter deformation preserving all relators and variation of a transcendental eigenvalue. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Abelian projections, cuts and support conclusions when the subgroup of finitely witnessed elements is trivial. |
| dependency | [C1374](Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Algebraic descent and scalar extension by countable reduction. |
| support | [C807](Yin_C_A0807_v1.md#decision-reviewed-character-arc) | The original joint character and regular coefficient hypotheses. |

### Decision reviewed-restriction-paths

| Field | Value |
| --- | --- |
| date | 2026-12-23T09:46 |
| status | proved |
| reason | The common path separates every prescribed subgroup even up to conjugacy. The moving atom implication uses the countable reductions at their exact scope. The amenability assertion in the example also has the checked attribution below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The separability criterion, fixed dimension, paths, cyclic implications and example. |
| argument | [Argument](#argument) | Near intertwiners, the infinite product, weak convergence, countable reduction and the affine example. |
| dependency | [C533](Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity) | Finite test convention for the relative property. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Direct sum argument for proximity to fixed vectors and the tracial crossed product. |
| dependency | [C797](Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Product of Gaussian actions and the half-space angle calculation in the converse. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank estimates for regular operations, including relative inverses. |
| dependency | [C808](Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Real parameter deformation preserving all relators and variation of a transcendental eigenvalue. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Abelian projections, cuts and support conclusions when the subgroup of finitely witnessed elements is trivial. |
| dependency | [C1374](Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Algebraic descent and scalar extension by countable reduction. |
| support | [C807](Yin_C_A0807_v1.md#decision-reviewed-character-arc) | The original joint character and regular coefficient hypotheses. |
| support | [BHV08, Proposition G.2.2(ii)](../literature/pdf/BHV08--draft-2007.pdf#page=457) | Amenability under extensions in the solvable example, proved here by finite probabilities and checked also in [R715](../audits/reviews/Yin_R_A0715_v1.md#sources-and-limits). |
| review | [R1343](../audits/reviews/Yin_R_A1343_v1.md#finding) | Independent inspection of the comparison, the path and its applications, including the example and the countability limits. |
