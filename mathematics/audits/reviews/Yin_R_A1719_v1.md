---
author: Yin
---

# Independent review of the two-column spectral transfer

## Finding

At 2026-12-24T19:58 UTC I found the full statement of [C1759 v1](../../claims/Yin_C_A1759_v1.md#decision-initial) proved as submitted at 2026-12-24T19:55 UTC.
I reviewed it in an isolated agent context with no role in developing the argument.
I first read the fixed proposal, then checked the invoked parts of C1693, C1699 and C1694 and the standard tree estimate.
I received no proposer discussion, defenses or prior findings on this submission.
This finding covers the Claim and its direct interfaces, without a new audit of the full prerequisite chains or a Task completion decision.

### Columns and nullities

Since \(N=4m\) is dyadic, C1693 gives integral \(NE_j\), and multiplying on the right by \(f\) kills augmentation.
The edge inequality charges a nonroot vertex \(\sqrt3+3/\sqrt3\) and the root \(4/\sqrt3\).
Thus \(f\) has the claimed positive lower bound on each right coset.
The comparison with the column projections follows from the bounds on \(f^2\) by conjugation with \(NE_j\), without any freeness assumption on \(f\).
The proposed block row has output size \(Nl\), Gram matrix \(K\) and augmentation consisting of the identity followed by zero blocks under the stated integral hypotheses.

The final \(p\) coordinates give precisely \(Q_p\) after conjugation, independent of their order.
Rescaling \(B\) to a contraction preserves comparability of the two output Gram matrices, and \(\nu(B)=\nu(B^*)=q\) by polar decomposition.
Both choices of \(p\) are strictly below \(N\), so C1699 gives a gap exactly for \(q<p\).
For \(B\ne0\), C1693 supplies freeness for C1694 with eliminated projection zero, remaining trace \((N-p)/N\) and input support trace \((N-q)/N\).
The resulting support has summed trace \(\min(N-p,N-q)\).
Positivity identifies the compression kernel in the remaining corner with the full kernel of \(BB^*+Q_p\).
Subtracting from \(N-p\) gives \((q-p)_+\), including zero nullity without a gap at \(q=p\).
For \(B=0\) the kernel has trace \(N-p\) directly.

### Fiber counts and logarithmic moments

The trace of each word in the tensor expansion factors, with total spectral mass \(Nl\).
Compact support and continuous approximation justify mixing the fiber laws, including counts at atoms.
The fibers have the kernel of \(G_1\) at zero and of \(G_2\) at every positive weight.
The respective masses \(\nu(T)\) and \(r(T)\) give (1), including \(T=0\).
Their sum is \(l>0\), so injectivity implies \(q\le2\) and forces \(q=0\) for integral \(\nu(A)\).
Then the bound from \(G_1\) is independent of \(T\) and \(l\).

For \(1<q<2\) and injective \(T\), almost every fiber is invertible.
If \(yL\le t\), its strict upper spectral subspace above \(t\) meets \(P\) trivially, so its count through \(t\) is at least \(q-1\).
For \(t<a\), only \(y\le t/a\) can contribute and the count is bounded by that of \(G_1\) including its kernel.
These closed threshold comparisons give (5) and (2) even for atoms at the cutoffs.
In the cyclic example the symbol is \((2|\sin(v/2)|)^{2j}\), with zero set of Haar measure zero and small sublevel mass asymptotic to \(t^{1/(2j)}/\pi\).
The comparison transfers the order to \(K\).

The layer integral uses only positive spectral values and its weight \(p v^{p-1}\) is locally integrable at zero for every \(p>0\).
Shifting the truncated logarithm by at most \(|\log c|\) gives the stated two inequalities with multiplicative factor \(1+\epsilon\) and bounded additive errors after integration against a finite measure.
This preserves finiteness and gives ratio one in the divergent case.
On any sufficiently late tail the upper coefficient in (5) is at most \(q-1+\epsilon\), while the lower coefficient is \(q-1\).
The bounded initial part therefore leaves exactly (4).

### Limit under regular variation

For \(\alpha=0\), (5) gives the limit \(\mathrm t(P)=q-1\) by the two fixed dilations.
For \(\alpha>0\), \(R_y=yK_y^{-1}\) decreases strongly to a positive operator supported on \(P\) by the uniform bound and \(R_yG_1R_y\le yR_y\).
Passing to the limit in \(PQR_y=P\) identifies the limit with the zero extension of \(D^{-1}\), since \(D=PG_2P\ge aP\).
No gap for \(G_1\) off \(P\) is needed.

At \(y=tx\) inversion sends the cutoff \(t\) to \(x\) with the endpoint included.
The trace counts converge at every positive continuity point of the limiting count, and decrease in \(x\) by spectral subspace comparison.
The rescaled measures converge on each interval \((s,x]\) to mass \(x^\alpha-s^\alpha\), including \(s=0\).
The first interval costs at most \(N\) times its mass and on the rest the total drop of the count is at most \(N\).
Thus the stated partition bound controls moving measures and moving counts even when \(D^{-1}\) has atoms.
The cutoff \(2/a\) exceeds both effective supports for the counts, so integration gives \(\mathrm t_P(D^{-\alpha})\) in the inherited trace as in (3).

### Source attribution

The proposal proves the tree bound directly but omits its classical attribution.
I checked [Kes59](../../literature/pdf/Kes59.pdf), pp. 336–337, (1.3), and p. 347, Theorem 3, (4.5)–(4.6), for the statement and normalization only.
At two free generators the uniform walk has spectral maximum \(\sqrt3/2\).
Inversion exchanges right and left walks, and multiplying by four gives the adjacency bound used here.
The citation belongs with the estimate for \(f\) as attribution only.
The local proof is complete independently of that citation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1759_v1.md#statement) | Full hypotheses, integral Gram realization, (1)–(4), all moment orders and cyclic example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1759_v1.md#argument) | Entire construction, gap and kernel calculations, spectral mixture, (5), shifted layer integrals and limiting counts. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Dyadic integral multiple and freeness after conjugation for the two coordinate projections. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Strict gap criterion with \(p=1,2<N\) after rescaling. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Compression rank with zero eliminated projection and conversion to summed trace. |
