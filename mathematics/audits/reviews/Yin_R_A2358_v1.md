---
author: Yin
---

# Bounded Krein representations and finite indices

## Finding

On 2026-12-29T16:54 UTC I independently reviewed the full statement and argument of C2388 v1, working tree blob `2c277af92fb82e8c02c9a140540fdcdc9465591d` at base commit `b583b890aaf9cf3d25a23b11da5cab1201c86db6`.
I was the isolated reviewing agent for Yin, outside proof development.
I read the contract, fixed Claim and required inputs without development discussion or prior findings on the Claim.
**The proof passes for all five assertions.**
The result concerns the bounded indefinite specialization of A0009 v6, with definite cases allowed.
This review covers no completion decision for that Task.

### Extension and bounds

The unit test and the commuting actions in C2346 recover the section product in the stated order.
The reversal and scalar compatibility in C2351 therefore give the required anti-automorphism, conjugating complex scalars.
In the extension, \(s^2=1\) gives both \((ab)^\dagger=b^\dagger a^\dagger\) and \((a^\dagger)^\dagger=a\).
The retraction fixes \(A\), and extending a representation to a \(\dagger\)-representation amounts to choosing the image of \(s\) as a selfadjoint unitary implementing (1).
The two bound generators control \(a\) and \(a^\dagger\) even for asymmetric \(r\).
The product identity cancels the middle terms, and the sum estimate gives \(M_{b+c}^2=2(M_b^2+M_c^2)\).
Thus every word and finite sum has an order bound.

For selfadjoint \(v\), adding \((v\pm1)^2\) to its bound yields domination in both directions.
Exclusion of \(-1\) gives the finite sublinear functional \(m\) of C2351 with \(m(t1)=t\).
The inequality \(-m(v)\le m(-v)\) allows dominated extension from the line through \(v\), giving a normalized positive maximizer.
The symmetric part over the reals and the two Hermitian parts over the complexes give exactly the functionals encoded by the scalar-compatible paths on the compact dual of \(B\).
The zero algebra fails the exclusion test, as required for nonzero Hilbert spaces.

Congruence by \(z\) gives \(\|[bz]\|\le M_b\|[z]\|\), so multiplication preserves null vectors and extends with the prescribed adjoint.
Since \(b^\dagger b\in C\), its upper bounds are nonnegative and \(m(b^\dagger b)=p(b)^2\).
The maximizing cyclic vector attains this value even if the cone inequality fails at the infimum in (3).
The same bound for every summand makes the sum over paths bounded at each \(b\).
Its kernel is exactly \(\{p=0\}\), and its closed image realizes the universal completion by contractivity and density.
For \(t>p(b)\), the real binomial series for \((1-b^\dagger b/t^2)^{1/2}\) converges in this completion.
Thus every \(\dagger\)-representation of the completion respects the bound \(t\), hence \(p(b)\), over either field.
For bare rings the kernel must be pulled back along realification, which may already kill a nonzero element.

The bound difference \(r_1(a)^2-r_2(h(a))^2\ge0\) gives cone preservation and hence contractivity in the asserted direction.
Setting \(s=1\) restores the original involution.
In the doubling argument, two order reversals and two scalar conjugations cancel.
The norm is \(\max(\|P(a)\|,\|P(a^*)\|)\), explaining the symmetry hypothesis and the unrestricted union.
The first summand preserves faithfulness.

### Indices and examples

The entries in (4) are inner products of the projections of \([b_i]\) and \([b_j]\) onto the indicated eigenspace.
Their Gram determinants test dimension on a dense linear subspace, and a finite-dimensional subspace is closed.
This includes \(k=0\).
Restriction to the closed cyclic space for \(B\) retains the symmetry and can only reduce both indices, which suffices for simultaneous upper bounds.

The alternating symmetry anticommutes with the unilateral shift and its adjoint.
Applying a finite relation successively to \(e_m\) isolates the coefficients with \(j=m\) after the earlier ones vanish.
In particular \(1-uv\) survives as the projection onto \(e_0\), although \(u^*u=-1\) excludes a state.
Sign reversal gives injections in both directions between the sign spaces by projection, so one finite index forces equality and finite dimension.
The missing inverse relation then holds.
For \(D=\operatorname{diag}(\lambda,-\lambda)\) and the exchange symmetry, \(JD^\dagger J=-D^{-1}\) when \(|\lambda|=1\).
Varying \(\lambda\) on the unit circle separates the Laurent quotient, proving exactness of the common kernel without prescribed bounds.
In the bilateral example the vector state is defined on the invariant finite sequences, while \(\|\pi(U)^m\|>0\) permits cancellation in the commutator estimate for every \(m>0\), independently of any adjoint rule.

### Source checks

I checked the cited passages and found no outstanding source issue.
Conway's real domination theorem applies on the selfadjoint real space without a topology.
Switching the linear slot in the Hilbert space formulas preserves the adjoint and norm identities.
The word estimates establish Ozawa's algebraic boundedness hypothesis.
Kawamura assumes a given involutive action, and Iovanov and Sistko use \(x=v,\ y=u\) in the one-sided inverse relation.
The Claim proves the corresponding constructions directly.
I did not audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2388_v1.md#statement) | All definitions and five assertions, including the bare ring convention and finite upper bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2388_v1.md#argument) | Entire proof, both directions of the tests, completion, morphisms, signature and both examples. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0009_v6.md#contract) | Bounded indefinite representations within the involutive and order module only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, section multiplication and the compact dual identification used here. |
| [Finding](#finding) | [C2351](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Scalar and reversal actions, paths, realification, order domination and cyclic construction, and the two example algebras. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Chapters I §§1, 6 and II §§1–2 on Hilbert spaces and operators, and Theorem III.6.2 on real domination. |
| [Finding](#finding) | [Oza13](../literature/Oza13/readme.md#yin) | Sections 3 and 6 and Theorem 1 on algebraic bounds, universal completion and cyclic representations. |
| [Finding](#finding) | [Kaw06](../literature/Kaw06/readme.md#yin) | Theorem 1 and (2.5) on the covariant construction and doubling. |
| [Finding](#finding) | [IS16](../literature/IS16/readme.md#yin) | Pages 1–2 on shifts, word basis and Laurent quotient. |
