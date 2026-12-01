---
author: Yin
---

# Algebraic spectral points and middle-color sign coefficients for a shared Wigner product

<a id="statement"></a>
## The original three-color model

Use independent real symmetric Wigner colors \(X,Y,Z\) within each size, as in the [scalar polynomial determinant question](../tasks/Yin_T_F0014_v1.md#contract), with arbitrary coupling across dimensions.
The first color has zero diagonal and independent strict upper entries \(\alpha M_{ab}/\sqrt N\), where the independent symmetric integers \(M_{ab}\) have magnitude probabilities \(k^{-4}/\zeta(4)\), \(k\ge1\), and \(\alpha=\pi/\sqrt{15}\).
The other two colors have independent signs divided by \(\sqrt N\) on and above their diagonals.
Let \(B=XY+YX+ZYZ\), \(P=(2+X)B\), and
\[
 G(w)=(Xw)w^{\mathsf T}+w(Xw)^{\mathsf T}+(Zw)(Zw)^{\mathsf T}.
\]
In every size and at every input configuration, \(P\) has no nonreal algebraic eigenvalue.
There exist constants \(c,C>0\) and events measurable with respect to \((X,Z)\), of one-size probability tending to one, with the following simultaneous properties for sufficiently large dimensions.
For every complex unit \(w\), at least \(cN^2\) strict upper entries of \(G(w)\) have modulus at least \(N^{-47}\).
For every \(w\) chosen from \(X,Z\) alone and every complex center \(u\), the conditional probability of \(|w^{\mathsf T}Bw-u|\le N^{-48}\) is at most \(C/N\).
Both constants are independent of \(N,w,u\).
The second property uses all three appearances of each sign and applies to centers chosen measurably from \(X,Z\) as well.
Only the coefficient count is asserted for vectors that depend on the middle color.

<a id="argument"></a>

<a id="exact"></a>
## Exact roots in the power-law model

Let \(M\) have zero diagonal and symmetric integer entries with \(\Pr(|M_{ab}|=k)=k^{-4}/\zeta(4)\), \(k\ge1\), and independent fair signs above the diagonal.
The variance normalization gives \(X=\alpha M/\sqrt N\) with \(\alpha=\sqrt{\zeta(4)/\zeta(2)}=\pi/\sqrt{15}\).
The matrices \(Y,Z\) are the independent real symmetric sign colors divided by \(\sqrt N\), including their diagonals.
Put \(A=2+X\), \(B=XY+YX+ZYZ\), and \(P=AB\).
For every realization and every algebraic \(z\notin\mathbb R\), \(P-z\) is invertible.
Indeed, replace \(\alpha\) by an indeterminate \(t\), and denote the resulting determinant by \(f(t)\).
All matrix entries are polynomials in \(t\) with algebraic coefficients, and \(f(0)=\det(2ZYZ-z)\ne0\) because \(ZYZ\) is real symmetric.
Every root of the nonzero polynomial \(f\) is algebraic, whereas \(\alpha\) is transcendental.
In particular there is no infinite term in the [microscopic loss at \(i\)](Yin_C_F0365_v2.md#fixed) at any size.
This argument gives no rate for the distance of a root to \(i\).

<a id="many-edges"></a>
## Many strict upper coefficients for every proposed vector

There are constants \(c,C>0\) such that, on an event of \((X,Z)\)-probability \(1-o(1)\), every complex unit vector \(w\) satisfies
\[
 \#\{a<b:|G(w)_{ab}|\ge N^{-47}\}\ge cN^2 .
 \tag{4}
\]
All entries of \(G(w)\) use ordinary transpose, including for complex \(w\).
In particular (4) applies to proposed vectors even if their construction used \(Y\).
To resample \(Y\) while keeping a proposed vector fixed, one also needs the independence stated below.

<a id="erasures"></a>
### An estimate after deleting a small fraction of rows

For a set \(I\) of physical sites, let \(P_I\) denote coordinate restriction and identify vectors supported on \(I\) with the corresponding coordinate subspace.
For suitable fixed \(\gamma>0\), with probability \(1-o(1)\) the following two exclusions hold simultaneously for every \(|I|\le\gamma N\), with \(O=I^c\).

1. No unit vector \(w\) satisfies both \(\|P_Ow\|\le N^{-4}\) and \(\|P_OZw\|\le 2N^{-1}\).
2. No unit \(w\) and complex \(|\lambda|,|\mu|\le 2N^6\) satisfy both \(\|P_O(X-\lambda)w\|\le N^{-14}\) and \(\|P_O(Z-\mu)w\|\le N^{-14}\).

We give the probability estimates for these assertions.
Choose a sufficiently large fixed \(K\) so that \(\Pr(\|Z\|>K)\le e^{-c_0N}\).
Indeed, for each fixed real unit vector \(x\), \(x^{\mathsf T}Zx\) is a centered sign sum with coefficient squared sum at most \(2/N\).
The scalar exponential bound followed by a \(1/4\)-net of at most \(9^N\) vectors gives this norm guard.
By the second moment, \(\Pr(\|X\|>N^2)=o(1)\).
For any chosen \(\kappa>0\), choose a fixed \(d>0\) sufficiently small that, with probability tending to one,
\[
 \sup_{\lambda\in\mathbb C}
 \operatorname{rank}\mathbf1_{\{|X-\lambda|\le d\}}\le\kappa N.
 \tag{5}
\]
Indeed the [weak spectral limit of this single Wigner color](Yin_C_F0186_v4.md#statement) is the atomless semicircle; its mass in intervals of length \(4d\) can be made uniformly small.
A fixed finite mesh on a compact real interval containing the support, together with the vanishing mass outside this interval, supplies the uniform finite-matrix estimate; complex centers only shrink the intervals.

For any fixed \(I\) with \(|I|\le N/12\), fixed complex vector \(x\) with \(1/2\le\|x\|\le 2\), and fixed complex \(\mu\), there are absolute \(a,c_1>0\) with
\[
 \Pr_Z\{\|P_O(Z-\mu)x\|\le a\}\le e^{-c_1N}.
 \tag{6}
\]
Choose \(\lceil N/2\rceil\) columns \(J_0\) carrying at least half the squared mass of \(x\).
At least \(N/3\) rows lie outside \(I\cup J_0\) for large \(N\).
For these rows reveal everything except the rectangle from them to \(J_0\) and its reflected entries.
The tested row sums are independent conditional on this exposure.
Each sum is a translated complex sign sum of variance at least \(1/(8N)\); its conditional fourth moment is at most an absolute multiple of the square of its translated second moment.
This follows by expanding the fourth power of the centered sign sum and bounding the deterministic translation by the triangle inequality in \(L^4\).
Paley--Zygmund therefore gives a fixed positive probability in each row of exceeding a fixed multiple of \(N^{-1/2}\) in absolute value, uniformly in the translations.
A binomial lower-tail bound proves (6).

Choose fixed \(\eta>0\) so small that \(3(K+1)\eta<a/2\).
For exclusion 1, any putative \(w\) is within \(N^{-4}\) of the ball of radius one on \(I\).
Use an \(\eta\)-net of that ball of size at most \((1+2/\eta)^{2|I|}\), retaining net points of norm in \([1/2,2]\) when approximating unit vectors.
On \(\|Z\|\le K\) the transferred row residual is at most \(2N^{-1}+K(N^{-4}+\eta)<a\).
Apply (6) at \(\mu=0\) and sum over the sets \(I\).

For exclusion 2, condition on \(X\) satisfying (5).
Round \(\lambda,\mu\) to grids of mesh at most \(N^{-15}\) in both real coordinates; their cardinalities are polynomial in \(N\).
The putative residuals at the rounded centers are at most \(2N^{-14}\) for all large \(N\).
Use these rounded centers below.
Let \(E=\mathbf1_{\{|X-\lambda|\le d\}}\), and let \(R\) be the inverse of \(X-\lambda\) on the orthogonal complement of \(E\), extended by zero on its range \(E\mathbb C^N\).
Thus \(\|R\|\le d^{-1}\).
The \(X\)-residual yields
\[
 \operatorname{dist}(w,V)\le 2d^{-1}N^{-14},\qquad
 V=E\mathbb C^N + R\mathbb C^I .
\]
Indeed \(w=Ew+R(X-\lambda)w\), and the row error outside \(I\) has norm at most \(2N^{-14}\).
The complex dimension of \(V\) is at most \((\kappa+\gamma)N\).
Large \(|\mu|\) need not enlarge the logarithm of the covering number.
Let \(T\) act as the identity on \(I\) and as \(\max(1,|\mu|)\) on \(O\).
The \(Z\)-residual and its norm guard imply \(\|Tw\|\le K+3\), and \(\operatorname{dist}(Tw,TV)\le 2d^{-1}\|T\|N^{-14}=o(1)\).
Cover the radius \(K+4\) ball of \(TV\) by a fixed \(\eta\)-net of size at most \((1+2(K+4)/\eta)^{2(\kappa+\gamma)N}\).
For some net point \(u\) we have \(\|Tw-u\|\le2\eta\) for large \(N\).
Put \(x=T^{-1}u\); then \(1/2\le\|x\|\le2\) and
\[
 \|P_O(Z-\mu)(x-w)\|\le (K+1)\|T(x-w)\|\le 2(K+1)\eta .
\]
The centers \(x\) depend on \(X,I,\lambda,\mu\) alone.
Apply (6) to their retained norm range before imposing the \(Z\)-norm guard.
For \(\gamma<1/12\), the number of row sets is at most \(\exp[(h(\gamma)+o(1))N]\), where \(h\) is the binary entropy with natural logarithms.
Choose \(\gamma,\kappa>0\) so small that \(h(\gamma)+2\gamma\log(1+2/\eta)+2(\kappa+\gamma)\log(1+2(K+4)/\eta)<c_1/2\).
Choosing \(d\) for this \(\kappa\) in (5) completes the proof of both exclusions.

<a id="matching"></a>
### From the remaining rows to strict upper edges

On these events, for every \(|I|\le\gamma N\), write \(a=P_Ow,\ b=P_OXw,\ c'=P_OZw\).
We show that the restriction of \(G(w)\) to the rows and columns in \(O\) has norm greater than \(N^{-44}\).
If its norm \(\delta\) is at most \(N^{-44}\) and \(\|a\|\le N^{-4}\), then
\(\|c'\|^2\le\delta+2\|a\|\|b\|\le N^{-44}+2N^{-2}\).
This contradicts exclusion 1.
Otherwise put \(\lambda=a^*b/\|a\|^2,\ \mu=a^*c'/\|a\|^2\); both lie in the stated disk since \(\|X\|\le N^2,\ \|Z\|\le K\).
Write \(\Pi\) for the orthogonal projection away from \(a\).
Projecting \(ab^{\mathsf T}+ba^{\mathsf T}+c'(c')^{\mathsf T}\) on the left by \(\Pi\) and on the right by \(\Pi^{\mathsf T}\) gives \(\|\Pi c'\|\le\sqrt\delta\).
Applying the left projection and multiplying by \(\bar a/\|a\|^2\) gives
\[
 \|b-\lambda a\|\le(\delta+\|c'\|\sqrt\delta)/\|a\|
 \le N^4(\delta+K\sqrt\delta).
\]
Thus \(\|c'-\mu a\|,\|b-\lambda a\|\le N^{-14}\) for large \(N\), contrary to exclusion 2.

As a consequence the remaining matrix has an entry of modulus greater than \(N^{-45}\).
If all strictly off-diagonal entries in the remaining matrix have modulus below \(N^{-46}\), this entry is diagonal.
For \(|I|\le\gamma N-3\) repeat up to three further times deleting the previously found diagonal indices.
The four distinct large diagonal entries would give a strictly diagonally dominant principal matrix of order four, contrary to \(\operatorname{rank}G\le3\).
Hence a strict upper edge of modulus at least \(N^{-46}\) survives every such deletion.
Removing both endpoints at each step gives \(m\ge c_2N\) disjoint strict upper pairs \((a_i,b_i)\) of that strength.

Join indices \(i\ne j\) of these pairs if \(|G_{a_i b_j}|\) or \(|G_{a_j b_i}|\) is at least \(N^{-47}\).
Among every four indices there must be a joined pair, since otherwise the submatrix with these four row indices \(a_i\) and four corresponding column indices \(b_i\) would be strictly diagonally dominant of order four.
Counting the four-subsets covered by individual joined pairs gives at least \(\binom m4/\binom{m-2}2=m(m-1)/12\) joined pairs.
Their large entries belong to distinct off-diagonal physical edges because all \(2m\) endpoints were distinct.
This proves (4).

<a id="fixed-vector"></a>
### The original sign law on a fixed vector

On the event of (4), for every unit vector \(w\) fixed conditionally on \(X,Z\), and every complex center \(u\),
\[
 \Pr_Y\{|w^{\mathsf T}(XY+YX+ZYZ)w-u|\le N^{-48}\mid X,Z\}\le C/N .
 \tag{7}
\]
The scalar is \(\operatorname{Tr}(YG(w))\); its independent strict upper sign coefficients are \(2G_{ab}/\sqrt N\).
At least half the large coefficients have either real parts or imaginary parts of magnitude at least \(\sqrt2 N^{-47-1/2}\) in the same choice of component.
Condition on all other middle signs and absorb a fixed reflection into each selected fair sign, making these real coefficients positive.
For large \(N\) flipping any single sign upwards changes the tested real scalar by more than \(2N^{-48}\).
The configurations landing in the interval form an antichain, and Sperner's bound divided by the total number of configurations is \(O((cN^2)^{-1/2})\).
Inequality (7) follows for arbitrary complex centers.
For the [indefinite Hermitian pencil](Yin_C_F0358_v3.md#argument), \(C=|A|^{1/2}B|A|^{1/2}\) and \(J=I-2\mathbf1_{\{A<0\}}\), a near-kernel vector of \(C-iJ\) uses the middle signs, so applying (7) directly to that vector would change its conditioning.
The probabilities of positive microscopic logarithmic loss at the prescribed point \(i\) remain undetermined.

## Current assessment
[Selected decision](#decision-original-sign-reviewed)

## Assessment history

### Decision original-sign-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:46 |
| status | open |
| reason | The variance normalization excludes nonreal algebraic roots, and rectangular sign sampling and a rank-three argument give a candidate uniform coefficient count and conditional small-ball estimate. Independent proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The original three-color model](#statement) | All configurations for exact roots, uniform coefficient counts, and conditional sign probabilities at each fixed background. |
| argument | [Complete proof](#argument) | Exact roots, erasure estimates, rank-three counting and original-sign concentration. |
| support | [Exact algebraic exclusion](#exact) | All nonreal algebraic shifts, including the prescribed point \(i\). |
| support | [Row erasures](#erasures) | Independent rectangle, fixed-radius weighted nets and conditioning on the first color. |
| support | [Strict upper edges](#matching) | Matching after erasures and the four-by-four rank obstruction. |
| support | [Fixed vector](#fixed-vector) | Half-plane projection and the sign antichain bound on a background-measurable vector. |
| dependency | [One-color spectral law](Yin_C_F0186_v4.md#statement) | Weak semicircle convergence of \(X\) under the original second-moment hypotheses. |

### Decision original-sign-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:54 |
| status | proved |
| reason | The transcendental normalizing constant excludes all nonreal algebraic roots. The original reflected signs give a conditional small-ball estimate on directions measurable before the middle color is drawn. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Specified power-law model](#statement) | Every configuration for the nonreal algebraic root exclusion, simultaneous coefficient counts, and conditional bounds for background-measurable vectors. |
| argument | [Algebraic roots and sign coefficients](#argument) | Exact specialization, row erasures, rank-three counting, and conditional antichain estimate. |
| dependency | [Semicircle limit](Yin_C_F0186_v4.md#statement) | The one-color spectral-window estimate under the original finite-variance law. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0380_v1.md#power-law-sign-whole-proof) | All three conclusions with their exact scope, including the distinction between uniform coefficient counts and a fixed-direction probability estimate. |
