---
author: Yin
---

# Small spectral values of moving Gram matrices with infinite stabilizers

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I considered the infinite stabilizers left open by [C2979](Yin_C_A2979_v1.md#testing-the-actual-action).
Counting group elements separately can give an infinite answer even at one fixed ratio.
I count right cosets, keeping track of the fraction of representatives of each coset at which cancellation takes place.

## Statement

### Two tests on the ratios

Let \(\Gamma=\langle a,b\rangle\) act by automorphisms of a discrete group \(G\).
Write \(K=\{x\in G:|\Gamma x|<\infty\}\), a subgroup, and put
\[
  B=\sum_{i=1}^m B_i g_i,\qquad P=BB^*,\qquad
  B_i\in M_{k,w}(\mathcal N(K)),\qquad m,k,w\ge1 .
\]
Use distinct right cosets \(K g_i\) and assume the tuple of coefficients \(B_i\) has finite orbit.
The letters act entrywise.
Write \(\tau=\mathrm t/k\), where \(\mathrm t\) sums the group trace \(\tau_G\) on the diagonal, and use the same divisor \(k\) in the other matrix sizes below.

Use the finite set of ratios
\[
                  S=\{g_i g_j^{-1}:i\ne j\}.
\]
Each has infinite orbit.
The following are the tests.

1. For each \(T\subseteq S\) let \(J\) be its pointwise stabilizer in \(\Gamma\).
   For every \(u\in\Gamma\), put \(J'=uJu^{-1}\).
   Require
   \[
        [J:J\cap J']<\infty
        \quad\Longrightarrow\quad
        [J':J\cap J']=[J:J\cap J'].                                 \tag{1}
   \]
   No bound on the common finite index is required.
2. Put \(\delta=1/(4m^2)\).
   For \(x\in S\), any \(n\) distinct \(y_1,\ldots,y_n\in\Gamma x\), and \(|z_l|=1\), require
   \[
      Z=\frac1n\sum_{l=1}^n z_l y_l,\qquad
      \tau_G\mathbf1_{(\delta,\infty)}(|Z|)\le C\exp(-c n^\epsilon)      \tag{2}
   \]
   for some fixed \(C,c,\epsilon>0\).

### The spectral estimate

Suppose \(P\) is a positive contraction satisfying for every vector in \(\ell^2(G)^k\)
\[
 \langle P\xi,\xi\rangle
   \le e^d\sqrt{\langle(aP)\xi,\xi\rangle\langle(bP)\xi,\xi\rangle},
                         \qquad d\ge0.                               \tag{3}
\]
Suppose also that for a nonempty finite list \(I\) of words in \(a^{-1},b^{-1}\), allowing the empty word,
\[
           |I|^{-1}\sum_{h\in I}\sum_i h(B_i B_i^*)\ge \beta I_k ,
                           \qquad \beta>0 .                          \tag{4}
\]
Under (1) and (2) there are constants \(C_1,D>0\), independent of the nonzero projection \(Q\in M_k(\mathcal N(G))\) and \(g\in\Gamma\), such that for \(p=\tau Q\)
\[
            -\log\frac{\tau(Q(gP))}{p}
                      \le C_1(1+\log(1/p))^D .                      \tag{5}
\]
Consequently \(P\) is injective and for \(t\ge1\)
\[
                 \tau\mathbf1_{[0,e^{-t}]}(P)
                                  \le C_2\exp(-c_2 t^{1/D})          \tag{6}
\]
with \(C_2,c_2>0\).
Every positive moment of \(-\log P\) is finite.
The constants can depend on the fixed data.

### Exclusion of an exact identity

Let \(X=AA^*\) be injective with \(A=\sum_i A_i g_i\), \(A_i\in M_{k,w}(\mathcal N(K))\) a tuple of finite orbit.
This includes all finite group-ring presentations, by grouping coefficients on the occupied right cosets.
Under (1) and (2) for those cosets and representatives, the identity
\[
       X=e^d UV^*,\qquad UU^*=aX,\qquad VV^*=bX,\qquad d>0             \tag{7}
\]
is impossible over the group von Neumann algebra.
There is no gap or contraction hypothesis here.
None of the conclusions requires torsion-freeness.

## Argument

### Subgroups and the order for the induction

For subgroups \(H,W\le\Gamma\) write \(H\preceq W\) if \([H:H\cap W]<\infty\).
This is transitive, by intersecting the two finite-index conditions inside the middle group.
Write \(H\sim W\) for the two directions and \(H\prec W\) for the strict relation, so \(W\not\preceq H\).
For \(H\sim W\) put
\[
           r(H,W)=\frac{[W:H\cap W]}{[H:H\cap W]}.
\]
It is unchanged by simultaneous conjugation and is multiplicative along chains of commensurable groups, by computing all the ratios using the same finite-index intersection.
In particular (1) is unchanged when \(J\) is replaced by a commensurable subgroup.
Indeed the antecedent is equivalent for the two subgroups, and when both directions hold the two additional ratios from changing the subgroup and its conjugate cancel.

Let \(\Gamma_0\) be the kernel of the action on the finite orbit of the coefficient tuple.
Use the finite list
\[
              J_T=\Gamma_0\cap\operatorname{Stab}_{\rm pt}(T),
                         \qquad T\subseteq S ,
\]
where the stabilizer fixes each element of \(T\).
The list still satisfies (1).
On it use the strict order given by \(J_T\prec uJ_{T'}u^{-1}\) for some \(u\).
Transitivity follows by conjugating the next comparison and composing.
There is no cycle, since a strict comparison with a conjugate contradicts (1).
Moreover
\[
  H,W\text{ conjugate to members of the list},\quad H\sim W
                              \quad\Longrightarrow\quad r(H,W)\le C_3. \tag{8}
\]
In fact first fix the conjugate of the first member by simultaneous conjugation.
Any two possible second groups for a given second member are then commensurable conjugates of one another, so have ratio one by (1).
There are only finitely many pairs of members.

### Averaging over a subgroup

For \(H\le\Gamma\) let \(K_H=\{y\in G:|H y|<\infty\}\).
It is a subgroup containing \(K\).
Write \(E_{K_H}\) for restriction of group coefficients to it.
This is compression to the subgroup followed by right translation of the resulting operator to every right coset.
In particular it preserves positive contractions.
For \(g\in\Gamma\) the restriction of \(gP\) retains exactly the pairs with \(g(g_i g_j^{-1})\in K_H\).
Indeed the factors on both sides have coefficients in \(K\), so the assertion follows first on group labels and then on operators by compression.
The retained pairs give an equivalence relation on the positions.

On the trace Hilbert space let \(E^H\) be projection onto the \(H\)-invariant vectors.
For a vector \(Y\) this projection is in the closed convex hull of \(hY,\ h\in H\).
The element of least norm there exists and is unique by the parallelogram identity applied to a minimizing sequence.
It is fixed and has the same inner products with fixed vectors as \(Y\).
The Fourier coefficients of any fixed vector vanish on infinite \(H\)-orbits by square summability.
Thus
\[
     E^H(gP)=E^H(E_{K_H}(gP))
                =\operatorname{av}_{h\in H} E_{K_H}(hgP).            \tag{9}
\]
Here the last average is over a finite orbit, using the uniform measure on a finite permutation image.
The retained ratios have finite \(H\)-orbits and the coefficient tuple has finite orbit.
The restriction commutes with \(H\), so this gives the orthogonal projection of the retained sum.

Fix \(Q\) and put \(\omega(Y)=\tau(QY)/p\).
For \(s=a,b\) use right multiplication on \(H\backslash\Gamma\).
With the value \(+\infty\) at a zero expectation, put
\[
     F_H(Hg)=-\log\omega(E^H(gP)).
\]
This is well-defined, nonnegative and satisfies
\[
         F_H(Hg)\ge\tfrac12(F_H(Hga)+F_H(Hgb))-d .                   \tag{10}
\]
Indeed (3) holds after translation by any \(hg\) by applying the induced unitary permutation on the regular space.
Use the vectors \(Q(\delta_e\otimes e_j)\) with \(e_j\) the coordinate vectors as test vectors and sum, using traciality and Cauchy–Schwarz.
Use Cauchy–Schwarz again on convex combinations with the same weights on the three arguments.
Apply the least-norm argument to the direct sum of the three trace vectors for \(gP,gaP,gbP\), then use continuity of \(\omega\) in the trace Hilbert space norm \(\|\cdot\|_2\).
This proves (10) even if some expectations vanish.

### The induction and its first step

We prove a bound for \(F_H\) polynomial in \(u=1+\log(1/p)\), uniform over all cosets, all conjugates \(H\) of each member and all \(Q\).
Proceed downwards in the strict order.
For \(H\) of finite index, \(K_H=K\).
Apply (3) first to the diagonal sum \(P_0=E_K P=\sum_i B_i B_i^*\).
It holds by testing on each right coset space and using Cauchy–Schwarz on the sum, since \(K\) is \(\Gamma\)-invariant.
For \(F_0(g)=-\log\omega(gP_0)\), (10) thus holds on \(\Gamma\).
For \(s=a,b\), it gives \(F_0(gs^{-1})\ge F_0(g)/2-d\).
In particular \(F_0(gh)\ge 2^{-|h|}F_0(g)-2d\) for \(h\in I\).
By (4) some such \(h\) has \(\omega(ghP_0)\ge\beta\), so
\[
            F_0(g)\le 2^{\max_{h\in I}|h|}(\log(1/\beta)+2d).
\]
This passes to (9).
All infinite-index members are strictly below \(\Gamma_0\).

Now fix \(H\) of infinite index conjugate to a list member.
Choose \(L=L(u)\ge1\) polynomial bounding all the \(F_W\) already treated with \(H\prec W\), for \(W\) conjugate to a list member.
We count the elements of
\[
             \Omega=\{Hg:F_H(Hg)>M\},\qquad M=L+\log4 .
\]
For each of them more than half of the representatives in the finite average (9) satisfy
\[
                        \omega(E_{K_H}(gP))< e^{-L}/2 .              \tag{11}
\]
We first cover **all** representatives satisfying (11) by a polynomial number of right cosets \(Wg_0\), each with \(W\sim H\) and \(W\) conjugate to a list member.

### Covering the representatives

Start with the finitely many right cosets of \(\Gamma_0\).
At a step the representatives being covered belong to \(Wg_0\) with
\[
                    W=g_0 J_T g_0^{-1},\qquad H\preceq W .
\]
If \(W\preceq H\) stop on this coset.
Otherwise enlarge \(T\) to \(T_0=\{x\in S:|J_T x|<\infty\}\).
The group \(J_{T_0}\) has finite index in \(J_T\), bounded in terms of the finite list.
Split \(g_0 J_T\) as a disjoint union of \(g_1 J_{T_0}\) using left cosets inside \(J_T\).
For each piece write \(W_1=g_1 J_{T_0}g_1^{-1}\), so the piece is \(W_1 g_1\), with \(W_1\) of finite index in \(W\).
In particular \(H\prec W_1\), and the ratios with finite \(J_{T_0}\)-orbit are exactly those in \(T_0\).
Indeed finite-index subgroups preserve the distinction between finite and infinite orbits.

For \(g\in W_1g_1\) the coefficients \(gB_i\) and the images of all ratios in \(T_0\) are constant.
Group the positions in blocks \(C\) by equality of the right cosets \(K_{W_1}g(g_i)\).
This is the partition given by \(T_0\), independent of \(g\) in the piece.
Choose one index \(i_C\) per block and put
\[
                 D_C=\sum_{i\in C}(g B_i)\,g(g_i g_{i_C}^{-1}).
\]
These operators are constant on the piece.
They satisfy
\[
        \sum_C D_C D_C^*= E_{K_{W_1}}(gP)=E^{W_1}(gP)\le I_k
\]
by (9), since \(W_1\) fixes all retained terms.
With \(V_C=D_C^*Q\) and \(\|V\|_2^2=\tau(V^*V)\), we obtain
\[
          \|V_C\|\le1,\qquad
          m_0=\sum_C\|V_C\|_2^2\ge p e^{-L}                          \tag{12}
\]
by the induction hypothesis.

Since \(H\preceq W_1\), we have \(K_{W_1}\subseteq K_H\).
Thus the partition for \(K_H\) combines whole blocks of the last partition.
For (11) to hold, the cross terms between distinct blocks joined in that partition must cancel at least \(m_0/2\) in the trace against \(Q\).
Indeed the diagonal contributes \(m_0\) and the retained sum is below \(p e^{-L}/2\).
Consequently some ordered pair \(C\ne C'\), with \(x=g_{i_C}g_{i_{C'}}^{-1}\notin T_0\), gives
\[
              y=g x\in K_H,\qquad
              |\tau(V_C^* y V_{C'})|\ge m_0/(2m^2).                  \tag{13}
\]
Here the scalar group element acts on all \(w\) coordinates.
To see the cross term, write \(gB=\sum_C D_C\,g(g_{i_C})\) and multiply by the adjoint, using \(Q^2=Q\) and cyclicity of the trace.

For fixed blocks take any finite nonempty list of \(n\) distinct such \(y\).
Choose phases as in (2) to make the individual correlations nonnegative.
Cauchy–Schwarz and (12) then give
\[
              \|ZV_{C'}\|_2\ge\sqrt{m_0}/(2m^2).
\]
Cut \(|Z|\) at \(\delta\).
The low part contributes at most \(\delta\sqrt{m_0}\) to this norm.
Since \(\|V_{C'}\|,\|Z\|\le1\), the high part contributes at most
\(\big((w/k)\tau_G\mathbf1_{(\delta,\infty)}(|Z|)\big)^{1/2}\).
It follows that
\[
                  k p e^{-L}/(16m^4w)
                              \le C\exp(-c n^\epsilon).
\]
This bounds the total number of possibilities for \(y\) by a polynomial in \(u\), since \(L\) is polynomial.

For each choice of blocks and \(y\), choose one representative \(g_2\) giving this image if one exists.
All such representatives in the piece belong to \(W_2g_2\), where
\[
         W_2=W_1\cap\operatorname{Stab}(y)
                         =g_2 J_{T_0\cup\{x\}}g_2^{-1}.
\]
We still have \(H\preceq W_2\) because \(y\in K_H\).
The subset of \(S\) has strictly increased.
Thus there are at most \(|S|\) such increases along a branch.
The number of cosets is bounded by a polynomial, with a possible empty branch when (13) has no solution.
This proves the asserted cover.

### Counting cosets and estimating the maximum

For a fixed terminal coset \(Wg_0\) there are exactly \([W:W\cap H]\) right \(H\)-cosets meeting it.
On each such \(Hg\), the fraction of \(h\in H\) with \(hg\in Wg_0\) is \(1/[H:W\cap H]\), since the solutions form one right coset of \(H\cap W\) in \(H\).
Here and in (11) all fractions can be computed in a common finite quotient of \(H\) on each \(Hg\).
Indeed take the kernels of the finite permutation actions for (9) and the right cosets of the finitely many \(H\cap W\) in \(H\), and intersect them.
Each terminal coset therefore contributes in total at most \(C_3\) by (8).
Every \(Hg\in\Omega\) needs more than half by (11), so \(N=|\Omega|\) is polynomially bounded in \(u\).

Apply the finite support argument of [C2978 (6)–(7)](Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) to this coset space.
For clarity, if \(F_H\) takes a value at least \(t>2M\), set \(f=(\min(F_H,t)-M)_+\).
Its support has size \(N\).
Write \(T f(v)=(f(va)+f(vb))/2\).
Then \((I-T)f\ge -(d+M)\) by (10), and this difference sums to zero and is supported on at most \(3N\) vertices, since each right step is a permutation.
Hence
\[
 \sum_v\big(|f(va)-f(v)|^2+|f(vb)-f(v)|^2\big)
           =4\langle f,(I-T)f\rangle\le12t(d+M)N .
\]
The graph with the inverse steps included is connected and infinite.
From a maximum of \(f\) take a shortest path out of its support, of length at most \(N\).
Each squared difference on this simple path is counted in the sum.
By Cauchy–Schwarz, \(t^2/4\le12t(d+M)N^2\).
This gives a polynomial bound even when infinite values were initially allowed.
The induction is complete.

For any \(g\) take \(H=gJ_S g^{-1}\).
Then \(H\) fixes \(gP\), giving (5).
Take \(g=e\) and \(Q=\mathbf1_{[0,e^{-t}]}(P)\) when nonzero.
The left hand side is at least \(t\), proving (6) and excluding a kernel.
Integrating the tail gives the moment assertion.

### Applying the estimate to (7)

Use the [invariant normalization of C2977](Yin_C_A2977_v1.md#factoring-out-an-invariant-form) with the full set of positions and inverse words as in [C2979](Yin_C_A2979_v1.md#common-smallness-for-the-finite-list).
Take a list \(I\) averaging the tuple orbit uniformly and containing the empty word.
This exists because the inverse letters generate the finite permutation image as a monoid.
For
\[
                 R^2=m\sum_{h\in I}\sum_i h(A_i A_i^*),\qquad R\ge0 ,
\]
the compression \(E_K X=\sum_i A_i A_i^*\) is injective by positivity and injectivity of \(X\).
Thus \(R\) is injective and invariant.
The comparison \(X\le m E_K X\le R^2\) and the factorization in C2977 apply equally to bounded coefficients in the subgroup von Neumann algebra.
They give \(A_i=R B_i\), \(A=RB\), \(U=RU'\), \(V=RV'\) with contractive factors, the \(B_i\) over \(\mathcal N(K)\) and of finite tuple orbit by uniqueness.
Cancel \(R\) on either side using dense range and injectivity.
Then (4) holds with equality and \(\beta=1/(m|I|)\), and \(P=BB^*\) satisfies (7) with \(U',V'\).
It satisfies (3) by Cauchy–Schwarz.
Now (6) contradicts the [lower limit in C2978 (5)](Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group), which uses just the two product laws for injective \(P\) and (7), also when \(\Gamma\) is finite.

The search for a coset argument covered the local work on the periodic subgroup and the finite support energy estimate, the literature entries on Schreier graphs and permutation actions, the current public project lookup and external searches on Schreier graphs, stabilizer intersections and group determinants.
I found no direct bound for (11) on right cosets under (1) and (2).
The proof above uses the elementary finite support computation, without a heat kernel or a growth assumption on the graph.

## Current assessment

[Selected decision](#decision-width-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:21 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A stretched exponential bound for the spectral tail in the logarithmic variable and exclusion of the scaled product identity for finite-orbit coefficients, with no bound on stabilizer sizes. |
| argument | [Argument](#argument) | Subgroup averages, induction on finite lists of stabilizers, the fraction of cancelling representatives per right coset, and finite support energy on the coset graph. |
| dependency | [C2978](Yin_C_A2978_v1.md#decision-reviewed-acting-count) | Finite support estimate and the lower limit for the spectral tail of an exact scaled identity. |
| dependency | [C2977](Yin_C_A2977_v1.md#decision-reviewed-selected-cosets) | Factorization and cancellation after division by the invariant positive form. |
| support | [C2979](Yin_C_A2979_v1.md#decision-reviewed-actual-action) | The inverse word average for a general two-generator action. |

### Decision width-gap

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:27 |
| status | open |
| reason | The spectral bound is verified. The last statement does not specify the widths of U and V. Its square case follows, but the permitted rectangular reading fails even in the trivial group as shown in R2971. I do not adopt the unqualified exclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A stretched exponential bound for the spectral tail in the logarithmic variable and exclusion of the scaled product identity for finite-orbit coefficients, with no bound on stabilizer sizes. |
| argument | [Argument](#argument) | Subgroup averages, induction on finite lists of stabilizers, the fraction of cancelling representatives per right coset, and finite support energy on the coset graph. |
| dependency | [C2978](Yin_C_A2978_v1.md#decision-reviewed-acting-count) | Finite support estimate and the lower limit for the spectral tail of an exact scaled identity. |
| dependency | [C2977](Yin_C_A2977_v1.md#decision-reviewed-selected-cosets) | Factorization and cancellation after division by the invariant positive form. |
| support | [C2979](Yin_C_A2979_v1.md#decision-reviewed-actual-action) | The inverse word average for a general two-generator action. |
| review | [R2971](../audits/reviews/Yin_R_A2971_v1.md#finding) | Independent review of the entire version, verifying (5) and (6) and giving the missing width condition and a counterexample to the wider assertion. |

For the example in R2971 the two rows have Euclidean norm one and inner product \(e^{-d}\).
This gives (7) for any \(d>0\) while both tests are vacuous or immediate.
The issue affects the application in [C2981 v1](Yin_C_A2981_v1.md#a-necessary-condition-at-every-size).
It does not affect the explicitly square factors in [C2979](Yin_C_A2979_v1.md#testing-the-actual-action).
