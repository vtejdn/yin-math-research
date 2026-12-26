---
author: Yin
---
# Independent review of the positivity test and the radial limit under one commutator

## Finding

On 2026-12-26T20:11 UTC an isolated reviewing agent for Yin checked the full statement and argument of [C2001 v1, initial decision](../../claims/Yin_C_A2001_v1.md#decision-initial), dated 2026-12-26T20:08 UTC.
I took no part in developing the proof.
I formed my mathematical findings from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the relevant fixed mathematical inputs, without proposer discussions, drafts, strategy materials or a prior review of this claim.
I then checked the selected decisions and review coverage of the inputs.

The argument establishes the stated tests and reduction, including (1)–(17), the three examples after (12) and the derivative identities.
The signed cancellation after (15) remains open, so this finding gives no completion of A0001.

### The two tests and the cyclic extension

With the summed matrix trace, polar decomposition equates the two kernel traces for square \(A\).
The orthogonal summand \(Q(I-AY)=Q\) gives the lower bound \(a\), and the rational geometric polynomials give residual squares \((I-AA^*/L)^{2d}\) decreasing to \(Q\).
Thus the strict first inequality in (1) has exactly the asserted range.
If \(a=0\), the congruence would force positivity on a dense range, whereas the column in (2) has squared norm \(m\) and its overlap with its shift is \(m-1\).
For \(a>0\), choose the indicated coordinate with \(b>0\).
The norm squared of evaluation there on a single right \(G\)-coset of the range is the diagonal of the range projection, \(1-b\).
At most one noncenter occurs per coset, so \(v\le1-b\).
The two lists of edge endpoints have squared masses \(v\) and \(2s-v\), giving the bound \(\sqrt{v(2s-v)}\le\sqrt{1-b^2}<1\), with room for a rational \(c\).
This also covers \(b=1\).

In (3) the identity \(AZ=I\) and its adjoint cancel both symbols before the trace is evaluated.
Full rank precludes the positive congruence for \(0<c<1\), regardless of square integrability, as the simple zero of \(1-e^{it}\) illustrates.
For a transformed involution or a putative least failure, C1997 applies to nonzero rational square input over a finitely generated group and preserves regular rank and size.
The scalar corner has trace one on its unit and the actual matrix inverses over it.
Rotating a centered letter past an alternating centered word reduces any adjacent same-factor product to its scalar and centered parts.
Both terms have zero trace unless just a single letter of that factor was present, in which case the factor trace gives equality.
The extension therefore remains cyclic, and the original group labels together with the new shift have the group trace by reduced words.
The negative value in (2) survives in (3) without any extension of the earlier norm estimates.

### Concentration and spectral mass

The generators \(gzg^{-1}\) indexed by \(gH\) and the action of \(G\) give inverse maps between the presentation and the semidirect product.
Projection onto \(G\) proves the stated torsion assertion since the kernel is free.
For a first free letter indexed by \(aH\), the multipliers carrying it to \(H\) are precisely \(Ha^{-1}\).
Thus compression to the noncenters restricts the convolution to \(H\) on each occupied right coset, so \(\|NF\|^2=\|NFN\|\le\|E_H F\|\).
The center vector is the integral of the vector Fourier transform, giving the lower bound in (4), and the edge calculation with \(s=1\) gives the lower bound in (5).
For the reverse inequalities, compression to \(\ell^2(H)^n\) gives the supremal squared mass \(\|E_H F\|\) of a unit range vector over \(G\).
Its right translates have disjoint support cosets, and only the sites from \(H\) share shift lines across translates.
The indicated density has cosine moment \(b(1-1/m)\), and its square-root integral differs from \(\sqrt{1-b}\) by at most \(O((1+\log m)/\sqrt m)\).
Sending \(m\) to infinity first avoids any assumption of an extremizing vector.
For the C150 column, the two diagonal functions are \(1/(1+x)\) and \(x/(1+x)\), where \(x=|h-1|^2\) on the circle.
Their essential supremum together is one, with no atom there.

In (6), preservation of trace gives \(\|(I-F)\pi_H\|_2^2=0\).
The subprojection \(\pi_H\) reduces the compression since it commutes with \(z\), and the product trace gives its precise mass.
For a unit vector in the remaining upper spectral band, \(1-v\le\sqrt{2u}\) and \(\|F'N\xi\|^2\ge v^2\).
Since \(N\) reduces \(E'\), these imply \(\langle(I-E')\xi,\xi\rangle\le1-v^2\le2\sqrt{2u}\).
For fixed \(d>0\) the squared loss under the commuting product \(fg\) is at most \(2\sqrt{2u}/d+1/4<1\) for small \(u\).
The polar decomposition of \(fgR_u\) thus bounds the remaining trace by \(\mathrm t(f)p(4u)\).
After division by \(p(u)\), the limiting upper bound \(2\mathrm t(f)\) tends to zero as \(d\downarrow0\).

### Minimality and the transfer estimate

For the complex contract, fractional nullity is equivalent to fractional rank even for rectangular matrices.
If any coefficients are nonrational, their finitely many values can be separate parameters in C1986 with rational coefficient matrices and identity factorizations.
The resulting finite direct power remains torsion-free.
An already rational failure needs no parameter elimination.
Choose a rational failure minimizing the sum of the two dimensions, then the total number of terms.
For its rank in \((k,k+1)\), all proper column submatrices have integer rank at most \(k\), and deletion of one column leaves rank \(k\) since the loss is at most one.
If more than \(k+1\) columns were present, the \(k\) columns giving positive increments before the last would span the same closed range as all preceding columns by faithfulness of the trace.
Adjoining the last column to those \(k\) would give a proper submatrix with the full fractional rank.
Applying this also to the adjoint uses only rational data from the C892 argument.
It gives \(n=k+1\) on both sides, including \(k=0\).

No row is empty, and row translation and restriction to the generated subgroup preserve the minima by unitarity and right cosets.
Each proper subgroup splits some row because every row contains the identity and the labels generate \(G\).
The other rows have rank \(n-1\), and the split row acts nontrivially on their common kernel.
At least one piece therefore raises their rank and the strict decrease in term count forces full rank, also for the empty list when \(n=1\).
The common kernel of the \(B_v\) lies in the kernel of this replacement.
Since \(E_H(B^*B)=\sum_v B_v^*B_v\), the first assertion of (7) follows, and applying the expectation to \(B^*B\pi_H=0\) gives the second.

The spectral value one of the positive contraction in (8) occurs exactly on \(P\), so the strict trace bound is attainable.
The exponent homomorphism gives orthogonality in (9).
In a centered alternating product of the conjugate groups, the internal shift powers are nonzero and successive subscripts differ because each intervening group letter lies outside \(H\).
The free word cannot disappear, and a single centered letter has zero subgroup expectation directly.
This justifies replacement of the innermost copy under the trace and gives \(a_k(H)=\mathrm t(\Phi^k(I))\).
For the lower bound, \(\Phi(X)-TXT=E_H((R-T)X(R-T))\ge0\) on positive \(X\).
On the trace Hilbert space, the forms of \(\Phi\) and \(\mathcal L-\Phi\) are the squares stated in the proof, with factor \(1/2\) for the commutator.
Thus \(0\le\Phi\le\mathcal L\le I\) in Hilbert space order.
Inverting the strictly positive shifted operators gives the upper bound since \(\mathcal L^j(I)=S^j\).
The scalar comparison follows from \(1-r^2(2x-x^2)\ge0\), and \(S\le T\) follows before expectation.
Monotonicity of the iterates on \(I\) identifies their limit with the radial average.
Both bounding resolvents with \(T^2,T\), multiplied by \(1-r^2\), converge in trace to the mass of \(T\) at one.
The inequalities \(x\le1-(1-x)^d\le dx\) on \([0,1]\) identify that mass with the kernel dimension in (11).
At the trivial subgroup the norm of the positive scalar matrix \(S\) is at most its summed trace, giving the geometric bound including the factor \(n\).

### The quotient and the three examples

The normalized group cannot be trivial because ordinary matrix ranks are integral.
Removing a generator \(s\) from a minimal finite generating subset gives a proper \(H\), and imposing \([z,s]=e\) makes \(z\) commute with all of \(G\).
The quotient preserves the \(G\) coordinate, so its kernel is the kernel of the exponent sum on the free group of cosets.
It is free on \(z^j z_{aH}z^{-j-1}\) for \(aH\ne H\) and \(j\in\mathbb Z\).
Indeed, adjoining \(z\) acting by the index shift on these formal free generators recovers the original free group by sending \(z_{aH}\) to the generator at index zero times \(z\), with the displayed words giving the inverse map.
Summing the finite coefficients over the quotient kernel gives \(\mathrm t(R^{2k})\).
By cyclicity and Cauchy–Schwarz, \(|c_k(v)|=|\mathrm t(U_k^*v^{-1}U_k)|\le\|U_k\|_2^2=a_k(H)\) uniformly in \(v\).
For general \(R\) as in (12), injectivity of \(I-E_H R\) forces the source limit to vanish, while positivity of \(R\) makes the target limit exactly \(\dim_G\ker(I-R)\le\mathrm t(R^2)<1\).
Together with the minimal construction this proves both directions of the equivalence.

For (13) the squared coefficient sum is \(25/64+2/16+2/256=67/128\).
The central \(g^4\) forces the two final exponents, and retaining all \(2k\) shift letters rules out any cancellation there.
Expanding the runs of equal shift letters determines every earlier exponent, including zeros, so these selected contributions survive grouping.
Their absolute weight is \(16^{-4}\|R_+^{k-2}\|_2^2\), with coefficient sum \((5/4)^{k-2}\) for the power on at most \(4(k-2)+1\) sites, including \(k=2\).
The Fourier function reaches one only on a null set.
For the second cyclic example \(R_0=(1+g)^2/(4g)\) gives the stated central coefficient at least \(1/(4k+1)\), while the scalar source has ratio \(3/8\).
For the involution the projection has trace \(1/2\), giving the source ratio \(1/2\) and constant positive target for \(k\ge1\).

### Records and the critical probability

For positive gaps, the Fourier site after each gap is the first prefix inverse times the second prefix.
The update \(v\mapsto x'^{-1}v y'\) with the adjoint coefficient on the left gives precisely that order for noncommuting matrix entries.
Taking trace at the identity interchanges the two paths compared with the original sum, a symmetry of the matching conditions.
Thus each intermediate expectation implements the specified coset equality even when the subgroups vary.
Grouping by endpoint and records gives sums of squared Hilbert–Schmidt norms.
For fixed \(H\), positive free words have no cancellation, so keeping every record gives \(a_k(H)\).
With no records the sum is \(\mathrm t(R^{2k})\).

For (14) each iterate lies between zero and \(I\), and \(R^{2l_i}\le R^2\).
Writing \(f_\delta=\mathbf1_{(1-\delta,1]}(S)\), the bound \(S\le(1-\delta)I+\delta f_\delta\) gives the stated scalar recursion from \(\mathrm t(I)=n\).
For proper \(H\) under (7)–(8), \(I-S\ge I-T\) is injective.
The averaged geometric term is \(n(1-\delta)(1-p\delta)^{k-1}\), which gives the asserted vanishing by taking the limit at fixed \(\delta\) first.

Conditional on \(j\) retained times, a union bound for the uniform subset gives probability \(O_j(b/k)\) of a gap at most \(b\).
For fixed \(j\), telescoping the \(j+1\) contractive maps against the limiting product uses strong convergence only on its finitely many fixed intermediate vectors.
The map \(X\mapsto R^l X R^l\) tends strongly to \(\mathcal V\) by the \(L^2\) estimate on bounded inputs and density, and the terminal expectation disappears under trace.
Since \(\mathcal V I=P\), the resulting scalar is \(\langle P,(\mathcal V E_H\mathcal V)^jP\rangle\), also for \(j=0\).
The bound \(n\) and the binomial mean at most \(s\) control the tail uniformly.
The Poisson weights then give (15), with \(s=0\) supplied by the empty set.
The formula uses \(P\) and the subgroup expectation as a map on the trace Hilbert space.

The negative derivative at zero of the limiting expression is \(a-\|E_H P\|_2^2\).
For the finite polynomial, the empty set contributes \(-(k-1)C_k(\varnothing)\) to the derivative and each singleton contributes \(+C_k(\{i\})\).
The singleton trace pairs the two expectations of \(R^{2i}\) and \(R^{2(k-i)}\).
Subtracting this trace from the unrestricted pairing leaves exactly the stated sum over \(g\notin H\) by Parseval.
The one-record limit therefore gives the same negative derivative after division by \(k\), without interchanging differentiation and a limit.
By C1893 (1) the outside mass uses the positive weights of \(1-g\).
Its vanishing would force \(P=E_H P\), excluded for \(P\ne0\) by (7).
For fixed \(p>0\) the inner difference in the proposed iterated limit tends in absolute value to \(a\).
Neither the fixed-\(p\) estimate nor (15) proves the requested cancellation.

For (17) the weights \(\mathrm t(q\Phi(p))\) are nonnegative by compression and have exactly the two marginals in that inequality.
Scalar Hölder and uniform finite spectral approximation suffice.
For the identity map, the positive dual test \(Y\) proportional to \(U^{p-1}\) gives the asserted norm and monotonicity.
For the step \(E_i\mathcal A_i E_{i-1}\) the adjoint reverses the order, so its two marginals are bounded by \(S_{i-1},S_i\) respectively for the input and output.
The second Hölder application changes the powers to \(m/(\alpha(m-1))=m/(i-1)\) and \(m/(\beta(m-1))=m/(m-i)\).
The latter is dual to \(m/i\).
Combining the first and last steps with the interior bounds gives exponent \(m/(m-1)\) on each \(\|S_j\|_m\), including exponent two for the sole record at \(m=2\).
This yields (16).
Since each expectation retains a subset of the fixed finite support of \(R^2\), the possible values of \(E_{H_i}(R^2)\) form a finite set in the common algebra.
Each value arising from a proper subgroup has no mass at one, so the maximum of their \(m\)-th traces tends to zero and bounds the geometric mean.
For unit gaps and a common subgroup the upper bound becomes \(\mathrm t(S^k)\), with \(k=1\) given directly by trace preservation.

### Inputs and scope of source verification

The five fixed dependency decisions below select the checked statements and arguments with independent coverage in [R1964](Yin_R_A1964_v1.md#finding), [R170](Yin_R_A0170_v1.md#free-copies), [R1953](Yin_R_A1953_v1.md#finding), [R849](Yin_R_A0849_v1.md#finding) and [R1857](Yin_R_A1857_v1.md#finding), respectively.
I used those results at the indicated interfaces and checked their applicability, including the scalar corner and the finite parameter reduction.
The review does not repeat the full earlier proofs or their transitive source audits.
The four comparisons below supply context, with the C1992 construction already incorporated in C1997.
I found no missing substantive source input or unresolved attribution in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2001_v1.md#statement) | All four assertions, groups, traces, minima, quantifiers and limits, including the equivalence and open cancellation question. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2001_v1.md#argument) | Whole proof (1)–(17), the three examples after (12), the derivative signs and both fixed and varying subgroup records. |
| [Finding](#finding) | [C1997](../../claims/Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) | Rank-preserving transformation, inverse and adjoint in the scalar corner, cyclic trace and involution instance used before adjoining the free shift. |
| [Finding](#finding) | [C150](../../claims/Yin_C_A0150_v1.md#decision-free-copies) | The two-coordinate compression over the torus and its spectrum at one. |
| [Finding](#finding) | [C1986](../../claims/Yin_C_A1986_v1.md#decision-reviewed-several-parameters) | Rational failure on a finite direct power for an affine pencil representing arbitrary finitely many complex coefficients. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | The deletion proof restricted to rational submatrices and their adjoints, giving square size and nullity strictly between zero and one. |
| [Finding](#finding) | [C1893](../../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | The coefficient weights of the complementary projection Laplacian in (1) and the mass outside the subgroup. |
| [Finding](#finding) | [C1992](../../claims/Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Comparison with the earlier formal inverse equations and the free multipliers that preserve rank but may increase support. |
| [Finding](#finding) | [C1964](../../claims/Yin_C_A1964_v1.md#recovering-all-entries-on-the-original-support) | Related row shortening argument, with the rational replacement proved locally in (7). |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#consequences) | Comparison of group scope only, with no approximation or splitting hypothesis used. |
| [Finding](#finding) | [C1886](../../claims/Yin_C_A1886_v1.md#statement) | Comparison with the growth hypothesis for nonnegative walks in light of (13). |
