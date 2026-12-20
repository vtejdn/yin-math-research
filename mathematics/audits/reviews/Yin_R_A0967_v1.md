---
author: Yin
---

# Prescribed conjugations and the ranks of the reduced tracial graph

## Finding

At 2026-12-20T19:04 UTC I independently reviewed for Yin the full statement and argument of [C1009 v1 as registered at 2026-12-20T19:00 UTC](../../claims/Yin_C_A1009_v1.md#decision-initial).
I worked in an isolated agent context and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) available for scope.
I checked the argument and its inputs before consulting the detailed findings on the supporting results.
I received no prior review of C1009, development dialogue or author defense.

**The unrestricted rank bound, the four equivalent conditions and the pointwise trace approximation hold as stated.**
The simultaneous set may depend on the countable lists and works for both topologies.
The trace approximation is a separate assertion about finite lists of bounded words.
I found no mathematical gap.
This finding covers the graph criterion and makes no Task completion assessment.

### Central cuts and the corner test

For \(d\in D_i\) the two module identities for \(E_{Q_i}\) give \(E_{Q_i}(d)\in Z(Q_i)\).
Pairing \(x\in Q_i\) against \(d\) therefore gives the same answer as pairing \(E_{Z(Q_i)}x\) against \(d\).
Since \(Z(Q_i)\subseteq Z(D_i)\), the two expectations on \(Q_i\) agree as claimed.
For a central projection \(e\in Q_i\),
\(\tau(e b_i(s))=\|e s^\circ\|_2^2\).
Consequently any abelian central summand misses every support in (1), and the complement of the join cuts every generator down to \(D_i\).
The projections \(p_i\) are central also in \(N_i\), giving the asserted two-sided support for centered letters.
These arguments allow arbitrary joins, including the empty join.
If \(p=0\), both evaluations coincide on all the leaves and no corner trace is needed.

For \(p\ne0\), commutation with the nonzero block units eliminates all off-diagonal entries.
In block \(i\) an element supported on \(p_i\) commuting with \(p_iQ_i\) commutes with all of \(Q_i\), so the relative commutant is exactly \(D^\circ\).
For a nonzero \((i,j)\) entry \(h\) of an intertwiner, restricting to source block \(i\) gives \(xh=h\psi_j(x)\) with \(h=h\psi_j(e)\) for that source unit \(e\).
The polar part \(u\) satisfies the same relations since \(h^*h\) commutes with the image.
The kernel of \(x\mapsto xuu^*\) is a central summand of \(eQ_ie\) by normality.
On the complementary central cut \(z\) we have \(zu=u=u\psi_j(z)\), both support commutations and faithfulness on the range.
In particular \(\psi_j\) is injective there, with target unit \(\psi_j(z)\) in \(p_jD_j\).
Conversely one such pair gives the block intertwiner by using just that entry.
This checks the two-sided corner convention including \(i=j\).

### The two rank inequalities

All vertex maps preserve the summed matrix ranks since each is a normal trace-preserving inclusion followed, on the internal leaves, by conjugation.
Spectral cuts transport supports to the affiliated algebras and the conjugations fix the entire edge rings.
Thus the internal maps induce competing ranks on the same abstract presentation.
In C987 (2) full affiliated edge rings give all projections on both sides, and the same linearization shift applies to every rectangular matrix.
This proves the upper bound without condition 1.

Under 1, each reduction by an edge term removes at least one leaf occurrence and is valid in both evaluations.
In a surviving nonempty reduced word the only internal returns at the central vertex are between equal consecutive labels, exactly where the separating coefficients are centered.
This uses distinct leaves even for repeated algebras.
With \(m=\sum_i\tau(p_i)>0\) the corner trace is the summed trace divided by \(m\).
Its expectation onto \(D^\circ\) discards off-diagonal blocks and on the diagonal sends \(p_i x p_i\) to \(p_i E_{D_i}(x)p_i\).
Hence all \(2l-1\) interior coefficients of the length \(2l\) test are centered.
C1004 applies with \(f=p\), the sole target \(D^\circ\), and the identity and the finitely many closing blocks among the endpoints.
The last block uses \(a_l a_0\) in that order.
Cyclicity and the leaf supports recover the internal trace divided by \(m\), also for \(l=1\).
The bound on the expectation in trace norm controls its scalar trace, so one tuple suffices for each finite list and tolerance.

