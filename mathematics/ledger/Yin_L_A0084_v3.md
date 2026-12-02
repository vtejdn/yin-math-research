---
author: Yin
---

# Generator commutation and the unchanged common-kernel obstruction

Comparison date: 2026-12-02.

This continues the conditional recovery in [C193 v10](../claims/Yin_C_A0193_v10.md#decision-reviewed-one-sided-invariant-kernel) at its actual mixed-label and simultaneous-basis scope.
The two module invariance assumptions are equivalent to commutation of the common-kernel projection with the original generators \(h,g\), and also to centrality in \(\mathcal N(K)\).
With the character and finite-conjugacy hypothesis of that claim, all these conditions are equivalent to the vanishing of the common kernel.
Thus the generator formulation does not weaken the remaining recovery hypothesis.
The original tensor supplies the kernel and its endpoint relations, but no argument here makes the exact residuals below vanish.
This is a comparison of the existing sufficient condition and its unresolved implication from the original witness.
No new original-group case or weaker recovery hypothesis is obtained.

## Actual input and the equivalent conditions

Keep the original [A0003 contract](../tasks/Yin_T_A0003_v3.md#contract), the original finite-rank solution with arbitrary finite rank on \(h\), rank at most two on \(g\), and rank at most one on \(k\).
Retain the two-sided binomial-unit assumptions for each occupied external label.
Work in the complementary-plane case of [C193 v2](../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions), and fix one actual simultaneous basis of that original witness.
Write
\[
 B=\mathbb C(h),\qquad L=\langle h,g\rangle,\qquad
 K=\langle h,g,k\rangle,\qquad U=U_K.
\]
The corresponding fractions are
\[
 F_1=(a_0+ga_1)^{-1}(b_0+gb_1)\in D_L\setminus B,
 \qquad F_2\in D_L\setminus B,
\]
\[
 F_3=(d_0+kd_1)^{-1}(n_0+kn_1)\notin B,
 \qquad a_j,b_j,d_j,n_j\in B.
\]
Their actual denominator and numerator columns are independent as in the retained basis construction.
Define the affiliated column and its common right kernel by
\[
 P=\begin{pmatrix}F_1-F_3\\F_2-F_3\end{pmatrix},
 \qquad Q=\ker_U P=qU,\qquad q\in\mathcal N(K)
 \text{ an orthogonal projection}.                     \tag{1}
\]
No nonzero-kernel assumption is needed for the following equivalence:
\[
\begin{array}{ll}
\mathrm{(a)}&BQ\subseteq Q\text{ and }F_3Q\subseteq Q,\\
\mathrm{(b)}&qh=hq\text{ and }qg=gq,\\
\mathrm{(c)}&q\in Z(\mathcal N(K)),\\
\mathrm{(d)}&[P,h]q=0\text{ and }[P,g]q=0.
\end{array}                                                    \tag{2}
\]
Here \([P,x]=Px-(xI_2)P\), and every product in (1)--(2) is in the associative ring of affiliated operators or the indicated matrix module over it.
The equivalence itself needs no character or FC assumption.
Its use to recover the original element retains the hypotheses stated below.

## Proof with the actual affiliated inverses

First recall the [finite-trace module lemma](../claims/Yin_C_A0193_v10.md#a-finite-trace-module-lemma-preserves-the-required-inverses).
If an actual unit \(A\in U^\times\) satisfies \(AqU\subseteq qU\), then \(AqU=qU\) and \(A^{-1}qU=qU\).
Indeed the left support \(p\) of \(Aq\) satisfies \(p\le q\), while its right support is \(q\); polar decomposition and faithful finite trace give \(p=q\).
Consequently the subring of operators preserving \(qU\) is closed under the inverses of those elements which are actual units of \(U\).
This lemma does not say that an arbitrary such unit commutes with \(q\).
For a unitary \(x\), however, the left support of \(xq\) is \(xqx^*\); hence \(xqU\subseteq qU\) is equivalent to \(xqx^*=q\), or \(xq=qx\).

Suppose (a).
The identities \(F_1q=F_2q=F_3q\) show that \(F_1,F_2,F_3\) all preserve \(Q\).
The actual [label inverses](../claims/Yin_C_A0193_v3.md#proof-of-the-rational-inverse) give
\[
 g=(b_0-a_0F_1)(a_1F_1-b_1)^{-1},\qquad
 k=(n_0-d_0F_3)(d_1F_3-n_1)^{-1}.                  \tag{3}
\]
Both denominators in (3) are actual units; their unit status follows from the indicated nontrivial binomial fractions, without assuming that \(D_L\) or \(D_K\) is a division ring.
Every factor before inversion preserves \(Q\), and the module lemma supplies preservation by the inverses in their displayed order.
Thus \(gQ\subseteq Q\) and \(kQ\subseteq Q\), while \(hQ\subseteq Q\) follows from \(h\in B\).
The three operators are actual unitaries, so each commutes with \(q\).
They generate \(K\), proving (c), and therefore (b).

Conversely suppose (b).
The bounded projection \(q\) then commutes with \(\mathcal N(L)\): its bounded commutant is weakly closed and contains both generating unitaries and their adjoints.
This also gives commutation with every \(X\in U_L\), interpreted in \(U_K\).
To see the unbounded step explicitly, put
\[
 b=(1+X^*X)^{-1/2}\in\mathcal N(L),\qquad
 a=Xb\in\mathcal N(L),\qquad X=ab^{-1}.
\]
The positive \(b\) is injective and is therefore a unit in the finite affiliated ring.
Since \(qb=bq\), multiplication by its actual inverse on the appropriate sides gives \(qb^{-1}=b^{-1}q\).
Commutation with \(a\) then gives \(qX=Xq\).
This uses bounded transforms and ring products, without asserting a common pointwise domain for arbitrary unbounded compositions.

In particular \(q\) commutes with \(B\) and \(F_1\), so \(BQ\subseteq Q\) and \(F_1Q\subseteq Q\).
For \(v\in Q\), the actual kernel equation gives \(F_3v=F_1v\in Q\).
This proves (a).
Condition (c) plainly implies (b), so the first three conditions are equivalent.

For (d), use \(Pq=0\) to get
\[
                         [P,x]q=Pxq.              \tag{4}
\]
The right side vanishes precisely when \(xqU\subseteq\ker_U P=qU\).
For each unitary \(x=h,g\), the module lemma makes this equivalent to \(xq=qx\).
This proves (b) if and only if (d).

## The character makes these conditions equivalent to a zero kernel

Now keep the actual additional hypotheses of C193 v10:
\[
 \chi:K\longrightarrow C_2,\qquad
 \chi(h)=\chi(g)=0,\qquad\chi(k)=1,
 \qquad \chi\big|_{\operatorname{FC}(K)}=0.          \tag{5}
\]
Under (5), any of (2) is equivalent to
\[
                              q=0.                 \tag{6}
\]
The reverse implication is immediate.
For the forward implication, (2) makes \(q\) central.
Its square-summable Fourier coefficients vanish on infinite conjugacy classes, and (5) therefore fixes \(q\) under the character automorphism \(\alpha_\chi\).

The actual unit
\[
 V=d_1F_1-n_1\in D_L^\times,\qquad
 T=(n_0-d_0F_1)V^{-1}\in D_L                         \tag{7}
\]
has exactly the unit proof given in [C193 v10](../claims/Yin_C_A0193_v10.md#the-common-third-fraction-yields-the-contradiction).
For clarity, if \(d_1\ne0\), factor \(V=d_1(F_1-d_1^{-1}n_1)\); writing \(F_1=s^{-1}t\), the nonzero binomial \(t-sd_1^{-1}n_1\) is a unit by the retained assumption.
If \(d_1=0\), the third fraction's coefficient independence gives \(n_1\ne0\), so \(V=-n_1\) is a unit.
Subgroup reflection of invertibility puts \(V^{-1}\) in \(D_L\).
The third fraction and \(F_3q=F_1q\) give
\[
 kVq=(n_0-d_0F_1)q,
 \qquad kq=Tq,                                     \tag{8}
\]
where the second equality uses centrality to commute \(q\) with \(V^{-1}\).
The automorphism fixes \(T\), fixes \(q\), and sends \(k\) to \(-k\).
Applying it to (8) gives \(-kq=Tq\), hence \(2kq=0\), and thus \(q=0\).
This argument never used the assumption \(u\notin D_G\).

For an original witness in the retained rank class, [C193 v9](../claims/Yin_C_A0193_v9.md#a-nonmember-forces-a-common-kernel-not-just-two-separate-kernels) gives \(u\notin D_G\Rightarrow q\ne0\).
Consequently any of (2), under (5), implies \(u\in D_G\).
There is no claim that \(u\in D_G\) implies (2) for every original witness or every simultaneous basis.
The generator formulation is equivalent to the old sufficient condition, not a weaker sufficient condition and not an equivalence with complete deletion.

## Exact residuals after cyclic-field invariance

Even the first condition \(qh=hq\) is not known to follow from the original witness.
If it is assumed, then all coefficients in \(B\) commute with \(q\), and the remaining extra condition can be written in any of the following equivalent ways:
\[
 qg=gq,
 \qquad F_1Q\subseteq Q,
 \qquad F_3Q\subseteq Q,
 \qquad (1-q)F_1q=0,
 \qquad [P,F_1]q=0.                                \tag{9}
\]
The middle equivalence uses \(F_1q=F_3q\), while the last uses \(Pq=0\) and \(\ker_U P=qU\).
The equivalence with \(qg=gq\) uses the already proved module argument; invariance of a general affiliated unit alone would not justify it.

One can also retain an exact full commutator identity.
Put \(s=a_0+ga_1\), \(t=b_0+gb_1\), and \(D=a_1F_1-b_1\in U^\times\).
Since \(sF_1=t\) and the coefficients commute with \(q\),
\[
 s[F_1,q]=[t,q]-[s,q]F_1
          =[g,q](b_1-a_1F_1)=-[g,q]D.
\]
Thus
\[
 [F_1,q]=-s^{-1}[g,q]D,
 \qquad [g,q]=-s[F_1,q]D^{-1}.                     \tag{10}
\]
These are identities in \(U_K\), with the original inverse order.
They transfer an established vanishing but do not prove one.
In particular replacing the generator commutator by the fraction commutator leaves the same obstruction.

## Assembly from the original tensor and the first missing step

The [actual balanced tensor](../claims/Yin_C_A0193_v2.md#original-input-and-the-balanced-tensor) is
\[
 u\otimes_B1-1\otimes_Bu
   =\sum_{i=1}^{3}
       (l_i g_i\otimes_B r_i-l_i\otimes_B g_i r_i),
 \qquad(g_1,g_2,g_3)=(g,g,k).                       \tag{11}
\]
Under the provisional nonmembership \(u\notin D_G\), the accepted argument gives the complementary planes and their actual simultaneous fractions.
It also gives the original endpoint row and coordinates
\[
 wP=0,\qquad wc=1,\qquad we=u,
 \qquad w=(w_1,w_2),\quad c,e\in D_G^2.            \tag{12}
\]
The accepted common-kernel argument then gives \(q\ne0\).
If one could derive the two residual vanishings in (d) from the original data, (2), (5) and (6) would contradict \(q\ne0\) and prove recovery in this rank class.
The first missing implication is precisely
\[
 \text{the original data (11)--(12) and the retained hypotheses}
 \quad\Longrightarrow\quad
 [P,h]q=[P,g]q=0.                                  \tag{13}
\]
No original hypothesis has been identified here that supplies either vanishing.

Multiplying a residual on the left by the existing endpoint row adds no constraint:
\[
              w[P,x]q=wPxq-w(xI_2)Pq=0
                 \qquad(x=h,g).                   \tag{14}
\]
This uses only (12) and \(Pq=0\); it says the residual lies in the kernel of that row, not that the residual is zero.
The identity coordinate \(wc=1\) makes the row split surjective and does not give a left inverse for it.
Thus it cannot be cancelled from (14).
Likewise \(Pq=0\) is a right-module equation and supplies \(Pqa=0\) for \(a\in U\), rather than the needed left-translation equation \(Pxq=0\).

The full two-sided tensor has also been retained in the [actual block comparison](../ledger/Yin_L_A0084_v1.md#the-actual-coordinates-of-the-identity-and-the-detected-element), including its coefficient identity \(\mathscr Z=X\Omega Y\) and original label equations.
Its coefficient rank identities do not supply a left-invariance statement for the affiliated kernel (1).
Even after assuming \(qh=hq\), compressing the actual label equations leaves the [explicit external-label residuals](../ledger/Yin_L_A0084_v2.md#compressing-the-real-label-equations-leaves-group-commutators), whose blocks contain \([g,q]\) and \([k,q]\).
Using those compressed equations as unchanged original equations would assume the vanishings being sought.
The cross-side fractional comparison also retains the non-\(B\) transport units and the distinction between unstarred and adjoint-side kernels in that same fixed account.
No cancellation or right-module argument here removes those restrictions.

## Consequence for further work

This calculation supplies a precise generator formulation and identifies its full strength at the actual character scope.
It supplies no weaker recovery condition and no new original-group case.
Further rewriting of (2), (9), or the existing coefficient-rank identities would leave (13) unchanged.
This branch should be deferred unless a new argument controls those actual left-translation residuals, supplies a genuinely weaker sufficient input, or uses additional original tensor information not already present in the retained comparisons.
Such a future input must be checked on the actual simultaneous fractions and original witnesses; independently chosen fractions or a formal matrix model would not establish (13).

## Inspection boundary

This comparison uses the accepted [C193 v9](../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels) and [C193 v10](../claims/Yin_C_A0193_v10.md#decision-reviewed-one-sided-invariant-kernel) interfaces at their stated scopes.
The [independent inspection](../audits/reviews/Yin_R_A0292_v1.md#equivalent-conditions-and-the-unchanged-residual-obligation) covers the complete comparison, actual affiliated interfaces and the unchanged residual obligation.
It certifies no weaker recovery condition or complete deletion theorem.
