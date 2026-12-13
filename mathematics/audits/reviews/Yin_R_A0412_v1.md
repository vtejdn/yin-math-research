---
author: Yin
---
# Independent review of the determinant test on the negative central summand

## Finding

At 2026-12-13T17:31 UTC I found all three parts of [C470](../../claims/Yin_C_A0470_v1.md#statement) proved at their stated scope.
I checked the entire argument and the [initial decision](../../claims/Yin_C_A0470_v1.md#decision-central-projection) of 2026-12-13T17:21 in Git blob `06b1322a4819d29519a3f413430600501f7347ad`.
I was a separate reviewing agent for Yin and took no part in developing the proof.
I received the fixed candidate and the assignment to check its dependencies, with access to the rules, Task, supporting materials and original sources.
I formed my findings without a development dialogue, author defense or prior review conclusions.
I then compared [R408](Yin_R_A0408_v1.md#finding) with the same [C467](../../claims/Yin_C_A0467_v1.md#statement) I had checked, Git blob `6ba10b1f03d08fa8fc06288d3f6a1a03c4e693bd`.
Its independent coverage applies to the inputs used here.

For [A0007](../../tasks/Yin_T_A0007_v1.md#contract), the remaining counterexample obligation for this particular nonsofic group is the inequality on \(p\) for every size and every integral matrix over \(P\).
The inequality for \(\Gamma\), the failure of logarithmic convergence in particular models and the obstruction to one coefficient selection method leave that obligation open.

### The quotient map and the logarithmic integral

In \(S_R\) the substitution \(X(v)\mapsto X(tv)\), \(Z(v)\mapsto Z(tv)\) preserves the only nonscalar cross term because \(t(rv)=r(tv)\).
It has inverse given by \(t^{-1}\), commutes with the two actions and preserves \(L_0\) in both directions.
It thus induces the claimed automorphism of \(H\) fixing \(F_2\) pointwise.
On the central line the map and its inverse multiply the coordinate by \(2\) and \(1/2\), respectively.
Consequently \(\theta^{-n}(\iota(\mathbb Z))=\iota(2^{-n}\mathbb Z)\).
Passing through \(q\) gives the kernels in C470, including \(C_0=\{1\}\) and \(C_1=\langle j\rangle\).
Surjectivity descends from \(H\), and every preimage under \(\phi\) of an element of \(\Gamma\) has trivial free coordinate.

For either group \(G\), averaging over \(C_n\) projects onto its fixed vectors.
These subspaces decrease, and by normality the projection onto their intersection has trace \(\lim_n 2^{-n}=0\).
Faithfulness makes this projection zero.
Hence the differences \(p_n\) exhaust the identity.
The coefficient of the identity in \(p_ng\) is
\[
  2^{-n}\mathbf1_{C_n}(g)-2^{-n-1}\mathbf1_{C_{n+1}}(g)
  =2^{-n-1}\bigl(\mathbf1_{\{1\}}-\mathbf1_{\{j\}}\bigr)(\phi^n(g)).
\]
This proves (2) with the normalized trace on \(p\).
Applying it to diagonal entries of polynomials in \(A^*A\) works because the group-ring map preserves products and adjoints.
The coefficient norm bound gives one compact interval for the squared singular values.
Equality of polynomial integrals there identifies the full finite measures, including their masses at zero.
The unnormalized matrix trace gives total mass \(m\) after summation.
The positive part of \(f(\sqrt{\cdot})\) is bounded on this interval, and monotone convergence applies to its negative part.
Thus (1) holds even with value \(-\infty\), without passing a discontinuous logarithm through a weak limit.

Each \(\phi^n(A)\) is integral, which gives one direction of the equivalence.
For the other, the matrix \((1-j)(A^*A)^k\) vanishes on \(1-p\) and on the kernel of \(A\) in \(p\).
On the remaining spectral subspace the logarithm is \(\log 2+2k\log t\).
Its integral is \(r\log 2+k\mathcal P_{G,-}(A)\) because the corner trace doubles the group trace.
Here \(0\le r\le m/2\), so a negative value of \(\mathcal P_{G,-}(A)\), including \(-\infty\), contradicts \(D(G)\) for some positive integer \(k\).
When \(r=0\) the omitted-zero integral on \(p\) is zero.

### Approximation on the cover and the free presentation

In C467 the joint finite quotient separates each fixed element off \(\iota(B)\) from the central line eventually.
The corresponding coset permutation then has no fixed points in any character block.
For \(a/2^b\) on the line, the second factor of C467 (4) differs from one by at most \(2\pi |a|2^n/(2^b(2^{2n}+1))\).
The equal dimensions therefore allow the odd indices \(k=2h+1\) to be averaged using the first factor alone in the limit.
For \(n\ge\max(b,1)\) the geometric sum has \(2^{n-1}\) terms and ratio \(\exp(-2\pi i\,2a/2^b)\).
It vanishes unless \(2a/2^b\) is integral, in which case the common phase distinguishes integers from nonintegral half-integers.
This yields precisely \(\tau_{P,-}\circ q\).

On \(p\), either representative \(w\) or \(jw\) has square \(-1\) and adjoint equal to its negative.
Thus \(pA(w)/2\) is a projection with both diagonal entries \(p/2\), of total trace one for \(\operatorname{Tr}_2\otimes\tau_{P,-}\).
The positive singular value \(2\) contributes \(\log 2\).
The lifts of the class in \(P/\langle j\rangle\) are exactly the stated \(s\), since the composite quotient has kernel \(\iota(\tfrac12\mathbb Z)\).
For any one fixed such \(s\), \(q(s^2)=j\).
In every finite image doubling on the image of \(B\) is bijective, so \(-1\) cannot be an eigenvalue of \(V_n^2\).
With the same lift in both entries the Schur complement is \(I+V_n^2\).
Its mean squared singular value is \(2+2\operatorname{Re}\operatorname{Tr}(V_n^2)/d_n\), positive and tending to zero by the trace limit at \(s^2\).
The arithmetic-geometric mean bound therefore gives divergence to \(-\infty\) after division by \(d_n\), with no zero singular values at finite stages.
The argument requires the specified fixed lift and gives no uniformity over varying lifts.

For a finite-image monomial representation, the basis choice of C467 makes all Galois conjugates unitary and monomial.
Their direct sum still factors through the same finite group and has rational normalized trace.
The tensor square has the square of this trace, also rational and hence unchanged by its own full Galois average.
The proposed pointwise limit would then be \(\mathbf1_{\pi^{-1}(\{1,j\})}=\mathbf1_{\ker(\phi\circ\pi)}\).
The composite remains onto \(P\), contradicting the monomial criterion of C467 and nonsoficity.

### The loss of rank

The scalar projection \(S_R\to R\) kills the central correction in \(z_R(L)\) and retains the order-four matrix \(v\).
Thus its nonidentity powers are distinct from \(j\), and the free generators fix \(v\) entrywise.
The three projections correspond to eigenvalues \(1,-1,\{i,-i\}\), respectively.
Their traces are \(1/4,1/4,1/2\) for either trace because the \(j\)-translate of each has zero identity coefficient.
Each \(g\in\{1,y,d\}\) commutes with all three projections, so \(\sum_g Q_g g\) acts unitarily on each of their orthogonal ranges.
The sum \(\sum_i\gamma_i\) has norm at most \(a<a+2\), so the geometric series gives an inverse for \(B_0\) and the product defining \(T\) is invertible.
Clearing denominators gives integrality.
Positive coefficients at free coordinate \(1\) supply the kernel generators, and right multiplication by \(B_0\) cannot annihilate either of the other blocks.
Multiplication by kernel elements then recovers \(y,d\), so the support generates \(P\).

In the coset matrix the term of label \(g\) in column \(x\) has free coordinate \(u_{g,x}=s(gx)^{-1}gs(x)\).
Even when \(gx=hx\), equality of these coordinates forces \(g=h\).
Thus selection of whole coefficients retains or removes actual edges separately.
The coset representation preserves the normalized trace by the identity-coefficient test, also after multiplication by the diagonal \(p\).
Removing the common invertible right factor preserves the range.
For each retained edge the block \(Q_gu_{g,x}\) has initial projection \(Q_g\) in column \(x\) and final projection \(Q_g\) in row \(gx\).
Edges of one label have different columns and different rows, and distinct labels give orthogonal projections even in a common column or row.
Their rank contributions therefore add with weight \(1/N\), unchanged by unitary row and column translations.

If translation puts every retained edge over \(\Gamma\), its free coordinate has the form \(r_{gx}^{-1}c_x^{-1}\) for the free coordinates \(r,c\) of the row and column factors.
Along a path from column \(x\) to column \(z\) via row \(gx=hz\) the product \(u_{h,z}^{-1}u_{g,x}=c_zc_x^{-1}\) therefore telescopes around a cycle.
Substituting \(u_{g,x}\) also cancels the intermediate representatives, leaving the label word conjugate to the identity.
In a cycle without backtracking consecutive labels differ, including on parallel edges.
Deleting identity labels leaves a nonempty word whose neighbors either have different generators or have the same sign across a deleted identity.
This freely reduced word gives the contradiction.
The forest has at most \(2N-1\) edges, so at least \(N+1\) edges of weight at least \(1/(4N)\) each are lost, including when \(N=1\).
The estimate concerns the specified selections and translations only.

### Dependencies and source scope

I found the source identifications adequate for the uses in C470.
I checked the relevant arguments of C467 and the theorem interfaces in the originals listed there.
The ring is generated by the displayed Laurent and nilpotent generators since \(X(e_i)U(1)=Z(e_i)\).
EJZ10, Theorem 1.1 and (6.1), apply in rank three, and finite generation and property (T) pass to \(\Gamma\).
The central image \(B^3/\mathbb Z e_1\) is infinite.
The columns of \(Y\) give the required cycle, and evaluation gives \(D(2e_2)=e_2\) and \(De_3=e_3\) on that image.
This verifies BJ26, Theorem B (1.1), in the countable semidirect product.
I also checked the direction of transport and the contradiction from the orders in BJ26, pp. 4–6, accepting its expander decomposition and Lemma 2.1 as inputs.

In the finite Laurent tests \(h>2N\) prevents collisions and \(2^NM\,2^k\) is a multiple of \(M\) throughout \([-N,N]\).
The central additive test therefore imposes precisely integrality in the first coordinate and zero in the other two on the finite list for large \(M\).
This gives local embeddings and hence soficity of \(\Gamma\).
ES05, §6, Theorem 5, applies with \((A^*A)^2\) giving \(4\mathcal P_\Gamma(A)\) in the omitted-zero convention.
In C467 (3) the first kernel forces scalar form, and the second condition on the scalar is \(\epsilon(v)=0\) for \(H\) or \(\epsilon(v)\in Be_1\) for \(H/\iota(B)\).
Finite ring reductions preserve the actions and separate failures of those scalar tests, while a nontrivial free coordinate is separated by completing the partial permutations along its reduced word.
In C467 (6), the norm of \(1-\xi\) for a nontrivial root of unity has absolute value at least one.
The mean squared distance of its conjugate phases from one is thus at least one, bounding their mean real part above by \(1/2\) and trivially below by \(-1\).
The resulting inequalities force fixed fractions tending to one on the kernel and of upper limit at most \(1/2\) elsewhere.
Taking Cartesian powers on each finite word set then meets the permutation trace condition of BS15, Proposition 3.4.
I accept these external inputs at the stated interfaces without a full review of the external proofs.

The scalar construction and phases agree with Bur26, §§2–3, and the use of character blocks agrees with the second proof of Tho10, Proposition 3.3.
I also checked [L98](../../ledger/Yin_L_A0098_v1.md#a-bound-from-an-extremal-coefficient) at the cited estimate.
The positive factor \(\epsilon(PP^*+\epsilon I)^{-1}\) gives subharmonicity and the degree action preserves the boundary law, so the disk mean bound concerns the ordinary determinant, which vanishes for nonzero kernel.
This motivates the selection test and supplies no rank or omitted-zero lower bound in C470.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0470_v1.md#decision-central-projection) | Open assessment of 2026-12-13T17:21 and all its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0470_v1.md#statement) | Both groups, all sizes and integral matrices, the fixed lifts, full Galois averages and finite-cover restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0470_v1.md#argument) | Whole proof of (1), the equivalent test, both approximation obstructions and the rank estimate. |
| [Finding](#finding) | [A0007](../../tasks/Yin_T_A0007_v1.md#contract) | Original determinant convention and the remaining obligation for this candidate group. |
| [Finding](#finding) | [C467 statement](../../claims/Yin_C_A0467_v1.md#statement) | Groups in (1) and (2), kernel bound and trace criterion used by C470. |
| [Finding](#finding) | [C467 construction](../../claims/Yin_C_A0467_v1.md#the-group) | Ring automorphisms, central quotient, finite generation and nonsoficity under EJZ10 and BJ26. |
| [Finding](#finding) | [C467 kernel](../../claims/Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Local embeddings and ES05 for all integral matrices over the kernel. |
| [Finding](#finding) | [C467 cover](../../claims/Yin_C_A0467_v1.md#two-central-quotients) | Central line, integral quotient and separating finite images of the quotient by the line. |
| [Finding](#finding) | [C467 characters](../../claims/Yin_C_A0467_v1.md#selected-characters) | Equal-dimensional blocks, vanishing outside the central line and the uniform phase estimate in (4). |
| [Finding](#finding) | [C467 monomial criterion](../../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) | Cyclotomic basis, bounds (6) and implication from approximation to soficity via BS15. |
| [Finding](#finding) | [L98](../../ledger/Yin_L_A0098_v1.md#a-bound-from-an-extremal-coefficient) | Ordinary determinant estimate (1) as motivation for seeking an injective coefficient. |
| [Finding](#finding) | [R408](Yin_R_A0408_v1.md#finding) | Compared after the independent check for matching coverage of the C467 inputs only. |
