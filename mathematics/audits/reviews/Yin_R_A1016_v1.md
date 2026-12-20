---
author: Yin
---

# Independent review of simultaneous approximation of tensor ranks and rank-one boundaries

## Finding

At 2026-12-20T23:08 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1057_v1.md#statement) and [argument](../../claims/Yin_C_A1057_v1.md#argument) of C1057 v1 [registered at 2026-12-20T23:04 UTC](../../claims/Yin_C_A1057_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, the applicable rules and human requirements, and access to its mathematical inputs and the relevant Task contracts.
I examined the argument and its inputs before comparing findings on those inputs.
I received no development dialogue, author defense or prior verdict on C1057.

**Mathematical conclusion.**
The argument establishes both approximation statements, including the prescribed equations, exact ranks and equality over \(k\).
I found no missing mathematical step.
The last paragraph uses the actual star-regular closure \(R_{\mathbb Q}(G*\mathbb F_2)\) of the rational group ring.
The wording “actual rational closure” in the initial text is ambiguous here.
The specified relative inverses and C1025 identify the intended ring uniquely.
The scalar intersection assertion has no support here for the matrix-inversion closure denoted by \(\operatorname{Rat}\) in [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Specialization with affiliated coefficients

Conjugation stability of \(k\) and inversion in \(G\) make \(kG\) a unital star-subring.
By minimality \(R\) is its own star-regular closure of \(kG\), so Jaikin-Zapirain's epimorphism applies with target \(R\).
In C1040 take the base ring \(kG\), both subsequent rings equal to \(R\) with the identity map, and the other factor \(k[z]\) with central variables.
The density condition is automatic.
An evaluation at any complex tuple \(y\) pulls the canonical Sylvester rank on \(U\) back to \(R\otimes_k k[z]\), with the same restriction on \(R\).
Equation (3) of C1040 therefore gives
\[
 r(D(y))=r(W(y))-r(C_0)
\]
for a single polynomial matrix \(W\) over \(kG\) and a fixed matrix \(C_0\) over \(kG\).
C1025 applies at the shifted real threshold with \(kF(G)=k\).
Thus the entire \(k\)-locus of the parameter tuple \(x\) lies in the sublevel at \(r(D(x))\) for each system.

The positive affiliated element \(I+\sum_a aa^*\) has full support and inverse \(0<c\le I\) in \(R\).
Multiplication on both sides by \(c\) gives \((ca)(ca)^*\le c\) for each coefficient, proving boundedness by polar decomposition.
Left multiplication of the equations by the diagonal matrix with entries \(c\) preserves the rank and the kernel on affiliated columns by invertibility in \(U\).
For a Hilbert column the cleared product is now the bounded operator product, so its vanishing is equivalent to the original equality in \(U\).
No domain condition on a separate unbounded summand has been imposed.

Coordinate conjugation fixes the left group matrices and preserves affiliation.
Its composition with adjoint reverses products, fixes every complex scalar and takes \(g\) to \(g^{-1}\).
It preserves adjoint and interchanges the two support identities for relative inverses.
On \(M\) it preserves trace by the identity coefficient, hence is isometric for the Hilbert norm by traciality.
Consequently it takes \(R,B,H\) onto themselves and turns \(\sum_i v_i a_i=0\) into a system with transformed coefficients on the left.
No parameter is conjugated, and the two systems use one tuple throughout.

For the metric approximation in C1055, reduction by the successive monic equations gives zero remainders for a finite generating set of the relation ideal by the successive power bases.
The finitely many denominators stay nonzero near the independent coordinates.
These can be approximated in \(k\) since \(\mathbb Q(i)\subseteq k\).
At a dependent coordinate \(b\) a specialized monic polynomial \(g_n\) of degree \(d\) has a root in \(k\) within \(|g_n(b)|^{1/d}\) of \(b\).
Induction gives one convergent sequence \(x_n\) on the locus, also allowing a constant tuple.

Write \(X_n,X\) for the cleared matrices and \(P_n,P\) for their kernel projections.
The summed matrix trace satisfies \({\rm t}(P_n)\ge{\rm t}(P)\) by the rank bound.
The bounded coefficients give norm convergence and \(XP_n=(X-X_n)P_n\).
For \(a>0\) the spectral estimate in C1055 gives
\[
 0\le \|P_n-P\|_2^2
 \le 2{\rm t}((I-P)P_n)
 \le 2a^{-2}\|XP_n\|_2^2+2{\rm t}(1_{(0,a)}(|X|)).
\]
The first term tends to zero at fixed \(a\) by finite matrix trace, then the second tends to zero by normality.
Density of bounded columns and contractivity give strong convergence on Hilbert columns.
C837 constructs the initial support of \(X_n\) from the orthogonal column remainders of \(X_n^*\) using only operations in \(R\), so its complement \(P_n\) has entries in \(B\).
For \(b\in PH^m\) and \(kG\)-columns \(b_n\to b\), the error of \(P_nb_n\) is at most \(\|b_n-b\|_2+\|(P_n-P)b\|_2\).
This gives exact solutions in \(B\) for all the systems at the same points.

### The two spans and the tensor field

After substitution the right coefficients for \(e_a\) are \(\sum_i C_{ia}a_i\), and the left coefficients for \(f_b\) are \(\sum_j D_{jb}b_j\).
These depend polynomially on the joint parameter tuple.
Recombination converges in Hilbert norm by finiteness.
The basis rows of the two coordinate matrices stay the corresponding unit rows on the locus, and the Gram determinants of the approximating bases stay positive eventually.
A relation over \(k\) is a system of polynomial equalities on the rows, so every such relation persists.
Elimination on each specialized coordinate matrix over \(k\) gives a basis of its complex relation space after extension of scalars.
The finitely many minors on all sublists retain their zero patterns simultaneously by the locus condition and ordinary convergence.

The coefficient matrix of (2) is \(C^{\mathsf T}AD\) by bilinearity, with no adjoint.
Its minors obey the same argument.
The specialized bases are independent over \(\mathbb C\), hence over \(k\) in \(B\).
Contraction by their coordinate functionals, extended linearly to \(B\), bounds the number of simple tensors below by the matrix rank over \(k\).
Rank factorization gives equality, and extension from \(k\) to \(\mathbb C\) preserves that matrix rank by minors.
Thus a zero matrix gives zero already in \(B\otimes_k B\) without having to infer injectivity of a map on arbitrary tensors.
Empty spans and zero vectors give zero matrices and retain the asserted dimensions and ranks.

### The commutator and the output

For \(w,\xi\in H\), the pairing \(\tau(w\xi)=\langle \xi,w^*\rangle\) identifies the second factor linearly with the continuous dual.
Independent functionals map onto the corresponding finite coordinate space, giving ordinary rank equal to tensor rank.
Since \(w\xi\in L^1(M)\), cyclicity gives \(\tau(w\xi s)=\tau(sw\xi)\), with the sign \(vs\otimes w-v\otimes sw\) for \([\rho_s,T_{v,w}]\).
The additional translates have defining equations of the allowed sides with coefficients in \(kG\).
Each input, the output and their commutator discrepancy are thus among the prescribed tensors with integer coefficients.
The discrepancy retains rank zero over \(k\).
The trace norm error of a simple term is at most
\(\|v'-v\|_2\|w'\|_2+\|v\|_2\|w'-w\|_2\), which tends to zero.
Finite summation proves the required convergence.

With a one-term output decomposition its preserved rank forces both new factors to be nonzero.
The \(k\)-linear multiplication map \(B\otimes_k B\to B\) kills each difference by associativity, leaving \(v'w'=0\).
The rows \(v(p-I)=0\) and columns \(pw=0\) use the prescribed \(p\in R\) unchanged.
The one-term assertion concerns a choice of representation of the rank-one output and imposes no disappearance of individual summands in a prescribed longer decomposition.

For finitely generated \(G\), the rational group ring on \(G*\mathbb F_2\) is countable.
Finite applications of ring operations, adjoints and unique relative inverses retain countability, giving precisely the ring specified above by C1025.
Its scalar intersection \(F(G)\) is a real field, so the elements of \(\mathbb C\) algebraic over \(F(G)\) form a conjugation-stable field, countable by counting polynomials and their roots.
Consequently each attainable ordinary rank pattern on the fixed marking admits the stated witnesses.
[C157](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) supplies the context for rank-one exclusion.
The approximation itself decides neither existence nor exclusion, and supplies no unconditional integrality or denominator bound for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I make no Task completion assessment.

### Source coverage

I accepted [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) at the inspected GAFA edition, pp. 477–479 and 491–492, for relative inverses, iteration and epicity.
For finite generation in C1055 I accepted [The Stacks Project, Commutative Algebra, Lemma 31.1](../literature/The26b/readme.md#yin-on-countably-generated-algebras), revision ed88ff78, p. 63, for finitely many variables over the field \(k\).
I used [R999](Yin_R_A0999_v1.md#finding) and [R984](Yin_R_A0984_v1.md#finding) for unchanged coverage of the fixed difference formula and the field theorem.
I compared [R1014](Yin_R_A1014_v1.md#finding), [R791](Yin_R_A0791_v1.md#regular-expressions-and-sources), [R1013](Yin_R_A1013_v1.md#the-trace-and-the-given-marking) and [R172](Yin_R_A0172_v1.md#rank-one-separation) at the uses above.
I found no outstanding source issue for these inputs.
I did not re-audit the original external proofs or the entire antecedent chains.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1057_v1.md#statement) | Both lists and all sublists, equations (1), ranks of (2), all assertions for (3), projection constraints, countability and the fixed marking. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1057_v1.md#argument) | Whole proof from polynomial rank comparison to simultaneous specialization, exact tensor and operator ranks, trace norm convergence and the rank-one output. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#arbitrary-other-factors) | Formula (3) for the identity extension of the epic target and a central polynomial ring. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 with the unital star-subring and its actual star-regular closure. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#statement) | Arbitrary discrete groups, definition of rank sublevels over the chosen field, reality and the rational group ring with relative inverses. |
| [Finding](#finding) | [C1055](../../claims/Yin_C_A1055_v1.md#argument) | Simultaneous metric specialization on the scalar locus and kernel convergence applied to the cleared polynomials. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Closure under matrix support operations and relative inverses, giving the bounded kernel projections. |
| [Finding](#finding) | [C1054](../../claims/Yin_C_A1054_v1.md#ordinary-finite-rank-operators) | Ordinary bounded finite-rank operators, bilinear trace pairing and the sign for right multiplication. |
| [Finding](#finding) | [C157](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Context of exclusion on a fixed marking only. |
