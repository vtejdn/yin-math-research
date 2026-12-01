---
author: Yin
---

# Ordinary bulk determinants for matrix-valued rectangular Gram polynomials

<a id="statement"></a>
## Rectangular Wigner blocks with finite variance

Let \(k,\ell\ge2,\ q=k+\ell\), and let \(V=(X_{i\alpha})\) be a \(k\)-by-\(\ell\) rectangular array of independent original \(N\)-square Hermitian Wigner colors.
The centered upper laws have second absolute moment one; the independent centered real diagonals have finite second moments, all with the original \(N^{-1/2}\) normalization.
A plane upper law has positive definite real covariance in \(\mathbb C\); an oblique line upper law is supported on \(e^{i\theta}\mathbb R\) with \(\sin(2\theta)\ne0\).
Use the same notation for the free limit with each \(X_{i\alpha}\) replaced by its own standard semicircular.
Take real symmetric invertible \(J,H\) of sizes \(k,\ell\), respectively.
Suppressing scalar identity tensor factors, form
\[
             T=\begin{pmatrix}J&V\\ V^*&H\end{pmatrix},
       \qquad S=H-V^*J^{-1}V .
\]
Require that \(J,H\) take a common strict quadratic sign and there are \(s,t\in\mathbb C^+\) with
\[
    s=\operatorname{Tr}(J-tI)^{-1},\qquad t=\operatorname{Tr}(H-sI)^{-1}.
\]
It suffices that all upper colors are real, or that **at least one** rectangle color has a plane or oblique line upper law with all others unrestricted.
All real noise diagonals in these two branches are arbitrary.
For \(J=I_k,H=aI_\ell\) the indicated bulk includes each prescribed
\[
          (\sqrt k-\sqrt\ell)^2<a<(\sqrt k+\sqrt\ell)^2 .
\]
For these two scalar blocks there is also a purely axial support choice: label every top and bottom channel by \(0\) or \(1\), use real upper laws on equal-label edges and imaginary upper laws with zero diagonals on unequal-label edges.
The real upper colors keep all their original admissible real diagonals.
In particular the complete purely imaginary zero-diagonal rectangle is covered.

There is an additional model with \(k>\ell,\ J=I_k\) and actual bottom block \(aI_\ell+\sum B_j Z_j\), \(a>0\), for independent additional original Hermitian Wigner colors \(Z_j\).
Let \(B_j\) be fixed Hermitian coefficients with \(\sum B_j^2=\sigma^2 I_\ell\).
Use all real upper laws and real symmetric \(B_j\), or require at least one original color of nonzero coefficient in the entire pencil to have plane or oblique line upper law, with all other upper laws unrestricted.
Assume
\[
       a=b^{-1}+k/(1-\ell b)+\sigma^2 b \quad\text{for some } \Im b>0.
\]
Every \(\sigma\ge0\) has such a fixed positive \(a\) and an open interval around it.
The new Schur complement includes the arbitrary allowed lower matrix coefficients and their genuine sampled independent colors.

In every stated case set \(U_N=(qN)^{-1}\log|\det T_N|\) and \(u=(\operatorname{tr}_q\otimes\tau)\log|T|\) using the corresponding free pencil.
Then \(u\) is finite and a deterministic infinite dyadic subsequence depending on the fixed model gives \(U_N\to u\) almost surely for each coupling across sizes.
The full almost-sure limsup and the dyadic almost-sure limsup both equal \(u\) under every coupling.
If all upper laws have a common absolute moment \(s_0>2\), the same convergence holds in probability through all sizes and almost surely along all dyadics under every coupling.
For the ordinary normalized \(\ell\)-channel log determinant of \(S_N\) and its free evaluation the same conclusions follow by the exact affine conversion
\[
      \frac{\log|\det S_N|}{\ell N}
         =\frac q\ell U_N-\frac1\ell\log|\det J| .
\]
Indeed the two block unitriangular Schur factors have finite and Fuglede--Kadison determinants one, as also follows by their strictly upper or lower square-zero off-diagonal logarithm.
The corresponding free factorization and multiplicativity give that same free logarithmic shift.
The point and the coefficients are fixed before the probability statements, and \(\log0=-\infty\).

<a id="argument"></a>
<a id="dyson"></a>
## A strictly stable bulk solution without a positive coefficient frame

