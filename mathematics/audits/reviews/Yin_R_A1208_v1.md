---
author: Yin
---

# Independent review of the projection representing a normal weight

## Finding

At 2026-12-22T08:30 UTC I found that the [argument of C1257 v1](../../claims/Yin_C_A1257_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1257_v1.md#statement) for each presentation satisfying (1), including existence of such a presentation for every von Neumann algebra.
The inspected file had Git blob hash 29afb12f0ffc127e584166c00c3f0ff8aa78e16e.
I reviewed it for Yin as an isolated agent with no role in proof development.
I formed my initial findings from the statement, argument and necessary inputs before consulting assessment rows and the earlier reviews [R1207](Yin_R_A1207_v1.md#finding) and [R1204](Yin_R_A1204_v1.md#finding) on the unchanged supporting arguments.
This review makes no Task completion judgment.

### Averaging and order

For the core presentation, the spectral slice of \(A\) in the argument contributes an interval of length one at each strictly positive spectral value.
Injectivity excludes mass at zero, so the increasing averages have supremum one.

In (3), \(F(a)=1-(1+a)^{-1}\) and \(g_n(u)=(1+1/n)(1+1/n-u)^{-1}-1\) preserve order on the specified intervals.
The resolvent bound at fixed \(n\) gives the strong limit in \(R\), while \(g_n(F(a_R))\uparrow a_R\) at fixed \(R\).
Normality permits both suprema even for an infinite result.
The shifted intervals have the same limiting bounds after applying \(F\), placing \(v_y\) in the fixed algebra.
The compactness argument for normality of \(A_R\) works for nets because the finitely many indices have a common upper bound.

The vector decomposition extends \(\psi\) on the same Hilbert space.
Equation (4) gives additivity and normality from increasing suprema on the left and independence of the extension on the right.
The terms on the right test order on the fixed algebra, and (5) recovers each value there, so the map reflects order.
The core trace meets the reference hypotheses of C1256 even when \(\psi\) has trivial finite ideal.
The inverse in C1256 uses exactly \(g_n\) in (6), and the automorphism rule gives \(d=m_{e^{-s}}(\theta_{-s}(d))\) for an invariant weight.
Applying \(\theta_s\) gives the stated covariance.

### Cuts and compression

The translates commute by inclusion.
Their integral against \(\ell'(s)\,ds\) is at least \(\ell(t)\) on \(\pi_t\) and at most \(\ell(t)\) on its complement.
The upper cut bound at \(t+\epsilon\) and the lower cut bound at \(t-\epsilon\) force equality of both cuts by ultraweak continuity.
For a covariant contraction, the strict cuts in turn integrate to \(d\) since the scalar integral equals \(u\) at every \(u\in[0,1]\), including both endpoints.
Thus the constructions are inverse and the translates have no interior jump.

In (7), the trace identity moves one square root across the compression and \(\theta_s\) contributes \(e^{-s}\), giving \(e^t\) after reversal.
For a nonnegative continuous scalar summand nonzero on the interval with \(R>0\), continuity supplies a positive lower bound on a subinterval of positive length.
The countable choices of rational data force infinitely many summands to share such a bound in the uncountable case.
This makes both the integral of the sum and the sum of the integrals infinite.
The countable case uses increasing partial sums.
The strict cut condition is \(e^t<u/(1-u)\), with infinite threshold at \(u=1\).
Thus \(G_R(u)\) has the stated value, with limit zero at \(u=0\) and infinity at \(u=1\).
Equation (3) therefore identifies the average of the compression weight with \(W_d\).
Together with (5) this proves both existence and uniqueness.
Testing the identity gives the normal state criterion, and applying the compression to each diagonal entry in C1253 (3) gives both marked observations without a finiteness assumption.

### Endpoints and operations

The join and meet of all translates are invariant.
For a fixed projection \(e\), \(A_R(e)=2Re\) transfers vanishing to the core weight, whose largest zero projection is \(z\) by C1256.
Conversely \(\pi z=0\).
Faithfulness and scaling force infinite trace on every nonzero fixed positive element.
The bound by the compression at \(q\) thus forces \(xq=0\) throughout the finite left ideal and its ultraweak closure \(\mathcal M p\).
In the reverse direction, all \(g_n(v_{x^*x})\) have the same support as \(v_{x^*x}\).
Their finite weight for \(x\in\mathfrak n_{W_\psi}\) puts that support under \(p\), hence also the support of every \(A_R(x^*x)\).
Continuity of the nonnegative vector evaluations on \(1-p\) then gives \(x(1-p)=0\).
The core ideal closure from C1256 yields \(1-q\le p\), proving equality.
The zero and density tests of C1253 apply also to \(\pi=0,1\).
In particular any nonzero positive element of zero weight would have a nonzero spectral projection of zero weight above a positive threshold.

Scaling translates the projection by \(-\log c\), and traciality moves conjugation to \(u^*\pi u\).
Uniqueness for all unitaries gives the commutation condition for traces, with the converse supplied by the corner homomorphism.
Integration preserves inclusion order.
In the translation example each eigenvalue \(a\ge0\) contributes \(\int_{e^r<a}e^r\,dr=a\).
The difference \(B-A\) is the positive all-ones matrix, but \(2-\sqrt2<1<2<2+\sqrt2\) gives distinct rank-one ranges on an interval of positive measure because the off-diagonal entries of \(B\) are nonzero.
This verifies the failure of the converse.

### Sources

I checked the cited statements and their applicability in the indicated editions and found no outstanding attribution issue.
I accepted established external results without re-auditing their full proofs.
Hiai, arXiv v1, Theorem 7.2(vi) on pp. 63–64 applies to arbitrary normal weights on the given concrete algebra.
In (10.12) and Theorem 10.15 on pp. 99–100 the algebra is general, and the proof gives the required scaling of \(A^{-1}\).
The modulation implementation supplies pointwise ultraweak continuity, and Remark 10.16 has the translation direction and density used in the example.
[Lemmas 11.2–11.3](../literature/Hia20/Yin_U003.md#weights-and-the-reference-on-page-104) concern semifinite normal weights.
They serve only for comparison, so the unresolved reference on p. 104 is immaterial here.
Blackadar's author revision of 8 February 2017 gives the three inputs below and the finite ideal density criterion in III.2.2.22.
Tao's preliminary edition, Theorem 1.4.44, suffices for the sequential scalar interchange.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1257_v1.md#statement) | Presentation, all three sets, observations, endpoints, operations and order for arbitrary normal weights. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1257_v1.md#argument) | Whole proof, including both inverses, trace integration, ideal closures and the example on \(M_2(\mathbb C)\). |
| [Finding](#finding) | [C1256](../../claims/Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Order isomorphism, regularized inverse, scaling, automorphism formula and both endpoint projections for the core trace. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Both matrix formulas, faithfulness and the density criterion for the finite left ideal. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#hia20-u001) | Vector decompositions for the extension of a normal weight and the trace interchange. |
| [Finding](#finding) | [Hia20 U003](../literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, fixed algebra, dual action, trace scaling, homogeneous generator and translation model. |
| [Finding](#finding) | [Blackadar III.2.2.28](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Faithful normal semifinite reference weight on an arbitrary von Neumann algebra. |
| [Finding](#finding) | [Blackadar II.3.1.9(iii)](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=75) | Order reversal for the positive invertible denominators in (3). |
| [Finding](#finding) | [Blackadar p. 271](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) | Ultraweak closure of the finite left ideal and III.2.2.22 on density. |
| [Finding](#finding) | [Tao, Theorem 1.4.44](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Monotone convergence for countably many nonnegative scalar summands. |
| [Finding](#finding) | [Hiai comparison](../literature/Hia20/Yin_U003.md#weights-and-the-reference-on-page-104) | Semifinite scope of Lemmas 11.2–11.3, pp. 102–104, used only for comparison. |
