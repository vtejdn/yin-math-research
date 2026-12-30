---
author: Yin
---

# Successive Gram identities without sign characters

I obtained this criterion on 30 December 2026 UTC for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) imposed a character taking value \(-1\) on every label of a matrix \(T\).
In the integral case the trace at the identity suffices for the relevant symmetry between \(I-T\) and \(I+T\).
In particular the new test makes sense on supports generating groups with no index two subgroup.
I also allow a persistent kernel if the leading logarithmic integral of the fixed Gram matrix is negative up to the complementary dimension.

## Statement

### A single square

Take a discrete group \(G\), use left convolution and write \(\mathrm t\) for the group trace **summed** on matrix diagonals.
Use \(\mathcal P\) for the logarithmic integral on positive singular values omitting the kernel.
Let \(T\in M_k(\mathbb Z G)\), \(k\ge1\), satisfy
\[
                         C=I-T^2\ge0 .
\]
In particular \(T^2\) is selfadjoint.
Denote by \(\mu_-,\mu_+\) the singular measures of \(I-T,I+T\), respectively, counting zero.
Then
\[
             \boxed{\quad \mu_- - \mu_+
                  =(\mathrm t T)(\delta_0-\delta_2).\quad}            \tag{1}
\]
On the orthogonal complement of \(\ker C\) their singular measures agree, and on \(\ker C\) neither has singular values in \((0,2)\).
In particular \(\mathrm t T=0\) or injectivity of \(C\) gives equality of the entire measures.
Only the sum of the diagonal identity coefficients enters \(\mathrm t T\).

### An ungraded construction test

Fix a finitely generated torsion-free group \(J\), a boundedly invertible positive \(D\in M_k(\mathbb Z J)\), and a number \(0\le m_*<k\) such that
\[
           F_{k-m_*}(D):=\int_0^{k-m_*}\log\mu_D(s)\,ds=-b<0,          \tag{2}
\]
where \(\mu_D(s)\) here is the **decreasing singular function** with trace parameter in \((0,k)\).
For \(m_*=0\) one may for instance use the doubled Gram of C2074.
Fix a finite coefficient bound \(K\).

In a torsion-free group \(G\) ask for \(T_0,\ldots,T_n\in M_k(\mathbb ZG)\) with total absolute coefficient sum at most \(K\) per matrix.
Use a possibly different embedding \(J\to G\) for each copy \(D_j\) of \(D\).
Set \(A_j=I-T_j\) and require only
\[
       I-T_j^2=A_{j+1}^* D_j A_{j+1},\qquad
                   \mathrm t T_j\le m_*\qquad (0\le j<n).             \tag{3}
\]
No terminal condition and no sign character are required.

If there are such strings of arbitrarily large length with the data fixed, there is an infinite one.
In **every** infinite string, at every index \(j\),
\[
 \boxed{\quad
       \mathcal P_G(A_j)=-\infty,\qquad
       \mathrm t\,\mathbf1_{(0,e^{-v}]}(|A_j|)\asymp 1/v
                                      \quad(v\ \text{large}).\quad}  \tag{4}
\]
The constants are uniform in the strings and levels for the fixed data.
The kernels of \(A_j\) increase and stabilize at dimension \(m\le m_*\) with \(m\) an integer.
For \(m_*<1\) every \(A_j\) is injective.
Thus a positive answer to this construction test would refute both torsion-free bounds on a single finitely generated group.

At \(m_*=0\) one may instead omit the trace inequalities in (3) and require \(A_n\) injective.
They then hold with equality and
\[
                        \mathcal P(A_0)=\mathcal P(A_n)-nb/2.         \tag{5}
\]
In particular this covers the terminal value \(T_n=0\).

