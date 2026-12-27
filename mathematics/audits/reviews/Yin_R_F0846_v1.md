---
author: Yin
---

# Independent review of the constrained derivative for indefinite quadratic forms

## Finding

At 2026-12-27T22:55 UTC I completed an independent mathematical check for Yin of the [statement](../../claims/Yin_C_F0842_v1.md#statement) and all five argument sections of the [candidate dated 2026-12-27T22:53](../../claims/Yin_C_F0842_v1.md#decision-constrained-pole-candidate).
I reviewed this as a separate agent outside proof development, with the fixed candidate, its listed inputs, the relevant Task scope and directly linked definitions and source facts.
I received no development discussion, author defense or prior review finding.

**Verdict.** The argument establishes the qualitative implication under (1), the uniform finite order estimate (2) under strictness and the stated array conclusions with (3) on every letter whose original square coefficient vanishes.
I found no mathematical gap requiring repair.
This settles the indicated class of quadratics within Axis A.1.
It leaves the array converse without (3) on such letters and the broader Task outside this finding.

### The normalized equations

Failure of (2) supplies models of positive deficit with the first \(k\) errors below \(\delta/k\) along \(k\to\infty\).
For the qualitative contradiction one retains a positive lower bound on \(\delta\).
Each replacement outside \(I\) costs at most \(m_j\) per edge in the averaged tree weight, since the incident sites are independent and uniform.
Thus both contradictions retain errors \(o(\delta)\) in every fixed degree, using the original denominator.
For \(j\in I\) the identity \(\mathcal B_{jj}=\sum_\lambda\lambda\|E_\lambda e_j\|^2\) and the nonzero row hypothesis force a strict common sign if only one sign survives.
That conflicts with the first moment after division by \(\delta\).
An overall sign change preserves the absolute moment errors.
If the whole matrix has only one eigenvalue of one sign counting multiplicity, each mixed subset can put that sign on the negative side, giving the strict test \(b/(a+b)<1\).

In the paired path recursion the first excursion from internal state \(j\) to \(k\) has weight \((S_jG)\mathcal B_{jk}\).
The return to the base uses the \(jj\) entry of \(\mathcal B(I-S(G)\mathcal B)^{-1}\), with no conjugation or coordinate split.
This verifies the order also for complex coefficients.
The full inverse series then gives mean \(1+o(\delta)\) after composition and division by \(t\), coefficientwise.
Dividing by this mean changes each site coefficient by \(o(\delta)\) uniformly, since the mean has constant term one and each fixed tree sum is bounded.
If \(w\in\operatorname{ran}E_\lambda\) is orthogonal to \(L_\lambda(I)\), then \(w_j=0\) for each \(j\in I\).
Consequently \(D(h)\) kills the projection onto the omitted part of that eigenspace on both sides.
With \(E h=1\) the omitted block sees identity in \(S(h)\) and its trace cancels exactly, including its sign.
The zero eigenspace contributes no resolvent numerator.
This cancellation precedes analytic continuation, so even a larger discarded positive eigenvalue causes no intermediate pole.
At each successive order the new unknowns enter by \((u,e)\mapsto(u+e\mathbf1,E u)\), whose inverse sends \((f,b)\) to \((f-(E f-b)\mathbf1,E f-b)\).
This proves the coefficientwise estimate on \(\eta\) in (4).

### Matrix order and continuation

For positive \(h\) of mean one the two diagonal matrices \(Y,X\) are complementary positive contractions.
The Hermitian resolvent formula and \(dR=R\,dY\,R\) prove (5) along the whole order interval from zero to identity, since \(ta<1\).
In particular all real bounds on \(h\) hold uniformly on each compact interval below the pole when \(|\eta|\le c_*/2\).

The two congruences of \(R\) in (6) use different scalar functions.
The spectrum of \(Y^{1/2}tA Y^{1/2}\) lies below one, giving the lower bound \(-I_g\) after applying \(r/(1-r)\).
The spectrum of \(X^{1/2}C X^{1/2}\) lies above \(-1\), giving the upper bound \(I_g\) after applying \(r/(1+r)\).
The latter identity uses \((I_g+XC)(I_g-tA)=I_g-YtA\).
For \(E u=0\) the same \(Z=S(u)=-D(u)\) factors through \(Y^{1/2}\) and \(X^{1/2}\) with diagonal quotients whose squares are bounded respectively by \(M\) and \(mI_g-M\).
The weighted Cauchy–Schwarz bounds force the numerator to vanish wherever either denominator is zero.
Thus \(Q=M+ZRZ\) lies between zero and \(mI_g\), including at singular \(X,Y\).
In particular \(\operatorname{Tr}(RQ)\le\operatorname{Tr}(P_+Q)\le m\operatorname{Tr}P_+\) without commuting the matrices.
Table symmetry gives \(E[hv^2\mathcal S(R)]=E\operatorname{Tr}(MR)\).
Together with the derivative pairing \(E\operatorname{Tr}(RZRZ)\) this gives precisely (7).

For prescribed mean \(b\), subtract \(b\mathbf1\) and project the right side \(f-b\mathcal L\mathbf1\) onto the mean zero space.
The compressed operator has lower bound \(c_*/(2\|h\|_\infty)\) in normalized \(L^2\).
Averaging then controls the scalar unknown, and \(\|S_j u\|_\infty\le\|u\|_2\) recovers the site sup bound without a factor depending on site count.
This real inverse complexifies with at most a fixed factor.
The center identity \((I_g-YtA)^{-1}=I_g+YR\) gives uniform separation for the rational inverses on smaller neighborhoods.
The resulting derivative bounds justify the stated iteration on a common ball and disk.
Reality on the real slice follows from the real diagonal of the Hermitian resolvent, even when the off-diagonal entries are complex.

Averaging (4) after multiplication by \(h\) gives the sign \(-\eta=\operatorname{Tr}C-E\operatorname{Tr}(RY)\).
On the complex disks \(C-R=CXR\) and \(E\|X\|\le\delta\|h\|_\infty\) keep \(\eta/\delta\) bounded.
Its vanishing limiting Taylor coefficients imply local uniform convergence to zero on the initial disk.
Since \(\delta\le g\), this supplies the smallness of \(\eta\) needed at the next real center.
Uniqueness there gives agreement on an open overlap, so compactness and the identity theorem propagate convergence through finitely many disks for each fixed \(T<1/a\).
This reasoning needs no estimate for a disk reaching \(1/a\).

### The two scales at the pole

By eigenvalue order, replacing \(A\) by \(A_+\) inside the compression can only increase the positive sum.
For this replacement the resolvent is \(P_+^{1/2}(I_g+W)^{-1}P_+^{1/2}\).
Splitting \(Y=I_g-X\) in the trace gives the loss \(\operatorname{Tr}((I_g+P_+)W(I_g+W)^{-1})\).
With \(B_0=P_+^{1/2}\operatorname{diag}(d_j)P_+^{1/2}\) one has \(W\succeq B_0/M_t\) and \(B_0\preceq pI_g\).
Inverse order followed by scalar calculus on \(B_0\) gives \(W(I_g+W)^{-1}\succeq B_0/(M_t+p)\).
The retained top projection then contributes exactly the lower bound (10).
At least one \(j\in I\) has \(\Pi_{jj}>0\) by the definition of its range.
Hence \(\alpha=\lim\sum_j\Pi_{jj}m_j/\delta>0\).

Each negative sum lies in \([-g,0]\).
If \(\delta\ge d>0\), the lower limit of \(-\eta\) at fixed \(t\) is at least \(d\alpha p(1+p)/(M_t+p)-g\).
For the strict test the negative scalar function clipped at zero has Lipschitz constant \(t\), and the ordered eigenvalue changes are at most \(2\|A\|\|X\|\).
Here \(\inf_{0\le t<1/a} c_t>0\) gives a common upper bound for \(h\) for sufficiently late models at each fixed \(t\).
The lower limit of \(-\eta/\delta\) is therefore at least \(\alpha p(1+p)/(M_t+p)-C_0\) with \(C_0\) independent of \(t\).
Both lower limits must be zero by (9), whereas \(M_t=O(1+p)\) makes both lower bounds diverge as \(t\uparrow1/a\).
The model limit is taken first in both cases.

### Transfer and source scope

The normalized output trace is bounded by the coefficient product norm.
Telescoping such products and then using the edge deficit bound gives the claimed \(O_{\mathcal B,K}(\epsilon\delta)\) perturbation uniformly in fixed output order.
The radius can retain half the strict lower bound and preserve every originally nonzero square coefficient.
Under (D-trunc) the diagonal removal uses a small norm part and a vanishing rank fraction after cutting large singular directions of the off-diagonal inputs.
For a nonzero square coefficient the band argument produces positive expected spectral rank fraction at any fixed large threshold if a fixed amplitude band persists.
Compression against a channel vector detecting that coefficient retains the quadratic growth on a subspace of positive expected rank fraction, contradicting compact support of the limiting law.
The loss of a factor equal to the fixed output order is harmless here.
For every other letter (3) supplies the required vanishing band mass.
Above amplitude \(R\) the normalized count is bounded in expectation by \(R^{-2}\), so all letters admit a common shrinking cutoff with negligible rank cost.
Centering costs vanishing normalized squared Hilbert–Schmidt norm by Cauchy–Schwarz and the variance \(1/n\).

In the truncated trace expansion a connected pattern with \(v\) vertices and \(l\) distinct colored edges in length \(s\) contributes at most \(n^{v-1-l}(2\eta_n)^{s-2l}\) when no edge occurs singly.
Surviving doubled trees traverse each edge in opposite directions, so only absolute second moments enter.
Higher even orders give uniform integrability at each fixed order.
The resulting deficit tends to zero by the table result and bounds each original Lindeberg tail by \(n m_j/(n-1)\) eventually.
The weak implications respect arbitrary couplings, with almost sure convergence taken separately in each coupling.
The centered kernel and distributional Laplacian give the stated potential implications, including necessity for ordinary local \(L^1\) convergence in probability under (D-trunc).
The ordinary sufficiency assertion retains the indicated extra diagonal moment bound.
Invertible affine changes preserve weak convergence by pushforward in both directions.

I checked the cited project inputs at their uses, including the linked array normalization, band estimates, tree count and mode statements.
I used the existing selfadjoint weak law and potential bounds at their stated scopes without reauditing their full proofs.
I found no unresolved source dependency in this argument.
This review makes no priority claim or Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0842_v1.md#statement) | Both spectral tests, zero diagonal entries, finite order estimate and array hypotheses and modes. |
| [Finding](#finding) | [Mean constraint](../../claims/Yin_C_F0842_v1.md#reduction) | Entire formal reduction, orientation, omission and coefficient estimates. |
| [Finding](#finding) | [Tangent estimate](../../claims/Yin_C_F0842_v1.md#tangent) | Resolvent order, both factorizations and coercivity in (5)–(7). |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_F0842_v1.md#continuation) | Uniform inverse, complex disks, normalized scalar and overlapping branches in (8)–(9). |
| [Finding](#finding) | [Trace obstruction](../../claims/Yin_C_F0842_v1.md#obstruction) | Positive projection loss, negative sum estimates and both limit orders. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0842_v1.md#transfer) | All truncation, stability, moment and mode implications. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of per-letter necessity for these quadratics. |
| [Finding](#finding) | [Table conventions](../../claims/Yin_C_F0840_v1.md#uniform) | Tree weights, normalized output trace and total deficit. |
| [Finding](#finding) | [Array conventions](../../claims/Yin_C_F0840_v1.md#statement) | Fixed order, entry conditions, weak and potential modes. |
| [Finding](#finding) | [Paired paths](../../claims/Yin_C_F0841_v1.md#formal) | Ordered recursion and retained eigenspace cancellation for general Hermitian coefficients. |
| [Finding](#finding) | [Normalized contradiction](../../claims/Yin_C_F0840_v1.md#formal) | Extraction, edge replacement and scalar composition. |
| [Finding](#finding) | [Analytic compactness](../../claims/Yin_C_F0840_v1.md#extension) | Locally bounded holomorphic functions with vanishing limiting Taylor coefficients. |
| [Finding](#finding) | [Positive trace identity](../../claims/Yin_C_F0841_v1.md#average) | Identity at mean one and lower bound from inverse order. |
| [Finding](#finding) | [Array transfer](../../claims/Yin_C_F0840_v1.md#transfer) | Perturbation bound, tree convergence, normalized tails and implications for modes. |
| [Finding](#finding) | [Band and truncation](../../claims/Yin_C_F0825_v1.md#argument) | Diagonal removal and square coefficient compression through truncation and centering. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence and normalizations of (L-off) and (D-trunc). |
| [Finding](#finding) | [First pair](../../claims/Yin_C_F0824_v1.md#paths) | Order of factors in the path recursion. |
| [Finding](#finding) | [Band estimate](../../claims/Yin_C_F0537_v1.md#tails) | Spectral rank from a persistent fixed band. |
| [Finding](#finding) | [Square term](../../claims/Yin_C_F0537_v1.md#squares) | Conditional compression, threshold selection and centering. |
| [Finding](#finding) | [Tree count](../../claims/Yin_C_F0837_v1.md#moments) | Equality pattern estimate extended to each fixed length. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0537_v1.md#modes) | Laplacian and affine change implications. |
| [Finding](#finding) | [Weak law](../../claims/Yin_C_F0477_v1.md#arrays) | Applicability of the selfadjoint matrix polynomial conclusion. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Bounded continuous disk kernels and scalar correction. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0393_v1.md#statement) | Additional diagonal bound and convergence of disk norm errors. |
