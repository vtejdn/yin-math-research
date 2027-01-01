---
author: Yin
---

# Reversing short row ratios and comparing the conditional quantiles of the original matrix

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#next-discriminating-step-and-decision-conditions) on 1 January 2027 UTC, agent-S developed the conditional median estimate and the generator test using a tracial state.
I checked the arguments, found sharp examples for the two multiplicative constants of the scalar estimate and expressed the obstruction directly by the spectral projections of the original matrix.
All comparisons use the original group.

## Statement

### Scalar conjugations

Use a discrete group \(G\) with regular trace \(\tau\), left convolution and \(\mathrm t=\operatorname{Tr}\otimes\tau\) on matrices.
For an affiliated matrix \(U\) write
\[
             J_T(U)=\mathrm t\min(\log^+|U|,T),\qquad J=J_\infty ,
\]
using zero at the kernel and \(0\le T\le\infty\).

Let \(y\) be any scalar affiliated unit in the group von Neumann algebra, with trace \(\tau\).
Put \(h=|y^*|\) and take a conditional median \(d>0\) of \(h\) over the center \(\mathcal Z\).
Thus \(d\) is a central affiliated unit and
\[
  E_{\mathcal Z}\mathbf1_{\{h>d\}}\le 1/2,\qquad
  E_{\mathcal Z}\mathbf1_{\{h<d\}}\le 1/2.
\]
Use the [trace-preserving expectation](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection).

