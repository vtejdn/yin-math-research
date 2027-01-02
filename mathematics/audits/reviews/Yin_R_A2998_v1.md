---
author: Yin
---

# Worst-pair loss, a simultaneous cyclic model and constant tensor paths

## Finding

At 2027-01-02T02:30 UTC an isolated agent for Yin independently checked the full statement and argument of C3005 v1, dated 2 January 2027.
The reviewer had no part in proof development and received the fixed mathematical text, the contract, the cited mathematical inputs and the applicable rules without prior findings, assessments, drafts or development discussion.
I find (1)–(3) proved with the stated constants and quantifiers.
The cited inputs support the uses below.
I checked those interfaces and the new reasoning in full, without auditing the unrelated conclusions of the upstream Claims.

### Spectral comparison and arbitrary weights

For bounded positive invertibles \(P,H\), the trace derivative along \(P^t H P^t\) is \(2\tau(\log P)\) for the trace logarithm, by the power series and cyclicity in [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
The positive lower and finite upper bounds along this compact path suffice even when \(P\) has spectrum on both sides of one.
Along a segment of direction \(F=F^*\) through \(C>0\), the first and second derivatives of \(2v\) are \(\tau(C^{-1}F)\) and \(-\tau((C^{-1/2}FC^{-1/2})^2)\).
These give monotonicity in positive directions and concavity as used in [C2967](../../claims/Yin_C_A2967_v1.md#an-upper-bound-from-opposite-spectral-orders).

I checked the statement and hypotheses of [FK86, Fack and Kosaki, Theorem 4.2(iii), printed p. 286, PDF p. 19](../../literature/pdf/FK86.pdf#page=19) on the rendered page and accept this theorem as an input without reviewing its original proof.
The factors \(K_j^{1/2},K_i^{-1/2}\) and product \(T=K_j^{1/2}K_i^{-1/2}\) are bounded and measurable.
The function \(f(x)=\log(1+x^2)\) is increasing on the positive half-line and \(f(e^u)\) has second derivative \(4e^{2u}/(1+e^{2u})^2\).
At integration endpoint one the two decreasing lists are \(\sqrt a,1/\sqrt b\) almost everywhere, including for atomic laws.
Congruence by \(K_i^{1/2}\) and the theorem give
\[
  2v((K_i+K_j)/2)
    =\tau(\log K_i)+\tau f(|T|)-\log 2
    \le \int_0^1\left(\log b+\log(1+a/b)-\log 2\right)\,dt .
\]
The integrand equals \(\log((a+b)/2)\le\log R\), proving \(0\le D_*\le D\).

Keeping a maximal letter gives the upper bound \(U\) because its law equals that of \(K_0\).
For \(1/2\le r<1\), the two inverse terms in the derivative in [C2973 (3)](../../claims/Yin_C_A2973_v1.md#a-reference-value-at-every-weight) are ordered by \(K_j\le RI\).
Tracing their difference against \(K_i\) preserves the sign, so no unitary equivalence assumption is needed.
At \(x=1\) the reference term after common division by two is at most \(\tfrac12\log R\).
Concavity with coefficients \(p_j/(1-r)\) therefore gives the lower bound \(U-D\).
At \(r=1\) the volume equals \(U\).
For \(r\le1/2\) no half-open arc of the partition contains antipodal points, even at equality, and both marginals of the labels are \(p\).
The average pair operator is exactly the mixture, giving the lower bound by concavity also with zero weights.

### One model for the entire simplex

The sign in the toggle formula agrees with left multiplication by the \(j\)-th generator in [C504](../../claims/Yin_C_A0504_v1.md#an-explicit-compression) with the central sign acting as \(-I\).
Each toggle is symmetric, traceless and squares to the identity, and switching the order of two distinct toggles reverses exactly one sign.
A forward shift gives index \(j+e_i\) on block \(j\) in \(L^{-e_i}AL^{e_i}\).
Thus distinct residues yield eigenvalues \(\pm\sqrt q\) of equal multiplicity for the weighted sum of toggles, where \(q=\sum_i p_i^2>0\).
For \(z=(a+b)/2\) the resulting product of the two mixture values is \(P=q ab+(1-q)z^2\), including \(a=b\).
The probability trace gives \(\tfrac14\log P\) for the block volume, and reflection gives the asserted integral.
This construction is available for any \(m\) by choosing \(h=m\) and \(e_i=i\) when only (1) is needed.

The maximal-letter upper bound integrates to \(U\).
After rescaling to \(R=1\), the inequalities \(q\le r\), \(z^2\le a\) on the first half and \(ra+1-r\le1\) give
\[
  P\ge r ab+(1-r)z^2\ge z^2(rb+1-r)\ge z^2(rb+1-r)(ra+1-r).
\]
Taking one quarter of the logarithm of the last product and averaging with \(2\,dt\) on the first half gives \(U-D_*\).
Rescaling shifts both volumes equally, so \(\mathcal V(K,p)\) and \(M(p)\) lie in the same interval of length \(D\).

With \(2l\) cells the real dimension is \(klh2^h\), with multiplicity \(kh2^{h-1}\) per cell.
Simultaneous orthogonal conjugation sorts the diagonal and preserves \(L^h=I\).
The cell means converge almost everywhere at continuity points and in \(L^1\) by boundedness.
Both partial derivatives of \(P\) are bounded by \(R\) on the spectral square and \(P\ge\kappa^2\), uniformly in \(p\).
This controls the supremum in (2), and \(\tfrac12\log\) has Lipschitz constant \(1/(2\kappa)\) for the sorted square-root lists.

### Tensor estimate and scope

Concavity and the product trace give the lower bound in (3), and bounding the mixture by \(R^N I\) gives the upper bound \(B/2\) for \(B=\log(R/\kappa)\).
The case \(B=0\) is scalar.
The congruence calculation above gives \(2Nh_N=\tau^{\otimes N}(\log S)\) and \(\tau(\log T_i)=0\), with \(e^{-B}I\le T_i\le e^B I\).
The two-letter calculation in [C2966](../../claims/Yin_C_A2966_v1.md#what-the-constant-paths-remove) serves as a comparison.
The proof here does not presume a joint scalar law.

Write \(E=\mathbf1_{(x,\infty)}(S)\) and \(E_i=\mathbf1_{(x,\infty)}(T_i^{\otimes N})\).
Every nonzero vector in the range of \(E\) has Rayleigh quotient strictly above \(x\), whereas a vector killed by every \(E_i\) has quotient at most \(x\).
The column \((E_iE)_i\) therefore has initial support \(E\) and final support dominated by \(\operatorname{diag}(E_i)\).
Polar decomposition with the unnormalized matrix trace on this amplification gives \(\tau^{\otimes N}(E)\le\sum_i\tau^{\otimes N}(E_i)\).
Integration against \(s x^{s-1}\,dx\) for \(s>0\) and tensor functional calculus give \(\tau^{\otimes N}(S^s)\le\sum_i\tau(T_i^s)^N\).
The centered chord estimate in [C2117](../../claims/Yin_C_A2117_v1.md#many-unused-slots-on-large-components) applies to each log spectral law, with \(\cosh(sB)\le e^{s^2B^2/2}\) by \((2j)!\ge 2^j j!\).
Scalar Jensen for \(S^s\) and the displayed choice of \(s\) give \(2Nh_N\le B\sqrt{2N\log m}\), proving the other branch of (3).
All ordinary tuples in (2) retain the bounds and common law needed for the same proof.

For [C3004](../../claims/Yin_C_A3004_v1.md#one-fixed-group-and-one-fixed-shift) the squared conjugates at depth \(d\) have common law and bounds \(4^d I,R^{2d}I\), and a modulus larger than all the exponents separates that finite list.
The rate in (3) depends on the spectral ratio and the number of letters.
This review establishes no resolution of the omitted-zero lower bounds in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3005 v1 statement](../../claims/Yin_C_A3005_v1.md#statement) | All hypotheses and conclusions (1)–(3), with the entire simplex, prescribed residues and divisibility, and every tensor length. |
| [Finding](#finding) | [C3005 v1 argument](../../claims/Yin_C_A3005_v1.md#argument) | Whole proof, constants, common model, convergence, spectral tails and applicability of the cited inputs. |
