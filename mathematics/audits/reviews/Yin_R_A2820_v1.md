---
author: Yin
---

# Independent review of division ring evaluation on almost invariant subspaces

## Finding

At 2026-12-31T22:24 UTC I found the full statement of C2831 v1 supported by its argument, taking the four bound input statements as given.
I conducted this initial review as an isolated agent outside proof development.
I received the candidate, the input statements and the Task contract without development discussion, author defenses or prior findings.

For a left \(E\)-space \(V\), right multiplication followed by the quotient \(D\to D/V\) is left \(E\)-linear for every multiplier.
Its kernel \(K_a=\{x\in V:xa\in V\}\) has codimension \(b(a)\) in \(V\).
The intersection \(K_a\cap K_c\) lies in \(K_{a+c}\).
On \(K_a\) the map \(x\mapsto xa+K_c\) into \(V/K_c\) has kernel contained in \(K_{ac}\), giving the product bound even for \(a=0\).
Right multiplication by nonzero \(a\) maps \(V+Va^{-1}\) isomorphically onto \(Va+V\).
These facts use neither normalization of \(E\) nor multiplicative closure of \(V\).

Count occurrences of leaves from \(A\) in the expanded prescribed lists, retaining repetitions.
Each such leaf already occurs in the initial expressions.
If \(m=\dim_E V\) and this count is \(n>0\), the sum of the kernel codimensions is less than \(nm/(n+1)\) at tolerance \(1/(n+1)\).
For \(n=0\) the sum is zero.
Thus the whole list admits one nonzero \(v\), with no need to identify the spaces or maps used for different lists.

For expressions defined on both sides, the recursive identity (5) holds for every admissible \(w\), including zero.
The entry \(1\) places \(w\) in \(V\), so right \(R\)-linearity handles leaves and additivity handles sums and signs.
At \(pq\) the shifted list makes \(wp_D\) admissible for \(q\), even if \(p_D=0\).
At \(p^{-1}\) it makes \(wp_D^{-1}\) admissible for \(p\), giving \(\psi(wp_D^{-1})=\psi(w)p_B^{-1}\) by cancellation on the right.
No product of images of two arbitrary members of \(VR\) is used.
In the separate induction on successful evaluation, the operand of each required inverse already evaluates to a unit by the induction hypothesis.
Equation (5) then applies, and left cancellation of \(\psi(v)\) gives zero or a unit according as \(f_D\) vanishes or is nonzero, since \(v f_D\in V\) and \(v\ne0\).
Testing differences therefore gives well-defined evaluation on \(D\).
Arithmetic gives the ring operations and agreement on \(R\), while division generation gives uniqueness and the unit conclusion gives injectivity.

In C1432 (2), \(J=\{e\}\) gives \(D_J=D_{K_t}=F\) and \(u_tF=Fu_t\), hence the required direct sum over \(Ht\).
For a homogeneous unit \(a\) of label \(g\) and \(Hs=Htg\), the element \(r=u_t a u_s^{-1}\) has label \(tgs^{-1}\in H\).
Thus the summand maps onto \(D_Hu_s\), and
\[
  \psi(d u_t a)=\varphi_H(dr)\varphi(u_s)
               =\varphi_H(d)\varphi(u_t)\varphi(a).
\]
Taking \(a=1\) also verifies independence of representatives.
Any one \(Ht\in S\) gives \(D_H\subseteq VR\) by multiplying back by \(u_t^{-1}\), so \(VR=D_HR\).
Every element has finite coset support, where C2823 applies with pairwise disjoint cosets and the same extension throughout.
Right translation permutes the cosets, giving exactly the boundary count in (3).
Inversion takes this action to left translation by \(g^{-1}\) on \(L/H\), as required for the Følner condition.
Normality is unnecessary.

For \(H\) in the class of C1580, each nontrivial finitely generated \(P\le H\) retains its assigned degrees, independence and calculation rule.
For \(J\le H\), a matrix over \(F*J\) has the same rank in \(D_H\) and \(D\), since reduction over \(D_H\) remains valid in \(D\).
The maximality and stable finiteness hypotheses therefore give exactly the subgroup extension in C1586, consequence 2.

I found no missing source input in the local deductions, using the Følner formulation of coamenability.
I checked the cited interfaces only and did not audit the proofs or source histories of the four inputs.
This embedding criterion alone settles neither determinant bound in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2831 statement](../../claims/Yin_C_A2831_v1.md#statement) | Both criteria, common multiplier, tolerance and quantifiers. |
| [Finding](#finding) | [C2831 argument](../../claims/Yin_C_A2831_v1.md#argument) | Whole proof, including both inductions and all subgroup interfaces. |
| [Finding](#finding) | [C2823 statement](../../claims/Yin_C_A2823_v1.md#statement) | Unit conclusion on finite unions of disjoint right cosets. |
| [Finding](#finding) | [C1432 statement](../../claims/Yin_C_A1432_v1.md#statement) | Direct sum in (2) with trivial second subgroup. |
| [Finding](#finding) | [C1586 statement](../../claims/Yin_C_A1586_v1.md#statement) | Consequence 2 applied inside each chosen subgroup. |
| [Finding](#finding) | [C1580 statement](../../claims/Yin_C_A1580_v1.md#statement) | Definition of the group class only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
