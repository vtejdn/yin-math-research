---
author: Yin
---

# Extreme projections and greatest rank for several transports on one input

## Finding

At 2026-12-20T18:18 UTC I independently reviewed for Yin the full [C1003 v1 proposal](../../claims/Yin_C_A1003_v1.md#decision-initial) registered at 2026-12-20T18:15 UTC.
I worked in an isolated agent context and took no part in development or repair.
I received the statement, argument, necessary dependencies, applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the proposal and its mathematical inputs before consulting the reviews of those inputs.
I received no previous conclusion on C1003, proposer discussion or defense.

**The argument proves (1)–(4) and the greatest rank assertion on every finite matrix over the presented ring.**
The calculation uses the reduced graph trace for equality and requires agreement on coefficient ranks for comparison.
This review makes no integrality claim or completion assessment for A0009.

### The common input

For a projection \(L\) and a projection \(c\) over \(D\), the summed trace of \((I-c)L\) is the squared trace Hilbert space norm of \((I-c)L\).
By the trace pairing it is also the squared norm of \((I-c)E_D(L)^{1/2}\).
Thus \(L\le c\) exactly when \(s(E_D(L))\le c\).
This gives the least projection property at every matrix size, including its transitivity for nested algebras and covariance under a unitary carrying one subalgebra to another.

Transport gives \(u_i p=\theta_i([p]_{B_i})u_i p\), so \(\operatorname{lp}(Tp)\le W(p)\).
On affiliated columns the initial support of \(Tp\) is \(p-(p\wedge P)\) and has the trace of the final support by polar decomposition.
The excess of the trial value over the actual rank is therefore
\[
  \dim P-\dim(p\wedge P)+\dim W(p)-\operatorname{rk}(Tp).
\]
Both differences are nonnegative, and faithfulness gives precisely (5) at equality.

### The variations

In C839 the terminal embedding is the inclusion of \(B_i\) and the initial embedding is \(\theta_i\).
The auxiliary symmetry of C981 centralizes \(A_i\) and is centered over it.
Between successive insertions of the symmetry in a reduced word, a segment with crossings has zero expectation onto \(M\), hence onto \(A_i\).
An empty segment occurs between a reverse and a forward crossing of this letter, where reducedness centers the separator over \(A_i\).
Amalgamated freeness then kills each term with insertions, and the unchanged transport relation allows reduction of general words.
At one vertex every word is closed.
In particular arbitrary fixed vertex cutoffs in the Gram moments are allowed, even when \(p\) lies outside all the edge algebras.

For \(Y=[dY_0\ \cdots\ dY_g]\), the weight \((I+YY^*)^{-1}\) has affiliated inverse and its product with \(Y\) has norm at most \(\sup_{x\ge0}x/(1+x^2)=1/2\).
Consequently the weighted Gram measures are supported on a common compact interval and equality of moments fixes their masses at zero.
Removing the invertible weight preserves rank.
This proves constancy for both fixed restrictions, using equality of the rank of a matrix and its adjoint.
Normal trace-preserving inclusion preserves the original spectral projections.

Norm differentiation of the exponential and continuity of multiplication and adjoint in measure give the derivatives of the unweighted paths.
For a path \(X(t)\) with kernel projection \(F\) at zero, the invertible rescaling on the right by \(I-F+t^{-1}F\) gives limit \(X(0)+X'(0)F\) in measure.
The input summands supply the two images independently, so the rank increment is the rank of \(X'(0)F\) projected off the first image.
In C973 the spectral cut of the limit on \([\delta,K]\) loses at most the discarded trace on intersection with an error cut at \(\delta/2\).
Exhausting the initial support proves lower semicontinuity and forces the increment to vanish at constant rank, as required in C976.

For (6) the relative inverses of \(L,Z\) reduce the hypothesis to \(lsk=0\) for the right support \(l\) of \(L\) and \(k=\operatorname{lp}Z\).
Taking the product with its adjoint and applying the expectation onto \(\mathcal N\) gives \(lE_{A_i}(k)l=0\) by C981 (7).
Positivity gives \(l[Z]_{A_i}=0\).
Only bounded entries enter the expectation.

### The two extrema

For \(T(t)p^-\) the full kernel at zero contains \(P\).
The variation gives \(Q_1Y_i s u_iP=0\) since \(p^-P=P\).
In (6) the least projection of \(u_iP\) over \(A_i\) is \(\theta_i([p^-]_{B_i})\) by covariance and nesting.
Thus \(Q_1\) kills each nonconstant contribution to \(W(p^-)\).
Subtracting their terms from \(Q_1Tp^-=0\) kills the constant contribution as well.
Hence \(W(p^-)=I-Q_1\), and (5) proves attainment and leastness.

For \(T(t)^*q\) the opposite kernel is \(P_1\) and the derivative on \(Q\) is \(-i u_i^*sY_i^*Q\).
Testing \(Y_i^*Q\) against \(I-c\) for each \(A_i\)-projection \(c\) tests containment of \(Q\) in an \(M\)-kernel, equivalently containment of \(q\).
Thus (6) gives \(P_1u_i^*c_i=0\) for \(c_i=[Y_i^*q]_{A_i}\).
Right multiplication by \(u_i\) yields \(P_1\theta_i^{-1}(c_i)=0\).
Subtracting the nonconstant terms from \(P_1T^*q=0\) now gives \(P_1Y_0^*q=0\).
Conversely each term of \(T^*q\) has image in \(h\), so \(I-P_1=h\).

In particular \(p^+=P_1\) is over \(M\) and contains \(P\).
The bound \(p^+\le\theta_i^{-1}(I-c_i)\) passes to \([p^+]_{B_i}\), and \(qY_0p^+=0\), giving \(W(p^+)\le I-q\).
Since \(TT^\dagger(I-q)=I-q\), the columns of \(T^\dagger(I-q)\) belong to \(\ker(qT)\).
This gives the reverse inclusion through \(\operatorname{lp}(Tp^+)\), also for nonclosed Hilbert space range.
For any optimum, (5) gives \(Q\le I-W(p)\) and hence \(q\le I-W(p)\), forcing \(p\le P_1\).
The conclusions include \(p^-=0\) for zero kernel and \(p^+=I\) for zero adjoint kernel.

For common identity transports, replacing \(p\) by \(p'=[p]_D\) leaves all edge terms unchanged.
The extra image lies in the sum of the old image and the image of \(Y_0(p'-p)\), costing at most \(\dim p'-\dim p\).
The join for \(p'\) is the range of the horizontal concatenation in (4), and every restricted optimum dominates \([p^-]_D=[P]_D\).

### The presented ring

The formal relation gives \(x_i p=\theta_i([p]_{B_i})x_i p\) entrywise since \([p]_{B_i}p=p\).
This proves the factorization through \(W(p)\) before evaluation.
The product bound, subadditivity and agreement on \(U\) give the same trial bound for every competitor, without an adjoint axiom.
The tracial evaluation preserves coefficient ranks and gives a normalized Sylvester rank by image dimensions.
For the triangular axiom the projection onto the lower output has image the second diagonal image and kernel containing the first diagonal image.

In C977 the inverse-letter equation \(x_i y=z\) uses the unit \(x_i\) as pivot.
The triangular auxiliary block remains invertible after imposing all transports.
Invertible shears split it off and leave the original matrix up to sign, adding its auxiliary size to every rank under comparison.
The enlarged equations have only constants and positive letters with left coefficients.
Thus subtracting the common shift proves the comparison for arbitrary rectangular word matrices, including words with intervening affiliated coefficients.

### Sources and limits

I found no unresolved source use.
I checked the relevant argument sections against [R793](Yin_R_A0793_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R939](Yin_R_A0939_v1.md#finding), [R934](Yin_R_A0934_v1.md#finding), [R931](Yin_R_A0931_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding) and [R773](Yin_R_A0773_v1.md#finding) at the scopes below.
I used R793's checks of Fima and Freslon, Section 6, and [Ueda, Proposition 2.1](../literature/Ued08/Yin_U001.md#ued08-u001) for the reduced construction and incidence conventions.
I accepted [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for the finite tracial measure topology including matrix amplifications, [JZ19, Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and [JZLA20, Section 2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures) for the rank conventions.
I used the recorded source inspections without a new review of the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1003_v1.md#statement) | All rectangular affiliated pencils under the given transports, (1)–(4), both extreme minimizers and the comparison on all matrices with coefficient ranks fixed. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1003_v1.md#argument) | Whole proof including (5)–(6), both restrictions, transport of the two supports, exact images, the common algebra case and elimination in the quotient. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Trace-preserving vertex inclusion, orientation of every loop and reduced path expectations. |
| [Finding](#finding) | [C839 amalgamation](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace pairing and auxiliary tracial amalgamation. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Least projections, invariance of all closed words, symmetry covariance (7), implication (10) and the two restricted variations at their common-input uses. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses on supports, exact column images and dimensions of restrictions. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#a-first-variation) | Measure derivatives of rectangular matrices at constant rank. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of rank by spectral cuts. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#reduction-over-the-coproduct) | Triangular linearization with inverse letters, rank shift and tracial rank axioms. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) | Sylvester rank operations and invariance under invertible changes. |
