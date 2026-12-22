---
author: Yin
---

# Comparing a free sum with one change of inputs and selecting equal kernel dimensions

## Finding

At 2026-12-22T18:12 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1292_v1.md#statement) and [argument](../../claims/Yin_C_A1292_v1.md#argument) in the working revision registered at 2026-12-22T18:09 UTC for Yin.
I was a separate agent with no role in developing the proof.
For this initial review I received the open Claim and the permitted input scope, then read the mathematical dependencies and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) at their uses.
I had no proposer discussion, defense or earlier review of this Claim.

I find the argument valid throughout, with the common input unit \(I\) in the two realizations and the Task's sum of canonical group traces in the matrix group case.
These conventions matter.
A further input summand outside a nonunital copy would contribute an extra multiple of \(\log s\) in (1), and arbitrary trace rescaling would change the integer lattice for \(d_0=1\).
This finding concerns the comparison and its selection and finiteness consequences only.
It gives no general lower bound or completion verdict for A0006.

### Logarithms in the two realizations

I checked [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) through [C515 (4)](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
For every \(s>0\), the expectations of \(R=(T+sI)^{-1}\) dominate \((\|T\|+s)^{-1}I\).
Thus the interior identity at \((-s+i\varepsilon)I\) admits the indicated norm limit and inversion, even over an infinite dimensional base.
The order bound gives \(H_i\ge sI\), and the sum identity gives the other bound \(H_i\le C\).
The traced derivative of the right side of (4) is \(\mathrm t(C^{-1}(H_1'+H_2'-C'))=\mathrm t(R)\).
Dividing the arguments by \(s\) at infinity fixes the integration constant.
No assumption on the expectation of the kernel enters.

Pairing \(D_i^{-1}\) with every element of the common base determines its expectation separately in each copy.
This also preserves each \(\ell(D_i)\) and works after tensoring with a tracial state.
In (5) the positive difference before taking logarithms is \(H_1-sI+F^*H_2F\).
The two Gram operators used there have the same positive spectral law, and the added identity makes their kernel contribution zero in the logarithm.
All congruences use bounded invertibles.
Centrality of \(e\) in the base and the support of \(A_2\) give \(D_2=C\) on the complementary block.
On \(e\), cycling \(F^*CF\le\|F\|^2 eC\) against \(D_1^{-1}\) costs at most \(n_0\|F\|^2\) by (4).
The other term contributes \(n_0\), so Jensen with the corner trace divided by \(n_0\) gives exactly (1).
The zero corner contributes zero.

On bounded spectral intervals \(\log(x+s)/\log s\) is uniformly bounded for sufficiently small \(s\) and tends to the indicator of zero.
The negative divisor reverses (1).
At equality of kernel dimensions the common atom cancels, and the off-zero integrals decrease to twice the respective omitted-zero logarithms, allowing \(-\infty\).
This verifies the direction and the factor in (2), including rectangular factorizations.

### The rank formula and the stopping bound

For a trial \(W\) with image span \(V\), rank and nullity on its amplification give
\[
 d(W)-d(V)\le d(\ker(Z|_W))\le\mathrm t(p).
\]
Equality forces the restricted kernel to contain all of \(p\) by faithfulness.
The same faithfulness applied to a complementary compression of \(p\) gives \(P_{W_F}=s(E_0(p))\).

The signed deletion defining \(D_j'\) is isometric on the basis words ending in \(g_j\).
On nonempty words left multiplication by a positive generator preserves the deletion rule, including full cancellation of a single negative letter, when both terms vanish.
On the empty word the negative sign gives the positive vacuum projection in the commutator.
For \(W=W_F\), deletion preserves the amplified domain, so \(qZ|_W=0\) and \(Zp=0\) kill the two terms separately.
The inserted vacuum projection makes the vacuum matrix entry exactly \(E_0(q)B_jE_0(p)\), also for rectangular \(B_j\).
Its vanishing and the dense range on \(W\) force \(E_0(q)\) to vanish on the entire closed span \(V\).
As \(q\) is supported there, faithfulness gives \(q=0\).
This proves attainment and minimality in (6), including the empty list with \(V=0\).

Each \(u\) commutes with the entire base because it is supported on the central block \(e\) and commutes with \(e\mathcal B\).
If no member enlarges \(V\), the closed span of all \(uW\) reduces the family by product and adjoint closure.
Its projection is a join of range projections in the corner algebra and hence belongs to \(e\mathcal B\) by the commutant hypothesis.
Adjoining \(I-e\) gives \(Q\supseteq W\) with \(X_2 Q=V\).
The kernel of the first restriction in \(Q\) contains \(W\), and the ranks of both restrictions are read from \(P_Q A_i P_Q\).
Their transfer to the free realization permits the intersection estimate there, contradicting excess nullity.
Appending the indicated member decreases the objective strictly at the old least maximizer and weakly everywhere.
Unchanged nullity therefore forces strict growth of the least maximizer.
Only the states before equality need counting, with \(1\le d_0\alpha\le d_0d(W)\le b\).
Thus at most \(b(b+1)/2\) additions are needed, also when there are no excess states.

### The lattice and source scope

The join over the free group has scalar second-factor slices because the Fourier coefficients of each central slice are square summable and constant on conjugacy classes.
Unused generators give infinitely many conjugates of every nonidentity word.
Minimality therefore identifies the join with the amplification of \(P_{W_F}\).
The singleton join and normality on increasing finite joins give both lattice conditions.

The subgroup assertion in [DW13 v3, Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31), checked directly via C377 v4, gives local indicability of the free quotient.
Every finitely generated subgroup of \(P\times\mathbb F_\infty\) with finite abelianization thus lies in \(P\).
Consequently [C513, part 1](../../claims/Yin_C_A0513_v1.md#statement) gives division independently of determinant class.
Part 2 supplies determinant class for the selected rectangular \(Y_F\) under the extra assumption.
The subgroup trace and unit conventions agree by [coset decomposition](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Conjugation stability makes the division ring closed under adjoints.
A basis matrix from elimination has an affiliated left inverse, hence full initial support and invertible Gram matrix over the division ring.
The associated range projection has trace the number of columns by polar decomposition.
The same check applies after concatenating the conjugated bases and selecting independent columns, including rank zero.
This verifies the finite joins and hence \(d_0=1\).
Boundedness gives the finite upper bound once (2) gives the finite lower bound.

I found the cited inputs sufficient at these uses.
I used the recorded BBL21 and FK52 source checks below and the proved C513 at its subgroup and extension interfaces.
I did not re-audit the underlying analytic foundations, the full induction of C513 or the general theory of tree actions.
The commutator and partial trace were checked directly.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1292_v1.md#statement) | Both realizations, (1)–(3), both lattice tests, the length bound and the group case with summed group trace. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1292_v1.md#argument) | Whole proof including (4)–(6), the dual system, partial trace, selection, finite joins and determinant class. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Identity (3) at positive regularization for a general base. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Negative-axis limit, order and derivative proof of (4) only. |
| [Finding](#finding) | [BBL21 U001](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | arXiv v2 p. 8, (3.7) for bounded inputs on the strict upper half-plane. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity for bounded invertibles in finite tracial algebras. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Parts 1 and 2 for the direct product with a locally indicable free quotient. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Free action on a tree without inversions, only the cited DW13 Corollary 3.20. |