The original rectangular noise coefficients are \(A_{i\alpha}=E_{i,k+\alpha}+E_{k+\alpha,i}\).
Testing both frame vectors in the top channel space gives zero; this persists after any additional noise confined to the bottom block.
Every nonzero real element of the rectangular noise span has even rank at least two.
We first verify the three [Hermitian bulk hypotheses](Yin_C_F0385_v3.md#statement) for the all-real or all-planar rectangle and then verify the actual kernel and linear sampling for the other stated supports.

Put \(P=(J-tI)^{-1}\), \(Q=(H-sI)^{-1}\).
The covariance on a block \((B_{11},B_{12};B_{21},B_{22})\) has entries \((\operatorname{Tr}B_{22} I_k,B_{21}^{\mathsf T};B_{12}^{\mathsf T},\operatorname{Tr}B_{11} I_\ell)\).
Thus \(M=\operatorname{diag}(P,Q)\) is a strictly positive-imaginary root.
Write \(p_i,q_\alpha\) for the eigenvalues of \(P,Q\), and diagonalize \(J,H\) with real orthogonal matrices when computing the linear stability map.
Imaginary parts in the two scalar equations give \((\sum_i|p_i|^2)(\sum_\alpha|q_\alpha|^2)=1\).
Each \(|p_iq_\alpha|<1\), so the paired off-diagonal fixed-point perturbations \(B_{12}=P^2 B_{12}Q^2\) vanish.
The two diagonal trace perturbations can persist only if \((\sum_i p_i^2)(\sum_\alpha q_\alpha^2)=1\).
For a nonscalar \(J\), two distinct \(p_i\)'s have distinct arguments in \((0,\pi)\) since their inverses have equal nonzero imaginary parts and different real parts.
Consequently \(|\sum p_i^2|<\sum|p_i|^2\); a nonscalar \(H\) works on the other factor.
When \(J=jI,\ H=hI\), \(\Im(pq)=j\Im(q)/|j-\ell q|^2\ne0\), so \(k\ell(pq)^2\ne1\).
This gives stability on the whole complex matrix space.

<a id="low"></a>
## The free low vectors on the original rectangular positions

Suppose unit low vectors \(f=(f_i;g_\alpha)\) violate the free test with a convergent sequence of tested directions, of unit limit \(e=(u;v)\).
The boundedness of the channel matrices lets us use this limiting direction in the vanishing errors.
Each \(\bar v_\alpha f_i+\bar u_i g_\alpha\) tends to zero.
If \(u=0\) the top \(f_i\) vanish and the bottom residual together with \(H^{-1}\) forces \(g\to0\).
If \(v=0\) one uses \(J^{-1}\) instead.
Otherwise a nonzero coordinate from each side gives \(f_i=-\bar u_i h+o(1)\), \(g_\alpha=\bar v_\alpha h+o(1)\) with \(\|h\|\to1\), by solving the corresponding two rows of these equations.
The top residual implies \((\sum_\alpha\bar v_\alpha s_{i\alpha}-(J\bar u)_i)h\to0\) for every \(i\).
The first two of these nonconstant scalar linear polynomials are affiliated-invertible by [faithful free-field evaluation](../audits/literature/MSY23/Yin_U001.md#msy23-u001).
They belong to freely independent row algebras even for complex coefficients and shifts.
Their absolute values therefore have kernel-free laws; let \(p_1,p_2\) be their low spectral projections at a sufficiently small fixed positive threshold.
They are free projections with \(\sqrt{\tau(p_1)}+\sqrt{\tau(p_2)}<1\).
Indeed \(\|p_1p_2\|\le\sqrt{\tau(p_1)}+\sqrt{\tau(p_2)}\): in the free-product Hilbert space let \(E_i\) project onto reduced words starting in row algebra \(i\).
For a projection \(p_i\) in that row, \(p_i\) acts on a word not starting in row \(i\) by prepending \(p_i\) with its scalar and centered parts, hence \(\|p_i(1-E_i)\|=\sqrt{\tau(p_i)}\).
Split the product by \(E_1+(1-E_1)\), using \(E_1\le 1-E_2\) and adjoints.
The residual equations imply \(\|(1-p_i)h\|\to0\), contradicting that norm bound.
Compactness gives the uniformly positive free polynomial margin in the tested channel direction.

<a id="poles"></a>
## Rank-one poles at scalar rectangular substitutions

For the coefficient test choose real \(\xi\in\mathbb R^k,\eta\in\mathbb R^\ell\) with \(\xi^\mathsf T J\xi=\eta^\mathsf T H\eta=c\ne0\) of the common sign.
At the commuting scalar substitution \(x_\lambda=\lambda(J\xi)(H\eta)^\mathsf T/c\), the bottom Schur complement is \(H-\lambda^2 H\eta\eta^\mathsf T H/c\).
It has a single simple inverse pole at \(\lambda=1\) whose residue is a nonzero scalar multiple of \(\eta\eta^\mathsf T\), by the rank-one inverse formula.
The full inverse residue is proportional to \(ww^\mathsf T\) with \(w=(-\xi,\eta)\).
If every \(\operatorname{Tr}(C^\mathsf T A_{i\alpha}G A_{j\beta})\) were constant, all of its simple residues would vanish.
The real vectors \(A_{i\alpha}w=\eta_\alpha e_i-\xi_i e_{k+\alpha}\) span the hyperplane perpendicular to \(n=(\xi,\eta)\): the equations \(\eta_\alpha z_i=\xi_i z_{k+\alpha}\) force \(z\) proportional to \(n\) using one nonzero coordinate from each group.
Consequently \(\Pi_{n^\perp} C\Pi_{n^\perp}=0\) for all these normals, also for complex Hermitian \(C\).
This gives \(\operatorname{rank}C\le2\).
At rank two, \(C(n^\perp)\) is nonzero and belongs to \(\mathbb C n\), so every \(n\) lies in its fixed two-dimensional image.
At rank one write \(C=ab^*\); each \(n\) must lie in the line of \(a\) or of \(b\).
Both alternatives contradict that the admissible real normals span all \(k+\ell\) coordinates.
Indeed independent sign reversal isolates the two blocks, while the directions with a given allowed strict quadratic sign form an open cone spanning their own real block.
Thus the third bulk test holds by the [finite-substitution criterion](../claims/Yin_C_F0385_v3.md#coefficients).

For \(J=I_k,H=aI_\ell\) the scalar root equations reduce to \(p=1/(1-\ell b)\), \(b=1/(a-kp)\), hence
\[
        \ell a b^2+(k-\ell-a)b+1=0.
\]
Every prescribed \(a\in((\sqrt{k}-\sqrt\ell)^2,(\sqrt{k}+\sqrt\ell)^2)\) is positive and has a strictly positive-imaginary root \(b\) and a positive-imaginary \(p\).
The block Gram polynomial \(V^*V\) therefore obeys the ordinary limsup throughout that open spectral interval, pointwise in \(a\), with normalization \(1/(\ell N)\) on its own determinant.
At \(k<\ell\) the finite block matrix \(V^*V\) has nullity at least \((\ell-k)N\) at zero, a separate exact rank fact.
Neither endpoint of the positive bulk interval is settled by this stability calculation.

<a id="noise"></a>
## Other independent colors in the square bottom block

For \(k>\ell\), set \(J=I_k\) and replace \(H\otimes I\) in the pencil by \(aI+\sum_j B_j\otimes Z_j\), with additional independent original Wigner colors and fixed Hermitian \(\ell\)-square matrices satisfying \(\sum_j B_j^2=\sigma^2 I_\ell\).
Use real symmetric \(B_j\) and all real additional laws in the all-real branch.
When the rectangle colors have genuine upper planes the added colors can have any original complex upper law and the \(B_j\) can be complex Hermitian.
Take \(a>0\).
The three bulk tests hold whenever
\[
  p=(1-\ell b)^{-1},\qquad a=b^{-1}+kp+\sigma^2 b,\qquad \Im b>0.
\]
At every intensity \(\sigma\ge0\), there is an explicit such strictly positive \(a\).
Indeed the unique \(y>0\) satisfying \(\sigma^2y^2+k\ell y^2/(1+\ell^2 y^2)=1\) exists by strict increase, since \(k>\ell\) also at \(\sigma=0\).
Take \(b=iy\) and \(a=k/(1+\ell^2y^2)\).
Stability gives an open interval of admissible energies around it.

The full Dyson root is \(\operatorname{diag}(pI_k,bI_\ell)\) and its imaginary part gives \(k\ell|pb|^2+\sigma^2|b|^2=1\).
The map \(\Phi(Z)=\sum B_j Z B_j\) preserves the scalar and traceless spaces and has operator norm at most \(\sigma^2\), by the row-column \(C^*\) estimate.
The off-diagonal paired derivative has \(|pb|<1\); the bottom traceless derivative \(b^2\Phi\) is strictly contractive.
The scalar diagonal fixed-point multiplier is \(k\ell(pb)^2+\sigma^2 b^2\), which cannot equal one since \(\Im(pb)>0\) and the sum of the corresponding squared moduli with their weights is one.
In the free covariance test only the case \(u=0\) had used lower-block invertibility.
Now \(f_i\to0\) forces \(\|Vg\|\to0\) by the top equation.
In the full Fock representation \(s_{i\alpha}=\lambda_{i\alpha}+\lambda_{i\alpha}^*\) with orthogonal creation ranges.
The stacked creation part on \(g=(g_\alpha)\) has squared norm \(k\|g\|^2\), while the squared norm of the stacked annihilation part is at most \(\ell\sum_{i,\alpha}\|\lambda_{i\alpha}^* g_\alpha\|^2\le\ell\|g\|^2\).
Hence \(\|Vg\|\ge(\sqrt k-\sqrt\ell)\|g\|\).
When \(u,v\ne0\) only the unchanged top equation and two independent rows were used, and for \(v=0\) the top pivot is still the identity.
In the finite raw tests set all additional variables equal to zero; the previous rank-one poles of the true rectangle still force every functional to vanish.
This gives a matrix-valued lower polynomial with arbitrary allowed independent Hermitian lower noise of this covariance, including intensities outside a small-perturbation regime.

<a id="tree"></a>
## Direct checks on a connected set of planar colors in the pure Gram matrix

In the pure pencil \(J=I_k,H=aI_\ell\), keep a connected spanning bipartite graph of original rectangle positions with genuine planar upper covariance.
All the other rectangle positions can have any admissible complex two-moment upper law.
The ordinary comparison on the same entire positive bulk interval follows by using just these graph edges for the two active tests.
In particular \(k+\ell-1\) planar colors on a tree suffice and all remaining matrix blocks still consist of their genuine original entries.

For the free low-vector test first exclude a vanishing single top component \(f_i\) of an approximate unit null vector of \(T\), at every \(a>0\).
Let \(r\) be row \(i\) of the free rectangle and \(V'\) the remaining rectangle.
The equations give \(rg=o(1)\), \(f_{\ne i}=-V'g+o(1)\), and \((V'^*V'-aI)g=o(1)\).
Here \(\|g\|\) is bounded below.
The row algebra and the remaining-rectangle algebra are freely independent.
Define \(Q=\mathbf1_{[0,t]}(r^*r)\) and \(P=\mathbf1_{[0,t]}(|V'^*V'-aI|)\) in their respective \(\ell\)-square matrix amplifications.
Take \(t>0\) sufficiently small.
The first expected matrix trace is strictly below one since \(r^*r\ne0\).
The second tends to zero as \(t\downarrow0\) because the free polynomial matrix \(V'^*V'-aI\) is affiliated-invertible: its zero-input evaluation is \(-aI\), so its inner rank is full.
Each projection has a scalar conditional expectation onto the constant \(\ell\)-square matrix algebra.
Indeed free row-color sign changes and permutations of columns implement simultaneous orthogonal conjugations of each Gram matrix, forcing its matrix of entrywise traces to be scalar.
The amplified row algebras are free over the constant matrices by expanding matrix entries.
A centered scalar polynomial of one projection is a multiple of that centered projection and has zero conditional expectation onto the constant matrix algebra.
Thus \(P,Q\) are freely independent projections under normalized scalar trace.
Choosing \(t\) smaller gives \(\sqrt{\tau_\ell(P)}+\sqrt{\tau_\ell(Q)}<1\).
The original component equations place \(g/\|g\|\) asymptotically in both projections, contradicting the preceding free-projection norm estimate.
If a single bottom component vanishes, use \(a\ne0\) to eliminate the remaining bottom coordinates instead and obtain the same two tests at \(a\) for the Gram matrix of the remaining columns and the independent omitted column, now on the \(k\)-dimensional top side.

If the tested auxiliary direction has both zero and nonzero coordinates, the connected active graph has an edge crossing that partition.
On such an edge the relation \(\bar v_\alpha f_i+\bar u_i g_\alpha=o(1)\) forces the physical vector at its zero endpoint to vanish.
This is excluded by the single-component result.
If every coordinate is nonzero, propagation along the connected active graph gives \(f_i=-\bar u_i h+o(1),\ g_\alpha=\bar v_\alpha h+o(1)\) on all sites, and the two independent row tests above give the contradiction.
Compactness completes the uniform free inequality.
For the raw inverse tests take the previously used real \(\xi,\eta\) with all their entries nonzero.
The ratios in the null equations for \(A_{i\alpha}w\) now propagate along the same connected graph, so the active vectors still span the whole hyperplane perpendicular to \((\xi,\eta)\).
These generic normals retain full span by continuity.
The derivative and positive root use all original rectangle colors, whose free semicircular variances remain one as required.

<a id="gauge"></a>
## Real symmetric finite pencils formed by two different axial upper supports

There is a second support choice for a rectangular Gram matrix that need not have a planar upper color.
Give each top and bottom channel a label \(0\) or \(1\), and use a real upper law on an edge whose labels agree, or a purely imaginary upper law on an edge whose labels differ.
The latter colors have identically zero real diagonals; all real upper colors keep their arbitrary admissible real diagonals.
This includes the complete imaginary rectangle with zero diagonals.
Equivalently an assignment of real and imaginary upper types admits these labels precisely when the number of imaginary types on every graph cycle is even, by parity propagation from one fixed vertex.

For \(J=I_k,H=aI_\ell\) let \(U\) multiply the channels with label \(1\) by \(i\) and fix those with label \(0\).
The full actual \(U^*T_NU\) is real symmetric at all sites.
Indeed for color \(j\) with raw upper phase \(\gamma_j=1\) or \(i\), its genuine old-to-new block is \(B_j r_j\), \(B_j=\gamma_j U^*A_jU\) real, where \(r_j\) is the original centered real scalar of unit variance without the ambient normalization.
The block returning on that edge is \(r_j B_j^\mathsf T\), and pure imaginary colors have no diagonal term.
The matrix \(B_j\) can be skew-symmetric, so this application requires verifying the actual rectangular exposures in the [positive-bulk proof](../claims/Yin_C_F0385_v3.md#return).
Its original finite-variance local and truncation estimates are applied to the unchanged original \(A_j,W_j\), whose upper phases are allowed in the [physical compressed bound](../claims/Yin_C_F0374_v4.md#statement).
Conjugation by the fixed \(U\) carries all their spectral projections, original diagonal blocks, inverse square-mass bounds and ranks to the real representation.
The bounded-core inequality uses \(\sum_j B_j e e^\mathsf T B_j^\mathsf T=U^*(\sum_j A_j (Ue)(Ue)^* A_j)U\) for every new real direction \(e\).
Thus the already established free inequality for complex directions supplies the low-space estimate and the real random row has the required covariance from its independent original real coordinates.
Both sides of the physical matrix border use that sample and its transpose.

The regularized old resolvent is \(G'=U^*GU\) and its true full or top inverse is real symmetric on the finite matrices.
For a real symmetric channel functional \(C\), the actual distinct-panel raw kernel is
\[
 \operatorname{Tr}\big(C^\mathsf T B_j^\mathsf T G' B_k\big)
  =\bar\gamma_j\gamma_k\operatorname{Tr}\big((U C^\mathsf T U^*)\, A_j G A_k\big).
\]
Its finite physical entries are real even when the displayed fixed phase factor is imaginary.
The test matrix \((U C^\mathsf T U^*)^\mathsf T\) is Hermitian and nonzero for \(C\ne0\).
The previously proved commuting rank-one residues for the rectangle separate all such tests.
Since each eligible true finite kernel is real, its singular norm on a pair of distinct old panels is attained by real probes, without assuming independent real and imaginary components.
The actual symmetrized matched output is \((Z(c)^\mathsf T G'Z(d)+Z(d)^\mathsf T G' Z(c))/2\), with \(Z(c)_i=\sum_j B_j c_{j,i}\) for the exposed real coordinates.
Thus the [physical Schur comparison](../claims/Yin_C_F0385_v3.md#coefficients) gives the full real symmetric target ball in the gauged coordinates.
Its identity and real codimension-one projection, original linear old-to-new probes, raw two-copy boxes, chronological conditioning and all true norm budgets are then those of the real terminal.
This proves the same bare-moment limsup and the separate surplus-moment modes on this axial family throughout the positive bulk interval.
This argument uses the genuine zero diagonals on imaginary colors; arbitrary real diagonals there break the exact finite real symmetry of \(U^*T_NU\).

<a id="one"></a>
## A single plane or oblique color with the other original laws unrestricted

In this branch the full preceding low-space inequality uses all rectangle colors, irrespective of upper support types.
For independent centered true cross coordinates \(g_{j,i}\), each complex scalar linear observation has squared expectation equal to the sum of its squared color coefficients since \(\mathbb E|g_{j,i}|^2=1\).
The same identity holds for independent formal real Gaussians on the actual line or plane supports with these second absolute moments.
Thus the low-space inequality supplies the required linear projected covariances for every complex unit new channel, just as in the [original supported linear calculation](Yin_C_F0385_v5.md#return).
No extra direction from a one-dimensional upper support is taken.
All old truncation, original positive-height corner estimates and the clipped determinant comparison of the [bulk theorem](Yin_C_F0385_v3.md#original) continue to use the original Hermitian colors with their actual covariances and diagonals.

It remains to detect every Hermitian channel functional \(C\) in the two-panel matched output.
Choose one allowed upper phase \(\gamma_j\) for each true color \(j\), including the added bottom colors where applicable.
At separated sites the old-to-new block is \(\sum A_j g_j\) and its reflection is the adjoint of the same block.
By Hermiticity of the old inverse and the constant matrices, the two ordered trace terms in the [joint signed-field formula](Yin_C_F0385_v5.md#panels) are equal: in its notation \(F_{jn}=2\bar\gamma_j\gamma_n\operatorname{Tr}(C A_jG A_n)\).
If every actual real part of these matched panel kernels were zero, the established ordered-field intersection and fast-label reduction place each \(F_{jn}\) in the affiliated algebra of the standard-axis colors.
This implication uses the fixed faithful ordered model, its genuine original/conjugate joint moments, the equal periodic panels and the phases, independently of any positive coefficient-frame hypothesis.
Choose a nonzero coefficient \(A_h\) belonging to a plane or oblique upper law.
Duplicate all nonstandard free letters, fixing the standard ones.
The two copies of \(F_{jn}\) are identical, so in the formal inverse expansion at all scalar old variables zero every tested coefficient of a word containing \(h\) vanishes, by the [copied free-field argument](Yin_C_F0385_v5.md#ideal).
This substitution is regular in both copies: \(M=\operatorname{diag}(J,H)\) is invertible, and \(M=\operatorname{diag}(I_k,aI_\ell)\) in the model with added lower noise.

The matrices \(M^{-1}A_{i\alpha}\) already generate \(M_q(\mathbb C)\) as a unital algebra.
For \(J,H\) diagonal in real orthonormal bases they are \(p_i E_{i,k+\alpha}+q_\alpha E_{k+\alpha,i}\) with every \(p_i,q_\alpha\ne0\); here these scalars are entries of \(J^{-1},H^{-1}\).
For general real symmetric invertible blocks first apply their separate real orthogonal diagonalizations.
The rotated rectangular coefficient span is still the span of every cross position and its transpose, so these generators remain available by real linear combinations.
Products at two different top positions with common bottom give every top off-diagonal matrix unit up to a nonzero constant.
Products at two different bottom positions with common top give every bottom off-diagonal unit.
Because \(k,\ell\ge2\), further products give every diagonal unit, and multiplication on the left and right then isolates the two directed units at every cross position.
This proves the assertion even for \(k\ne\ell\), when every individual rectangular coefficient combination is singular.
The presence of the extra bottom generators preserves this full algebra.

The span of words containing the specific nonstandard letter \(h\) is a two-sided ideal in this generated matrix algebra, and contains its nonzero generator.
It is the full simple algebra, including when that generator is an additional bottom coefficient.
The inverse expansion \(G=\sum_w(-1)^{|w|}(M^{-1}A)_w M^{-1} x_w\) now implies
\[
          \operatorname{Tr}(C A_j B M^{-1} A_n)=0
               \qquad\text{for every }B\in M_q(\mathbb C)
\]
for every original \(j,n\).
Trace duality yields \(A_n C A_j=0\) for all these pairs.
The ranges of the rectangular \(A_j\)'s together span the entire channel space, and their kernels intersect in zero.
Consequently \(C=0\).
This last argument needs no invertible linear combination of the rectangular noise coefficients.

The fixed-height joint trace approximation with genuine diagonal rows, fractional rank exclusions and true real bilinear singular directions of the [one-color terminal test](Yin_C_F0385_v5.md#return) consequently give a positive ball of actual Hermitian matched outputs, including both \(I\) and \(I-e_1e_1^*\).
The rank of old top or exterior inverse changes is allowed there, and in the bulk theorem their fixed-height error is uniformly small off the chosen small singular fraction.
Combine the original supported linear observations just verified with these two exact targets in the [bare or surplus bulk terminal](Yin_C_F0385_v3.md#return).
The proof uses the fixed low-space bound and the original physical low-vector energy comparison on each relevant prefix in place of any full one-step coefficient frame.
Its parameter order, one initial or regular restoration per true physical site, whole-edge selectors, and final original clip bound therefore give the asserted probability modes for the indicated signed and truly complex coordinates.
The proof of this one-color result leaves all-axial assignments without a global real gauge to separate arguments.

## Current assessment
[Selected decision](#decision-rectangular-gram-reviewed)

## Assessment history

### Decision rectangular-gram-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:45 |
| status | open |
| reason | A stable matrix-valued quadratic Schur family with zero coefficient frame now has free low-space and raw panel tests in the original two-moment model. A single plane or oblique color is sufficient by the rectangular coefficient algebra. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original rectangular pencils and matrix Gram polynomials](#statement) | Finite second moments, arbitrary cross-size coupling, precise support choices, the free logarithmic conversion and the additional lower-block noise. |
| argument | [Full bulk root](#argument) | Exact covariance and complete derivative on all block and trace directions for real symmetric invertible pivots. |
| support | [Low-space test](#low) | Two independent free shifted row fields, their low projections and the genuine channel observation. |
| support | [Raw coefficient test](#poles) | Simple commuting rank-one poles, all hyperplane compressions, explicit interval and normalization. |
| support | [Extra bottom colors](#noise) | Arbitrary intensity and allowed matrix coefficients, full stability, rectangular Fock gap and a positive energy at each intensity. |
| support | [Direct spanning-tree tests](#tree) | Free projections after deleting a physical channel and direct connected-panel detection throughout the positive bulk. |
| support | [Exact two-axis real representation](#gauge) | Original imaginary zero diagonals and real diagonals, real matrices on the true supported rows after one fixed channel unitary. |
| support | [Single nonstandard original color](#one) | Ordered joint fields, generated simple matrix ideal without an invertible noise combination, supported early observations, genuine complex terminal. |
| dependency | [Bulk theorem with zero frame](Yin_C_F0385_v3.md#statement) | Free, finite and original-law comparison and the favorable and positive-surplus regimes at the prescribed real energy. |
| dependency | [Original trims and terminal](Yin_C_F0385_v3.md#return) | Low-space physical rows, terminal normalized products and order of all tolerances. |
| dependency | [Ordered shared fields](Yin_C_F0385_v5.md#panels) | Original and signed partner at actual upper covariance, real two-panel kernel and the common-axis algebra. |
| dependency | [Nonstandard letter coefficients](Yin_C_F0385_v5.md#ideal) | Two free copies fixing the common colors and vanishing of every word containing the chosen letter. |
| dependency | [Original radial or linear supports](Yin_C_F0385_v5.md#return) | Real line or plane probes, detection and original polynomially normalized terminal tests. |
| dependency | [Free-field evaluation](../audits/literature/MSY23/Yin_U001.md#msy23-u001) | Affiliated inverse for full free polynomial matrices and ordinary rational identities on regular finite substitutions. |

### Decision rectangular-gram-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:50 |
| status | proved |
| reason | The rectangular block geometry gives the low-space estimate and finite rank-one pole observations needed for the original bulk determinant, including the stated whole-strength bottom noise and mixed supports. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original rectangular Gram comparisons](#statement) | The stated strict rectangular blocks, support conditions, common-sign bulk or additional noise, and the separate moment and normalization regimes. |
| argument | [Matrix pole tests](#poles) | Explicit rank-one poles, all transverse hyperplanes and the open Marchenko-Pastur bulk. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v6.md#rectangular-gram) | Two input regimes, genuine supports and diagonals, real gauge, extra noise and both physical normalizations. |
