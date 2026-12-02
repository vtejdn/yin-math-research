---
author: Yin
---

# Shear ranks, finite-prime bounds and the limits of linear calibration

<a id="md26b-u001"></a>
## Original and inspected scope

The source is Mghirbi and Douglas, *Group algebras that are domains but embed in no division ring*, [arXiv:2611.36189v1](https://arxiv.org/abs/2611.36189v1), submitted 26 November 2026.
The [retained original](../../../literature/pdf/MD26b.pdf) has 27 pages, with matching printed and PDF page numbers.
This bounded source reading on 2 December 2026 inspected the statements in the introduction, Section 7.4 on pages 20–21, the statement of Theorem D on page 21 and its displayed argument on page 22, and the complete statement and proof of Proposition B.1 on pages 24–25.
The source's main geometric constructions, Theorems A and B, and the diffuseness prerequisites of Theorem D were not completely audited.
The matrix-rank conventions and written-versus-Lean scope on pages 23–24 were read; no Lean code or build was inspected or executed.
This is source preparation and a bounded mathematical inspection, not an independent review or adoption of the entire paper.

<a id="shear-rank"></a>
## The characteristic-zero part of Proposition B.1

For each index \(i\), the source assumes actual elements \(s_i,\gamma_i,e_{i,uv}\) of a group \(H\) satisfying
\[
 [s_i,\gamma_i]=[s_i,e_{i,uv}]=1,\qquad
 \gamma_i e_{i,uv}\gamma_i^{-1}=s_i^{\delta_{uv}}e_{i,uv},
 \qquad \operatorname{ord}(s_i)=\infty.
\]
Set \(M_i=(e_{i,uv}-1)_{u,v=1}^{n_i}\) and
\[
          T=\operatorname{diag}(I_a,M_1,\ldots,M_t),
 \qquad n=a+\sum_i n_i.
\]
The characteristic-zero conclusion is that \(T\) has full canonical regular rank \(n\).
It therefore has no factorization \(T=PQ\) over a characteristic-zero group algebra through fewer than \(n\) intermediate columns.
No torsion-freeness of all of \(H\), domain assertion, or strong Atiyah assertion is assumed; the individual \(s_i\) must have infinite order.

Here is the source proof with the group-basis input made explicit.
For one block work in the affiliated ring \(\mathcal U(L)\), where \(L=\langle s,\gamma,e_{uv}\rangle\), and put
\[
 \Delta=\operatorname{diag}(e_{uu}),\qquad C=\Delta^{-1}(M-\Delta).
\]
The matrix \(\Delta\) is invertible, \(s\) is central in \(L\), and the actual conjugacy equations give
\[
               \gamma^jM\gamma^{-j}=\Delta(s^j I+C).
\]
Hence all kernels \(K_j=\ker(s^j I+C)\) have the same canonical von Neumann dimension \(d\).
For distinct integers \(j,\ell\), the operator \(s^\ell-s^j\) is invertible in \(\mathcal U(L)\).
Indeed a nontrivial power of \(s\) has only infinite orbits on the group basis, so an invariant square-summable vector must vanish on every orbit.
Its adjoint has the same zero-kernel property, giving full affiliated rank and an affiliated inverse.
This uses the canonical regular representation, not an arbitrary faithful unitary representation of the abstract group.

For any finite set of indices, the modules \(K_j\) form an algebraic direct sum.
To check this, apply \(\prod_{\ell\ne j}(s^\ell I+C)\) to a relation among their vectors.
Every term except the \(j\)-th vanishes; that remaining vector is multiplied by a product of the central invertible differences \(s^\ell-s^j\).
It must therefore vanish as well.
Arbitrarily many copies of dimension \(d\) inject into the module of dimension \(n_i\), so \(d=0\).
Faithfulness of affiliated dimension gives the full rank of \(M_i\).
Subgroup induction preserves canonical rank, and the block diagonal sum gives rank \(n\) for \(T\).
A factorization through \(b<n\) columns would give rank at most \(b\), a contradiction.
For coefficients in an arbitrary characteristic-zero field, embed the finitely generated coefficient field of the finite factorization into \(\mathbb C\).

The standard affiliated-ring partial inverses, additive faithful dimension and subgroup induction are external foundations in the source, cited there to Lück, Chapters 6 and 8.
Their actual conventions agree with the previously inspected [JZ19 account](../JZ19/Yin_U001.md#regular-closure-definitions).
They were reused here, not re-audited through all of their original proofs.
The finite-module and conjugacy argument of Proposition B.1 itself was checked throughout.

<a id="finite-primes"></a>
## Uniform finite-prime conclusion and its exact bounds

The additional hypotheses fix \(a,n_1,\ldots,n_t\), the intermediate width \(b<n\), and a bound \(h\) for the actual support size of every entry of both \(P\) and \(Q\).
Proposition B.1 gives a computable positive integer depending only on those parameters such that a factorization in characteristic \(p>0\) requires \(p\) to divide it.
The group, group elements and coefficient field may vary.

The proof pads each factor entry to \(h\) coefficient slots and partitions all formal terms of \(PQ-T\) by equality of their actual group labels.
There are finitely many possible partitions at the fixed dimensions and support bounds.
A realized partition satisfying the shear hypotheses has no complex coefficient solution by the preceding full-rank argument.
Its coefficient ideal is therefore the unit ideal over \(\mathbb Q\).
For every enumerated partition whose ideal is the unit ideal, a rational Gröbner certificate can be obtained and its denominators cleared to give a positive integer in the integral ideal.
Multiplying these finitely many integers yields the exceptional-prime integer.
There is no need to decide which partitions are realizable by groups: the realized relevant patterns are among the unit-ideal patterns already included.
The Nullstellensatz and effective rational polynomial-ideal arithmetic are standard inputs, not new proofs in this inspection.

The dimensions and support sizes are measured after any amplification representing extension-field coefficients by matrices.
Allowing those dimensions or supports to grow with \(p\) falls outside the conclusion.
No numerical value or feasible complexity bound for the exceptional integer was computed here.
This is an obstruction for the specified actual shear factorizations; it does not assert such a pattern exists in every zero-divisor pair or square-zero element.

<a id="linear-invisibility"></a>
## Theorem D and the characteristic-zero boundary

Theorem D states that a three-generated diffuse group \(E\) has an infinite-order central element \(z\) killed by every finite-dimensional linear representation over any field, and by every map to the unit group of a division ring of positive characteristic.
Its diffuseness makes its group algebras domains over every field through the unique-product implication used in the introduction.
These existence and diffuseness conclusions were read at statement level and are not adopted by a complete proof review here.

The final centralizer argument on page 22 was checked conditional on its constructed inputs.
If a representation preserves \(z\), the relations \([v_p,x_1]=z\) force nonabelian images of infinitely many pairwise commuting factors \(\Lambda_p\).
Choosing a noncommuting pair in each yields a strictly descending sequence of centralizers.
In \(\mathrm{GL}_n(K)\), each strict step lowers the dimension of a centralizer subspace of \(M_n(K)\), allowing at most \(n^2\) steps.
The full construction of the diffuse factors and their embedding was not verified in this bounded reading.

Section 7.4 distinguishes division-ring embedding from the domain problem.
If the same group's prime-field group algebras embed in division rings for infinitely many distinct primes, a nonprincipal ultraproduct gives an embedding of its integral and rational group algebras into a characteristic-zero division ring.
The converse is not supplied.
Neither failure of a division-ring embedding in positive characteristic nor failure of every finite-dimensional linear representation produces a complex zero divisor.
Theorem D therefore cannot be treated as a counterexample direction for A0002 without new information.

<a id="a0002-applicability"></a>
## What this supplies to A0002 and what it does not

The new usable candidate mechanism is the canonical-regular-rank argument in Proposition B.1.
It uses actual group-label independence through the absence of an invariant square-summable vector for an infinite-order translation, a property missing from the represented quotient controls in [L87 v1](../../../ledger/Yin_L_A0087_v1.md#group-algebra-gap).
This is different from assuming only a faithful trace or integer traces for algebraic idempotents.

The first application gate is a verified tuple of actual group words satisfying the stated shear identities and a proposed narrow factorization of its block matrix.
Neither the general square-zero/current-orbit reduction nor the accepted Gardam Laurent-family theorem supplies such a tuple for an arbitrary witness.
Introducing that extraction as a universal assumption would create a new unproved bridge, not complete the original contract.
The finite-prime result can instead test a specified characteristic-transfer construction at its real post-amplification dimensions and collected supports.
It does not rule out constructions whose dimensions or supports grow with the prime, or the possibility of complex zero divisors outside the shear setting.
