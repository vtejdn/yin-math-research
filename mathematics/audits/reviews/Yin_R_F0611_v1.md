---
author: Yin
---

# Independent review of the last-site Schur complement and the scaled inverse row

## Finding

At 2026-12-26T13:34 UTC an isolated agent outside proof development reviewed the [statement](../../claims/Yin_C_F0607_v1.md#statement) and [entire argument](../../claims/Yin_C_F0607_v1.md#argument) in the [candidate of 2026-12-26T13:27](../../claims/Yin_C_F0607_v1.md#decision-paths-candidate).
The initial review used the fixed candidate, the mathematical inputs bound below and the applicable rules.
The reviewer received no development discussion, author defense or prior review finding.

**The proof establishes all three finite-dimensional conclusions.**
I found no remaining mathematical gap or necessary source correction at this scope.
The rank assertion uses the stated witness, and the noise estimate uses both orientations together.
The argument supplies neither a probability bound for singular values of the full inverse row nor a conclusion on convergence for pseudoinverse realizations.

### Reflected products and rank

The fixed-law affine theorem applies after replacing every diagonal law by the point mass at zero.
This preserves the coefficient condition, and even sizes remain eligible for every obstruction.
Eventual invertibility there gives the needed admissible bases for all four symbols, also after specialization.
Rescaling raw entries to a common normalization in an algebraic substitution preserves every allowed upper span.

In (1) the two border factors contribute \(N^{-1}\), with the conjugated phase on the left because the new site is last.
Averaging with the swapped indices gives the paired expression even for coincident indices.
For two paired paths, a forward concatenation through \(G_0\) reverses to the opposite concatenation through that same diagonal block.
The two former exterior phases become permissible interior phases.
This gives \(D_X\mathcal T_l\subset\mathcal T_{d+l}\) by real bilinearity, without requiring that reversal define a map on the resulting matrices.
For (3), the right extension of a forward path \(A\) contributes \(A G(T)_{ib}\gamma_j P_j\), paired with \(\bar\gamma_jP_j G(T)_{bi} A^{\rm rev}\) from the left extension.
The two use the same real coordinate and sign in the identities from \(GP=PG=I\).

Thus \(D_XP_h=2X\bmod\mathcal T_{d+1}\) and \(D_X^2P_h\in\mathcal T_{2d}\).
The exponential and its inverse preserve \(V\), and its commuting left and right factors preserve rank even if \(G_0\) is singular.
At step \(d\) subtract the current representative from the target to obtain \(X\in\mathcal T_d\).
After exponentiation the remaining difference lies in \(\mathcal T_{d+1}\).
These descending spaces eventually stabilize at \(V\) by finite dimension.
The same small closed diagonal ball works for the regular base and for persistence of a witness minor by continuity.
Consequently every translate contains a point where (5) is positive.

In fixed real coordinates the coefficients in \(v\) are polynomial in \(h,u\).
The minimum \(m(R)\) of their maximum modulus over the stated balls is attained and positive.
Existence and the universal lower bound on that compact set are real polynomial conditions with quantifiers, precisely the projection input of the real elimination argument.
The sign description gives a nonzero polynomial vanishing on the graph as claimed.
After division by the largest power of the value variable, its constant coefficient is bounded away from zero at large \(R\).
For \(m(R)<1\) the remaining terms together have modulus at most \(C(1+R)^b m(R)\) for fixed \(C,b\), giving the bound at \(R=n^a\).
This includes \(U=0\) and constant polynomials when \(V=0\).
For \(k=p\) the empty minor equals one.

### Path coefficients and formal alphabets

The two terms in (6) use opposite orders of the site indices, and taking the real part of a complex linear functional averages the output with its conjugate.
Full transpose exchanges the indices while transposing the channel block, whose entries may be combined arbitrarily by the separate copies.
Hermiticity thus gives the four stated pencils with the reflected signs, including \(-\bar W_j=W_j-2\delta H_j\) in the third group.

The path test can use disjoint copies even of identical tuples.
Each required orientation orders just two adjacent summands of the abstract path, so a total order satisfying all requirements exists and preserves the internal site orders.
The measured endpoints remain those in the first and last *path* summands regardless of this total order.
In degree \(d-2\) a walk between them must use every linking edge once in path order.
In the reverse entry it exchanges \(a_i,b_i\), conjugates the phases and keeps the channel coefficients unchanged.
The sign is \((-1)^{d-2}\) in both entries.
The parameters are real, so extracting the mixed coefficient commutes with \(\theta\).
If all the observations are polynomial, \(\theta\) therefore annihilates every sufficiently long pair and hence \(V\).
This test needs no independence of the two coordinates of a planar edge.

For finitely many regularity requirements, direct sums give a common size and its multiples where the determinant polynomials are individually nonzero.
Their product is nonzero, even for shared letters.
One can clear denominators on the common open set and pass to arbitrary smaller regular sizes by repeating a tuple in direct sum.
Polynomial identities at these sizes detect words by placing the successive letters on successive upper shifts.
In particular, alternating replacement of the two private alphabets cancels each single-family expression and retains the original coefficient of any word using both private alphabets.
No such word occurs in a specialized polynomial.
The finite degree bound on the original polynomial specializations therefore permits lifting each term to one family, assigning shared terms to either.
The added triangular summands realize those lifts and have polynomial inverse rows.

### Reduction, polynomial columns and nilpotence

Full row rank in \(W_*\mathcal M=L V_*\) forces regularity of \(L\) at each regular \(\mathcal M\).
A smaller row pair for \(L\) would pull back via \(W_*,V_*\) to one for \(\mathcal M\).
For a regular base of size \(a\), write \(R_\omega\) for the matrix coefficient of an increment word.
Then
\[
 R_\varnothing L(T)=c\otimes I_a,\qquad
 R_{\omega(j,u,v)}L(T)=-R_\omega(L_j\otimes E_{uv}).
\]
Word shifts make the evaluated pencil block triangular with \(L(T)\) on the diagonal and recover the individual coefficients.
The recurrence gives both inclusions in (7) by putting any channel slice at any site.
Subtracting the noise part places \(W'L_0\) in \(V'\), so invertibility sends the amplified \(W'\) injectively into the amplified \(V'\).
Equation (7) gives the opposite dimension inequality.
Minimality now forces full row span, proving independence without a scalar regular point.
Since \(W_*\) has a right inverse, the enlarged and reduced lists span the same functions on their common domain, also after specialization.
The regular-set argument above extends polynomial identities to any additional regular points of the reduced pencil.
Subtracting the added polynomial terms and then the lifted pure terms therefore leaves exactly a column vanishing after specialization, as required for (10).

For \(w\) in the amplified target, a finite series for \(R(T+y)w\) agrees with the rational expression near zero at each matrix size.
Clearing determinants before putting \(y_{j,uv}=\mathbf 1_{u=v}X_j-(T_j)_{uv}I\) gives the same fixed polynomial formula at every regular \(X\).
The resulting \(I_a\otimes X_j\) separates the site slices of \(w\), putting each in \(E\).
The converse follows by expanding the polynomial of each slice.
For \(w\in E\otimes\mathbb C^a\) and \(v=L(T)^{-1}w\), distinct final letters in the expansion of \(RL=c\) prevent cancellation between the tails for different \((j,u,l)\).
Thus each \(L_jv_l\in E\) for the slices \(v_l\), and \(v\in K\otimes\mathbb C^a\).
Together with \(L_0K\subset E\) this gives equal dimensions.
A vector in the joint noise kernel on the quotient lifts into \(K\), hence is zero there.

The coefficient rows \(r_\omega\) of \(c_B B^{-1}\) span the first row space by independence.
The polynomial identity gives \(r_\omega B_j=-r_{\omega j}B_0\), so any vector in \(\ker B_0\) is killed by all \(B_j\), contradicting regularity for a nonzero vector.
If the row has degree \(D\), the same recurrence gives \(r_\omega(B_{j_1}B_0^{-1})\cdots(B_{j_{D+1}}B_0^{-1})=(-1)^{D+1}r_{\omega j_1\cdots j_{D+1}}=0\).
Simultaneous conjugation gives the asserted order \(B_0^{-1}B_j\).
Each term of \(B(T)^{-1}\sum_j B_j\otimes Z_j\) contains at least one such factor, which proves the product assertion even for varying site matrices.
An empty block poses no constraint.
Finally, vanishing of every projected source puts each input in \(E\), so the path test forces \(\theta|_V=0\).
This kernel inclusion factors restriction through a finite-dimensional real linear map and proves (9).

### Specialization and the diagonal test

For \(L_{\rm sp}\) the dimension equality from (7) survives without minimality.
The zero-series test identifies the annihilator of \(W'\) with \(E_d\).
Taking the annihilator of \(V'\) gives \(K_d\) with \(cK_d=0\) and \(L_{{\rm sp},j}K_d\subset E_d\) including the drift.
On the quotient by \(K_d,E_d\) a relation among the inverse row coordinates would lift to a column in \(E_d\), and (10) gives polynomial target \((E+E_d)/E_d\).
At a regular specialized base the two amplified pairs map onto their respective targets.
The intersections therefore correspond as well.
Hence \((K+K_d)/K_d\), already contained in the polynomial domain there, has its full dimension.
This proves the joint noise kernel is zero modulo the two sums.

In the opposite order, quotienting by \(K,E\) leaves the \(d\) block with domain \(K_d/(K\cap K_d)\) and target \(E_d/(E\cap E_d)\).
The simultaneous bases allow both scalings to descend to this quotient.
The observation is fixed since \(cT_\delta^{-1}=c\), and the induced row scaling on the target quotient satisfies \(\|\Pi_o S_\delta y\|\ge\delta\|\Pi_o y\|\) for \(0<\delta\le1\).
Fixed changes of coordinates only change the constant in (11).
The specialized coefficients have zero lower left block and acquire a factor \(\delta\) above the diagonal.
Only the lower left block of the extra \(-2\delta L_{Y_j}\) survives in the limit.

On an oblique line the orientation matrix for the two coefficients has determinant \(\gamma_j^2-\bar\gamma_j^2\ne0\).
The planar directions give the sum and \(\mathrm i\) times the difference.
Axial colors see the single specialized coefficient up to phase.
Thus at zero the complementary block has trivial combined kernel, and the \(d\) block contributes exactly \(K_H\).
This space stays in the kernel for every positive scale.
Continuity on its orthogonal complement gives the uniform bound there for small scales, with the physical normalization outside the map.

Regularity on the specialized \(d\) block of this quotient forces \(J_0\) to be injective on \(K_H\), where all its noise terms vanish.
For \(z\in K_H\) lift to \(v\in K_d\).
Each specialized noise coefficient sends \(v\) into \(E\cap E_d\).
If all \(J_jz=0\), each third-group \(L_{Y_j}v\) belongs to \(E+E_d\).
By (10) its observed function specializes to a polynomial.
Under a change of bases \(L\mapsto Q_{\rm out}^{-1}LQ_{\rm in}\), the row reduction identities persist with \(Q_{\rm out}^{-1}W_*,Q_{\rm in}^{-1}V_*\) and \(cQ_{\rm in}\).
In these coordinates choose \(\hat v\) with \(V_*\hat v=v\).
Then \(L_{Y_j}V_*=W_*\mathcal M_{Y_j}\) expresses the observed function before specialization as \(c_{\rm old}\mathcal M^{-1}\mathcal M_{Y_j}\hat v\), entirely in the second family, including any added words.
Specialization is injective on that alphabet.
Clearing just the second-family denominators on the common regular set permits setting extraneous variables to zero even if this makes a first-family pencil singular.
Reversing the renaming therefore gives \(L_{Y_j}v\in E\).
Subtracting from the combined coefficient recovers \(L_{X_j}v\in E\), so \(v\in K\) and \(z=0\).

A fixed vector lying in \(\operatorname{ran}J(h')\) almost surely would determine a fixed \(z\) by its upper component.
The mean squared fluctuation of its lower component would be \(4\sum_j\operatorname{Var}(h'_j)\|J_jz\|^2\) by independence.
This must vanish, forcing \(z=0\).
The expected orthogonal projection off the limiting image is therefore positive definite.
Cutting to a common large ball costs at most the tail probability in operator norm.
On the ball the shifts converge uniformly, and the lower bound from \(J_0\) gives uniform convergence of the projections.
The test uses only independent site diagonals, giving (13) and the stated independence.
With no third group the specialization is the identity and \(E_d=K_d=0\).
For \(K_H=0\) the uncut projection is the identity, and on an empty quotient all lower bounds are vacuous.
In particular, if every \(P_j\) with \(j>0\) vanishes, \(P_0\) is invertible, all path products vanish and the entire row is polynomial.

### Inputs and limits

I used the proved fixed-law affine result for even-size regularity and the real projection input identified in the fixed semialgebraic argument (Coste, Theorem 2.6, printed p. 28).
I checked the hypotheses and the use of these inputs here, without re-auditing the probabilistic theorem or the original elimination theorem.
The word-shift test was checked directly above.
The strict-pencil probability estimate and the Task's rational-function objective supply context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0607_v1.md#statement) | All three conclusions, with the witness, fixed laws and normalization as stated. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0607_v1.md#argument) | Whole argument from the definition of paired products through (13). |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_F0607_v1.md#rank) | Reversal, translations of the stabilized space, persistence and polynomial lower bound. |
| [Finding](#finding) | [Paired kernels](../../claims/Yin_C_F0607_v1.md#symbols) | Real functionals and the four inverse symbols. |
| [Finding](#finding) | [Alphabets](../../claims/Yin_C_F0607_v1.md#gsymbols) | Signs, ordering, coefficient test, regular sets and lifting polynomial observations. |
| [Finding](#finding) | [Minimal row](../../claims/Yin_C_F0607_v1.md#independence) | Reduction, finite matrix base and independence in (7). |
| [Finding](#finding) | [Polynomial part](../../claims/Yin_C_F0607_v1.md#polynomial) | Slice criterion, equal dimensions, nilpotence, source bound and (10). |
| [Finding](#finding) | [Diagonal difference](../../claims/Yin_C_F0607_v1.md#gscale) | Both quotient orders, scales, joint kernel and projected expectations in (11)–(13). |
| [Finding](#finding) | [Rational realizations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation concerning singular finite evaluations only. |
| [Finding](#finding) | [Inverse blocks](../../claims/Yin_C_F0396_v1.md#statement) | Strict expansion assumption and scope of the motivating comparison. |
| [Finding](#finding) | [Entry model](../../claims/Yin_C_F0604_v1.md#statement) | Reflection, fixed laws, diagonal independence and ambient scaling only. |
| [Finding](#finding) | [Affine theorem](../../claims/Yin_C_F0385_v17.md#statement) | Application to even dimensions with all diagonal laws zero. |
| [Finding](#finding) | [Real elimination](../../claims/Yin_C_F0195_v2.md#argument) | Recorded projection theorem and sign argument for the minimum of the coefficient norm. |
| [Finding](#finding) | [Word shifts](../../claims/Yin_C_F0396_v1.md#visibility) | Extraction of formal coefficients at a regular matrix base only. |
