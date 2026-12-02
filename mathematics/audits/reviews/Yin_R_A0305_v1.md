---
author: Yin
---
# Independent review of support rigidity and finite current orbits

## Review context

Review performed at 2026-12-02T07:27 UTC for Yin by a separately assigned proof-review agent.
The fixed review object is [L86 v1](../../ledger/Yin_L_A0086_v1.md), dated 2 December 2026 in its scope section and inspected in the working copy based on commit 66e1693c2bf6a1a3950e578924dbc499d4a02118.
The review covers the complete exploration, including every displayed identity, minimality comparison, construction, control and limitation.
The reviewer did not participate in developing this exploration and received no development conversation, author explanation or previous conclusion about its new deductions.
No development draft or strategy summary was read.

The same reviewer's [R302 finding](Yin_R_A0302_v1.md#whole-finding) is reused at its actual C378 scope: polynomial preservation, the exact nonnormality criterion and the finite coefficient-rank test.
The [accepted C378 decision](../../claims/Yin_C_A0378_v1.md#decision-reviewed-transformations) was checked against that unchanged mathematical interface.
None of L86's new support obstructions, minimality deductions, square-zero spectral constructions or controls is assigned retrospective coverage by R302.
They were checked independently in this review.

The [C95 fixed-group equivalence](../../claims/Yin_C_A0095_v1.md#statement) is used with its [existing independent finding](Yin_R_A0131_v1.md#whole-finding), after checking the torsion-free scalar hypotheses and the same-group square-zero construction in its argument.
The C103 comparisons were checked against the exact [v1 statement](../../claims/Yin_C_A0103_v1.md#statement), [v2 statement](../../claims/Yin_C_A0103_v2.md#statement), their selected decisions and their existing R139 findings.
This reuse does not re-audit those Claims or their external source proofs.
The [Ope26g source unit](../literature/Ope26g/Yin_U001.md#ope26g-u001) is inspected only for the stated conditional trace interface and its recorded evidence boundary.
This review neither audits nor accepts the preprint's support theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Scope](../../ledger/Yin_L_A0086_v1.md#scope) | Actual scalar group-ring setting, cubic hypothesis when C378 is invoked, and exploration status. |
| [Whole finding](#whole-finding) | [Universal descent](../../ledger/Yin_L_A0086_v1.md#universal-descent) | Both fixed-group equivalences and the minimum-support argument. |
| [Whole finding](#whole-finding) | [Abelianization](../../ledger/Yin_L_A0086_v1.md#abelianization) | Equations (1)--(4), actual support subgroup, fiber sums and exterior ranks. |
| [Whole finding](#whole-finding) | [Square-zero abelianization](../../ledger/Yin_L_A0086_v1.md#square-zero-abelianization) | Equation (5), fiber multiplicities and its exact limitation. |
| [Whole finding](#whole-finding) | [Character extraction](../../ledger/Yin_L_A0086_v1.md#character-extraction) | Equations (6)--(9), minimum square-zero support, free abelian rank and kernel-group pair. |
| [Whole finding](#whole-finding) | [Minimality comparison](../../ledger/Yin_L_A0086_v1.md#minimality-comparison) | Distinction between all three minimalities and the actual C103 comparison. |
| [Whole finding](#whole-finding) | [Square-zero currents](../../ledger/Yin_L_A0086_v1.md#square-zero-currents) | Equations (10)--(12), preservation and the exact spectral-measure identity. |
| [Whole finding](#whole-finding) | [Finite orbit](../../ledger/Yin_L_A0086_v1.md#finite-orbit) | All three equivalent conditions, explicit matrix units, augmentation, trace bounds and converse. |
| [Whole finding](#whole-finding) | [Conditional trace](../../ledger/Yin_L_A0086_v1.md#conditional-trace) | Only the implication from (17), its scalar application and the stated source-evidence boundary. |
| [Whole finding](#whole-finding) | [Infinite orbit](../../ledger/Yin_L_A0086_v1.md#infinite-orbit) | Full column rank of C378's C matrix, equation (18) and the distinction between the two orbits. |
| [Whole finding](#whole-finding) | [Leading coefficients](../../ledger/Yin_L_A0086_v1.md#leading-coefficients) | Empty singleton premise, normal derivations, equation (19), full exterior rank and the extra cubic restriction. |
| [Whole finding](#whole-finding) | [Torsion-free control](../../ledger/Yin_L_A0086_v1.md#torsion-free-control) | Group law, normal forms, all displayed coefficients, infinite orbit and failure of the cubic equation. |
| [Whole finding](#whole-finding) | [Research consequence](../../ledger/Yin_L_A0086_v1.md#research-consequence) | Exact unresolved alternatives and absence of an original-task completion claim. |
| [Whole finding](#whole-finding) | [C378 accepted input](../../claims/Yin_C_A0378_v1.md#decision-reviewed-transformations) | Reuse of the precise transformation and finite-rank interface previously checked in R302. |
| [Whole finding](#whole-finding) | [C95 statement](../../claims/Yin_C_A0095_v1.md#statement) | Accepted fixed torsion-free scalar equivalence and square-zero witness route; no broader new review. |
| [Whole finding](#whole-finding) | [C103 v1 statement](../../claims/Yin_C_A0103_v1.md#statement) | Comparison with geometric inclusion-minimality, independently translated factors and the common subgroup's finite abelianization. |
| [Whole finding](#whole-finding) | [C103 v2 statement](../../claims/Yin_C_A0103_v2.md#statement) | Comparison with the existing product-set and socle improvement, not a new proof of those bounds. |
| [Whole finding](#whole-finding) | [Ope26g source boundary](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Recorded conditional implication and unnormalized trace convention only; support-theorem proof excluded. |

## Whole finding

The complete exploration is supported at its stated unconditional and conditional scopes.
No mathematical gap was found in the support obstructions, character extraction, spectral equivalence, matrix-unit construction, rank reductions or explicit control.
The trace-based exclusion remains a conditional result with hypothesis (17).
This finding makes no Claim assessment or Task-completion decision and supplies no verdict on the separate source-proof audit.

### Universal descent and abelianization

For a fixed group, the support cardinalities of hypothetical nonnormal cubic solutions form a nonempty subset of the positive integers whenever any such solution exists.
A minimum therefore exists.
C378 keeps a polynomial-current output cubic; its asserted nonnormality and proper-subset support contradict that minimum.
If there is no nonnormal cubic solution, the universal descent statement is vacuous.
The accepted C95 equivalence turns these two implications into precisely the fixed torsion-free domain assertion.
The same reasoning applies to nonzero square-zero witnesses because the later calculation (11) keeps their outputs square-zero and every nonzero square-zero bounded operator is nonnormal.
C95 supplies such a witness in the same torsion-free group from a zero-divisor pair; no passage to a different free product is required.

The abelianization map is an algebra homomorphism, so it kills \(H\) and every \(E_n\) with \(n\ge1\).
All computations take place in the actual support subgroup \(\Lambda\); no extension of its characters or quotient map to an ambient group is needed.
Distinct group elements of \(\Lambda_{\mathrm{ab}}\) are linearly independent even when that abelian group has torsion.
Thus pairwise distinct abelianized support labels give the stated injectivity on their span, proving (2).
If a proper subset omits one label of \(D\), that label has a nonzero coefficient and forces \(p(0)=0\), hence \(F=0\).
The fiber formula (3) is the corresponding coefficient identity without injectivity.
Deleting a fiber whose original sum is nonzero forces all output fiber sums to vanish; a nonzero output then needs at least two labels in one surviving fiber.
This is necessary information only.

A nonzero polynomial relation among \(D,TD,\ldots,T^ND\) would express the highest iterate in terms of earlier ones, and applying \(T\) repeatedly would keep the whole cyclic span finite dimensional.
Thus an infinite-dimensional orbit has linearly independent initial segments.
Under (2), a current supported in \(S\) has no coefficient in those independent positive iterates, giving the constant-polynomial kernel of dimension one.
For a proper subset even the constant coefficient vanishes, giving the zero kernel.
Rank-nullity proves both ranks in (4), including \(N=0\).
No rank formula is asserted in the finite-dimensional case.

For square-zero \(D\), its abelianized image is square-zero in a commutative star algebra of bounded operators.
It is normal there, so it is zero.
This proves (5) for arbitrary groups, including abelianizations with torsion.
Every occupied fiber must contain at least two nonzero coefficients if its sum is zero.
Consequently the distinct-image obstruction cannot itself furnish a nonzero square-zero example.

### Character layers and the three minimalities

A real character is additive on products.
Among the finitely many occurring degrees, only a highest-highest pair can attain \(2h\).
Therefore the \(2h\) component of \(D^2\) is exactly \(D_h^2\), with no cancellation from other layers.
The layer is nonzero by its definition, and two or more degrees make its support strictly smaller.
The analogous minimum-degree argument is valid as well.
This checks (6) without a singleton-layer or group-order hypothesis.

For a minimum-support nonzero square-zero element in the fixed ambient algebra, every character must consequently be constant on the support.
The support generates the finitely generated group \(\Lambda\), so its abelianization has a finitely generated free quotient.
Real functionals separate distinct points in its realification, forcing all support labels to have the same free image.
That single common image generates the entire free quotient, so its rank is at most one.
In rank one it is a primitive integer generator, with sign chosen to give (8); in rank zero every real character vanishes.
This proves (7)--(8) and does not eliminate torsion in the full abelianization or its separate fiber constraints.

Writing \(D=gP\) gives \(D^2=g^2(g^{-1}Pg)P\).
The character of each label in \(P=g^{-1}D\) is zero, and the kernel is normal in \(\Lambda\), so both nonzero factors in (9) belong to its group algebra.
Their finite supports generate a finitely generated subgroup, which remains torsion-free when the ambient group is torsion-free.
No support-size or generator-count decrease follows from this step.

C103's actual hypothesis is geometric inclusion-minimality over all coefficients on two independently chosen supports.
Its separate translations preserve the zero product and put the identity in both supports; the common generated subgroup and its finite abelianization are exactly the stated accepted conclusions.
The v2 comparison accurately records the sharper numerical bounds.
Choosing such a smaller pair from a hypothetical zero product need not retain equality of the factors, a square-zero element, or a genuine-adjoint cubic equation.
Conversely minimum square-zero support and minimum nonnormal cubic support are different assumptions, even though every nonzero square-zero element is a nonnormal cubic solution.
L86 uses each minimum only in its appropriate argument and makes no inference identifying all three.
The finite-abelianization result for the separately normalized pair is not assigned to the original square-zero support subgroup.

### Square-zero currents and their measures

From \(D^2=(D^*)^2=0\), direct multiplication gives \(BC=CB=0\), \(BD=DC=0\) and \(CD=DB\).
In particular \(T(DB^n)=DB^{n+1}\) for all \(n\ge0\), including the case \(n=0\) where \(DC=0\) is used.
This proves (10).
Since \(BD=0\), the identity \(p(B)D=p(0)D\) gives \((Dp(B))^2=p(0)D^2p(B)=0\).
There is no claim that an arbitrary translation of a square-zero element remains square-zero.

The trace inner product gives
\[
 \langle DB^n,D\rangle_2=\tau(D^*DB^n)=\tau(B^{n+1}).
\]
The spectral measures of the bounded operators involved are supported in a common compact real interval.
The measure \(t\,d\nu_B(t)\) is positive because \(B\ge0\), and its moments are exactly the displayed quantities.
Polynomial density therefore proves equality with \(\mu_D\), including the total mass at \(n=0\).
The zero atom is killed by the weight \(t\), independently of the size of \(\nu_B(\{0\})\).
This does not remove positive spectral values approaching zero.

### Finite orbit, polynomial projections and matrix units

Finite orbit is equivalent to a nonzero polynomial relation by (10) and the cyclic recurrence.
For such \(q\), the positive operator \(B|q(B)|^2\) has trace \(\|Dq(B)\|_2^2\).
Faithfulness turns zero trace into zero operator.
Continuous functional calculus then says \(t|q(t)|^2=0\) on the full spectrum of \(B\), placing its positive spectrum among the finitely many positive roots of \(q\).
Conversely, a polynomial vanishing at all positive spectral values gives zero \(B|q(B)|^2\) and therefore \(Dq(B)=0\).
Equivalently, \(D\) kills the zero spectral projection because \(D^*D=B\).
These arguments concern the full spectrum, not merely a list of eigenvalues seen by an unfaithful state.

For nonzero \(D\), the finite positive spectral set is nonempty.
Each \(p_\lambda\) interpolates the value one at \(\lambda\), zero at all other positive spectral points and zero at zero.
Hence \(P_\lambda\) is a nonzero orthogonal projection.
It is a polynomial in the actual finite-support element \(B\), so no completion is needed to place it in \(\mathbb C[G]\).
The vanishing constant term and \(BD=0\) give \(P_\lambda D=0\).

Suppressing the subscript, the relations \(W^*W=P\), \(WP=W\), \(PW=0\) and \(W^2=0\) follow directly from the definition and \(BP=\lambda P\).
They give \(Q^2=Q=Q^*\), \(QW=W\), \(WQ=0\), and \(PQ=QP=0\).
Together with their adjoints and \(WW^*=Q\), these are all matrix-unit products for the stated order \(Q,W,W^*,P\).
Neither \(P\) nor \(Q\) is zero, and traciality gives equal strictly positive traces.

Augmentation is an algebra and star homomorphism on the original group algebra.
Since \(\varepsilon(D)^2=0\) in \(\mathbb C\), one has \(\varepsilon(D)=0\), then \(\varepsilon(B)=0\), \(\varepsilon(P)=p_\lambda(0)=0\), and \(\varepsilon(W)=\varepsilon(Q)=0\).
Thus the orthogonal sum \(P+Q\) is a projection different from the identity.
Its nonzero positive complement has positive trace by faithfulness, proving \(2\tau(P)<1\).
This establishes the strict upper endpoint in (16), not merely \(\tau(P)\le1/2\).
All four matrix units have finite support in the original scalar algebra.

Conversely, for a nonzero star matrix-unit system, \(D=e_{12}\) has \(D^2=0\), \(H=e_{11}-e_{22}\), and \([H,D]=2D\).
Thus \(TD=D\), proving the converse existence implication.
An arbitrary nontrivial idempotent has not been shown to contain such a system, and no such implication is used.

### Conditional trace and infinite orbit

The matrix version of (17) uses the unnormalized extension of the canonical trace, as stated in the cited U.
Its application here already takes \(q=1\): the constructed projection has augmentation zero but strictly positive canonical trace.
Thus (17) excludes the finite-orbit square-zero branch in any group satisfying that additional assumption.
No proof that all torsion-free groups satisfy (17) enters this argument.
The U records the deduction from the source support theorem and explicitly leaves that theorem's proof outside its inspection; this review preserves that boundary and does not anticipate the separate source audit.

In the infinite-orbit square-zero case, each nonzero coefficient vector gives a nonzero current by independence.
Equation (11) makes this output square-zero and therefore nonnormal.
The accepted C378 equivalence then gives \(C_Na\ne0\) for every \(a\ne0\), so \(\operatorname{rank}C_N=N+1\).
The stacked matrix in C378 consequently has full column rank, and its strict rank inequality reduces exactly to (18).
This argument does not infer a deficiency of \(B_{N,R}\); that deficiency is the remaining obligation.
The finite orbit of \(D^*\) under \(\operatorname{ad}_D\) arising from the cubic equation has neither the same operator nor the same cyclic vector as the \(T\)-orbit here.

### Leading coefficients and the scalar control

Each homogeneous part of \(H\) is the displayed sum of commutators and has augmentation zero.
A nonzero single group monomial has nonzero augmentation, so the discarded singleton premise is indeed impossible.
This observation does not require the cubic equation or torsion-freeness.

If \(A\) is normal, \(\operatorname{ad}_A=L_A-R_A\) is a bounded normal operator on the tracial Hilbert space: the left and right actions commute with each other and their adjoints.
For every positive integer \(n\), the spectral theorem gives \(\ker(\operatorname{ad}_A)^n=\ker\operatorname{ad}_A\).
Thus \([A,P]\ne0\) keeps every positive iterate on \(P\) nonzero; the zeroth term is \(P\ne0\).
The highest degree \(h+n\delta\) is attained only by using the highest layers at each step, so the resulting coefficient is exactly \(2^{-n}\operatorname{ad}_A^n(P)\).
This proves (19), not just an upper degree bound.

When \(\delta>0\), distinct current indices have strictly increasing highest degrees.
A polynomial of positive degree therefore has an uncancellable coefficient above every degree in \(\operatorname{supp}D\).
Only constant currents can stay inside that support, and no nonzero coefficient vector can have output in a proper subset.
This proves full column rank of each such exterior matrix, including the constant-only case.
This coefficient statement itself does not require a cubic input.
For a cubic input, the top degree of \([D,[D,H]]\) gives \(\operatorname{ad}_P^2(A)=0\).
If \(P\) is also normal, the same normal-kernel argument gives \([P,A]=0\), contradicting the test's premise.
L86 therefore correctly withholds any inference that the cubic equation supplies those extra leading hypotheses.

For the displayed integer-coordinate group, associativity follows because both bracketings have third coordinate
\[
 c+c'+c''+ab'+ab''+a'b''.
\]
The stated inverse is correct.
Projection onto the first two coordinates eliminates finite order unless \(a=b=0\), after which the third coordinate eliminates it as well.
The form \(z^c v^b u^a\) has exactly coordinates \((a,b,c)\), proving uniqueness, infinite order of \(z\), and the relation \(uv=zvu\).
The three support labels generate this group, since \((zu)u^{-1}=z\).
Also \(z=[u,v]\), so \(u\) and \(zu\) have the same abelianized image.

The normal terms \(fu\) and \(v\) contribute no self-commutator separately.
From \(uv^{-1}=z^{-1}v^{-1}u\), the highest layer is precisely \(A=f(z^{-1}-1)v^{-1}u\).
Writing \(k=z^{-1}-1\), direct multiplication gives
\[
 AP=f^2k\,v^{-1}u^2,\qquad
 PA=f^2kz^{-1}v^{-1}u^2,
\]
and hence \([A,P]=-f^2k^2v^{-1}u^2\).
The central Laurent coefficient is nonzero, and uniqueness of normal forms prevents coefficient collapse.
The central coefficient commutes with the unitary factor and its adjoint, proving normality of \(A\).
Thus all actual hypotheses of the conditional leading test hold and imply an infinite current orbit.

The highest degree in the cubic expression is three and can arise only from the three \(fu\) factors and the degree-zero adjoint \(v^{-1}\).
Successive commutation multiplies its coefficient by \(fk\), giving exactly \(f^3k^3v^{-1}u^3\ne0\).
The control is therefore not cubic.
It refutes finite-orbit inference from finite scalar support alone, while leaving any assertion specifically restricted to hypothetical nonnormal cubic solutions untouched.

### Retained limits

All conclusions of L86 can be used with their displayed hypotheses.
The three minimality arguments remain distinct, the matrix units remain inside the original scalar group algebra, and the source trace exclusion remains conditional.
No universal polynomial support decrease, torsion-free zero-divisor counterexample, unconditional finite-orbit exclusion through Ope26g, or resolution of A0002 is established.
The complete review supports those limitations as well as the positive deductions.
