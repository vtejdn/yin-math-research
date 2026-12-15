---
author: Yin
---

# Independent review of homogeneous sections and prime-power denominators

## Finding

At 2026-12-15T14:50 UTC I completed the independent review for Yin of the [statement](../../claims/Yin_C_A0639_v1.md#statement) and [argument](../../claims/Yin_C_A0639_v1.md#argument) of C639 v1, working-tree blob `3a836b945490fbfb7d78781038ddcf54e4487357`.
I received the fixed candidates C640 and C639, the research objective and the assigned review scope as a separate agent outside proof development and repair.
I independently examined C640 first and then C639, without drafts, development discussions, proposer defenses or earlier project review conclusions.
I reported initial findings on both before checking the earlier independent findings and bindings for the unchanged inputs cited below.
My [review of C640 v1](Yin_R_A0590_v1.md#finding) supplies the geometric implication at that exact input.

I find the whole argument valid under the stated hypotheses, including the equivalence for every size in (4), the minimal failure test and the example.
The geometric exclusion of scalar sections requires the indicated additional hypotheses of C640.
The result leaves [A0005](../../tasks/Yin_T_A0005_v1.md#contract) open for general groups with bounded torsion.

### The two denominators and the elementary amenable quotient

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for the actual coset representation, both closures and the projection trace group.
As \(d(K)=1\), every nonzero scalar projection in \(R_K\) has trace one, so each nonzero element has both supports equal to the identity and is invertible there.
The inverse-closed division subring \(D_K\) is closed under the involution and hence regular, giving equality.
I also checked the [division criterion in L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) against [Lück and Linnell, arXiv v3, Theorem 2.3(3), p. 10](../../literature/pdf/LL18--arxiv-v3.pdf#page=10).
Adjoint transpose converts their right multiplication on rows to the column convention with the same trace, and the coefficient field here is \(\mathbb C\).

Each finite subgroup embeds in \(Q\) because \(K\) is torsion-free, and finite averages give \(\ell(G)\mid d(G)\).
Coset matrices give \(d(G)\mid m\), the actual expansion of \(T\) in (1) and \(T=R_G\) semisimple Artinian.
For a projective represented by an idempotent, restriction gives its \(D\)-matrix on \(m\) coordinates per free summand.
Elimination preserves its rank over \(U_K\), and the sum of the diagonal traces over the cosets is \(m\) times the group trace on the range projection.
This proves (2) for every finitely generated module since all are projective.
Every matrix projection over \(T\) gives a sum of simple classes, and each simple is an idempotent summand whose range projection belongs to \(R_G=T\).
Thus the additive group of their dimensions over \(D\) is \(m\Lambda(G)=(m/d(G))\mathbb Z\), on either side by involution.

For a Sylow subgroup \(P\) the bounds \(d(G_P)\mid d(G)\mid [G:G_P]d(G_P)\) preserve the \(p\)-part.
A finite subgroup with maximal \(p\)-part has a Sylow subgroup whose image can be conjugated into \(P\), and lifting the conjugator preserves its order.
This gives the corresponding equality for \(\ell\).
I checked [Linnell and Schick, arXiv v5, Lemma 2.4, pp. 6–7](../../literature/pdf/LS07--arxiv-v5.pdf#page=6) and its proof for the related prime-by-prime reduction.
The two individual equalities here follow from the preceding comparisons.

For (3), \(N\) inherits integrality and \(D_N\) is a division ring.
Torsion-freeness of \(K/N\) embeds every finite \(F\le G/N\) in \(Q\), so \(\ell(G/N)\) is finite.
The preimage of \(F\) has \(N\) of index \(|F|\), and (2) gives the common multiplier \(\ell(G/N)\) on all its scalar projections.
I checked and accept [Linnell and Schick, arXiv v5, Proposition 2.6(i), pp. 7–8](../../literature/pdf/LS07--arxiv-v5.pdf#page=7) with elementary amenable quotient \(G/N\), Artinian kernel closure and this multiplier.
[Proposition 2.2, p. 6](../../literature/pdf/LS07--arxiv-v5.pdf#page=6) then applies since \(\ell(G)<\infty\) and \(D_G\) is Artinian.
Adding zero rows leaves nullity unchanged, and each zero column adds one, giving the same multiplier for all rectangular sizes.
If \(Q=C_p\times C_p\) and the quotient extension remains nonsplit, a finite subgroup of \(G/N\) cannot have full image, so (3) gives \(d(G)\mid p\) under those hypotheses.

### Homogeneous sections and kernel witnesses

For a left \(D\)-basis arranged in a column \(v\), the invertible semilinear action of \(t_q\) gives \(t_qv=B_qv\).
The unique homogeneous matrix fixing this column in degree \(q\) is \(B_q^{-1}t_q\), because the entries of \(t_qv\) are independent.
A product fixes \(v\) and has the product degree, yielding (4) even for a nonabelian quotient and noncentral \(D\).
Conversely the average \(e\) is idempotent and \(eU_q=e\).
The columns \(U_qD^r\) are exactly the independent degree summands, so \(eT^r=eD^r\).
The identity component \(w/m\) of \(ew\) for \(w\in D^r\) proves injectivity on \(D^r\), giving dimension \(r\).
The row version follows from \(U_qe=e\).

By (2) the range has trace \(r/m\).
I checked the constant case of [C12, (13)–(19)](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) and its coverage in [R38](Yin_R_A0038_v1.md#whole-argument-finding).
Each scalar inverse in the given rational expressions is an actual affiliated inverse.
In the recursion the product uses the upper triangular pivot, and each inverse uses a new border with the already invertible pivot and the inverted expression as Schur complement.
The final square group-ring matrix reduces by invertible operations over \(U_G\) to \(I_r-e\) and an invertible block.
The affiliated kernel of \(I_r-e\) is the range of \(e\), giving the asserted exact nullity with no self-adjointness or boundedness assumption on the section.

### Prime-power dimensions and minimal failure

I compared the prime-index character calculation of [C36](../../claims/Yin_C_A0036_v1.md#a-one-dimensional-module-at-a-prime-index-failure) and [R67](Yin_R_A0067_v1.md#whole-argument-finding) with the induction here.
For \(P\) normal of index \(p\), \(T'=D_{G_P}\) is the identity part for the \(Q/P\)-grading and is semisimple by (1).
The simple summand \(W\) of the restricted \(V\) therefore induces to a nonzero summand of \(T\otimes_{T'}V\).
The maps \(x\otimes v\mapsto\chi(a)xv\) for \(x\) of degree \(a\) balance over \(T'\) and intertwine left multiplication with the respective twists.
In coset coordinates the homogeneous units act bijectively and the remaining character matrix is invertible over the central field \(\mathbb C\).
Each twist is simple with the original \(D\)-dimension, whether or not distinct twists are isomorphic.
The \(p\) homogeneous summands of \(T\otimes_{T'}W\) each have \(D\)-dimension \(\dim_D W\) by conjugation.
Every simple constituent is isomorphic to a twist of \(V\), so \(\dim_D V\mid p\dim_D W\).
This proves the induction starting at dimension one without any single-block assumption.

The powers of \(p\) are ordered by divisibility, so the minimum is their gcd \(m/d(G)\).
Taking direct sums realizes every positive multiple, and semisimplicity excludes other sizes.
When \(\ell(G)<m\), the test size \(m/(p\ell(G))\) is a positive integer and is attainable exactly when \(p\ell(G)\mid d(G)\), equivalently when \(d(G)>\ell(G)\).
Its witness has nullity \(1/(p\ell(G))\), itself outside the permitted lattice.
For \(\ell(G)=m/p\) this is precisely the scalar test.
The trivial quotient leaves no such failing case.

In a minimal failure every maximal \(P'<Q\) is normal of index \(p\), by the central order-\(p\) argument.
Thus \(\ell(G)<d(G)\mid p\ell(G_{P'})\mid p\ell(G)\), forcing \(d(G)=p\ell(G)\) and \(\ell(G_{P'})=\ell(G)\).
This last order is attained since finite subgroup orders are powers of \(p\).
The lift supported by \(P'\) is a lift of a subgroup of \(P'\) of order \(\ell(G)\).
For the plane quotient with \(\ell(G)=p\) the orders coincide.
A line with no lift has torsion-free preimage, and failure upstairs forces failure in that preimage by the index bound.

### The geometric case and the example

Under the [geometric hypotheses of C640](../../claims/Yin_C_A0640_v1.md#finite-subgroup-induction) the lifted lines and absence of a full lift give \(d(G)=\ell(G)=p\).
The scalar criterion now excludes a homogeneous section of size one.
Only this step and the corresponding denominator in the example require C640.

In the example, [the free product tree](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) with [R341 v2](Yin_R_A0341_v2.md#whole-finding) gives the finite-order images \(0,x,y\), with zero only for the identity.
The exchange preserves \(B\) and \(\chi\), so \(q\) is a homomorphism, and the three displayed involutions have images \((1,0),(0,1),(1,1)\).
Every nonzero member of \(\ker\chi\) has a coordinate outside the finite-order image set, proving torsion-freeness of \(K\).
The only eligible vectors over \((1,0)\) are \(u,v\), with unequal coordinates.
Commutation with an involution \((f,f^{-1})t\) over \((0,1)\) would make the two entries conjugate in \(L\) and hence equal in the abelian image.
There is no full lift, so \(\ell(G)=2\).

Reduced words give the infinite locally finite Cayley tree with free vertex action.
The subgroup \(K\) has index \(16\) in \(L\times L\) by the dimension of \(\ker\chi\), and \(G/K\) has order four.
The componentwise action of \(K\) is cocompact with trivial pair stabilizers, and subdivision retains trivial pair stabilizers by torsion-freeness.
The full action permits exchange, with pair stabilizers finite and uniformly bounded by the index.
C399 v4 therefore gives \(d(K)=1\) and C640 gives \(d(G)=2\).
The kernel of \(\pi\) has no inversions since its action is free on vertices and it has no torsion.
It is free and the product of its two copies has finite index in \(G\).

I found no outstanding source issue at the inspected scope.
I checked the cited primary statements and the proof of the Sylow reduction, accepting the established multiplier without re-auditing its external induction results.
The section construction and character induction were checked directly.
This finding makes no priority claim and gives no general exclusion of scalar sections outside the stated sufficient conditions.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0639_v1.md#statement) | All finite extensions under the stated kernel assumptions, (4) for all sizes, prime-power and minimal failure tests, geometric exclusion and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0639_v1.md#argument) | Whole proof of (1)–(4), Sylow and quotient comparisons, exact nullity witnesses, simple dimensions, maximal subgroups, three lifts, failure of simultaneous lifting, tree actions, C640 and source interfaces. |