The Gram measures of a fixed bounded matrix have common compact support and total mass equal to its width.
The trace limits of the Gram powers give weak convergence there by uniform polynomial approximation.
Continuous functions increasing to the indicator of the positive half-line give the stated lower limit inequality, including an atom at zero.
For an affiliated word the sum of ranks of discarded tails over all occurrences bounds the rank error in either evaluation, uniformly in the tuple.
Truncating first and then letting this error tend to zero proves 2.

### Simultaneous attainment and the two closures

Only the active \(p_iQ_i\) need small projections.
C1004 excludes abelian corners of the diagonal algebra under 1 and gives dyadic partitions inside each nonzero block.
For a coordinate difference \(H_i\), the directions \((H_i e+eH_i)/2\) lie in its prescribed real space, sum to \(H_i\) and have ambient rank at most \(2\tau(e)\).
The algebraic sublevel argument in C975 needs no diffuseness of the rest of \(M\).
In [C128](../../claims/Yin_C_A0128_v1.md#statement) arbitrary finite tracial coefficients are allowed after the common left weight, whose affiliated inverse preserves rank.
For \(k\) scalar slots including any conjugate slots, at most \(k\) independent perturbation parameters are lost after fixing the coefficients.
Deleting those directions at both tuples costs at most \(2Ck\delta\) in the notation of C975.
This can be made smaller than the witness margin, uniformly on the compact ball.
The countable field of defining equations precedes all parameter choices, so the exceptional set is common to the ball.

By [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) and [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) the rank inequalities are jointly open for strict lower bounds, and imposing them on a compact ball preserves openness.
Rational thresholds and balls suffice since each strict excess persists for one witness on a neighborhood.
The finite product of the real norm spaces is complete, so Baire applies to the countably many templates on the combined alphabet.
Each regular coefficient occurrence has separate witnesses with unique output, leaving a constant extra kernel dimension when the input vanishes.
The sum of approximation errors counted over all coefficient occurrences bounds the errors in both the value and the supremum.
Normal tracial inclusions preserve relative inverses and ranks, so the combined closure contains all the separate \(E_i\) and \(E_0\).
The [relative inverse estimate of C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) uses just the support identities and ensures regularity after rank closure.

Extending each selfadjoint by zero gives the ordinary Cayley transform, with unique solutions for the inverse equations and identity on the complement.
In the active groups the image is norm dense by the spectral gap perturbation.
Lower semicontinuity then gives the full suprema on the norm dense set of maximizers obtained by this transform.
The countable unitary conditions containing that set are open also in measure, so their intersection is dense in both topologies.
Restoring the unused unitary groups preserves both conclusions since the two central components vary independently and the inactive action on the leaf is trivial.

For the matched expressions the projected output dimension is the full system kernel dimension less that with output constrained to zero.
Both are determined by word ranks, including for [affiliated inputs](../../claims/Yin_C_A0973_v1.md#projections-of-polynomial-systems).
Testing differences gives the isomorphism fixing \(E_0\).
As in C977, every rank-Cauchy sequence is measure-Cauchy by cutting to kernels of differences.
Lower semicontinuity passes the eventual rank bounds to its measure limit.
This proves rank completeness on each side under finite trace alone and gives inverse extensions by continuity of the operations.
Conversely a single matrix fits into countable lists, so 3 gives 2, and a scalar of reduced rank zero vanishes by faithfulness, giving 4.

### The quadratic obstruction

The source projection \(q_0\) must meet some central support \(c\) in (1), so \(q_0c\) is a nonzero projection.
For \(i=j\) a noncentral \(q_0c\) has a nonzero off-diagonal block across it.
The two polar supports give the required \(q\le q_0c\) and its equivalent copy in \(p_i-q\).
If \(q_0c\) is central, its nonabelian summand supplies a noncentral projection and the same two supports inside it.
Since \(w_0w_0^*\) commutes with the source corner and represents it faithfully, \(q w_0\) has nonzero range projection \(q w_0w_0^*\).
Its initial projection \(r\) commutes with \(\psi(qQ_iq)\) and \(w^*xw=r\psi(qxq)\).
This proves (2) by the two outside \(r\)'s even if \(r\) fails to commute with \(a\) or \(z\).

For \(i=j\), if \((p_i-q)r=0\) then \(r\le q\), so the partial isometry starting at \(q\) has \(ar\ne0\).
Otherwise \(a=p_i-q\) works.
Both give \(qa=0\).
For \(i\ne j\) the identity suffices, and in all cases \(p_j ar=ar\).
The join in (1) therefore supplies \(t\) with \(s(b_j(t))ar\ne0\), where \(s(B)\) denotes support.
The means are fixed bounded coefficients and the commutator uses at most two letters even when their labels coincide.

In \(R^*L\) the successive separators are \(wa^*,arw^*=aw^*,wa^*\).
For the same leaf, \(\tau(dwa^*)=\tau(a^*qdw)=0\) for \(d\in D_i\), and the other separator is its adjoint.
For distinct leaves no such centering is required.
The tree rule gives \(\tau(R^*L)=0\).
In
\[
 L^*L=r a^* Z^*(a w^*)Y^* S Y(w a^*)Z a r
\]
the same two outside separators handle both the centered part of \(S\) and the centered remainder after collapsing the middle pair.
Commutation of \(Y\) with \(D_i\) gives \(E_{D_i}(S)b_i(s)\) for that pair.
The final two \(Z\) letters give \(E_{D_j}(H)b_j(t)\) in the same way, yielding (3) after cycling.

For a positive \(B\), faithfulness gives \(s(E_D B)\le d\) exactly when \(s(B)\le d\) for any projection \(d\in D\), by testing \(\tau((I-d)B)\).
Thus \(E_{D_i}(S)b_i(s)\) is positive with support at least \(S\) since the two factors commute and both supports contain \(S\).
Its compression by \(w\) has kernel \(\ker w\), hence support \(r\).
The square root of that compression has dense range in the range of \(r\), so multiplication by \(a\) gives the same closed range as \(ar\).
Consequently the expectations of \(H\) and \(ara^*\) onto \(D_j\) have a common support \(P\) majorizing \(\operatorname{lp}(ar)\).
Centrality gives \(s(E_{D_j}(H)b_j(t))=P s(b_j(t))\ne0\) by the choice of \(t\).
This support is under \(P\), so the product of the two positive square roots in the trace pairing is nonzero.
Its squared \(L^2\) norm is the strictly positive trace in (3).
Orthogonality now gives \(L-R\ne0\), contradicting 4 and proving necessity.

### Source coverage

I found no unresolved source input at these uses.
I used [Pop14 U001](../literature/Pop14/Yin_U001.md#pop14-u001) for the convention in the second text of arXiv v3, printed p. 7, and checked the corresponding corner and full-support uses against [R962](Yin_R_A0962_v1.md#finding).
Neither arbitrary-corner lemma is needed.
I checked the full-edge comparison against [R945](Yin_R_A0945_v1.md#finding) and the parameter, Baire and unitary arguments against [R933](Yin_R_A0933_v1.md#finding), including its [source checks](Yin_R_A0933_v1.md#source-coverage).
I accepted the recorded statements of FK86 §§1.2 and 1.4–1.5 for finite trace and [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses in the proper regular affiliated rings.
I used the existing source inspections and did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1009_v1.md#statement) | All families, the unconditional rank bound, the four equivalent conditions including both topologies and both closures, and approximation of bounded traces. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1009_v1.md#argument) | Whole argument including central and block cuts, trace realization, affiliated truncation, simultaneous maximization and the quadratic obstruction with equal or distinct labels. |
| [Finding](#finding) | [C1004](../../claims/Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Polar restriction, halving and simultaneous alternating tests at the block unit with arbitrary endpoints. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Trace pairing and immediate returns in the reduced tree. |
| [Finding](#finding) | [C987](../../claims/Yin_C_A0987_v1.md#two-ranks-on-one-presentation) | Equality of reduced and greatest ranks on the full affiliated presentation, including rectangular matrices. |
| [Finding](#finding) | [C975](../../claims/Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Finite direction argument, compact parameter balls, coefficient extensions and Cayley substitution in the prescribed spaces. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions with unique outputs and ranks from projected solutions. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness and extension by continuity in finite tracial algebras. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Least majorant in the subalgebra and the support of a positive expectation. |
| [Finding](#finding) | [Pop14](../literature/Pop14/Yin_U001.md#pop14-u001) | Section 1.5 in the second arXiv v3 text, including faithfulness on the range of the intertwiner. |