For every \(T\in[0,\infty]\) set \(W_T=\tau\min(|\log(h/d)|,T)\).
Then
\[
       W_T/4-1/2
       \ \le\ \sup_{s\in G} J_T(y^{-1}s y)
       \ \le\ W_T .
 \tag{1}
\]
The supremum is over the actual group and can use a different element at each cutoff.
No rank, conjugation gap or torsion hypothesis is needed.
In comparison with the two commuting copies in [C1190 (5)](Yin_C_A1190_v1.md#statement), this test keeps the original group and measures variation about the conditional median.
The multiplicative constants \(1/4\) and \(1\) are optimal for arbitrary conditional medians, allowing a bounded additive error, even over one torsion-free group with \(J(y^{-1})=0\).
For a fixed \(G\) with all nonidentity conjugacy classes infinite, \(J(y)=\infty\) and \(J(y^{-1})<\infty\), the supremum divided by \(J_T(y)\) tends to one as \(T\to\infty\).

### A test on the original matrix

Use either [minimality condition of C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) for torsion-free groups and the integral rank assumption of [C1312](Yin_C_A1312_v1.md#under-integral-ranks).
Use its conventions for a sequence in the uniform problem, so after removing an initial segment we have a square \(B\) of fixed size \(n\), with affiliated inverse \(X\) and all entries of \(X\) invertible.
Take \(y\) to be any one of these entries.

**Definition.**
Use the center as a probability space with trace \(\tau\), and put
\[
 \begin{split}
   N(r)&= E_{\mathcal Z}\operatorname{Tr}_n\mathbf1_{(0,e^{-r})}(|B|),
                                          \qquad r\ge0,\\
   Q(u)&=\int_0^\infty \mathbf1_{\{N(r)>u\}}\,dr,\qquad 0<u<1,\\
   D_T(B)&=\tau\int_0^{1/2}\min\big(T,Q(u)-Q(1-u)\big)\,du .
 \end{split}                                                         \tag{2}
\]
Thus only the first unit of conditional spectral mass is used, with trace summed over the \(n\) coordinates.
Take nonincreasing right-continuous representatives for \(N\) from positive rational thresholds, using normality, so almost everywhere \(N(r)\to0\) and \(Q(u)\) is finite for \(u>0\).

Uniformly at all cutoffs,
\[
          D_T(B)/4-O(1)\le\sup_{s\in G}J_T(y^{-1}s y)
                              \le 2D_T(B)+O(1).                       \tag{3}
\]
In particular
\[
            D_\infty(B)=
             \tau\int_0^\infty\min(\overline N(r),1-\overline N(r))\,dr,
                  \qquad \overline N(r)=\min(1,N(r)).                 \tag{4}
\]
Replacing the integrand in (4) by the distance of \(N(r)\) to \(\{0,1\}\) changes the integral by a bounded additive amount.

For each inverse column \(x=X e_i\), all the reversed ratios
\[
                         (w x)^{-1}(w' x)
\]
of admissible nonzero shorter tests of C1312 have \(J_T\) bounded above by \(2D_T(B)+O(1)\), and likewise in the adjoint formulation for columns of \(B\).
Use the same dependence on coefficient sets, fixed lists and nonvanishing as in C1312.
Already the one-term choices \(w=e_j^*,w'=s e_j^*\) give the lower estimate after taking the supremum, with no restriction on \(s\) in either problem.
Boundedness of the supremum in (3) at all cutoffs is equivalent to the existence of one central positive affiliated unit per input by which one can divide **all** entries of \(X\) so that both the results and their reciprocals have bounded \(J\).
For a family, all these bounds are uniform.
This criterion does not bound the logarithm of that central factor.

### A test on generators

Suppose \(G\) is fixed and finitely generated with a symmetric finite marking \(S\).
Take the individual minimal failure \(B\) of C1311 under integral ranks and any entry \(y=X_{ji}\) of \(X=B^{-1}\).
If
\[
           \liminf_{T\to\infty}
                \frac{\max_{s\in S}J_T(y^{-1}s y)}{J_T(y)}=0,
 \tag{5}
\]
there is a tracial state \(\varphi\) on \(C_r^*(G)\) supported on the amenable radical in the sense that it vanishes on each group element outside that subgroup.
Moreover
\[
      \lim_{\epsilon\downarrow0}
          (\operatorname{Tr}_n\otimes\varphi)
             \big((I+\epsilon^{-1}B^*B)^{-1}\big)\ \ge\ 1 ,
 \tag{6}
\]
where \(n\) is the size of \(B\).
Thus the loss in this state is at least one full unit, in the summed convention.
In particular, when \(G\) has trivial amenable radical, (5) is impossible for **every** entry.
For each entry the maximum over the given generators must then be at least a positive multiple of \(J_T(X)\) at all sufficiently large cutoffs.
The generator may depend on the cutoff, and at least one generator has infinite cost.
This assertion uses the original matrix.
The conclusion concerns a single fixed group and does not give a common lower constant for varying markings.
Neither test settles the two determinant bounds.

## Argument

### Passing to the median

For existence take the central distribution functions \(E_{\mathcal Z}\mathbf1_{\{h\le r\}}\) at positive rational \(r\).
Outside one null set they increase from zero to one by normality and invertibility.
Take the infimum of the rationals where the value is at least \(1/2\).
Approximating this infimum strictly from below and above by countably valued rational central functions gives the two inequalities by normality, also at atoms.

First, the product estimate holds with coefficient one on both inputs at a common finite cutoff.
Indeed replace each factor on its right spectral subspace above \(e^T\) by zero.
If that subspace has trace \(r\), the remaining full positive logarithm is \(J_T\) of the factor minus \(T r\).
The product changes by rank at most the sum of the discarded ranks.
By [the rank comparison in C2915](Yin_C_A2915_v1.md#elementary-comparisons-and-the-common-cutoff), the resulting cutoff error is at most \(T\) times this sum.
Applying the full product estimate to the truncated factors proves \(J_T(MR)\le J_T(M)+J_T(R)\).
This gives the upper bound in (1) since, by polar decomposition, \(y^{-1}s y\) is unitarily conjugate to \(A_s=k^{-1}s k\) for \(k=h/d\).

For the converse take finite \(T\).
Write \(p_r=\mathbf1_{(e^r,\infty)}(k)\), \(q=I-p_0\) and \(D_+=\int_0^T p_r\,dr\).
The identity
\[
                 q s p_r=q k A_s k^{-1} p_r
\]
has outer factors of norms at most \(1,e^{-r}\).
Thus for \(0<t<1\) the trace above \(t\) for \(|q s p_r|\) is at most the trace above \(t e^r\) for \(|A_s|\).
Integrating in \(r\) costs at most \(J_T(A_s)+\log(1/t)\), by shifting the logarithmic integration interval.
Integrate next against \(2t\,dt\) on \((0,1)\).
Since \(q s p_r\) is a contraction, this integrates its squared Hilbert norm \(\tau(p_r s^* q s p_r)\).
Using \(\int_0^1 2t\log(1/t)\,dt=1/2\) gives
\[
            J_T(A_s)+1/2\ \ge\ \tau(D_+ s^* q s).
 \tag{7}
\]
For \(A_s^*\) use \(k^{-1}\) and \(s^{-1}\) instead.
Write \(D_-\) and \(q_-\) for the corresponding operators, so \(q_-=\mathbf1_{\{k\ge1\}}\).
This bounds \(\tau(D_- s q_- s^*)=\tau(q_- s^*D_- s)\) by the same left hand side.

Average the two right hand sides together, using the [conjugation averaging argument of C125](Yin_C_A0125_v2.md#reduction-of-the-defect-with-one-more-group-element) on the pair \((q,D_-)\).
The closed convex hull of the simultaneously conjugated pairs in the direct sum of the two trace Hilbert spaces contains \((E_{\mathcal Z}q,E_{\mathcal Z}D_-)\).
Indeed its least norm point is invariant and its projections onto the invariant spaces are unchanged.
The invariant space is the closure of the center since the Fourier coefficients are constant on each conjugacy class and vanish on every infinite class.
Finite class sums are central.
Consequently
\[
 2\sup_s J_T(A_s)+1\ \ge\
 \tau(D_+ E_{\mathcal Z}q)+\tau(D_- E_{\mathcal Z}q_-)
 \ \ge\ (\tau D_++\tau D_-)/2=W_T/2 .
\]
This proves (1), including \(T=\infty\) by monotone convergence.

For a fixed group with all nonidentity conjugacy classes infinite, \(J(y^{-1})<\infty\) and \(J(y)=\infty\), one even gets
\[
               \frac{\sup_s J_T(y^{-1}s y)}{J_T(y)}
                      \longrightarrow 1 .
\]
Indeed use (7) alone, now with \(k=h/c\) for any scalar \(c\ge1\).
The averaged right side is at least \(\tau(h\le c)(J_T(y)-\log c)\), writing \(\tau(h\le c)\) for the spectral probability.
First let \(T\) grow, then let \(c\) grow, and use the product upper bound with \(J(y^{-1})\).

### Sharpness at a finite cutoff

Use \(G=(\bigoplus_{\mathbb Z}\mathbb Z)\rtimes\mathbb Z\), with the last factor shifting the coordinates.
The group is torsion-free by projection to the shifting factor and then restriction to the base.
It has infinite conjugacy classes away from the identity.
A nonzero finitely supported base element has infinitely many shifts, and conjugation of an element with nonzero shift by the powers of one base generator adds distinct multiples of a nonzero difference.
Thus the center of the group von Neumann algebra is scalar by the Fourier argument above.

Let \(p\) be the spectral projection of the base generator at zero for an arc of Haar measure \(\theta\).
For \(s\) with nonzero shift, the projections \(s^{-1}p s,p\) commute and are independent in trace since they use distinct coordinates.
For zero shift the projections are equal.
Put \(y=\exp(2T p)\) with \(T>0\).
Then \(J(y^{-1})=0\) and for nonzero shift
\[
           |y^{-1}s y|=\exp(2T(p-s^{-1}p s)),\qquad
           J_T(y^{-1}s y)=T\theta(1-\theta).
\]
For zero shift the cost is zero.
When \(\theta=1/2\), the choice \(d=e^T\) gives \(W_T=T\), attaining ratio \(1/4\).
When \(0<\theta<1/2\), take \(d=1\) to obtain \(W_T=T\theta\) and ratio \(1-\theta\).
Taking \(T\to\infty\) for each fixed \(\theta\) proves both optimality assertions.

### Comparing the two conditional distributions

Let \(n_y(r)=E_{\mathcal Z}\mathbf1_{(e^r,\infty)}(h)\), using the same representative convention as for \(N\).
Then
\[
             n_y(r)\le N(r),\qquad
             \tau\int_0^\infty(N(r)-n_y(r))\,dr=O(1).                \tag{8}
\]
Indeed \(|X^*|=|B|^{-1}\), and coordinate restriction on each side does not increase a singular tail by C1312 (4) and its contraction argument.
Apply this comparison on every central projection, which commutes with the coordinates.
Pairing with all such projections gives the first inequality at rational thresholds, hence at all thresholds by the choice of versions.
The second is C1312 (1) for the entry \(y\), since the tails are ordered before integration.
In particular the integral of \((N-1)_+\) has bounded trace.

Let \(Q_y(u)\) be the quantile defined in (2) with \(n_y\) in place of \(N\).
Then \(Q\ge Q_y\) and
\[
        \tau\int_0^1(Q-Q_y)\,du
                 =\tau\int_0^\infty(\overline N-n_y)\,dr=O(1).
\]
This follows by integrating the nonnegative differences of the two indicators.
The expression for \(D_T(B)\) therefore changes by \(O(1)\) upon replacing \(Q\) by \(Q_y\), by the Lipschitz bound in each variable.
Integrating the defining indicators for \(Q(u)-Q(1-u)\) also gives (4), since at level \(r\) the length in \(0<u<1/2\) is precisely \(\min(\overline N,1-\overline N)\).
Equation (8) now justifies the alternative distance in the statement.

In the conditional law, \(Q_y(u)\) for uniform \(u\in(0,1)\) has the distribution of \(\log^+h\).
Indeed the probability of exceeding \(r\) equals \(n_y(r)\) by the quantile formula and right continuity.
One may first use rational \(r\), which determines the law and allows measurable central thresholds by countably valued approximation.
The number \(m=\log^+d\) is a conditional median.
Thus \(Q_y(u)\ge m\ge Q_y(1-u)\) for almost every \(0<u<1/2\).
Truncating the sum of these two distances at \(T\) gives a number between half the sum of their separate truncations and that sum.
It follows that
\[
 \tfrac12\,\tau\min(|\log^+h-m|,T)-O(1)
                  \le D_T(B)\le
                      \tau\min(|\log^+h-m|,T)+O(1).
\]
Replacing the expectations by \(W_T\) costs at most
\(\tau\log^- h+\tau\log^- d\le 3J(y^{-1})=O(1)\).
Here for the second summand use the conditional probability at least \(1/2\) of \(h\le d\), and for the last bound use C1312 (2).
This proves (3) by (1).

### Short rows at all vertices

For an inverse column \(x\) under the integral rank hypotheses of C1312 take \(y=e_j^*x\).
Every pair of admissible nonzero short tests has \(w x=M y\), \(w'x=R y\), with \(M,R\) and their inverses of bounded \(J\) by the original ratios.
Thus
\[
         J_T((w x)^{-1}(w'x))=J_T(k^{-1}M^{-1}R k)
                       \le W_T+O(1).
\]
Here the constants have the dependence of C1312.
Already the one-term choices \(w=e_j^*,\,w'=s e_j^*\) give the lower estimate of (1).
In the individual problem the upper bound for these particular choices is uniform in \(s\) since \(M=1,R=s\).
For other replacements keep the fixed finite lists of C1312.
In fact a single \(d\) works across the entire matrix of inverse entries.
For \(y=X_{ji}\) and \(z=X_{lk}\), write
\[
  z=(X_{lk}X_{jk}^{-1})\,y\,(X_{ji}^{-1}X_{jk}).
\]
The two outer factors and their inverses have bounded \(J\) by the ratios for a common inverse column and a common inverse row in C1312, respectively.
Because \(d\) is central, the product bound gives
\[
              J_T(d^{-1}z)+J_T(z^{-1}d)\le W_T+O(1).
\]
Thus every admissible reversed ratio at any vertex is bounded by the same \(W_T+O(1)\), by applying the original ratios at that vertex to one of these entries.
For a family of failures, a uniform bound on the single supremum in (1) at all cutoffs is therefore equivalent to the existence of one common central scale per input making all inverse entries and their reciprocals have uniformly bounded positive logarithmic integrals.
For the converse apply the product estimate directly with the supplied scale to \(y^{-1}s y\).
Even for all \(s\), this argument does not detect the size of that central scale.

### A state from the high spectral projections

To see this take a sequence of cutoffs in (5), put \(\Lambda=J_T(y)\) and suppress sequence indices.
By C1312, \(\Lambda\) tends to infinity and \(J_T(X)=\Lambda+O(1)\).
For every fixed word \(g\), the common-cutoff product bound gives \(J_T(y^{-1}g y)=o(\Lambda)\).
Let \(v=y c\) be the polar clipping at \(e^T\), with \(c=\min(1,e^T|y|^{-1})\) a right contraction.
For every fixed finite list \(F\) of words containing the identity,
\[
                     J([g v]_{g\in F})=\Lambda+o(\Lambda).
 \tag{9}
\]
Indeed the horizontal list factors as \(y [ (y^{-1}g y)c]_{g\in F}\).
The second factor has cutoff cost \(o(\Lambda)\) by the fixed list estimate in [C1311 (4)](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
The norm of the product is at most \(\sqrt{|F|}e^T\), so the extra integral over the cutoff is bounded.
The identity column gives the lower bound \(J(v)=\Lambda\).

For any such matrix sequence \(E\) with \(J(E)=O(\Lambda)\) use the positive functional on bounded operator sequences
\[
       \varphi_E(H)=\lim_\omega \Lambda^{-1}
                  \mathrm t(H\log^+|E^*|)
\]
with a nonprincipal ultrafilter along these cutoffs.
The domination calculation in [C2915](Yin_C_A2915_v1.md#positive-functionals-from-the-joint-high-spectral-projections) applies with this normalization.
Adjoining columns increases the functional in the order of positive functionals, and adjoining columns at cost \(o(\Lambda)\) leaves it unchanged because the masses agree.
By (9), \(\varphi_{g v}=\varphi_v\) for each fixed word.
Hence \(\varphi_v\) is a state invariant under conjugation by the fixed words.
Restricted to the constant copy of \(C_r^*(G)\) this gives a tracial state \(\varphi\) by linearity and continuity.
The [fixed quotient support argument of C2915](Yin_C_A2915_v1.md#support-over-a-fixed-quotient-and-over-varying-groups) applies with the quotient by the amenable radical.
It uses only conjugation invariance of this state on bounded sequences in the fixed group.
This proves the asserted support property.

To pass to the entire inverse column, replace row \(i\) of \(B\) by \(e_j^*\), obtaining \(D\).
By [C1312 (6)](Yin_C_A1312_v1.md#rows-with-fewer-terms) this gives an invertible matrix with \(J(D^{-1})<\infty\) and \(D^{-1}e_i=X e_i y^{-1}\).
Set \(Z=I_n\otimes v\), \(z=D^{-1}e_i v=X e_i c\).
Use \(I_n\otimes v\) here for the diagonal matrix with \(v\) on all \(n\) positions.
By (9) and the finite support of \(D\),
\[
 J([Z,D Z])\le n\Lambda+o(\Lambda),\qquad
 J([Z,D^{-1}Z])\le n\Lambda+o(\Lambda).
\]
Indeed the first list is obtained by right multiplication of \(n\) diagonal copies of the list in (9) by a fixed numerical matrix, taking \(F\) to contain the support of \(D\).
For the second, interchange the two blocks and multiply on the left by \(D^{-1}\), which costs \(O(1)\).
Since \(J(Z)=n\Lambda\), this proves
\[
        \varphi_z\le\varphi_{[Z,z]}=\varphi_Z
                       =\operatorname{Tr}_n\otimes\varphi_v .
\]
The mass of \(\varphi_z\) is exactly one, since the \(j\)-th coordinate of \(z\) is \(v\) and \(z=D^{-1}e_i v\).
Also \(B z=e_i c\) is bounded.
Therefore \(\varphi_z(B^*B)=0\) by [C2915 (8)](Yin_C_A2915_v1.md#positive-functionals-from-the-joint-high-spectral-projections).
In detail the high left projection of \(z\) above \(e^r\) is \(z z^\dagger\mathbf1_{(e^r,\infty)}(|z^*|)\).
Multiplying it by \(B\) gives norm at most \(e^{-r}\), so integration of its squared trace Hilbert norm costs \(O(1)\) before normalization.
Since \(I-(I+\epsilon^{-1}B^*B)^{-1}\le\epsilon^{-1}B^*B\), the functional \(\varphi_z\) takes value one on each resolvent in (6).
Domination proves (6).
With trivial amenable radical the state agrees with the regular trace on every group polynomial and hence on the resolvents, contradicting injectivity by normal spectral integration in the regular representation.

## Current assessment

[Selected decision](#decision-reviewed-reversed-ratios)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:32 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sharp scalar constants, comparison by conditional spectral quantiles of a minimal failure, transfer to short tests and the fixed generator obstruction by a tracial state. |
| argument | [Argument](#argument) | Truncations, averaging two simultaneous conjugations, shift examples, conditional order under compression and high spectral projection functionals. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Choice of minimal failure and comparisons at a finite cutoff. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | The relative positive logarithmic areas for entries, replacement rows, ratios and formula (6). |
| dependency | [C2915](Yin_C_A2915_v1.md#decision-reviewed-joint-translations) | Changes of rank, high projection functionals and support over the quotient by the amenable radical. |
| support | [C125 v2](Yin_C_A0125_v2.md#decision-half-kernel-mixing) | Conjugation averaging in the trace Hilbert space, here on a pair. |
| support | [C1190](Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) | Comparison with two independent copies of one law. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace preserving conditional expectation as orthogonal projection. |

### Decision reviewed-reversed-ratios

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:38 |
| status | proved |
| reason | Simultaneous conjugation averaging gives both sides of (1) with optimal multiplicative constants. The order of conditional tails and the bounded area difference for an entry prove (3) and (4). A small generator cost along a common sequence in (5) gives the tracial obstruction (6) on a fixed group. These comparisons leave the common central factor uncontrolled. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sharp scalar constants, comparison by conditional spectral quantiles of a minimal failure, transfer to short tests and the fixed generator obstruction by a tracial state. |
| argument | [Argument](#argument) | Truncations, averaging two simultaneous conjugations, shift examples, conditional order under compression and high spectral projection functionals. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Choice of minimal failure and comparisons at a finite cutoff. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | The relative positive logarithmic areas for entries, replacement rows, ratios and formula (6). |
| dependency | [C2915](Yin_C_A2915_v1.md#decision-reviewed-joint-translations) | Changes of rank, high projection functionals and support over the quotient by the amenable radical. |
| support | [C125 v2](Yin_C_A0125_v2.md#decision-half-kernel-mixing) | Conjugation averaging in the trace Hilbert space, here on a pair. |
| support | [C1190](Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) | Comparison with two independent copies of one law. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace preserving conditional expectation as orthogonal projection. |
| review | [R2936](../audits/reviews/Yin_R_A2936_v1.md#finding) | Independent review of both sharp constants, the matrix quantiles, the shorter tests and the state argument. |
