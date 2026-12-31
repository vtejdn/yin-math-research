---
author: Yin
---

# Independent review of Laurent multiplication and the coefficient groups in C2800 v2

## Finding

At 2026-12-31T19:31 UTC I found the full statement of C2800 v2 proved by its argument with the indicated inputs.
I reviewed the fixed text as an isolated agent who took no part in developing the proof.
I read the statement and argument, then the specified parts of C2797 v1 and C2798 v1 and the A0006 v2 contract.
I received no prior findings or development discussion.

### Reduction

Translating the polynomial to put the identity in its support preserves the kernel of \(f\mapsto Pf\) and permits induction on the rank of the support differences, with an invertible monomial at rank zero.
At fixed rank the second induction counts the orbits in a finite presentation.
For an infinite-index stabilizer \(S\), the finitely generated abelian quotient \(B/S\) has positive rank, so the character exists and is constant on the choices of \(b\) representing \(bC\).
In that orbit the distinct cosets have the same subgroup and are disjoint.
By the finite-list relation assertion of C2797, in a comparison of presentations in \(E\) and \(L\) every component on the \(E\) side is a sum of transfers from the \(L\) side.
Thus each such component lies in \(L\), which justifies taking the grading on \(E/(E\cap L)\).

For a nonzero class killed by \(P\) with highest occupied degree \(t\), the term of degree \(t+\chi(b_0)\) in its product by \(P\) comes only from \(b_0R\) acting on that top component.
Translation by \(b_0\) is invertible, so \(R\) kills the component in the quotient.
Since \(R\) preserves degrees and commutes with \(P\), repetition exhausts the finite set of occupied degrees.
Then \(R^m f\) has a presentation using fewer orbits and is still killed by \(P\).
The inner induction kills \(R^m f\), and the lower rank of \(\ker\chi\) gives injectivity of \(R\) on the original space.
This avoids assuming injectivity of \(R\) on a quotient.

In the finite-index case the common stabilizer \(B_0\) fixes all positions in the chosen orbits because \(B\) is abelian.
At a common point \(y\) the inverse of \(y^{-1}Dy\) lies in the fraction field of the intersection subgroup, so division respects all transfers.
The determinant of multiplication by \(P\) over \(\mathbb F_p B_0\) is nonzero by clearing a hypothetical kernel vector over its fraction field.
Commutativity gives \(QP=PQ=D\), hence \(Df=0\) forces \(f=0\).
This also works when the index is divisible by \(p\).

For a virtually abelian group the restriction to the support subgroup preserves right injectivity.
Its finite-index abelian subgroup is finitely generated, and taking a multiple killing its torsion gives a finite-index lattice, possibly trivial.
In the basis \(x_i\) with coefficients on the left, right multiplication acts on rows by \(A\), whereas \(Pf=0\) gives \(A(x_jf)_j=0\) on a column.
The adjugate therefore uses precisely the established left injectivity of the nonzero Laurent determinant.
Inverting labels carries each intersection to the intersection of the inverse cosets and reverses the two actions, giving the opposite result with the regularity hypothesis reversed.

### Integral coefficients and rows

Conjugating a lattice preserves primitivity, so reduction commutes with both translations.
Every primitive factor survives modulo every prime, and the maps for a product compose in the prescribed order.
For either map \(J\), if \(J(x)=dy\) and \(p\mid d\), reduction gives \(x=px'\), hence \(J(x')=(d/p)y\) by torsion-freeness.
This handles repeated prime factors.
The Laurent inverses in the affiliated algebra give injectivity before reduction.

In the chosen finitely generated group \(L\), clearing denominators at one position leaves finite coefficient identities that split in an integral basis.
The transfers supplied by C2797 have coefficients in \(L\) and split in the same way, establishing the direct sum even for complex linearly dependent basis vectors.
The chosen presentation of \(J(F)\) uses \(L\cap\Lambda\).
Integer diagonalization of that subgroup gives divisibility in the occupied coordinates and zero in the others, both of which pull back under \(J\).
The finite part of C2797 then gives the two inclusions between the coefficient groups of any two finitely supported columns \(FT_1\) and \(FT_2\).

For \(d_i=1\), applying \(Y^\dagger\) gives \(F_rT_i=W_i/c_{b_i}\) with \(F_r=aY^\dagger e_r\).
If \(T_i=gPh\), right multiplication by \(h^{-1}P^{-1}g^{-1}\) places \(F_r\) in the required space.
Summing the coordinate projections of the common vector coefficient group gives the common scalar group on that row.
Its minimum valuation at each prime \(p\le N\) is \(-v_p(c_{b_i})\) by the hypothesis on \(W_i\).
All prime factors of \(c_b\) divide \((N-1)!\), and the consecutive ratio \((N-1-b)/(b+1)\) exceeds one for \(0\le b<s-1\).
This gives one index per used row and at most \(k\) in total.

### Free group example and scope

The four reduced words in \(Y\) are distinct, both factors have affiliated inverses, and \(W_1=1\) satisfies every required valuation.
Two common points with \(v^jH\) force the lattice to contain a nonzero power of \(u\).
Removing a terminal power of \(u\) from a conjugator shows by reduced words that the centralizer of \(u^m\) is \(H\) whenever \(m\ne0\).
Thus a retained and a discarded position intersect in at most one point, whose contribution is a Laurent polynomial after translation.
Meeting retained positions use the same \(j\), so their transfers cancel.
The resulting map is invariant under left translation by \(v\), yet sends \((1-u)^{-1}\) to a nonzero class by evaluation of the proposed polynomial inverse identity at \(u=1\).
This contradicts \((1-v)Y^{-1}=(1-u)^{-1}\) if \(Y^{-1}\) belongs to the space.
For an appended product \(T\), the identity \(T(YT)^{-1}=Y^{-1}\) preserves the obstruction.

The cited C2797 statement supplies the needed transfer, reduction and finite-coefficient facts.
The row argument uses the relative inverse and valuation calculation of C2798 and obtains the coefficient equality directly from C2800.
I found no missing source input in this use of the two claims.
I did not re-audit their underlying proofs or assess completion of either determinant question in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2800 v2 statement](../../claims/Yin_C_A2800_v2.md#statement) | All hypotheses and conclusions, including the row restriction. |
| [Finding](#finding) | [C2800 v2 argument](../../claims/Yin_C_A2800_v2.md#argument) | Whole proof, both actions, integral descent, row application and free group example. |
| [Finding](#finding) | [C2797 v1 statement](../../claims/Yin_C_A2797_v1.md#statement) | Applicability of the fraction spaces, transfers, reduction and finite part. |
| [Finding](#finding) | [C2798 v1 statement](../../claims/Yin_C_A2798_v1.md#statement) | Equation hypotheses, normalization and binomial range. |
| [Finding](#finding) | [C2798 v1 coefficient argument](../../claims/Yin_C_A2798_v1.md#recovering-a-coefficient-group) | Relative inverse identity and valuation inference after coefficient equality. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
