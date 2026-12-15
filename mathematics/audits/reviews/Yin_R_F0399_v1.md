---
author: Yin
---

# Independent review of polynomial frequencies for a reflected block system

<a id="finding"></a>
## Finding on the uniform lattice bound

At 2026-12-15T12:16 UTC I found the full [fixed argument](../../claims/Yin_C_F0395_v1.md#proof) valid for the [stated implication](../../claims/Yin_C_F0395_v1.md#statement).
I was an isolated reviewing agent outside proof development.
I examined the candidate and its mathematical inputs without development discussion, author defenses or earlier review conclusions.
I reread the wording clarifying that \(c\) is fixed as \(m\) varies and that independence is between blocks.
The conclusion bounds the probability that the tests hold and some admissible pair \(y,r\) violates (3).
It supplies neither a probability bound for failure of the tests nor a Task completion finding.

### Resampling, truncation and the net

The marks are feasible once \(K/\sqrt m\le1\).
Conditioning each color on a sufficiently large ball preserves a positive covariance floor by convergence of both moments.
Resampling on that ball preserves the original joint law, including independence from \(M_0,\mathcal H\).
The marks need not be independent across stages on one edge.
After revelation the replacement blocks for distinct stages are disjoint and independent.

Before conditioning on the base draws, each scalar difference array is centered, and each edge used at least twice costs \(O(d/m)\) in the trace moment.
With \(e\le l\) such edges there are \(O_l(m^{e+1})\) labelings.
At the scale \(m^\epsilon\sqrt d\) this gives a tail \(O_l(m^{1-2l\epsilon})\), sufficient for arbitrary \(D\) with \(l\) fixed accordingly.
The same estimate applies to the centered masks.
The degree tail is exponentially small in \(d\), and the fixed channel and transpose sums cost only constants.

The perturbation is \(o(\lambda)\), so the \(2\lambda\) test controls both omitted dimensions by \(q=\eta m/\log m\).
The inverse identity has two rank errors of total rank at most \(2q\) and a norm error \(O(m^{-1/4+3\epsilon})\).
The concatenated injection has bounded norm uniformly in unit \(z\), so singular value comparison gives the claimed half margins for the finite list.
The identity \(w=GMy+(I-GM_*)y\) puts \(w\) in the revealed space of complex dimension at most \(h+q\).
The \(O(m^{-1/4+2\epsilon})\) displacement and the net error preserve the \(\gamma/2\) floor simultaneously for all deletions.
The inverse defining \(Y\) has norm at most two on (4), so the vector and frequency meshes change the observed scaled solution by \(O(m^{-3}+m^{-2})\).
The adjacent exponent intervals meet and cover both endpoints of (3).

### Differences and the induction

Duplicating one group squares the conditional probability of the previous intersection given all other groups.
Iteration gives the \(p^{2^k}\) lower bound with the norm constraints included in the event.
The alternating sum kills words missing any of the \(k\) groups, leaving exactly the permutation sum \(v_{[k]}\) at degree \(k\).
After scaling and division by \(m^\theta\) the tail and lattice tolerances cost \(O_K(m^{-1/4+2(k+1)\epsilon}+m^{-1/8}\log m)=o(1)\).
The integer approximant has support at most its squared norm, which is \(O_K(m^{3/4+4K\epsilon})=o(m)\).
Deleting this support contradicts (5) with all auxiliary rows zero.

For the induction, \(m^{-1}\sum_b\|x_b\|^2=O_K(m^{4K\epsilon})\), so the feature cutoff removes \(o(m)\) sites.
After also dropping \(U_s\), deleting entries larger than \(3a_0/\delta_{s-1}\) costs at most \(\delta_{s-1}m/3\) sites and leaves normalized root mean square at most that threshold.
Thus \(a_0\ge\beta_{s-1}\delta_{s-1}/3\).
At the first step this applies to the full channel norms, giving a channel with positive mean modulus.
At later steps the joint row ball lies inside the preceding product of row balls.
Real separation in normalized complex \(\ell^1\) supplies a single choice of weights for that whole ball.
Minimizing the resulting real pairing over the ball subtracts \(m^{L_{s-1}}\|e\|\).
Together with \(\|z\|=O_K(m^{2K\epsilon})\) this proves both bounds in (6).

### The two orientations and real inputs

Splitting each word at \(D_s\) sums all right orderings into \(v_T\).
Only the full word with \(D_s\) leftmost contributes to the leading feature.
Each fixed feature injection over all sites is a bounded channel map followed by at most \(s\) inverses, \(s-1\) old differences and the output row.
This verifies the operator bound \(O_K(m^{2K\epsilon+L_s})\) without a factor from counting columns.
The compression has disjoint column supports and norm at most \(\sqrt3\).
The centered mask bound applied to the weighted feature matrix in Frobenius norm gives root mean square error \(O_K(m^{-1/4+(2K+1)\epsilon})\), leaving only \(o(m)\) exceptions at threshold \(m^{-1/8}\).

The forward diagonal errors, earlier features and centered reflected term have respective operator norm exponents
\[
 -1/8+2K\epsilon+L_s,\qquad
 4K\epsilon+L_s-L_{s-1},\qquad
 -1/4+(5K+4)\epsilon+L_s .
\]
All are negative under the stated choice of \(\epsilon\).
The reflected mean has rank at most one per feature and color component, regardless of its size.
Applying the base test to \(z/\|z\|\) gives a singular value floor multiplied by \(\|z\|\min_j p_j\sqrt{m/N}\), which is bounded away from zero.
Of at least \(b(t_s)m/2\) directions, deletion and rank errors consume at most \(b(t_s)m/8+o(m)\).
The compression norm transfers the remaining lower bound back to the complex column matrix.
That matrix factors through the complexification of its real stack by \([I,\mathrm i I]\), of norm \(\sqrt2\).
This verifies the count for real inputs even with complex weights and dependent orientations.

### Probability and source coverage

The fresh differences have covariance twice the conditional block covariance.
For the right singular projection \(P\) and any translated target \(a_*\), the squared distance \(F^2=\|Pg-a_*\|^2\) has expectation at least \(\kappa\operatorname{rank}P\) for a common \(\kappa>0\).
I checked [GNT14, arXiv v1](../literature/GNT14/readme.md), Theorem 3.7 and Corollary 3.8 on PDF page 30, as the external input to (9) in the [concentration argument](../../claims/Yin_C_F0187_v2.md#argument).
Scaling the bounded independent vector blocks to diameter one gives the convex Lipschitz tail for \(F\), with no component independence required.
I accept this statement at that scope without auditing the original proof.
The [projection calculation](../../claims/Yin_C_F0363_v5.md#projection) is stated for planar blocks.
Here the covariance bound and \(\|F-\operatorname{med}F\|_{L^2}=O(1)\) from tail integration give the same median floor directly in arbitrary fixed block dimensions.
The lower tail at half that floor is exponentially small in \(m\).
I found no unresolved source input for this argument.

These estimates precede restriction to the fresh norm event.
The coefficient mesh has polynomial size and error \(O_K(m^{-2+2K\epsilon})\) on that event.
The preliminary deletion bound gives a uniform exponent before choosing the smaller entropy budget \(\delta_s\), which in turn precedes \(t_{s+1}\).
After the finite induction and the \(2^k\)-th root, the exponential rate is still positive uniformly over the revealed data with the base properties.
The net and frequency entropy is \(O_B(\eta m+(h+1)\log m)\), absorbed by choosing \(\eta\) last.
Adding the unconditional failure of (4) gives the claimed bound in the original distribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Observed solutions](../../claims/Yin_C_F0395_v1.md#statement) | Both tests and the uniform implication for all admissible solutions and frequencies. |
| [Finding](#finding) | [Base and perturbations](../../claims/Yin_C_F0395_v1.md#proof) | Entire argument including resampling, norm tails, truncated inverses and the final net bound. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_F0395_v1.md#difference) | Conditional intersection, permutation sum, remainder and sparse lattice approximation. |
| [Finding](#finding) | [Induction](../../claims/Yin_C_F0395_v1.md#induction) | Deletions, uniform row separation and weights at all stages. |
| [Finding](#finding) | [Two orientations](../../claims/Yin_C_F0395_v1.md#compression) | Injection bounds, both compressed terms, singular counts and real stack. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_F0395_v1.md#probability) | Projection tail, conditioning, entropy, choice of constants and original law. |
| [Finding](#finding) | [Convex concentration](../../claims/Yin_C_F0187_v2.md#argument) | Inequality (9) for bounded independent real vector blocks and its source statement. |
| [Finding](#finding) | [Projection calculation](../../claims/Yin_C_F0363_v5.md#projection) | Covariance and median calculation with translated targets, checked directly for the bounded blocks used here. |
