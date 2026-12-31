---
author: Yin
---
# Commutator tails for kernel projections on a cyclic product

## Finding

At 2026-12-31T10:20 UTC I independently checked the full statement and argument of [C2723 v1](../../claims/Yin_C_A2723_v1.md#statement).
I was an isolated reviewing agent outside proof development.
I read the fixed mathematics, the relevant Task contract and the indicated input passages without prior assessments, reviews or development discussion.
I found the distributional and moment estimates and the stated equivalences valid.

### The two half-lines

The identity \(S_{\rm back}F=F S_{\rm forward}\) follows entrywise from the index sum \(i+j+1\), and the same identity holds for \(F^*\).
Thus both closed ranges are backward invariant, have equal trace by polar decomposition and have finite trace \(E\le hk\) by C2210.
The adjoint of index extraction on the negative state space inserts and then projects onto \(\overline{\operatorname{ran}F^*}\).
The discarded component lies in \(\ker F\), giving (4) with the indicated order of adjoints.

On the positive side \(Q_0XQ_0\) is injective on \(Q_0\) since \(Q_0\le\operatorname{supp}X\).
The inequality with \(YY^*\) gives full final support for \(Y\), hence full initial support since both dimensions equal \(E\).
Consequently \(D\ge Y^*Y\) is injective.
The low spectral subspace for the compression has zero intersection with the spectral space of \(X\) above \(v\) inside its support.
Dimension comparison there, and the same comparison on the equal-dimensional corners, give
\[
 b_D(v)\le b_{Y^*Y}(v)=b_{YY^*}(v)\le b_{Q_0XQ_0}(v)\le b_X(v).
\]
The two products \(T^*T,TT^*\) have equal positive laws and equal nullities by finiteness of the corner, giving the same conclusion for \(D'\).
Reflection interchanges \(F\) and \(F^*\) in the reindexed halves.
The factor \(Z^h\) restores the polynomial range and preserves the reflected kernel, while translation and reversal identify the compressed laws.
This proves (5) on both sides, including the trivial case \(E=0\).

### Norm and trace bounds

Subtracting \(\|Tx\|^2\) in the resolvent identity leaves a nonpositive term \((|z|^{2m}-1)\|Tx\|^2\).
The cross term is bounded by \(2\|D^{1/2}x\|\|y\|\) because \(T^*D'T\le D\).
The first \(m\) coordinates have squared norm \(\|D^{1/2}x\|^2\), giving (6) with \((1+\sqrt2)\sqrt m<3\sqrt m\).
In (7) the negative resolvent uses \(Z^*\) so its adjoint supplies \(Z^j\) to the right of \([Q,Z]\).
The series is dominated in norm by a constant times \(\sum_{n\ge1}nr^n\).

In block \(j\) the discarded part has rank at most \(b_{D'_+}(\delta_j)+b_{D'_-}(\delta_j)\le2 b_X(\delta_j)\) by (5), even when \(\delta_j\ge1\).
Orthogonality of both singular lists permits summation with ordinary multiplicity, and the inverse defect factors on the retained blocks together cost at most \(s_j/\delta_j\) including the singular weight.
The resulting direct sum is bounded by \(u/(36m)\) even if \(\delta_j\downarrow0\).
The outside factors therefore give norm at most \(u/4\) without any restriction on singular vectors.
Subtracting the adjoint doubles both bounds.
On the spectral space above \(u\) the difference of the discarded contribution and its adjoint is injective, which gives the factor four in (1).
An empty singular list contributes zero.

Poisson averaging gives bounded strong convergence of the operators and their adjoints.
Continuous approximation from below to the open tail and finite sums of diagonal trace evaluations give the required lower semicontinuity.
For \(v>0\) the counted indices satisfy \(c_0j\le\log(36mC_0/(uv))\).
Starting at one and integrating with \(p u^{p-1}\,du\) gives (2) by nonnegative integration, using positive mass at most \(mk\) and the unit norm bound on the commutator.
This covers all \(p>0\), atoms at zero and infinite integrals.

### The lower-bound questions

Taking the trivial subgroup in C1396 turns a rank failure into divergence in the same class, preserving finite presentation when required.
For a single base the separate integer-rank hypothesis supplies the needed input directly.
With \(a=hk+1\) and \(m=\max(1,h)\), C2210 gives an average on the support of \(X\) dominated by \(X\).
Its rational regular expression and C1093 give \(b_X\le b_{Z_m}\le b_A\) for an integral test matrix \(A\).
Zero padding preserves the positive law, and the positive logarithm is bounded by the padded order times \(\log(1+\|A\|_{\ell^1})\).
The system size and coefficient sum are computably bounded from the prescribed parameters.
This gives a bound simultaneous in \(Q\), with the tail at \(1/4\) controlled by \(4^p\) times the moment.

Conversely the two singular numbers per arc pair in C2721 obey the required decay.
Its four copies of \(d_n/2\) detect the omitted logarithm up to a bounded error per positive spectral mass for either test, with no contribution at zero.
For a square input of order \(k\) and coefficient sum \(N\) the row has width one, \(2k\) inputs and coefficient sum at most \(4(k+N^2)\).
This preserves individual and bounded-complexity quantifiers and gives effective transfer at \(p=2\).
Right cosets preserve the regular trace and the circle action for arbitrary cardinality.
The finitely presented case uses the original base.

The direct mathematical inputs match their cited scopes, and I found no missing substantive external source in this argument.
I used the cited project results at the indicated interfaces without recertifying their full proofs or source chains.
The equivalences leave the truth of the lower bounds open and supply no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2723 statement](../../claims/Yin_C_A2723_v1.md#statement) | Full estimates (1) and (2), test (3), both group classes, fixed base and effective bounds. |
| [Finding](#finding) | [C2723 argument](../../claims/Yin_C_A2723_v1.md#argument) | Whole proof including both state spaces, defects, singular lists, limit, integration and both reductions. |
| [Finding](#finding) | [C2210 compression](../../claims/Yin_C_A2210_v1.md#a-finite-compression) | Finite trace and rank bound for the height cut. |
| [Finding](#finding) | [C2210 initial segments](../../claims/Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments) | Equal dimensions and comparison before logarithmic integration. |
| [Finding](#finding) | [C2210 finite system](../../claims/Yin_C_A2210_v1.md#returning-to-integral-coefficients-on-the-base) | Integer-rank hypothesis, common support and regular expression cost. |
| [Finding](#finding) | [C1093 integral system](../../claims/Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) | Punctured counts in (1) and uniform integral realization. |
| [Finding](#finding) | [C1396 rank failure](../../claims/Yin_C_A1396_v1.md#statement) | Trivial finite subgroup with and without finite presentation. |
| [Finding](#finding) | [C2721 fixed projection](../../claims/Yin_C_A2721_v1.md#statement) | Decay (1), graph tests (2) at threshold \(1/4\) and fixed \(p>0\), and row cost. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero sum trace, individual finiteness and complexity-controlled lower bounds in the stated classes. |