All assertions remain true for \(qT_j\) integral with \(\|qT_j\|_{\ell^1}\le K\) for a fixed positive integer \(q\), **provided** for some fixed positive integer \(d\) one imposes
\[
                    \mathrm t T_j^{2l+1}\in d^{-1}\mathbb Z
                          \quad(l\ge0,\ 0\le j<n).                   \tag{6}
\]
Use the corresponding hypothesis for a single \(T\) in (1).
The limiting dimension then lies in \(d^{-1}\mathbb Z\), with automatic injectivity for \(m_*<1/d\).
Use \(q A_j\) for the integral counterexample.
In the integral case (6) holds with \(d=1\) without any extra condition.
Bounded denominators of the entries alone do not generally give (6), as \(T=I/2\) illustrates.

No strings of unbounded length are constructed here.

## Argument

### Odd traces and the two laws

Write \(T=S+N\) with \(S=(T+T^*)/2\) selfadjoint and \(N=(T-T^*)/2\) skew-adjoint.
The equality \(T^2=(T^*)^2\) gives \(SN=-NS\).
Hence \(N^*N=-N^2\) commutes with both.
The support \(P\) of \(|N|\) and its complement reduce \(T\).

On \(P\) conjugation by the polar unitary of \(N\) fixes \(N\) and negates \(S\).
Indeed the polar unitary is the strong limit there of \(N(|N|+\epsilon I)^{-1}\) as \(\epsilon\downarrow0\).
Thus \(T\) goes to \(-T^*\).
This gives the same two singular laws there, since adjoints have the same singular law with the same trace on the corner.
It works also after restriction to the kernel or the support of \(C\), which commutes with the polar unitary since it commutes with \(T,T^*\).
Moreover every odd trace on \(P\) is purely imaginary.
It is also real, since \(T\) commutes with ordinary coordinate conjugation, and so do \(N\) and its support projection.
Hence these traces vanish.

On \(I-P\) the matrix \(T\) is a selfadjoint contraction since \(T^2\le I\).
Let \(\sigma\) be its real spectral measure there.
The odd traces are now
\[
             \mathrm t T^{2l+1}=\int_{[-1,1]} x^{2l+1}\,d\sigma(x)
                        \longrightarrow \sigma\{1\}-\sigma\{-1\}.
\]
Each is an integer in the integral case by multiplying group-ring matrices and taking the summed identity coefficient.
More generally (6) suffices to make the sequence eventually constant.
For some \(l_0\) the signed measure on \([0,1]\) obtained by sending \(x^{2l_0+1}\,d\sigma(x)\) on \((-1,1)\) through \(x\mapsto x^2\) therefore has every polynomial moment zero, including the constant one.
It is zero by polynomial density.
On intervals bounded away from zero one can divide by the positive weight on the positive branch.
This gives symmetry of \(\sigma\) on \((-1,1)\), including its possible atom at zero.
It follows at \(l=0\) that the displayed limit is already \(\mathrm t T\).
The endpoints now give exactly (1).

Finally \(C\) reduces both sign choices in the sense that its spectral projections commute with them and their adjoints.
On \(\ker C\) each choice divided by two is an idempotent.
A bounded idempotent \(E\) satisfies \(\|Ev\|\ge\|v\|\) for \(v\perp\ker E\) because \(Ev-v\in\ker E\).
This gives the asserted gap on that kernel.

### The eventual kernel

