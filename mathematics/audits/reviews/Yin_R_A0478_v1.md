---
author: Yin
---

# Independent review of the regular trace for finite-rank changes of a permutation action

## Finding

At 2026-12-14T01:28 UTC I independently reviewed for Yin the entire [C535 candidate](../../claims/Yin_C_A0535_v1.md#decision-initial) of 2026-12-14T01:24 UTC.
Its unfiltered Git blob hash was `d6063a4db6f40bb7de15df50742dba9ee964c096`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review scope without development dialogue, defenses or prior conclusions on C535.
I formed my findings from the candidate, the relevant contracts and mathematical inputs before consulting the reviews of the supporting claims.

**Verdict.** Both constructions establish (5) under the stated inputs and failure of complex strong Atiyah for torsion-free groups.
The determinant, coefficient, eigenvalue and marked family assertions hold with their respective hypotheses.
Both examples separate the stated action conditions unconditionally.
The grading in (5) is over \(\Gamma\) only.
For general \(\Gamma\) in (2), obtaining the linear data leaves the grading of \(D\rtimes_Q\Gamma\) as a separate hypothesis.
The unrestricted [A0006 questions](../../tasks/Yin_T_A0006_v2.md#contract) remain open.

### Linear data and ambient group

The identity \(M_{gh}=M_g+A_gM_hP_g^{-1}\) follows by cancellation of \(A_gP_g^{-1}\).
The image of each \(M_g\) lies in finitely many output coordinates, even if a row reads infinitely many inputs.
The span of the translated rows is countable, and evaluation by \(W\) surjects onto the dual of every finite-dimensional subspace of it.
Indeed a nonzero annihilator of the image would be a nonzero functional on \(W\) vanishing on all of \(W\).
This suffices for the identity on \(D^*\), since both sides use finitely many evaluations.
For the free group, basis labels for the row occurrences avoid any relations among the rows.
The action on finite sums carries the term \(x(d)v\) to \(x(Q_gd)A_gv\).
Composition with \(R\) intertwines this action with \(M\mapsto A_gMP_g^{-1}\), so uniqueness of the cocycle with the prescribed generator values gives the first identity in (3) on every word.
The permutation module has elementary abelian sites and the actor is torsion-free, giving \(s=1/4\) by C529.

The orientation formula of C529 uses only the reserved pair and the positive blocks.
Rotating just those blocks therefore implements the desired translation on each line.
The simultaneous rotations and line permutations obey the affine action law even for infinitely many nonzero translations.
Conjugating a shift permutes the enlarged set of free generators, so there is no requirement that rotations commute with shifts.
The extra matrix lines and their rotation groups are fixed.
The free product is torsion-free by cyclic reduction, and the two successive extensions have torsion-free kernels and quotients.
Disjoint positive blocks give the product law for diagonal events conditional on \(q\).
Off-diagonal matrix units give zero trace against the other commuting factors by cyclicity and their orthogonal initial and final projections.

Taking \(j=1\) in (1) puts \(e_0\) in the kernel algebra.
For \(Y_l^0=dj\), the bounded coefficient \(d\) commutes with \(\mathcal N(K)\) and satisfies \(dd^*=e_0\), so conjugation implements \(l\) after compression.
The group \(K\times\ker\rho_0\) gives the product trace.
The average of the powers of the cyclic matrix has normalized trace \(1/p\) and projects onto its fixed space.
Removing it gives \(t=s(p-1)/(4p)>0\) and (6), including \(Z=-e\) for \(p=2\).
All operations use rational coefficients and actual inverses preserved by subgroup inclusion.

### Characters, translations and trace

Equivariance of \(R\) gives \(f(Q_gd)=P_g^\vee f(d)\).
The inverse translation in the exponent gives the minus sign in (7), hence
\[
       X_wY_dX_w^*=Z^{(Rw)(d)}Y_d .
\]
The average in (8) projects onto the fixed space of \(Z^aY_d\).
These projections commute, and a nonzero vector common to two different values of \(a\) would be fixed by a nontrivial power of \(Z\), impossible by (6).
Summing (8) over \(a\) leaves only \(j=0\).
On each joint projection the exponents add, giving consistent events for arbitrary finite lists, including dependent evaluations and zero projections.
Conjugation by \(X_w\) thus sends the event at \(a\) to the event at \(a+(Rw)(d)\), while \(Y_g\) replaces \(d\) by \(Q_gd\).

Moving \(X_w\) left through a bracket replaces \(F(x)\) by \(F(x)+FRw\).
On the cell \(K'(x)=v\) the product of the two translations in (10) consequently adds \(v+F(x)+FRv\).
Conjugating by \(Y_g\) changes the vector to \(P_gv\) and the function argument to \((Q_g^\vee)^{-1}x\).
These calculations give all three identities without requiring any probability law on \(D^*\).
For \(B=I_W+FR\) invertible, \(I_{D^*}-RB^{-1}F\) is a two-sided inverse of \(I_{D^*}+RF\).
Each cell is translated by \(Rv\), so its image is again a finite evaluation event.
The initial and final partitions both sum to \(e\), proving unitarity.
For \(F_g\) one has \(BP_g=A_g\), giving covariance and exactly the second law of (3) for the product of two corrected actors.

For (4), evaluating the transformed pair in (11) on \(A_g(w,u)\) cancels the two \(C_gw\) terms and leaves \(y(w)+a(u)\).
This gives an action on the copies since \(ga=L_g^\vee a\) permutes their indices bijectively.
The same permutation on the diagonal matrix units therefore gives the required covariance.
The product law uses that the \(Y_g\) fix these matrix units.

All factors except \(Y_g\) are supported in \(\ker\rho\), including the \(Y_d\) in (8).
Bounded products preserve the asserted degrees by translation of the Fourier vectors, so \(g\ne1\) forces zero trace.
At \(g=1\) the cocycle gives \(F_1=0\).
For \(w\ne0\) one uniform coordinate with nonzero coefficient makes each exponent uniform, independently of the cyclic matrix.
For \(w=0\) and \(u\ne0\), evaluation at \(u\) has equal fibers on \(U^*\), with equal diagonal weights against every power of \(Z\).
In both cases (6) kills the average.
Zero-dimensional \(U\) needs only one copy and no nonzero \(u\) test.

### Consequences of the regular trace

The normalized trace inner products of the representing unitaries are \(\mathbf1_{\{a=b\}}\).
Their span is dense in the trace Hilbert space of the generated algebra, so the intertwining unitary gives a faithful normal embedding there.
Restriction preserves this argument and finite direct powers multiply the trace factors.
For bounded matrices the moments in the corner scale by \(t\), and extension by zero adds mass only at zero.
Schur elimination subtracts the pivot rank at each inverse operand, so full square rank transfers to full rank relative to the corner.
Adjoining the identity on the complement, inverting and compressing back realizes each corner inverse in the ambient affiliated algebra.
The same elimination scales the final rank, including that of an unbounded output after subtracting a parameter in the corner.

These are the inputs used in the transfers of C529.
Restriction to the finitely generated subgroup of all formula letters preserves the inverses and singular measures.
The comparison for rational entries in C529 then gives \(tL_-(A)\le L_-(B)\) for an integral matrix \(B\) on a finitely generated torsion-free group.
The rank-zero test for \(\lambda e-ze\) isolates the scalar \(\lambda\), so the singleton argument gives membership in \(F_{\rm tf}\).
For an eigenvalue the kernel in the corner has strictly positive trace and lies in the ambient kernel after subtracting that eigenvalue times the ambient identity.
Thus C497 applies over \(kF_{\rm tf}\), with no adjoints of arbitrary coefficients introduced.
A transcendental eigenvalue for algebraic coefficients forces \(F_{\rm tf}\not\subseteq\overline{\mathbb Q}\).
The Gram obstruction follows with the stated failure hypothesis and can occur on a different group.
Under individual integral determinant class for all torsion-free groups, the polynomial rank comparison and its direct powers give the coefficient conclusions of C529 with the original restrictions on embeddings and bounded torsion.

For marked families the same additional determinant hypothesis is required.
In the free case each marked basis element uses boundedly many output vectors chosen from the basis and the same number of individual row labels.
At most \(p^{m_g}\) joint cells are needed in (9).
The support of a row on the input basis affects the action on the bits and need not be finite.
In (4) there are \(p^{\dim U}\) copies, with bounded matrix size and a bounded number of coordinates read by the marked vectors.
Thus finitely many formula patterns suffice in each family, with a common positive trace.
The two spectral cutoffs of C529 give convergence of the graph projections in moments on each convergent subsequence of ambient markings with constant formulas.
They use rank convergence of the equation matrices and the fixed trace of each graph projection.
The lower left block recovers half the word operator.
Equation (5) supplies the required normalized word traces, so the limiting ranks agree with those of the original limiting marking even without a realization of that limit.
Taking further subsequences and the maximum of the finitely many bounds gives both assertions.

### The two distinctions

In the first example \(d(e_0)=0\), so the extra generator acts by an involution with rank-one difference from the identity.
The original shift, swaps and transvections still act transitively on nonzero vectors, giving the obstruction of C532.
On any proposed finite-site decomposition, \(P_T'-I_W\) has finite rank and hence image supported on finitely many sites.
Moving or changing any vector at an outside site would give a nonzero component at that site.
Thus \(T-I_W\), and hence \(d\), vanish on all but finitely many sites.
The enlarged finite set \(Z_*\) contains every input and output exception for \(S\).
On an infinite orbit its forward exit is past the last retained site, and finite orbits meeting it are entirely retained.
Nothing that exits can return.
The compressed state therefore evolves by a single map on a finite set and determines \(d(S^ne_0)\), contradicting the unbounded gaps between its infinitely many ones.

In the second example C121 excludes nontrivial torsion in the constant term, and the first nonzero homogeneous part of positive degree survives every positive power over \(\mathbb Z\).
The specialization has finite image, so finite-index induction gives property (T) for \(\Gamma\).
Every elementary parameter modulo two with \(z=\varepsilon\) lifts to a multiple of three.
The dual number kernel contains the off-diagonal matrix units with arbitrary coefficients and their conjugates give the trace-zero diagonal differences.
This proves surjectivity onto \(B\rtimes E\).
The coordinate orbits separate \(B\), and equivariance of \(j\) converts the cocycle identity into the lower row of the action law in (4).

The action on \(J'\times W'\) is by fiber bijections, and finite support makes the zero section commensurated.
Property FW gives an invariant replacement with singleton fibers outside a finite invariant set \(J_0'\).
Extending the resulting finitely supported values by zero gives a map \(H(x)=\sum_i x(e_i)u(i)\).
Off the exceptional indices the contribution to \(F_gR\) is \(HR-A_gH(Q_g^\vee)^{-1}R\).
On \(N_0\) this equals \((I-A_g)HR\), so all its rows use a fixed finite set of functionals.
The exceptional indices add only finitely many more.
This contradicts the full infinite-dimensional row space \(j(B)\) realized already on \(N_0\).
The exclusion is for the indicated comparison action and permutation modules.
For the actual row space the fixed-vector argument of C533 still applies because \(\Gamma\) has property (T) and surjects onto \(E\).
Equality of elementary conjugates with distinct parameters forces commutation with their matrix unit over the domain \(\mathbb F_2[t]\), and a trace-zero scalar in size three is zero.
Thus the nonzero orbits are infinite and the exclusion of covers in C533 retains its factorization hypothesis.

### Source coverage

I checked EJZ10, arXiv:0809.4095v2, Theorem 1.1 on p. 1, at the statement and application level.
Both \(\mathbb Z[t,z]\) and the dual numbers over \(\mathbb F_2[t]\) are finitely generated unital associative rings and the matrix size is three.
I used the MSY23 source unit for the division closure convention and the prior findings below at the indicated unchanged interfaces.
The additional source notes and wording in C531 preserve its property FW argument.
I found no missing substantive source input at these scopes.
I did not re-audit the external proofs, reproduce the literature search or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0535_v1.md#decision-initial) | Fixed proposal of 2026-12-14T01:24 UTC with all ten declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0535_v1.md#statement) | Both sufficient conditions, free groups, (5), transfers, marked families and unconditional distinctions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0535_v1.md#argument) | Whole proof including (3), the ambient action, (6)–(11), regular trace, comparison and the two examples. |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#argument) | Common corner, returns, extra matrix units, permutation step and comparisons in [parts 1–3](../../claims/Yin_C_A0529_v1.md#statement), with [R472](Yin_R_A0472_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, spectral supports and reflection of units, with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C164](../../claims/Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Normal embedding from equality of trace inner products, with [R173](Yin_R_A0173_v1.md#algebraic-rank-attainment). |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Schur recursion (13)–(19) and actual inverse operands, with [R38](Yin_R_A0038_v1.md#whole-argument-finding). |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#statement) | Torsion-free field, eigenvalues of rational expressions and conditional Gram implication, with [R439](Yin_R_A0439_v1.md#finding). |
| [Finding](#finding) | [C531](../../claims/Yin_C_A0531_v1.md#property-fw-and-torsion) | Property (T) implies FW and the replacement by singleton fibers, with [R474](Yin_R_A0474_v1.md#finding). |
| [Finding](#finding) | [C532](../../claims/Yin_C_A0532_v1.md#an-action-transitive-on-nonzero-vectors) | Transitivity and exclusion of detecting cocycles, also the finite-site and eigenvalue scopes of its [statement](../../claims/Yin_C_A0532_v1.md#statement), with [R475](Yin_R_A0475_v1.md#finding). |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#a-kazhdan-semidirect-product-with-only-involutions-as-nontrivial-torsion) | Specialization, dual numbers, fixed vectors, nonzero orbits and the [factorization restriction](../../claims/Yin_C_A0533_v1.md#statement), with [R476](Yin_R_A0476_v1.md#finding). |
| [Finding](#finding) | [C121](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Level-three torsion test and finite-index induction, with [R158](Yin_R_A0158_v1.md#whole-finding). |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 for the elementary group of size three over both rings specified above. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Definitions 4.7 and 4.10 for actual inverses in the ambient algebra. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex coefficients and torsion-free failure hypothesis. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero, both group classes and limits of the conditional conclusions. |
