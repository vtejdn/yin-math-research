---
author: Yin
---

# Uniform logarithmic tails for a circle pencil

## Finding

On 2026-12-25T05:06 UTC I independently checked the full [C1867 v1 proposal](../../claims/Yin_C_A1867_v1.md#decision-initial) for Yin.
I worked in a separate agent context with no role in the proof's development.
I read the fixed proposal through its initial decision and then the cited mathematical inputs at their uses, without development dialogue, author defenses or previous findings on this proposal.
The statement and proof pass, including the unbounded case, the uniform equivalence and both quantitative consequences.

The hypothesis \(H(X)<\infty\) puts the powers, pencils and finite block matrices in the logarithmic ring.
In particular \(\log^+|I-\zeta X|\) has trace at most \(\log 2+H(X)\) for every \(\zeta\).
Thus the positive part is integrable before averaging, and the finite circular mean of \(\ell(X-\bar\zeta I)\) gives a finite negative part in the product trace.
This proves invertibility there in the affiliated sense, even if an individual exceptional shift has a kernel.
The reciprocal singular law now gives the excess integral \(b_t\), with no effect from a single threshold endpoint in the integral.
C1505 (5) applies to \(X\) and its powers with the same state, and C927 (3) after scalar rescaling gives (5).
Taking multiples of \(n\) proves \(D_n\ge0\) and gives \(L(X^n)=nL(X)\).

For (6), the least discarded rank argument works with unbounded entries because the spectral subspace strictly above the threshold can first be cut at a finite upper bound while retaining trace larger than any proposed smaller rank.
It gives the compression, norm displacement and rank perturbation comparisons used here.
The cyclic shift with Haar wrap has the required averaged law by diagonalization and averaging over all roots.
Clipping the logarithm to \([-t,A]\), \(A>0\), costs at most \((A+t)/m\) in comparing the two matrices by integration of their spectral tails.
The excess above \(A\) for each is bounded in trace by the mean excess of \(\log(1+|X|)\) above \(A\), which tends to zero independently of \(m\).
Subtracting \(\ell(T_m)=0\) from the lower-clipped trace gives exactly \(H_t(R_m)\).

The entries in block row \(i\) and column \(j\) before the polar compression are \(X^{(i+1-j)n}\) for \(i\ge j\) and zero otherwise.
In particular \(j=i+1\) vanishes by the subtraction of the identity.
On the nonzero corner \(e\), \(ev^*X^ne=|X^n|e\), and the scaled diagonal has bounded inverse there.
Triangular factorization with the restricted trace therefore gives \(dH_s(X^n)\) before division by \(m\).
Passing to the positive logarithm permits zero padding without any contribution, including when \(e=0\).
The scalar displacement inequality at \(s=\log(1+e^t)\) and \(d/m\to1/n\) give (2) with the stated loss.

For (3) the lower right block in the product is \(XUX+I-UX^2=I\) since \(U\) is central.
If \(\nu\) is the singular law of \(X\), the off-diagonal part of each inverse shear has singular law \((\nu+\delta_0)/2\) in the two-site trace.
The inequality \((1+x)/(2e^a)\le\max(1,x/e^a)\) gives the claimed cost for each shear.
The middle inverse contributes \(b_u(X^2)/2\) since \(u\ge0\).
Iteration discounts each successive trace by \(1/2\) while adding the full threshold costs.
Its terminal term is bounded by \(D_N+(\log 2)/N\), also the entire estimate when \(k=0\).

For uniformity, first fix \(t\) in (2) and then let \(n\) grow.
In the reverse direction, after fixing a common dyadic \(N\), one can take \(a_j=2^j A\) so the sum in (3) is at most \(kH_A(X)\).
The excess criterion follows from \(y1_{\{y\ge t\}}\le 2(y-t/2)_+\) for \(y\ge0\).
Trace preservation under the dual action yields the common law for degree one, including after matrix amplification.
Under the norm bound one can take the largest dyadic \(N\le 1+t/[2(\log^+K+\log2)]\), including \(K=0\).
Under the moment bound \(H(X^n)\le Cn^\gamma\) forces \(L=0\).
The weighted sum is bounded by \(C^p(4/t)^{p-1}W^{p-1}\sum_{j<k}w_j\) since \(2^{j(p\gamma-1)}=w_j^p\).
With \(N\asymp t^{1/\gamma}\), the terminal error is \(O(t^{1-1/\gamma})\), and the geometric sum gives exactly the three asserted regimes, including the power \(p\) of the logarithm at equality.
The excess at \(t/2\) bounds the closed spectral tail even at an atom, and \(b_0\le \log 2+C\) covers bounded \(t\).

I found the cited inputs sufficient at their recorded scope.
I checked the cited project arguments at the invoked steps and the HS07 source units for the affiliated conventions, Theorem 2.7 and (2.18).
I used those established results without a fresh audit of the original source proofs.
The [scalar interval comparison](../../claims/Yin_C_A1789_v1.md#inverse-minors-with-a-free-endpoint) explains the choice of triangular blocks and supplies no required estimate.
This finding covers C1867 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1867_v1.md#statement) | All assumptions, (1)–(4), uniform integrability, degree one specialization and quantitative regimes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1867_v1.md#argument) | Whole proof, including (5)–(6), the compressed inverse, two-site elimination, trace factors, uniform limits and rates. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Formula (5) for the limit in the finite tracial logarithmic ring. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and circular mean for an affiliated operator with finite positive logarithm. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion, shears and triangular determinants with restricted or summed trace. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Finite tracial scope of the ring and determinant identities used through C513. |
| [Finding](#finding) | [C927](../../claims/Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Positive logarithm product estimate (3) and its use after scaling. |
