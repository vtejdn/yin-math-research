---
author: Yin
---

# Independent review of the finite lower estimates for logarithmic loss

## Finding

At 2026-12-27T04:32 UTC I found the full statement and argument of [C2019 v1 submitted at 04:30 UTC](../../claims/Yin_C_A2019_v1.md#decision-initial) correct for Yin.
I worked in isolation as an agent outside proof development, with no proposer discussion, defense or prior verdict on C2019.
I first checked the fixed mathematics, the relevant Task contract and the mathematical inputs, then compared the selected dependency decisions with their review coverage.
The [C2014 review](Yin_R_A1981_v1.md#finding), [C1342 review](Yin_R_A1295_v1.md#finding) and [C1695 review](Yin_R_A1655_v1.md#finding) cover the inputs used below.
I checked these applications without repeating the full chain of earlier proofs.

### The probability bound

Splitting an atom at the quantile independently for each sample preserves the product law.
The probability of selecting only the lower pieces is at least \(1/4\) since the derivative of \(x\log(1-1/x)\) is \(1/(x-1)-\log(1+1/(x-1))\ge0\).
On this event the available margin is \((N+1)L-N\mu\ge B_0+L-\mu\ge B_0\).
For \(0<\sigma\le B_0\), the second moment of \(Z+\sigma\) is \(2\sigma^2\), giving upper tail at most \(1/2\) beyond \(B_0\) for \(Z\).
For \(\sigma>B_0\) the fourth powers cost at most \(B_0^2\sigma^2\), and the paired variances cost at most \(3\sigma^4\).
Interpolation therefore gives \(\mathbb E|Z|\ge\sigma/2\), so \(\sigma/4\le\mathbb E Z_-\le\sigma\Pr(Z\le0)^{1/2}\).
The product \(1/4\cdot1/16=1/64\) proves (5), with constant conditional sums, zero mean and \(N=1\) covered by the stated elementary cases.
I verified the attribution against [Feige's SIAM abstract](https://epubs.siam.org/doi/abs/10.1137/S0097539704447304) for independent nonnegative variables of mean one.
Only the local proof supplies the probability estimate used here.

### Blocks, spectral cuts and errors

The \(h\) compressions of \(qJ\) cost at most \(h^5(1+h)D^2\) in each block by C2014 (4).
The \(h-1\) internal links cost \(q\) each, the interblock link costs \(2q\) per affected row or column and the coupling costs at most \(d\).
This fits the bound even at \(h=1\), where there are no auxiliary coordinates.
Each of the \(dN\) square blocks has size \(b\), and the \(d-1\) additional rows use a fixed alphabet.

At full rank the negative logarithms of the pivots sum in expectation to \(L\) in summed trace, with zero padding contribution and both corrections in C1695 (2) zero.
Moving the shifts left in \(Y^N\) gives \(Nh\) distinct sites in the positive factor, with product trace unchanged under the free extension.
This yields the independent block sums even for infinite mean.
In the first case of (6) the subspace for \(|Y^N|<e^{-t}\) has codimension less than \(1/d\), so all \(d\) translates have nonzero intersection.
For a unit initial vector there, exact propagation leaves only the terminal outputs \(q2^{1-N}Y^N u_l x\).
The factor \(\sqrt d\) in their joint bound cancels against the initial norm and gives the first line of (6).

For the closed good cut, adjacent distinct conjugates of centered group ring elements have intervening nonidentity letters \(u_l u_{l'}^*\), also when one index is \(1\).
Reduction and separate trace square norm continuity thus give freeness.
In C1342 (6) the mutually orthogonal spaces of reduced words with prescribed first index give the lower norm estimate \(\sqrt{m-b'}-\sqrt{1-b'}\ge\sqrt m-1\), where \(b'\) is the sum of the corresponding squared components weighted by projection traces.
Here \(m=d\tau(P)\ge2\), so \(|Y^N|^2\ge e^{-2t}P\) gives (7), including equality at the trace threshold.

For a block of residual norm \(\rho\), the Schur equations of C2014 (5) give cumulative scalar error at most \(D_0\rho\) by Cauchy–Schwarz.
In particular \(\|Yx_{li}-2x_{l,i+1}\|\le D_0\rho\), including the terminal zero.
The joint norm of the scalar inputs within the block is at most \(\sqrt h(\|x_{li}\|+D_0\rho)\).
Including the auxiliaries multiplies this bound by at most \(1+K\) and adds at most \(K\rho\), proving (8) since \(K\le D_0^2\).
The error weights \(2^{-j}\) for \(j\ge1\) sum to one.
Thus the joint norm of \(2^{-N}Y^N u_l x\) is at most \((D_0+2^{-N})\eta\) after the coupling errors.
With (7) and the initial weights summing to at most two this gives
\[
 \|Z\|\le 32 D_0\|x\|+(2D_0+3D_0^2)\eta
 \le (64c^{-1}2^N e^t+5)D_0^2\eta .
\]
This suffices for the stated constant \(200\), independently of \(N\).

### Limits and uniformity

For finite \(L\), (5) exceeds the required \(2/d\), and \(1+K\le(1+\kappa_h)e^{2L}\) adds at most \(4L\) to the logarithmic cost beyond \(C_h\).
This gives (9) with \(N+1+4=N+5\).
For \(0<t_0<L\), the independent sums exceed \(Nt_0\) with probability tending to one, also by fixed truncation for infinite mean.
At \(L=0\) exact propagation using contraction alone gives \(\alpha_N\ge-\log(2q)\).
For nullity \(\delta\ge1\), the first blocks retain kernel dimension at least \(d\delta-(d-1)>0\).
For \(0<\delta<1\) only the last pivot loses support, so the common kernel of the translates has dimension at least \(1-d(1-\delta)^N>0\) eventually.
The halving preserves these terminal zeros.
Together these checks prove (2), and approximation of unit vectors by normalized finite vectors works even at zero lower norm.
The pointwise upper bound by \(L\) and the lower limit for each fixed input give (3) in the extended reals.

For (4) both sides concern the injective family.
The coupling has mass \(h\), and its integrated error beyond \(M\) is at most \(64h e^{-M/4}\).
The two excess inequalities at \(2M\) thus transfer uniform integrability in both directions.
If \(X_j\) are the nonnegative pivot losses and \(X=\sum_j X_j\), then
\[
 (X-hM)_+\le\sum_j(X_j-M)_+\le h(X-M)_+ .
\]
Uniform integrability bounds the means and makes the truncated Chebyshev error smaller than \(1/d\) uniformly for large \(N\).
For \(L\ge2\epsilon\) the resulting deficit from \(L\) is at most \(2\epsilon+(5L+\log(2q)+C_h)/(N+5)\), and for smaller \(L\) the contraction estimate suffices.

Conversely the cap at one large index gives a common finite bound on the means under uniform convergence.
Failure of uniform integrability supplies excess greater than a fixed \(\epsilon\) at arbitrarily large cutoffs for each \(N\).
For a common bound \(B_0'\) on the means and \(M>128N(B_0'+1)\), the probability of any truncation is at most \(NB_0'/M<1/128\).
Applying (5) with the truncated mean below \(L-\epsilon\) therefore leaves probability at least \(1/64-1/128=2/d\) for the original sum to be at most \((N+1)(L-\epsilon)\).
The resulting deficit is at least \((N+1)\epsilon/(N+5)\), even after capping.
The same contradiction works without the cap when bounded means are assumed.
For injective inputs \(L=2k\log D-2\mathcal P_G(A)\).
The reduction for singular inputs to the original omitted-zero questions uses C2014 across the torsion-free class.
No finiteness or uniform bound for that class follows from these estimates alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2019 statement](../../claims/Yin_C_A2019_v1.md#statement) | All sizes, coefficient bounds, variational identity, finite trials, family supremum and both forms of the uniform criterion. |
| [Finding](#finding) | [C2019 argument](../../claims/Yin_C_A2019_v1.md#argument) | Whole proof including (5)–(9), both singular cases, extended limits and the two directions of (4). |
| [Finding](#finding) | [C2014](../../claims/Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Integral blocks, elimination, pivot laws and mean, residual and inverse bounds, strong law, singular cases and torsion-free reduction. |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) for the free conjugates of the closed cut with total trace at least two. |
| [Finding](#finding) | [C1695](../../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Support and full-rank normalization, and the mass-\(h\) coupling in (3) for the negative logarithms. |
| [Finding](#finding) | [Fei06](../../literature/references.bib) | Published abstract and attribution only. The proof of (5) is local. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted-zero convention and scope of the torsion-free questions only. |
