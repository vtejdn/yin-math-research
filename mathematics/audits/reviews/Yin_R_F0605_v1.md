---
author: Yin
---

# Independent review of the constraints from a small border

## Finding

At 2026-12-26T12:48 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [the bordered pencil claim](../../claims/Yin_C_F0601_v1.md#statement) in its version of 2026-12-26T12:44 UTC.
The reviewer had no role in developing the argument and received the fixed candidate, the indicated mathematical inputs and the review instructions, without development dialogue, defenses or prior findings.

**Verdict.** The proof establishes the claim as stated.
There is no remaining mathematical gap in this scope.
If the determinant vanishes identically, the graph and pivot hypotheses suffice for the nullity and relation conclusions.
Recovery of the full complex family and the constrained identity uses one of the two additional hypotheses.
The following checks use the notation and equation numbers of the claim.

### Elimination and the differential quotient

On the pivot sites, injectivity of the stacked column implies injectivity of \(FJ\), and surjectivity of the concatenated row followed by \(L_0\) gives surjectivity of \(L_0G\).
Thus \(X=\ker G_0\) has codimension \(f\), and the elimination \(y=-H^-Gx+Ju\) is exhaustive and unique in \(u\) for each admissible pair.
Both kernel projections in (5) are injective, including when \(f=0\).

Work over the joint rational function field in the edges and the free coordinates.
For the quotient map \(Q\) by \(\operatorname{im} F_0\), differentiation gives
\[
 Q M'\operatorname{im}dx=Q\operatorname{im} A_x.
\]
The annihilator on the quotient identifies with \(\mathcal Z'\) by pullback, so the common dimension is \(qn-f-c'\).
The kernel of \(QM'\) in \(X\) is the projected right kernel of (5), contained in \(\operatorname{im}dx\) by varying just the free coordinates.
This adds precisely \(r\) dimensions to obtain \(\operatorname{rank}dx\), giving (6).
For a left kernel vector \((z,w)\) one has \(z^{\mathsf T} M'=-w^{\mathsf T}G_0\) and \(z^{\mathsf T}F_0=0\), so \(G_0\,dx=0\) and surjectivity of \(dt\) give \(z\in\mathcal Z'\).
The edge coefficient in (7) is the reverse multiplier divided by the forward one.

### The two dimension estimates

Specialization preserves any witnessing nonzero minors or entries for a violation of the graph rank test or strict expansion.
Strict expansion and its transpose give trivial common noise kernel and full noise image span, with activity alone sufficient when \(q=1\).
In the zero-span case the number of crossing neighbors outside \(T\cup P_0\) is at least \((L/g-1)|T|>q|T|\).
The chosen columns remain independent after \(Q\), since a vector of \(\operatorname{im}F_0\) zero on \(P_0\) vanishes.
This contradicts the differential quotient estimate.

For positive span, \(k\) deficient sites in one color would give a matrix of rank at most \(q\) supported on the rectangle from those sites to the disjoint bases.
Each row annihilates its neighbors and is nonzero on at least one member of each basis, violating the strict \(k^2\) bound.
Outside the bases and the exceptional sites, the edge equations determine an annihilator on \(V^I\) since the available columns span \(V\).
This gives the lower bound \(e(|I|-dk-gk)\).
Modulo \(V^n\) the drift contributes rank \(nd'\) on \(U^n\).
The common basis derivatives, discarded sites and the whole border image increase the intersection dimension by at most \(qd+q(n-|I|)+s\).
In particular the correction \(FH^-G\) and \(F_0\) both take values in the same \(\operatorname{im}F\).
For \(d<q\) the resulting bound \(n\le q(2q^2+q+g)k+q^2+s\) contradicts the specified constants uniformly in \(s\).
For \(d=q\) one has \(e=q\), giving \(c<\beta n/4\).

Projection outside \(P_0\) is onto from \(X\), so the projected differential deficit is at most \(\operatorname{codim}_X\operatorname{im}dx=a_0\).
The coordinates at the sites of \(J_1\) are jointly algebraically independent by differentiation of a hypothetical least-degree polynomial relation in characteristic zero.
In the component estimate the size \(\tau n-o(n)\) applies just after removing \(P_0\).
After the additional \(p\le a_0<\beta n/4\) deletions the lower bound \((\tau-\beta/4)n-o(n)\) still exceeds \(4k\).
The empty-cut test leaves fewer than \(k\) sites outside a largest component on each relevant side.
Expansion already excludes \(P_0\), so the larger remaining side has size at most \(p/(L-1)\) in the bipartite case and the whole remainder at most \(p/L\) in the induced case.
Thus specialization to the class vectors costs at most \(h(1+2p/(L-1))\) parameters, one per component for each color and unordered class pair.
For solutions zero on \(J_1\), the sites lacking \(q\) neighbors there in a given color number at most \(p/(L-q+1)\), again with no cost for \(P_0\).
This verifies (8), using \(a_0\le c\).

### Reference sites and gradients

The connected class graphs on \(R\) leave at most \(h\) parameters.
For each outside site the reference columns span because every color supplies \(q\) neighbors with linearly independent site vectors and the noise images span.
After selecting independent residual equations inside \(J_1\), their coefficients involve only \(x_{E_1}\).
Comparing coefficients of \(x_i,x_l\) for interior edges and of \(x_i\) for edges into \(E_1\) gives (9) for the basis, hence by linearity for all combinations.
This comparison precedes the second set of constraints, where independence over \(\mathbb C(x_E)\) could fail.
Both selections add at most \(2h\) endpoints each, so together with \(p\le2h\) there are at most \(6h\) deletions beyond \(P_0\) from the union of the \(P_b\).
The component and cut estimates give connected nonbipartite colors on \(W\).
Vanishing of the site matrices on \(W\) implies vanishing of the solution there and then everywhere by the crossing equations and full noise image span.
This proves injectivity of \(v\mapsto S_W(v)\).

The chosen rational representatives have \(z_E^\nu\) and the site matrices rational in \(x_E\).
They give the chain rule on the actual differentials even in the presence of relations among the coordinates.
Since \(b=-(M-N)x\), differentiating \((z^\nu)^{\mathsf T}b=0\) before taking combinations eliminates the \(du\) term for \(z(v)\in\mathcal Z'\).
On \(W\) the Jacobian contribution is \(S_W(v)b_W\).
Holding \(dx_E,dv,du\) zero leaves exactly the two terms with \(N'_{WW}\) in the derivative in (10).
In particular
\[
 \operatorname{codim}dx_W(\ker dx_E)
 =a-\big(q|E|-\operatorname{rank}dx_E\big)\le a .
\]
Holding \(dv,du,dd\) zero costs at most \(c+2f\) more dimensions.
An equality to \(G_0^{\mathsf T}d\) plus a constant is needed only on \(W\setminus T\).
Restoring those omitted block rows costs \(q|T|\) scalar rows, and changing the drift back costs at most \(2s\) in rank.
Thus the right side of (10) is bounded by \(4h+5s+q|T|\).

### Uniqueness and the annihilator

Even walks transport the noise products with solution-independent multipliers.
An odd closed walk fixes their transpose sign whenever nonzero.
The off-diagonal blocks of the symmetric part belong to the common span of those products.
Applying each of at most \(q^2\) annihilating functionals gives a diagonal matrix of rank at most \(q d_n\) by decomposing the functional into at most \(q\) row-column evaluations.
Outside at most \(q^3d_n\) sites the symmetric diagonal block is in the span, and subtracting half its positive-sign coefficients from the drift in the corresponding noise directions makes the product alternating.
The shifted tuple sends \(\ker S_i^{\mathsf T}\) into \(\ker S_i\).
Strict expansion and nonvanishing of the site matrix imply invertibility there, so every active product is nonzero everywhere by transport.

Comparison at an invertible site gives a common left multiplier \(U\) with \(US_iB_j=S_iB_j U^{\mathsf T}\).
The block diagonal difference of symmetric parts in the cited comparison has rank at most \(2d_n\).
Since \((q^3+2)d_n<|W|\) eventually for \(d_n=n^{2/3}\), there is an invertible site where also \(US_iN_{ii}=S_iN_{ii}U^{\mathsf T}\).
The endomorphism pair \(U^{\mathsf T},S_i^{-1}US_i\) for the strictly expanding tuple is scalar, also over the working field by scalar extension of the complex linear system.
This proves proportionality without requiring the rank constraint to be linear.
The same comparison holds on the full graph.

The domain of \(v\mapsto[Kv]\) has dimension \(c'\), and its target has dimension \(c'-r\).
By (10), injectivity of \(S_W\) and proportionality, the kernel has dimension at most one, so \(r=1\) and the map is onto.
A preimage of a constant class, or of a class represented on at most two sites, satisfies the same small-rank comparison with respectively zero or at most two omitted sites.
It is therefore proportional to a kernel vector and its class vanishes.
This proves the constant relation assertion by descent for the constant matrix \(G_0\).
Surjectivity of the projection of \(X\) onto a given set of one or two sites rules out any nonzero differential annihilator supported there, giving the asserted algebraic independence on that projection.

### Normalization and recovery

For the left kernel, multiplying the second line of (9) by \(\alpha_{il,j}t_{\{i,l\},j}\) and summing gives \(((M-N)^{\mathsf T}z)_i=-S_i((M-N)x)_i=S_i b_i\) at sites of \(W\) with no neighbor in \([n]\setminus J_1\).
Hence \(Kv=-G_0^{\mathsf T}w\) on the required rows.
There are at most \(g n^{1/8}(n^{1/3}+2h)\) exceptional sites in \(W\), giving rank \(O(n^{11/24})<n^{2/3}\) uniformly.
Specializing the rational family while retaining a nonzero entry preserves the edge equations and the vanishing upper minors.
Proportionality to this complex specialization allows a single rescaling of the entire left kernel vector over the working field.

In case 2 the restriction of \(S_*\) is nonzero and the symmetric part restricts to a principal submatrix.
After matching the scale, the difference at an exterior site is killed by all \(B_j^{\mathsf T}\) using \(q\) linearly independent site vectors among its neighbors in \(W\) for each color.
This works even for a deficient projection.
In case 1, if every value of \(\eta_i\) occurs fewer than \(q\) times, pairing neighbors \(q\) places apart in the grouped list gives distinct values within each pair.
The determinant of the paired rows specializes up to sign to the product of the differences in these pairs.
It is therefore nonzero by joint independence on \(W\), forcing \(C_jx_l=0\) contrary to the one-site projection.
For a value occurring at least \(q\) times the corresponding equations give \(B_j^{\mathsf T}z_l=-\eta_i^{-1}C_jx_l\).
The stacked transpose noise map is injective, and independence on each pair gives the full edge equations for the resulting constant site matrices.

Adding the left equation to the right equation multiplied by \(S\) cancels the variable terms and gives both negative signs in (11).
The constant relations put \(\operatorname{im}SF_0\) in \(X^\perp\) and then make the symmetric part with \(N'\) vanish on \(X\times X\).
Substituting \(y_i=-H^-Gx_i+Ju_i\) proves (3), also with \(M(t)\) by the edge equations.
Taking \(y_i=0\) gives rank at most \(2\operatorname{codim}\ker G\le2s\), within the uniqueness bound for large \(n\).
The argument includes \(s=0\) and both invertible and zero \(H\).

### Sources and limits

The local arguments listed below supply the substantive inputs at the indicated scopes.
I found no missing external theorem or attribution needed for this proof.
The deterministic comparison uses no graph sampling assertion.
This review covers neither the other conclusions of the input claims nor finite-size probability estimates or completion of the rational-function task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0601_v1.md#statement) | All graph and border hypotheses, generic nullity, relations, projection conditions, both alternatives, identities and uniqueness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0601_v1.md#argument) | Whole proof from elimination of the border and the differential quotient through recovery of (3) and (4). |
| [Finding](#finding) | [Deficit](../../claims/Yin_C_F0601_v1.md#first) | Disjoint bases, dimension estimates and bounded deficit outside the pivot sites. |
| [Finding](#finding) | [References](../../claims/Yin_C_F0601_v1.md#reference) | Successive linear systems, independence before coefficient comparison and injectivity. |
| [Finding](#finding) | [Gradient](../../claims/Yin_C_F0601_v1.md#gradient) | Chain rule, rank bound, uniqueness and specialization on the induced and full graphs. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_F0601_v1.md#relations) | Quotient annihilator, projected independence and the left kernel normalization. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0601_v1.md#restore) | Both alternatives, all edge signs and the constrained bilinear form. |
| [Finding](#finding) | [Sparse comparison](../../claims/Yin_C_F0598_v1.md#statement) | Unbordered deterministic pencil conventions and comparison only. |
| [Finding](#finding) | [Graph properties](../../claims/Yin_C_F0598_v1.md#graph) | Rank and cut tests, component estimates and their use after excluding the pivot sites. |
| [Finding](#finding) | [First count](../../claims/Yin_C_F0598_v1.md#first) | Selection of bases, rectangle argument, image and drift dimensions. |
| [Finding](#finding) | [Bounded deficit](../../claims/Yin_C_F0598_v1.md#bounded) | Differential independence, class specialization and exceptional sites. |
| [Finding](#finding) | [Reference construction](../../claims/Yin_C_F0598_v1.md#reference) | Reference equations, rational parametrization and coefficient comparison at the independent sites. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0598_v1.md#uniqueness) | Walk transport, shifted drift, exceptional diagonal blocks and common multiplier. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition of strict expansion. |
| [Finding](#finding) | [Pairs of maps](../../claims/Yin_C_F0424_v1.md#pairs) | Duality, joint noise kernels and images, and scalar endomorphisms. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite-dimensional denominator motivation only. |