Write \(C_j=I-T_j^2\), \(A'_j=I+T_j\) and \(m_j=\mathrm t\mathbf1_{\{0\}}(|A_j|)\).
Uniform bounds \(0<a I\le D_j\le d_1 I\) hold by subgroup inclusion.
Then
\[
       \ker A_j\subseteq\ker C_j=\ker A_{j+1},\qquad
       m_{j+1}=2m_j-\mathrm t T_j .                                  \tag{7}
\]
Indeed \(\ker C_j\) is the direct sum of the \(+1\) and \(-1\) eigenspaces of \(T_j\) by the complementary idempotents on that kernel.
Their dimensions add, since the map adding the two components is a bounded isomorphism with bounded inverse.
Use (1) at zero to obtain (7).

On an infinite string \(m_j\) increases weakly to a limit \(m\).
Thus the numbers \(2m_j-m_{j+1}\) in the fixed discrete set of (6) converge to \(m\le m_*\) and are eventually equal to it.
Now \(m_{j+1}-m=2(m_j-m)\) there forces equality of the dimensions with \(m\) throughout that tail.
Nesting and faithfulness give the same kernel at all these levels.
It equals \(\ker C_j\) and hence reduces both \(A_j\) and \(A'_j\) there.

### Negative drift on the complement

On this tail let \(Q\) be the projection onto the orthogonal complement of the common kernel.
All restrictions below use the original trace.
On \(Q\) both signs are injective, have equal singular laws and multiply to \(C_j\).
By (3),
\[
        2\mathcal P(A_j)=\mathcal P(C_j)
            = 2\mathcal P(A_{j+1})+\mathrm t_Q\log(Q D_j Q|_Q).
                                                                         \tag{8}
\]
Here \(A_j\) is zero on \(I-Q\).
To use [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) on the corner, extend its injective factors by the identity on \(I-Q\).
This gives logarithmic multiplicativity also with value \(-\infty\).

The trace of the corner logarithm is at most \(F_{k-m}(D)\).
Indeed the spectral space of \(QD_jQ|_Q\) strictly above any threshold has zero intersection with the low space of \(D_j\) up to that threshold by their quadratic forms.
Its trace is thus bounded by the high trace of \(D_j\) and by \(k-m\).
Comparison of decreasing rearrangements on \((0,k-m)\) gives the bound, since \(D_j\) has the law of \(D\) and the logarithm is increasing there on the common positive spectral interval.
Because \(k-m\ge k-m_*\), the average of the decreasing logarithm on this longer interval is at most its average in (2).
In particular the bound is at most \(-b\).
All \(\mathcal P(A_j)\) are uniformly bounded above by \(k\log(1+K/q)\), using \(q=1\) in the integral case.
Iterating (8) proves their divergence to \(-\infty\) in the sense that **each** is \(-\infty\) on this tail.

The conclusion passes backwards.
If \(\mathcal P(A_{j+1})=-\infty\), the comparison
\[
           a A_{j+1}^*A_{j+1}\le C_j\le d_1 A_{j+1}^*A_{j+1}
\]
and equality of kernels give \(\mathcal P(C_j)=-\infty\) by the same spectral comparison.
On the support of \(C_j\) the two commuting factors are injective with equal singular laws.
Their logarithms there are both \(-\infty\) by multiplicativity.
Consequently \(\mathcal P(A_j)=-\infty\) too.

For the finite case with injective \(A_n\), all the kernels in (7) vanish by backward induction.
Hence all indicated traces of \(T_j\) vanish by (7), and (8) with \(Q=I\) proves (5).

### Limits and positive spectral tails

For the limit of finite strings use the diagonal extraction of C2074.
Fix names for at most \(K\) labels per level, padding with zero coefficients, and for the images of a generating list of \(J\) at each step.
There are finitely many coefficient arrays at each level.
Pass to a subsequence stabilizing these arrays and every word equality on the countable set of names, using longer and longer strings.
In the resulting group defined by eventual equality a trivial positive power has trivial base since each group was torsion-free.
Each copy of \(J\) preserves all relations and nonrelations, and the equations pass by finite coefficient calculations.
The trace inequalities and (6) at every fixed power pass by the same calculation.
This gives an infinite string and equally applies to sequences of infinite strings begun at arbitrary levels.

For clarity set \(L=1+K/q\), decrease \(a\) to at most one and increase \(d_1\) to at least one.
With \(F_j(v)=\mathrm t\mathbf1_{(0,e^{-v}]}(|A_j|)\), we obtain for \(v\) large
\[
  \tfrac12 F_{j+1}((v+\log d_1)/2)\le F_j(v)
      \le \tfrac12 F_{j+1}((v+\log(a/L))/2).                          \tag{9}
\]
To see this use the argument of C2074 (2) on the support of \(C_j\), writing \(s=e^{-v}<1\).
The two small spaces through \(s\) for the absolute values of \(A_j,A'_j\) in this corner have zero intersection, since \(A_j+A'_j=2I\).
Both lie in the spectral space of \(C_j\) through \(Ls\), by the two product orders and commutation of their absolute values with \(C_j\).
Conversely split the space of \(C_j\) through \(s\) in the corner according as \(|A_j|\ge1\) or \(|A_j|<1\).
On the first piece \(A_j\) is bounded below by one and \(A'_j\) has norm at most \(s\) on its image.
On the second piece interchange the two factors, using \(\|A'_j v_0\|\ge2\|v_0\|-\|A_j v_0\|\) for vectors \(v_0\) there.
The dimensions are preserved on taking these images, and each is bounded by the corresponding small singular dimension by intersection with the high space.
The two sign choices have the same laws on the corner, and their discarded parts contribute no mass to \((0,s]\).
The comparison of \(C_j\) with the next Gram after removing the common kernel gives (9).
In particular its lower bound holds for every \(v>0\), and the upper bound holds whenever its argument on the right is positive.

At each fixed \(u>0\), the infimum of \(F_j(u)\) over all these infinite strings and levels is positive if there is any string.
Otherwise use the same diagonal extraction on the tails of a sequence with \(F_j(u)\to0\).
The singular measures at the first level converge weakly by moments of the Gram matrix and the uniform norm bound.
The limiting measure vanishes on the open interval \((0,e^{-u})\), impossible for the divergence just proved.
Now iterate the lower estimate of (9) for \(\lceil\log_2 v\rceil\) steps, using the fixed depth \(1+\log d_1\) at the end.
Iterate the upper one for \(\lfloor\log_2(v/(1+\log(L/a)))\rfloor\) steps and use the bound \(k\).
This gives (4).
Clearing the denominator adds only a finite multiple of the rank to the logarithm.
Right cosets preserve the regular singular law on the subgroup generated by the finite support, proving the assertion on one finitely generated group.

For comparison I checked the local work on signed Gram matrices, odd moments and endpoint tests, the literature overviews and the public ACME discovery check in [C2516](Yin_C_A2516_v1.md#argument).
Searches on 30 December 2026 UTC for selfadjoint squares, integral odd moments and spectral symmetry turned up work on integral moment measures.
Here the possibly unbounded range of negative values of \(T^2\) across different inputs is handled by the skew part at each input.
The moment calculation and its application to (7) are given above.

## Current assessment

[Selected decision](#decision-reviewed-odd-traces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The singular measures (1), the construction test (2)–(4), the finite case (5) and the precise discrete-trace extension (6). |
| argument | [Argument](#argument) | Polar symmetry, discrete odd traces, the eventual kernel, logarithmic drift after compression, diagonal extraction and the uniform positive tails. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The original signed condition, fixed negative example and limit and spectral comparisons, here made on the complement of the kernel. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the bounded injective products extended from corners and preservation of singular laws in subgroups. |

### Decision reviewed-odd-traces

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:49 |
| status | proved |
| reason | Discrete odd traces give equality of the singular measures on the complement of the kernel of the square difference. The limiting kernel and the leading logarithm bound are compatible in the same corner. I accept the conditional construction criterion and both uniform spectral estimates, with no assertion of the required unbounded lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The singular measures (1), the construction test (2)–(4), the finite case (5) and the precise discrete-trace extension (6). |
| argument | [Argument](#argument) | Polar symmetry, discrete odd traces, the eventual kernel, logarithmic drift after compression, diagonal extraction and the uniform positive tails. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The original signed condition, fixed negative example and limit and spectral comparisons, here made on the complement of the kernel. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the bounded injective products extended from corners and preservation of singular laws in subgroups. |
| review | [R2507](../audits/reviews/Yin_R_A2507_v1.md#finding) | Independent review of the two laws, coefficient hypotheses, kernels, corner products, compactness, spectral tails and implications for A0006. |
