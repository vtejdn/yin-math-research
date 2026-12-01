---
author: Yin
---

# Independent review of simultaneous common kernels and isolated characters

Review time: 2026-12-01T22:42 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C193 v9 and read no D18, D21, development discussion or proposing-agent explanation.
The whole fixed statement and proof, with necessary dependencies, were checked and an initial mathematical judgment was formed before the candidate assessment was read.
Earlier independent inspections of the fixed three-boundary input were available, but did not substitute for checking the new construction.

## Inputs and scope

The target is the worktree revision of [C193 v9, Statement](../../claims/Yin_C_A0193_v9.md#statement) and [Argument](../../claims/Yin_C_A0193_v9.md#argument) inspected at the review time.
Coverage is the entire statement and argument: the general simultaneous common-kernel necessity, the actual mixed-label fractional transforms, the index-two stack and relative bound, the adjoint-side scope and the separate recovery theorem for an actual infinite separating character.
All equations (1)--(11) and the final character-rotation proof are included.
The exact declared accepted v2 decision is bound below, together with the proof interfaces actually used.
This is no finding of recovery from the finite character alone, injectivity of either stack, independent endpoint choices or A0003 completion.

## Common kernels and isolated characters

The complete stated result is mathematically supported under its hypotheses.
No unresolved mathematical gap was found.
The common-kernel lemma is independent of the finite-character and mixed-label assumptions.
The finite-character result is a necessary positive-nullity condition with an exact normalization.
The infinite-character result is a recovery theorem under its separate actual homomorphism hypothesis.

### The original endpoint coordinates and the general common kernel

The accepted simultaneous construction gives a right \(B\)-basis
\[
 w_1,\ w_1f_1,\ w_2,\ w_2f_2
\]
of the total first endpoint space, containing \(1,u\).
Consequently the columns \(c,e\) can be chosen with their \(i\)-th entries in \(B+f_iB\), and hence in \(D\), so that \(wc=1\) and \(we=u\).
This does not assume \(u\in D\); it uses its actual expansion in that endpoint basis.
The same simultaneous construction gives \(wP=0\) for the column of the two differences.

If the column \(P\) were injective, then \(M=[P\ c]\) would have zero right kernel.
Indeed \(M(v,t)^{\mathsf T}=0\) gives \(t=0\) after multiplication by the original row \(w\), and then \(v=0\).
The finite affiliated matrix algebra makes this injective square matrix a unit.

The stated two-by-two scalar-Gram argument puts its inverse in \(M_2(D)\).
The first diagonal entry of \(M^*M\) is the Gram scalar of an injective first column, so its kernel is zero and it is an affiliated unit.
It belongs to the adjoint-closed ring \(D\), and its inverse therefore belongs to \(D\).
The scalar Schur complement belongs to \(D\) and is an actual unit because the pivot and full matrix are units.
Its inverse is in \(D\), and the ordered block inverse gives \((M^*M)^{-1}\in M_2(D)\).
Finally \(M^{-1}=(M^*M)^{-1}M^*\).
No division assumption on all nonzero elements of \(D\) is used.

Thus \(w=(0,1)M^{-1}\) has entries in \(D\), and \(u=we\in D\), contradicting nonmembership.
This proves the nonzero common kernel.
The reasoning needs only the actual simultaneous endpoint data from v2; for general three labels it is performed over \(D_G,U_G\), without a character.
It makes no statement about a pair of arbitrary unrelated nonunits.

In the mixed-label setting the differences lie in \(U_K\).
Their kernel projection is preserved by subgroup embedding and has the same canonical scalar trace in \(G\).
Therefore the nonzero global common kernel gives a nonzero native \(U_K\)-kernel module \(Q\), with strictly positive dimension.
This subgroup trace preservation is distinct from the index-two matrix normalization used later.

### Actual unit coefficients and the ordered common transform

For each same-label fraction \(f_i=s_i^{-1}t_i\), the numerator
\(t_i-s_i b'\) lies in \(B+gB\) for \(b'\in B\).
It is nonzero because \(f_i\notin B\).
The binomial-unit hypothesis therefore makes \(f_i-b'\) a unit.
Factoring \(af_i-b=a(f_i-a^{-1}b)\) when \(a\ne0\), and treating \(a=0\) separately, proves the asserted unit property for every nonzero coefficient pair.

The third fraction's coefficient matrix is invertible over \(B\).
Neither of its two rows is zero.
Thus \(A_i,B_i\) are units, including the cases in which one of \(d_0,d_1\) is zero.
They belong to the actual \(D_L\), and unit reflection for the subgroup embedding puts their actual inverses there as well.
Hence \(C_i=B_iA_i^{-1}\in D_L^\times\).

With \(d=d_0+kd_1\), direct multiplication gives
\[
 d(f_i-f_3)=A_i+kB_i=(1+kC_i)A_i.
\]
The order \(B_iA_i^{-1}\) is essential and is correct.
No coefficient from \(B\) is commuted across \(f_i\) or \(k\).

For \(v\in Q\), the equalities \(f_1v=f_2v=f_3v\) give
\(A_1v=A_2v\) and \(B_1v=B_2v\).
Equation (5) then maps this common vector into \(W\).

Conversely, for \(w\in W\), let \(v_i=A_i^{-1}w\).
The common equations give
\[
 A_1v_1=A_2v_2=w,\qquad
 B_1v_1=C_1w=-k^{-1}w=C_2w=B_2v_2.
\]
For \(\Delta=f_1v_1-f_2v_2\) and \(\eta=v_1-v_2\), these are exactly the two equations with coefficient matrix
\[
 \begin{pmatrix}d_0&-n_0\\ d_1&-n_1\end{pmatrix}.
\]
It is invertible over \(B\), and therefore as an actual matrix over \(U_K\).
It forces \(\Delta=\eta=0\).
The common \(v\) lies in \(Q\), proving
\(A_1Q=A_2Q=W\) and the pointwise equality on \(Q\).
These are affiliated right-module maps, not two independently chosen normalizations.

The same argument with only \(C_1w=C_2w\) proves equation (7), in both directions.
Multiplication by the actual units \(A_i\) preserves the canonical module dimensions.
Thus the dimension of \(\ker(C_1-C_2)\) is exactly that of the original same-label difference kernel.

### The index-two block and its normalization

For the finite character, \(L\subset K_0\), so \(C_i\in D_{K_0}\).
Normality of \(K_0\) makes conjugation by \(k\) preserve its actual division closure.
Also \(a=k^2\in K_0\).
Thus all three entries of \(J\) belong to \(D_{K_0}\), with no division-ring assumption on that closure.

In the actual coordinates \(x+ky\) of the two cosets, left multiplication by \(kC_i\) gives
\[
 kC_i(x+ky)=\sigma(C_i)a\,y+k(C_ix).
\]
Its matrix is therefore exactly
\[
 \begin{pmatrix}0&\sigma(C_i)a\\ C_i&0\end{pmatrix},
\]
with the stated noncommutative order.
The automorphism satisfies \(\sigma^2=\operatorname{Ad}(a)\); order two is not assumed.

The common equations for \(1+V_i\) give
\[
 y=-C_1x=-C_2x,\qquad N_1x=N_2x=0.
\]
They are equivalent to \(Jx=0\) and \(y=-C_1x\), proving the graph description in both directions.
The row \(C_1-C_2\) retains the requirement of one common odd coordinate; the two individual norm defects alone do not express it.

The graph is interpreted as an affiliated module.
The invertible triangular transformation
\((x,y)\mapsto(x,y+C_1x)\) maps it to \(\ker J\oplus0\), so its unnormalized \(K_0\)-dimension is \(\dim_{K_0}\ker J\).
This argument does not assert that every Hilbert vector in \(\ker J\) is in the pointwise domain of an unbounded \(C_1\).

Under the finite-index matrix realization, the canonical scalar trace of \(K\) is one half of the sum of the two \(K_0\) diagonal traces.
For instance an even element has diagonal entries \(X,\sigma^{-1}(X)\), with equal canonical traces, and an odd element has zero diagonal trace.
The equality extends to the bounded kernel projections.
Thus
\[
 \dim_KW=\tfrac12\dim_{K_0}\ker J.
\]
Together with the actual unit isomorphism \(Q\cong W\), this proves (10), including strict positivity.
No extra factor is inserted into the scalar subgroup embedding \(U_K\subset U_G\).

### The relative bound and its degenerate case

The finite character automorphism fixes the \(C_i\) and sends each \(V_i\) to \(-V_i\).
It maps \(W\) to \(W_-\) and preserves dimension.
For a vector in either common eigenspace, multiplication by the unit \(k^{-1}\) shows that \((C_1-C_2)w=0\).
The two eigenspaces have zero intersection, since \(V_1w\) would equal both \(w\) and \(-w\).

Their direct sum is therefore contained in \(\ker(C_1-C_2)\), and finite-trace module dimensions give
\[
 2\dim_KW\le\dim_K\ker(C_1-C_2).
\]
Using (6)--(7) gives exactly the relative estimate (11), with the same normalized scalar trace on both sides.
It is an upper comparison with a particular difference kernel, not a uniform positive lower bound.

If \(f_1=f_2\), then \(C_1=C_2\) by the same transform.
The right side equals one and the stack reduces to its repeated single norm defect.
The argument does not falsely exclude this case or turn its possible half-dimensional kernel into a contradiction.

### The actual adjoint-side data and retained coupling

The conjugate-linear flip sends \(\delta u\) to \(-\delta(u^*)\) and each boundary to the negative boundary at the inverse label with factors \(r_i^*,l_i^*\).
The signs cancel.
All original subgroup terms are included; inverse subgroup labels can be reoriented with finite rank still allowed there.

The ring \(D_G\) is adjoint closed, so nonmembership passes to \(u^*\).
The original second planes become precisely the first planes
\(r_i^*(B+g_i^{-1}B)\) of the adjoint identity.
Inverse-label binomial units follow by multiplying the original binomial spaces by the corresponding group unitary.
The same finite character kills \(h^{-1},g^{-1}\) and is nonzero at \(k^{-1}\).

The common-kernel, common-transform and index-two construction therefore applies to the actual simultaneous fractions of these adjointed planes.
Its inverse third label uses \(k^{-1}\), not a freely selected odd element, and its fractions are not arbitrary replacements for the first-side fractions.
No equality or independence between the two resulting stack kernels is inferred.
The original primitive-tensor pairing, and the rank-two balanced coefficient matrix with second factor space \(B1+Bu\), remain additional information to be used in any relation between the two constructions.

### Recovery from an actual infinite separating character

This part is separately valid and does not rely on lifting the finite character.
The units \(A_i,B_i,C_i\) and equation (5) were established by the original binomial hypotheses and common coefficient matrix alone.
They remain available for an actual \(\widetilde\chi:K\to\mathbb Z\) killing \(h,g\) and nonzero on \(k\).

The character action fixes \(U_L\), hence \(C_i\), and rotates \(V_i=kC_i\) through all phases.
For finitely many distinct eigenvalues, polynomial interpolation in left multiplication by \(V_i\) isolates the kernel-module summands, proving their algebraic direct sum.
Their dimensions sum to at most one.
The trace-preserving circle action makes the dimensions equal on every nonzero circle, so each is zero.
In particular \(1+V_i\) has zero kernel and is an affiliated unit.
No normality of \(V_i\) or bounded inverse is required.

Equation (5), with all outer factors actual units, makes \(f_i-f_3\) a unit.
That contradicts the nonunit conclusion of the original simultaneous construction under \(u\notin D\).
Thus \(u\in D_G\).
The character is needed only on the actual \(K\); no division property of \(D_L,D_K\), scalar-injectivity hypothesis or extension to the ambient \(G\) is used.

### Scope and source limits

The general common-kernel lemma, the exact finite-character stack and the infinite-character recovery are all included in this finding.
The finite-character stack is not proved injective and supplies no recovery theorem by itself.
The separate adjoint-side positive nullity does not replace the missing cross-side pairing.
The original rank restrictions, unit denominators, actual subgroup rings and normalized trace conventions are preserved.

The exact accepted v2 decision and its responsible proof sections were checked as inputs.
The two-by-two Gram inverse was checked directly, with C131 used only for that interface.
Finite-tracial affiliated and dimension foundations were reused at their retained scope.
No full re-audit of external foundations, numerical evidence, formal verification or A0003 completion is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v9 statement](../../claims/Yin_C_A0193_v9.md#statement) | Entire statement: general simultaneous common-kernel necessity, exact mixed-label transforms, finite-character stack and relative bound, adjoint-side boundary and infinite-character recovery. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v9 argument](../../claims/Yin_C_A0193_v9.md#argument) | Whole argument and equations (1)--(11), plus the final infinite-character theorem; all module, inverse-order, normalization, zero-case and original-witness scopes. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [Accepted C193 v2 decision](../../claims/Yin_C_A0193_v2.md#decision-reviewed-three-boundaries) | Exact declared dependency: original finite-rank reduction, simultaneous bases and fractions, their nonunit differences, and containment of 1 and u in the endpoint spaces. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v2 statement](../../claims/Yin_C_A0193_v2.md#statement) | Precise original rank and two-sided binomial-unit assumptions, with repeated labels allowed. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v2 tensor factor spaces](../../claims/Yin_C_A0193_v2.md#original-input-and-the-balanced-tensor) | Original complex-rank input, rank-two balanced tensor and inclusion of the actual spaces 1B+uB and B1+Bu. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v2 four-dimensional geometry](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | Actual complementary endpoint configuration and the reduction to exactly three terms under nonmembership. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v2 simultaneous fractions](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | Exact shared projection bases, unit denominators, subgroup membership and all simultaneous nonunit-difference consequences. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C131 scalar-Gram interface](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Only actual scalar-Gram pivots and inverse closure for a unit matrix over D; the present two-by-two proof was checked directly. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C131 adjoint closure](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Adjoint closure of the actual division closure, without importing a division-ring hypothesis or the strong Atiyah conclusion. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C169 subgroup and finite-index realization](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors) | Only general subgroup inverse/support preservation and the finite-index matrix realization; no free-group descent theorem is used. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [Finite-trace matrix foundations](../literature/MSY23/Yin_U004.md#msy23-u004) | Actual affiliated matrices, zero-kernel invertibility, module dimensions and rank invariance under invertible factors, with unnormalized amplification traces distinguished from scalar group traces. |
| [Common kernels and isolated characters](#common-kernels-and-isolated-characters) | [C193 v1 circle argument](../../claims/Yin_C_A0193_v1.md#rotation-of-a-binomial) | The retained kernel-module rotation mechanism, directly rechecked for V_i under the actual infinite separating character. |
