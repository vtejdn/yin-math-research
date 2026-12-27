---
author: Yin
---

# Independent review of the localized index obstruction and the power trace construction

## Finding

At 2026-12-27T12:41 UTC I independently reviewed for Yin the entire statement and argument of [C2082 v1](../../claims/Yin_C_A2082_v1.md#decision-initial), identified by the initial decision of 2026-12-27T12:38 UTC.
The SHA-256 of the working file was `8dcc2f80a7ab7b66f12bea90260860f168e116e90d7cbd383ccf9f2ddc3839ae`.
I worked in an isolated agent context, with no role in proof development and no proposer discussion, drafts, defenses or prior verdict on this candidate.
I formed my mathematical findings from the fixed text and the relevant Task contract before checking the selected decisions and review coverage of the inputs.

**The argument proves the statement at its full stated scope.**
The obstruction concerns the specified localized changes of the particular matrices in (4).
The construction without the moment condition genuinely separates the power traces from control at the individual sites.
Neither result settles [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
I found one attribution to add for a step proved locally, detailed below.

### Kernel, sites and changes of group

On either kernel the null space of the restricted difference is the common intersection, so the two complementary projections there have ranks at most \(\operatorname{rank}K\).
Their trace difference is integral.
The coisometry identifies the complement of \(E_0\) unitarily with the target, adding precisely \(E_0\) to \(U^*P_-U\) in the kernel of the compression.
The polynomials converge strongly to the respective kernel projections by bounded spectral convergence, so one can pass to traces inside each finite block.
The resulting difference \(P_+-U^*P_-U\) has finite rank, hence absolutely summable diagonal in any orthonormal basis.
Only the distinguished block contributes, with trace \(d\) for the unnormalized matrix trace.
For positive powers the identity \(UU^*=I\) and telescoping give the identical block calculation with finite-rank differences.
On the free tree the map to final edges is bijective off the root.
Changing the root affects only the intervening path, and the free edge orbits give the required regular traces even for the cyclic group.

Restriction to the finitely generated support and subsequent inclusion both preserve the trace by the right coset decomposition of left convolution.
Free product normal form and the direct product with an infinite cyclic group preserve torsion-freeness.
Since \(X=A^*A\) and \(y^*=(1+s^{-1})e_i^*X\), positivity in (4) gives both kernel inclusions, and the last Fourier multiplier vanishes only on a null set.
For the size assertion a global minimum is minimal in the fixed regular representation as well.
At rank \(k+\alpha\), \(0<\alpha<1\), every one-column deletion has integer rank \(k\).
The closed range of the first \(n-1\) columns is unchanged on retaining only the \(k\) columns that increase its dimension, since the nested range projections have faithful trace.
Adjoining the last column would give a smaller fractional matrix if \(n>k+1\), including when \(k=0\).
The adjoint gives the other dimension, as in C892 and its review R849.
Thus the square replacement keeps the minimum of the total size, with no claim about the number of terms.

The finitely generated \(\Gamma\) admits the finite marking required by C561.
I checked the embedding argument of part 1 against R506.
In the free lists the isolated pair of different residues can cancel only by reversal, while a run at one loop retains a nonzero power of an infinite-order label.
Amalgam normal form therefore embeds both vertices, and the tree fixed point argument puts finite subgroups inside conjugates of \(\Gamma\).
Conjugacy of the matrices of \(j,j^2\) makes their nested centralizers equal in finite dimension over every field.
Both commutators map to the identity, and rows three and four then force the two generators to do the same.
I use the normal form and tree inputs at the scope checked in R506.
The extra cosets are countably many copies and require no comparison of the two groups' word lengths.

For finite propagation in a word metric from a finite generating set, the columns of a finite-rank operator span its range by density and finite dimension.
Each has finite site support, and the same holds for the adjoint.
For left convolution one can measure propagation of group-ring operations by the right invariant distance \(|gh^{-1}|\).
There \(\ell+|m|\) is bounded by a constant times word length and each Neumann term propagates at most linearly in its degree.
Bounded invertibility supplies a strict geometric norm bound, which absorbs the polynomial moment weights and the number of terms in any fixed finite composition.

### The spectral endpoint

The coefficient of \(s\) in \(h_0\) is \(\|Xe_i\|_2^2>0\), so the inverse series at zero gives \(f(0,p)>0\) uniformly on a small interval of \(p\).
The circle integral for \(C\) diverges at \(b=1\) for every fixed \(N\).
At \(w=\delta\), all finite partial sums of \(m_j b^j\) tend to zero as \(N\) increases, forcing their first moment in \(j\) to diverge.
The derivative inequality for \(g\) follows from \(D_b^2\le w\sum j^2m_jb^j\).
Consequently at a zero of \(g-f\) its partial \(w\)-derivative is at most \(-\beta/\delta+M_0<0\).
After fixing \(N\), compactness allows \(\lambda\) to dominate both \(\sup |F_p|\) and \(\sup F/p_0\).
At a critical point of the resulting curve \(p'=0\), so the derivative along the curve retains the strict sign.
Opposite endpoint signs give the unique crossing, with \(p''<0\) there.
The increasing branch thus gives \(w'(0)<0\) in the variable \(r=\sqrt{z-c}\).

I checked (7) by using \((1-ah)U_1=ah-w/(1+w)\) and the analogous right product for \(U_2\).
The linear terms cancel and the cross coefficient is \(-ab/w=-\lambda p/(1+w)\).
The squared norms follow from \(\tau((1-ah)^{-2})=1+w+D_a\) and its cyclic counterpart.
Thus the sign of \(F_w\) gives the strict geometric bound before the maximum and equality there.
For a centered alternating product of length \(l\), the \(l+1\) ways to pass directly from removal to creation and the \(l\) possible positions of a preserved syllable exhaust the nonzero terms.
The creation norm and adjoint removal norm are the corresponding \(L^2\)-norms, and compression costs at most one operator norm.
This proves norm convergence for \(z>c\) and permits multiplication of the inverse formulas in (8).
Every positive power in the series still contains a centered cyclic letter after the exterior factors in the conditional expectation.
The zeroth power contributes \(w/(b(1+w))\) times the right inverse, giving the factor \(pa\) in (9).
At \(r=0\) the \(p\)-derivative term vanishes, and \(\tau(k_p(1-ah)^{-2})>0\) follows by cyclicity, faithfulness and invertibility of \(1-ah\).
Hence \(\kappa<0\).
The inverse excludes spectrum above \(c\), while a resolvent at \(c\) would have an even Taylor expansion in \(r\), proving \(\|T\|=c\).

### Regularity and the determinant

Neither \(N\) nor \(\lambda\) depends on the later rank \(R\).
Near \(r=0\) the normalized letters are analytic and centered, with uniform bounds for each fixed number of derivatives.
In an \(a\)-fold derivative at most \(a\) letters lose the unit \(L^2\)-norm bound, and the undifferentiated scalar factors have modulus at most one.
The preceding count therefore gives \(O((1+j)^{a+1})\) including all choices of differentiation.
After the outside factors the only possible cancellation of the inner alternating word occurs at its first \(H\)-letter if the preceding cyclic factor is scalar.
This leaves length at least \(2j-1\), whereas two words of lengths below \(j\) have relative length at most \(2j-2\).
Cauchy–Schwarz in the last Fourier variable leaves weight \(h-b-1\) for the \(b\)-th angular derivative.
At least one tail of length \(\ge j\) is necessary, giving the exponent \(a+b+2-h\le-2\) in (10), also when the angular derivatives split between both vectors.
This proves uniform convergence through the required total order without taking an operator norm limit of the resolvent at \(c\).

The change of variables contributes \(1/(\pi\sqrt{cL})\) from Haar measure and \(1/L\) from the inverse.
In the half-plane \(v_0\ge0\), the Taylor remainder after \(i\) derivatives is \(O((v_0+|t|)^{2D+2-i})\).
Each \(x\)-derivative costs two powers of \(v_0\) along \(v_0=\sqrt{x+t^2}\), where \(|t|\le v_0\).
The resulting derivatives through order \(D\) are integrably dominated up to zero.
Integration by parts gives the stated recurrence, with coefficient \(-1/2\) of \(x\log x\) in \(J_0\).
A monomial \(v_0^{2a+1}t^{2b}\) first contributes a logarithm at order \(a+b+1\).
Thus the sole contribution at order one in the summed trace is \(-\kappa/(2\pi\sqrt c)\).

At infinity the logarithmic derivative of the finite determinant is the trace of the perturbed resolvent minus the unperturbed one.
The trace-norm telescoping estimate permits coefficient comparison, giving \(-q\sum_{k\ge1}\mathrm t(W^k)z^{-k-1}\).
Integration fixes (14) with value one at infinity, and the determinant itself continues across possible zeros on \(z>c\) without any assumption of selfadjointness of the perturbation.
The exponent has a finite limit and first logarithm \(-qB_*x^2\log x/2\).
At order \(2R+2\) its exponential can yield logarithmic degree \(R+1\) only by taking this term \(R+1\) times, with the nonzero coefficient in the claim.
The determinant has at most \(R\) logarithms and its bounded entries preserve the stated little-oh remainder under multiplication.
Uniqueness of the finite expansions gives the contradiction also for \(R=0\), when the empty determinant is one.

### Positive realization and failure of domination

The conditional arcsine law gives the interval estimate by bounding \(x^{-1/2}\) by \(\epsilon^{-1/2}\) on \([\epsilon,\infty)\) and integrating \((t-x)^{-1/2}\) over at most \(\delta\) in length.
Faithfulness gives mass arbitrarily near \(c\) for \(T\), so the mixture is equivalent to Lebesgue measure on \((0,c)\) and has no atom at \(c\).
The mass at zero is exactly \(d/n\).
For a discrete approximant the boundary argument lies in \([-\pi,0]\) and the circle integrals vanish since every weight is below one.
The coefficient of \(z^{-1}\) bounds the masses by \(c\), permitting weak compactness and passage in the off-cut transform.
The negative real limit and monotone convergence give the inverse moment one.
On compact positive intervals the small-distance logarithmic integral is controlled by a constant times \(\sum_{j\ge1}j2^{-j/2}\), with the finitely many larger scales bounded separately.
The upper and reciprocal bounds for \(D_0\) thus both hold.
The Poisson estimate excludes singular mass anywhere away from zero, and the inverse moment excludes an atom at zero, proving \(\sigma\ll\mu\).

The vector \(\Omega\) averages the diagonal laws in separate copies, so the spectral density construction gives \(\|\xi\|^2=\int t\,d\mu(t)>0\) and \(\|S^{-1/2}\xi\|^2=1\).
The latter implies \(\xi\xi^*\le S\).
Each rank-one difference realizes normalized moments, hence \(n\) copies have rank \(n\) and the required summed traces.
For \(d>0\), \(D_0(-a)/a=\int [t(t+a)]^{-1}\,d\sigma(t)\) diverges by the atom of \(\mu\) at zero.
Thus \(\xi\perp\ker S\) but \(\xi\notin\operatorname{ran}S\), proving equality of the kernels.
The perturbed cyclic transform is \(1-D_0^{-1}\), so the reciprocal bound and the kernel equality give absolute continuity with respect to \(\mu\) on the full support.
Multiplication by the square root of the density identifies this cyclic restriction with a reducing subspace of the cyclic model for \(\Omega\).
The orthogonal complement of the original cyclic space of \(\xi\) is unchanged.
Separate infinite lists absorb the two summands of each modified copy even if their models overlap in a single copy.

After removing an \(n\)-dimensional subspace of the infinite kernel the remaining operator is still unitarily equivalent to \(S_+\).
Composing this equivalence with \(V\) on \(E_0^\perp\) and killing \(E_0\) gives the claimed coisometry.
For any bounded \(B\), cyclicity on terms containing \(V-I\) gives \(\operatorname{Tr}(V^*BV-B)=0\).
Thus the power traces persist and the kernel projection difference before adding \(E_0\) has trace zero, giving index \(n\).
The example \(A=(1,0)\) has \(d=1<n=2\).
For each polynomial in the final test the constant term adds \(n\) and the root already supplies the entire trace, so the nonroot sum is zero.
Summable domination would pass this equality to the kernel and force index \(d\), contradicting the example.

### Source coverage

I checked the cited tree, reduced-word, transform and perturbation references at the scopes below.
The argument supplies its own calculations and invokes no external theorem about positive branches, edge asymptotics or spectral averaging.
I did not re-audit the underlying general source proofs.

The first identity of (16) also has a known attribution, absent from the reviewed text.
I checked [L. F. James, arXiv:math/0505606v1, p. 2, (1)–(2)](https://arxiv.org/pdf/math/0505606v1#page=2) for the Cifarelli–Regazzini or Markov–Krein identity.
Take \(\theta=1\), \(H=\mu\), \(g(t)=t\) on \([0,c]\) and replace the source variable by \(-1/z\), initially for \(z<0\).
Bounded support ensures the log integrability in James's (1).
For the law \(\nu\) of the Dirichlet mean, James's (2) then gives \(D_0(z)=\int z/(z-t)\,d\nu(t)\), which continues off the cut and identifies \(d\sigma(t)=t\,d\nu(t)\).
This identifies the transform only.
The local proof independently establishes (16), including the absolute continuity needed for the spectral realization.
The checked citation belongs with that identity and requires no change to the proof or its dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2082 v1 initial decision](../../claims/Yin_C_A2082_v1.md#decision-initial) | Fixed candidate and declared uses of its inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2082_v1.md#statement) | All hypotheses and conclusions, including (1)–(5), the group transfers, finite propagation, inverse operations, realization and index discrepancy. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2082_v1.md#argument) | Whole argument through (17), the kernel and coisometry construction and the final domination test. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Regular trace convention, restriction to the support and scope of the open question. |
| [Finding](#finding) | [C892 v1](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Only squareness under least total size, checked directly in the fixed regular representation. |
| [Finding](#finding) | [R849 v1](Yin_R_A0849_v1.md#minimality-and-the-two-restrictions) | Independent coverage of the column deletion and adjoint argument. |
| [Finding](#finding) | [C561 v1](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Part 1 for the marked subgroup, finite subgroups and all finite-dimensional linear images. |
| [Finding](#finding) | [R506 v1](Yin_R_A0506_v1.md#the-group-and-the-two-free-lists) | Independent coverage of the edge maps, embedding, finite subgroups and centralizers, with its normal form and tree inputs. |
| [Finding](#finding) | [Con94 U001](../literature/Con94/Yin_U001.md#tree-module-representations-and-domains) | Tree example with the zero-action summand omitted, checked directly. |
| [Finding](#finding) | [L97 v1](../../ledger/Yin_L_A0097_v1.md#normal-fredholm-module-integrality) | Proposition 4 as comparison for the tree trace criterion only. |
| [Finding](#finding) | [L16 v1](../../ledger/Yin_L_A0016_v1.md#boundary-residues-and-failure-of-an-algebraic-cavity-repair) | Comparison with the earlier logarithmic exclusion for finite algebraic products. |
| [Finding](#finding) | [HM13b](../literature/HM13b/readme.md#yin) | Definition 1 and Lemma 3 motivate (6), with the positive branch established locally. |
| [Finding](#finding) | [C7 v9](../../claims/Yin_C_A0007_v9.md#a-norm-estimate-with-explicit-constants) | Three components of centered multiplication and their RX06 attribution, with the alternating estimate checked directly. |
| [Finding](#finding) | [CGK09](../literature/CGK09/readme.md#unaudited-discovery-overview) | Appendix A as background for the scalar rank-one formula, checked here by inversion. |
