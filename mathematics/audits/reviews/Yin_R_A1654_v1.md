---
author: Yin
---

# Independent review of the interval formula for a free Schur complement

## Finding

At 2026-12-24T14:59 UTC I independently checked the full statement and argument of [C1694 v1 through its initial decision](../../claims/Yin_C_A1694_v1.md#decision-initial) for Yin.
I had no role in the proof's development.
In an isolated context I read the fixed proposal and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The proof passes, including exact recovery for fixed \(a,c\).

### Corners and parameters

The spectral integrand \(\lambda/(\lambda+x)\) has strictly negative derivative for \(\lambda>0\), a set of positive mass.
Its endpoint limits give the stated inverse domain, and \(\psi_H'(0)=\tau H>0\) justifies the local inverse used in (1).
The substitution \(v=-1/x\) gives the displayed sign and normalization.

The spectral cuts converge up to the support as \(\sigma\downarrow0\), and uniformly bounded trace square norm approximants preserve the alternating trace identities by telescoping.
For C1342 (6) I checked the reduced word estimate using C1330's orthogonality at the junction.
In C1342's notation \(Q_jP_jQ_j=p_j Q_j\) on the complement of the space of words beginning in factor \(j\).
By idempotence \(Q_jP_j E_jP_jQ_j=p_j(1-p_j)Q_j\), which gives the required off-diagonal norm bound.
For a unit vector \(\xi\), orthogonality of the initial spaces gives \(b=\sum_j p_j\|E_j\xi\|^2\le1\) and \(\sum_j(1-p_j)\|E_j\xi\|^2\le1-b\).
The Euclidean triangle inequality therefore gives the lower bound \(\sqrt{m-b}-\sqrt{1-b}\ge\sqrt m-1\) for \(m\ge1\).
Here \(m=1+\tau Q-a>1\), and compression by \(E\) kills \(I-E\), giving (4).
For \(a+c<p\) one can choose \(\tau Q>a+c\) and repeat with \(P\).

In C1687 the completed square uses only invertibility of the leading block \(A=EHE\) and positivity of \(A\).
The minimizing first coordinate is \(-A^{-1}EHFv\) for \(v\in F\mathcal H\) in a faithful representation.
Thus even for singular \(PHP\) the minimum is nonnegative, and a lower bound \(\delta P\) gives a minimum at least \(\delta\|v\|^2\).
The same triangular elimination makes the last pivot \(B+zF\) after adding \(zF\), proving the asserted inverse formula.
For \(a=0\) faithfulness gives \(E=0\) and the last block alone suffices.

### Resolvent and rank

For \(0<t<\alpha\) we have \(0<u<p\) and \(0<t<1\).
Both \((H+xI)^{-1}\) and \(E/y+F/(z+y)\) have trace \(l=(1-u)/x=u/y\).
The strict variance bound for \(R\) follows from \(\tau(H(H+xI)^{-2})>0\).
The other positive operator is at most \(I/y\), including on \(I-P\).
Centering each successive middle square in the squared norm leaves a reduced word of trace zero and a scalar multiple of the shorter squared norm.
Consequently \(\|(RD)^j\|_2=(\|R\|_2\|D\|_2)^j\) with ratio strictly below one.

Expanding the right side of (5) gives \(l(H+xI)(I+D)-(I+D)+P\).
Using \(l(x+y)=1\) and \(l(zF+yI)(I+D)=P\) gives the left side with the required order of factors.
Since \(PV=V\), left multiplication of \((PHP+zF)V=P\) by the bounded corner inverse identifies \(V\) in \(L^2(M,\tau)\), including its vanishing right column on \(I-P\).
No operator norm convergence of the series is needed.
Trace against \(F\) is continuous on \(L^2\), and splitting \(F(I+D)\) leaves only centered alternating words in every term containing \(R\).
Thus \(\tau(FV)=c/(z+y)\), giving (6) with the normalized trace.

In particular \(B\ne0\) and its normalized support has trace at least \(\alpha\).
For \(\alpha<1\) we have \(p<a+c\le1\), hence \(x,y,z\to0\) at the upper endpoint and the support trace equals \(\alpha\).
For \(\alpha=1\) the lower bound suffices even at \(a+c=p=1\).
Then \(x_B(t)=z\) throughout the stated open interval in either case, and \((1-t)/(tz)=1/y=(1-u)/(ux)\).
As a normalization check \(H=sI\), \(s>0\), gives \(B=sF\) and both transforms equal \(1/s\).
The observed law gives \(\alpha\), so fixed \(a,c\) identify a nonempty interval of inverse values even when \(p\) is unknown.
Strict monotonicity and the identity theorem determine \(d_H\) on the positive half-line.
The convergent expansion for \(x>\|H\|\) recovers all positive moments, and unit mass and polynomial density on a common compact interval settle uniqueness.

### Sources and limits

The cited comparisons match the recorded statements.
[NS06, Theorem 14.10](../literature/NS06/Yin_U004.md) concerns normalized cumulants for free compression, as occurs when \(E=0\).
[BBL21, arXiv v2, (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) concerns an interior conditional resolvent and supplies no discarded-block limit here.
Neither comparison is a proof input.
I found no missing source dependency and did not re-audit the external proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1694_v1.md#statement) | All assumptions, (1)–(3), both bounded inverse assertions and recovery at fixed block traces. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1694_v1.md#argument) | Entire proof including (4)–(6), the discarded subspace, normalized trace, all support endpoints and analytic uniqueness. |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Free projection lower bound (6) for the spectral cut paired with the complement of the chosen corner. |
| [Finding](#finding) | [C1330](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) | Reduced word orthogonality and factorization of inner products used in the projection estimate. |
| [Finding](#finding) | [C1687](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Completing the square and triangular elimination with positive invertible leading block, including a singular full compression. |
