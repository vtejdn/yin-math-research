---
author: Yin
---
# Cancellation in the periodic equations and the singular values of selected columns

## Finding

At 2026-12-26T13:33 UTC I independently reviewed the full statement and argument of [C1959 v1 as submitted at 13:30 UTC](../../claims/Yin_C_A1959_v1.md#decision-initial) and the seven direct inputs listed below.
I worked in an isolated agent context outside proof development.
I formed my findings from the fixed mathematics, the relevant Task contract and the necessary mathematical inputs before comparing the selected decisions and review coverage of the supporting Claims.
I received no proposer discussion, defense or earlier verdict on C1959.

The argument establishes the stated conclusions.
In the similarity calculation the letter \(t\) must satisfy \(t^{-1}xt=R(x)\).
I spell out the direction below because the opposite convention for a generator implementing an automorphism is also common.
This choice of generator is local and leaves all the hypotheses and estimates unchanged.
These are necessary conditions for the indicated constructions, leaving existence and the torsion-free lower bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) unresolved.

### Multiplication and the cyclic column

Splitting each input at \(e^t\) gives a bounded part of norm at most \(2e^t\) for the sum and \(e^{2t}\) for the product.
For the product, with discarded parts \(a_1,b_1\) and retained part \(a_0\), the error \(a_1 b+a_0 b_1\) costs at most the sum of the discarded ranks.
Integration in \(t\) proves the ring assertion.
An injective affiliated element in this finite algebra has unitary polar part, so the positive logarithm of its inverse accounts for the negative logarithm of its modulus.
The normalized coefficient column with entries \(b_{j,i}M^{-1}\) has Gram equal to the identity.
Its entries are bounded, and its adjoint applied to the original column gives \(M\), proving both inclusions for \(W=\mathcal L M\).

For (3) the clipped \(P_n\) are boundedly invertible.
When \(F,F^{-1}\) are bounded, comparison of norms on spectral subspaces bounds the absolute difference of the two logarithmic quantiles by \(\max(\log\|F\|,\log\|F^{-1}\|)\).
Bounded multiplicativity computes the integral of the signed difference as \(\ell(F)\).
Both perturbation ranks are bounded by the mass of \(\{\bigl|\log |P|\bigr|>n\}\), which tends to zero.
C1192 (5) therefore sandwiches the quantiles between shifts by a vanishing amount in trace at each interior continuity point.
Dominated convergence applies first to the differences and then to the differences after clipping, even if neither limiting quantile is integrable.
For the polar truncation \(F_n\), C1192 (3) with left multiplier \(F F_n^{-1}\) on \(F_nP\) bounds the error at every cutoff by \(\tau((\bigl|\log |F|\bigr|-n)_+)\), tending to zero.
This works because clipping is one-Lipschitz and the polar unitary conjugates the quotient to the exponential of the discarded logarithm.
Taking adjoints gives right multiplication.

The recursion gives \(\beta(Z'_i)Z'_1=Z'_{i+1}\) also across the last edge.
Thus \(\beta(T_i)=T_{i+1}G\), and summing the three Grams on either side makes the affiliated unit \(G\) unitary.
The common right multiplier cancels in every shifted row and the three coordinates have the same singular law.
For fixed \(k\) the coefficients \(\beta^{-i}(c_{j,i+k})\) are precisely the entries of the normalized coefficient column acted on by \(\beta^k\), up to permutation.
Summing the squared shifted equations gives \(T_0^*T_0\le 2(1-T_0^*T_0)\).
Faithfulness and equality of laws transfer the bound \(2/3\) to each coordinate, so \(Q^2\ge 1/3\).

In fact the comparison of \(A,B\) needs only \(Q^{-1}\in\mathcal L\).
Equation (3) then adds the same finite limit to the two equal clipped traces for \(T_0,T_1\).
Since \((1+(Y')^*Y')^{1/2}A\) is unitary, the two log moduli are functions of one real spectral variable \(h\) up to common unitary conjugation.
They equal \(-h_+\) and \(-(-h)_+\) plus the same error \(-\tfrac12\log(1+e^{-2|h|})\).
The difference of the clipped functions, second minus first, differs from the clipping of \(h\) by at most \(\log 2\), with error tending pointwise to zero.
This proves (4) after the scalar change by two, without subtracting infinite integrals.

### Involution and submodules

For a generator \(s\) with \(sxs^{-1}=R(x)\), take \(t=s^{-1}\).
Then \(t R(M)^{-1}=M^{-1}t\), and hence
\[
        R(M)tR(M)^{-1}=Dt .
\]
Using \(s\) in place of \(t\) throughout this display would generally give \(R(M)R^2(M)^{-1}s\) on the left.
The singular laws of \(Dt\) and \((Dt)^{-1}\) are those of \(D\) and \(D^{-1}\), respectively, by the right coset decomposition and unitary invariance.
If either lies in the logarithmic ring, C1504 at zero gives logarithmic integral zero for that operator by similarity to \(t\) or \(t^{-1}\).
Consequently both logarithms are integrable and \(\ell(D)=0\), with no condition on the conjugator.
Since \(\alpha R=\beta\), the middle factors cancel in \(D(X')^{-1}\alpha(D)=\alpha(X')\).
The two applications of (3) give \(2s_T(X')\to 0\), contradicting (4).
Either ideal inclusion would put \(D\) or \(D^{-1}\) in the ring.
In particular \(M^{-1}\) cannot belong to it, proving the logarithmic assertion in (2).

For a generator \(M_1\) in the affiliated algebra the cyclic identities still hold.
The containment in (A) gives \(T_0=aT_1+bT_2\), and two shifts express \(T_2\) by \(T_0,T_1\) over the logarithmic ring.
Both \(T_iQ^{-1}\) for \(i=0,1\) are contractions by their combined Gram, so the expression for \(T_2Q^{-1}\) and the column isometry put \(Q^{-1}\) in that ring.
This proves (A) by the same contradiction.
The actions have orders dividing three and two by the two original products, and \(\alpha(Y)X=1/2\) gives \(\mathsf S\mathsf T I=R(I)\).
Any cyclic containment rotates back to the one in (A).

The column isometry for a sum and the row coisometry for an intersection work also for arbitrary affiliated units \(a,b\).
In the intersection calculation, \([x a^{-1}\ \ x b^{-1}]\) is \(xH\) times the coisometry, so multiplication by its adjoint recovers \(xH\).
For \(x=y+z\) in the indicated intersection \(J\), one has \(y=x-z\in\mathsf T I\cap(I+\mathsf T^2 I)=\mathsf T J\), and likewise \(z\in\mathsf T^2 J\).
Every eligible submodule inside \(I\) lies in \(J\) by monotonicity.
Each adjacent sum satisfies the containment because its two translates together contain all three summands.

The identity \(\beta^{-i}(Z_{i+k}Z_i^{-1})=Z_k\) rotates each original coefficient into the sum required in (A).
Conversely the one row from the containment has rotated entries in \(\mathcal L M_1\) and includes \(M_1\) itself.
For \(I=\mathcal L\), \(Z_2=2 R^{-1}(X)\) identifies \(J=W_*\).
The first entries of the rows annihilating the original column run through this intersection.
Every such row is fixed by right multiplication by \(1-TT^*\), whose first column therefore generates the same ideal.
Its Gram is \(1-P^2\), injective since \(Y^*Y+Z_2^*Z_2\) is injective.
This proves (B) and permits (2) for the largest ideal.

### Common scales and the numerator

For the original column the squared coefficients at positions \(0,1,2\) sum after rotation to \(M^2,\beta(M^2),\beta^2(M^2)\), respectively.
On the spectral space \(Q<e^{-s}\) with \(s\ge\log 2\), \(T_2\) has lower norm bound \(\sqrt{3}/2\) and \(\beta^2(M)T_2\) has norm at most \(\sqrt{2}K e^{-s}\).
The image is closed with unchanged trace dimension and the ratio is strictly below \(2K e^{-s}\), handling atoms at the threshold.
At smaller \(s\) the comparison tail for \(M/(2K)\) equals one.
Also \(Q^2=1-T_2^*T_2\) has the law of \(M_*^2\).

The defect difference for \(B,Q\) and \(A,Q\) equals \(L_T(B)-L_T(A)\) because \(BQ,AQ\) have identical laws.
The scalar clipping estimate now gives \(-s_T(Y)+o(1)\to\log 2\), since the involution gives \(s_T(X)=0\).
C1327 (2) applies to these injective contractions, giving (5) by nonnegativity of the second defect and the upper bound on the first.
The initial interval \([0,\eta T]\) costs at most \(C\eta/(1-\eta)\) under the proposed upper tail bound.
Choosing this below \(d/4\) leaves at least \(d/2\) for the other interval for every sufficiently large \(T\), giving the asserted pointwise bound by monotonicity.

The single numerator row gives \(W=\mathcal L u+\mathcal L R^{-1}(u)\).
The two exclusions (6) follow respectively from \(W\not\subseteq R(W)\) and \(R^2(W)\not\subseteq R(W)\).
The translated Gram lies between the unweighted Gram and four times it, so constant shifts of the logarithmic thresholds suffice for the divergence and tail comparisons.
The tail of \(B_0\) is the high tail of \(2u^{-1}\alpha(u)\) at \(\sqrt{e^{2s}-1}\), which by cutting \(u^{-1}\) has the claimed upper bound.
Since the joint Gram dominates \(u^*u\), the small singular mass of the column is bounded above by that of \(u\) at the same unscaled threshold.
No left combination can be a ring unit since its ideal is proper.

On two distinct left cosets of \(\operatorname{Fix}_\Gamma(R)\), equality \(g=h\) would give \(R(b^{-1}a)=b^{-1}a\).
Thus \(g^{-1}h\) has infinite order in the torsion-free case and Haar spectral law by its vanishing nonconstant moments.
The integrable circle logarithm makes \(g-h\) a ring unit, so the two differences recover both \(p,q\) without dividing by either.
This puts \(R^2(u)\) in the forbidden ideal, as does a single coset or the stated invertible two-by-two coefficient matrix.

Under C1943 the inverse coset and \(\alpha(X)=X^{-1}\) give \(\alpha(B)=A\) and \(\alpha(r)r\in B\).
These identities give a well-defined involution on cosets.
Orthogonality of the bounded Fourier pieces gives equality on each coset after right multiplication by the common cutoff over \(B\).
Cancelling that affiliated unit gives (7).
This also agrees with [the least coset calculation in C1937](../../claims/Yin_C_A1937_v1.md#the-least-coset).
The global rank premise ensures injectivity for every nonzero piece.
If every \(R^2(p_L)\) in one occupied orbit lay in its ideal, that ideal would contain its translate, contradicting (2).
The two-coset calculation thus forces at least three cosets for some piece in each orbit.
For \(J=B\), iterating \(\sigma B\subseteq B\) three times gives equality, whence \(\beta B=A\) and \(R(B)=B\).
Differences \(x^{-1}y\) within a left \(B\)-coset lie in \(B\), giving exactly the claimed test with \(H\cap B\).

### The right factor

Over the actual division ring, invertible elimination preserves affiliated rank.
Width \(r<3s\) forces positive nullity in one copy and the first two substitutions bound it by one.
The last substitution therefore gives the periodic product identity and the three entries \(Z_i\) parametrize that kernel.
Restriction of \(V\) to the full kernel has image \(\ker U\cap\operatorname{im}V\), of dimension \(\operatorname{rank}V-2s\), proving (8).
Each nonzero block has an injective entry under the division assumption, so (2) gives the claimed obstruction, also for the combined rows when \(r=2s\).
The triangular test requires all the indicated nonzero diagonal entries.
For a minimally dependent set of \(k\) columns of \(F\), the restricted kernel has dimension one with every coordinate in a dependence nonzero.
The corresponding \(3k\) columns of \(V\) have that same nullity by the kernel parametrization.
At least \(3k-1\) rows meet them, each in at least two blocks when every nonzero block forces a nonzero entry of \(F\).
This yields \(k\ge2\) and at least \(6k-2\) nonzero blocks.

For any maximal independent selection, \(W_0\) is injective with the same final support as \(V\), by inclusion and equality of trace dimensions.
Thus all omitted coordinates can be prescribed independently and \(L=-W_0^\dagger V_0\) supplies the selected ones.
Prescribing one coordinate to be one and another zero in the same copy would violate the invertible recurrence.
Hence the next coordinates form distinct selected rows, giving the diagonal of \(\beta^i(Y)\) and forcing \(V_0\ne0\).
At \(T=t+\log 2>0\), C1922 (3) gives the bound \((\log 2)/(6(t+2\log 2))\) for the trace above \(e^t\) for each diagonal entry.
The trace is summed over the \(\delta\) entries.
The high part of \(W_0^\dagger\) above \(e^t/\|V_0\|\) has rank exactly the positive small singular mass in (9) by polar decomposition.
The remaining product has norm at most \(e^t\), so the strict high projection of the diagonal has trace at most that rank, including at \(t=0\).
This proves (9) for every such choice.
A full-size triangular minor whose diagonal entries are invertible over \(\mathcal L\) gives a left inverse over that ring, incompatible with the diagonal tails.
Group translations preserve the laws, and right cosets preserve the subgroup trace, so C513 excludes the specified virtually locally indicable supports by integration of (9).

For the last assertion of C1959, equality of final supports follows already from the stated regular rank and injectivity conditions.
One freely prescribed coordinate equal to one forces the cyclic product starting there to be the identity, which gives the original identity by applying the inverse power of \(\beta\).
At width \(2s\), setting the omitted coordinate to zero in each copy forces both other coordinates to vanish, proving injectivity for every selection of two columns per copy and giving full regular rank.
This verifies the claimed scope without the division assumption.

### Sources and limits

I checked the applicable arguments and compared the selected findings [R1887](Yin_R_A1887_v1.md#finding), [R1143](Yin_R_A1143_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding), [R1280](Yin_R_A1280_v1.md#finding), [R1910](Yin_R_A1910_v1.md#finding) and [R456](Yin_R_A0456_v1.md#finding) at the scopes below.
The group rank assumption is the conditional [complex integrality assertion](../../tasks/Yin_T_A0001_v1.md#contract) with the [actual division closure criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
For the logarithmic ring the direct calculation agrees with [Haagerup and Schultz, Definition 2.1, Lemma 2.3 and Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms).
I checked the retained finite-tracial proof of bounded multiplicativity from FK52, Theorem 1 and Lemmas 2–3, pp. 522–524, where only bounded invertibles are needed here.
I found no unresolved source premise for these uses.
I relied on the retained source inspections and the cited Claims at their reviewed scopes without a new audit of the original papers or a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1959_v1.md#statement) | All hypotheses and conclusions, including (A), (B), finite rows, common scales, coset orbits and the distinct width and column hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1959_v1.md#argument) | Whole proof through (9), including the similarity convention, unrestricted affiliated generators, cutoff limits, strict spectral comparisons and final assertion without division. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Ordered periodic product, strict tails (3) at the shifted threshold, cyclic substitutions for (4), kernel and width. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic multiplicativity for boundedly invertible factors in the quantile calculation. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integrated distance (3) for the multiplier error and strict spectral rank perturbation (5) for affiliated operators. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Equality of logarithms in (1) at zero for the unitary and its similar operator with finite positive logarithm, allowing an arbitrary affiliated conjugator. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegativity and upper overlap bound in (2) for both pairs of contractions with the tracial state. |
| [Finding](#finding) | [C1943](../../claims/Yin_C_A1943_v1.md#decision-reviewed-coset-period) | Least supporting coset, global torsion-free rank premise, actual division closure and the representative giving an automorphism of cube one. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Finite omitted-zero logarithm of rectangular complex group-ring matrices over virtually locally indicable subgroups after group translations. |
