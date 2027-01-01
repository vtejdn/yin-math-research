---
author: Yin
---

# Independent review of the tree and volume estimates in C2934 v1

## Finding

At 2027-01-01T16:51 UTC I found the full statement and argument of [C2934 v1](../../claims/Yin_C_A2934_v1.md#statement) sound at their stated scope.
I reviewed them for Yin as a separate agent who took no part in developing the proof.
I read the fixed text with its preface, the task contract and the relevant mathematical portions of the cited inputs in isolation, without prior assessments, reviews, development discussions or author defenses.
I checked the new reasoning throughout and checked applicability of the upstream results taken as given.
This finding covers neither the full proofs behind those inputs nor completion of A0006.

### The product and the inverse

The end orientation gives \(S^*S=I\), so the terms of \(R_l A\) telescope with the sign in (4).
In the averaged identity, \(\|R_l^*\delta_e\|^2=l/q\), and the signed average of the \(N\) distinct even generations has norm \(N^{-1/2}\).
Since \(1/t\le N\le 2/t\), the estimate on the norm of the spectral projection applied to \(\delta_e\) is at most \((1+\sqrt{2/3})\sqrt t\).
Faithfulness eliminates the kernel, and integrating the small spectral mass against \(dt/t\) bounds the negative logarithmic part by four.
The product modulus is \(|A|\otimes |T|\).
The positive spectral region has mass \(r\), with the kernel of \(T\) excluded, and the range projection follows by applying the same support calculation to \(XX^*\).
The positive logarithmic parts are bounded, so the sum in (1) is valid even for \(\mathcal P(T)=-\infty\).
The four disjoint labels multiply the coefficient sum by four.
Torsion-freeness is preserved, and adjoining the same two free letters also gives one product template for a fixed original template.

In right cosets the decomposition over tree vertices works before applying \(A\), including when \(T\) has a kernel.
For any finite direct sum \(V\) as in the proof, the ancestor formula gives squared Hilbert–Schmidt norm \(q^{-j}\dim V\) for \((S^*)^j P_V\) by using a basis localized at vertices.
Thus the remainder acting on the fixed finite-rank \(K=P_VK\) tends to zero without assuming any bound on \(\|K\|\) uniform in \(V\).
Using \(P\le P_{U'}\) separately then bounds the tail by \(\sqrt{4\sigma}\sum_{j\ge l}q^{-j-1}\), uniformly in \(V\).

The rectangular complex coisometry gives \(ZZ^*\le I\) by coordinate restriction.
Equal counts of translates in each type and traciality give C2933 (7), with the factor \(dm\) and no division by \(k\).
The orientation need not be invariant.
Indeed \(\|R_l A\|\le2\) and \(\|R_l\|\le l/\sqrt q\) bound \(\|R_l(A^2+l^{-2}I)^{1/2}\|^2\) by \(4+1/q\).
Conjugating the resulting adjoint product by the inverse square root yields the asserted bound on \(R_l^*R_l\).
Only the majorant multiplied by \(\pi\) needs the trace identity here.
The dyadic shells contribute at most \(8l\,2^{-j}\) each, and \(q^{-l}\sqrt\rho\le1\) for the stated truncation.
These estimates give (6) for arbitrary complex coefficients.

### The spherical test and sharpness

The exceptional recurrence at radius one contributes \(q+1\) at the root in the sharpness example.
In \(AD_l\) only the initial radius zero and positive even radii are used, so the remaining odd sphere has squared norm \(q+1\) on the root vector.
Averaging disjoint odd spheres divides that quantity by \(n\), while the even spheres give \(\tau(D^2)=O(n)\) and \(\tau D=1\).
In (7), \(AK=P\) and \(D=D^*\) give the second trace, and the ranges of \(\pi-P\) and \(K\) both lie in \(\operatorname{ran}\pi\).
Thus the two Cauchy–Schwarz bounds use the same trace mass \(s\).
Choosing \(n=\lceil a L\rceil\) with an absolute sufficiently large \(a\) absorbs the term independent of \(\delta\) and gives (2).
This also permits \(\sigma=0\), when \(\delta=1\).

For the one-root example each residual before averaging has squared norm \(q/(q+1)\), and the distinct even radii are orthogonal.
The ball gives independent columns with \(L\) comparable to \(n\), so the upper error has the matching order.
The indicated integer multiplier clears all denominators and adds only \(O(n)\) to the logarithm of the squared norm.
For individual sites, Hadamard gives \(v(Y)\le (2b)^\sigma\) and \(v(U)=1\).
With \(B=4b\), bounded \(h\delta\) forces exponential growth of \(\rho\) by (2), and \(H_Y/M\ge r\rho\log 2\) diverges for fixed \(T\ne0\).

### Supports, minors and heights

The unique finite preimages immediately before \(A\) exist because \(W\) is in the algebraic image.
At each scalar fiber coordinate the bipartite forest with \(u\) inputs and \(p\) components has \((q+1)u\) edges and \(qu+p\) touched outputs.
At least \(2(qu+p)-(q+1)u\) outputs are leaves, each nonzero for some vector in the image.
Taking the sum over coordinates bounds the support of the preimages even when the vectors realizing the leaves differ.
Projection onto each vertex preserves \(\operatorname{ran}\pi\).
For a bound in terms of input support, each input coordinate contributes at most one dimension after \(T\) in its own vertex.
These two enlargements give (8) in both cases and strict positivity of \(\delta\).

For either array the rows are complex linear functionals, and their common kernel after \(j\) independent choices has annihilator equal to their span.
Since \(Y\) is injective on the coefficient space, the lost projection has rank \(j\), contributing at most \(j/s\) to the normalized error.
The count \(N_j\) is therefore exact for each prefix, including for arbitrary lifts \(U\).
For example, after decreasing \(c\) in (8) to at most one, \(c_0=c/16\) suffices.
In the nontrivial case \(\sigma\ge(1-\delta)s\) ensures \(m_0\le\sigma\) even after rounding, and \(j<m_0\) implies \(c/(\delta+j/s)>8L\).
The cost \(1+\log 2+\log^+\rho\) is below \(2L\), which justifies the uniform lower bound on \(\log(N_j/\sigma)\).
Every prefix extends to a basis, with at most \(\sigma^{m_0}\) prefixes per unordered basis.
Integrating the decreasing reciprocal gives (3), with the empty minor convention covering rank zero.

Cauchy–Binet gives \(2\log v(F)\ge\log\mathcal B(F)\) for integral \(F\).
In each rational span from an integral pair, replacing either array by a saturated lattice basis changes both arrays by the same invertible right factor.
Only the array whose volume is estimated needs to remain integral.
With \(B=8b\), orthonormalizing arbitrary inputs gives \(H_Y/M\ge r\rho\log 2\).
A bounded C2933 (2) objective at \(\theta=r\) also bounds \(h(r-\beta)\), hence \(hr\delta\) since \(\beta\le\alpha\).
At a fixed nonzero input, (3) therefore gives \(\log v(F)/s\ge(c_1/4)\log h\) for both integral arrays once \(h\) is sufficiently large in terms of the input and the objective bound.
For cleared orthogonal columns \(\log v(U)/s=\rho\log D\).
When \(\mathcal P(T)>-\infty\), (1) bounds \(L_h(r)\) for \(X\) uniformly in \(h\).
C2933 (2) permits choosing a pair of words for each \(h\) with objective at most \(L_h(r)+1\).
Clearing the first word preserves the objective and gives integral \(U,Y\).
The estimate leaves cancellation between the two log volumes open.

### Scope of the examples

In C1222 the loss per coordinate grows by a positive power of the size, while the correction per coordinate in (1) remains bounded.
This transfer requires no bounded inverse for \(X\).
In each pair from C2927 and C2928 the first logarithm stays finite and the second stays equal to \(-\infty\).
The two labels witnessing the involution on the divergent side can be taken with the same free letter, so their quotient still witnesses torsion.
These applications do not decide either torsion-free question.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2934 v1 statement](../../claims/Yin_C_A2934_v1.md#statement) | All hypotheses, estimates, sharpness and consequences for both integral volumes. |
| [Finding](#finding) | [C2934 v1 argument](../../claims/Yin_C_A2934_v1.md#argument) | Entire proof, including arbitrary overgroups, complex frames, both support estimates, counting and examples. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted zeros, summed trace, complexity and torsion-free scope. |
| [Finding](#finding) | [C2933 v1 output comparison](../../claims/Yin_C_A2933_v1.md#relative-volumes-and-an-output-test) | Costs, admissible selections and the restricted infimum in (2). |
| [Finding](#finding) | [C2933 v1 trace identity](../../claims/Yin_C_A2933_v1.md#what-the-full-translation-equations-supply) | Contractivity, equation (7), projections and volume ratio. |
| [Finding](#finding) | [C2933 v1 words](../../claims/Yin_C_A2933_v1.md#two-words-for-the-upper-singular-intervals) | Approximation at fixed precision and clearing denominators. |
| [Finding](#finding) | [C2870 v2 words](../../claims/Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) | Dyadic orthogonality and dimension in the free extension. |
| [Finding](#finding) | [C2919 v1 approximation](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) | Applicability of the full approximation used by C2933. |
| [Finding](#finding) | [C2865 v1 incidence](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) | Comparison of end orientations. |
| [Finding](#finding) | [C2919 v1 trees](../../claims/Yin_C_A2919_v1.md#the-normalization-and-the-trees) | Parent and child operators for the comparison. |
| [Finding](#finding) | [C2919 v1 selections](../../claims/Yin_C_A2919_v1.md#finite-selections) | Finite Gram cost and scope of the comparison. |
| [Finding](#finding) | [C2874 v1 minors](../../claims/Yin_C_A2874_v1.md#price-of-a-copied-index) | Unordered exterior coordinates only. |
| [Finding](#finding) | [C2767 v1 obstruction](../../claims/Yin_C_A2767_v1.md#an-obstruction-on-a-torsion-free-group) | Earlier support restrictions on interval losses. |
| [Finding](#finding) | [C2876 v1 statement](../../claims/Yin_C_A2876_v1.md#statement) | Earlier height construction by adjoining words. |
| [Finding](#finding) | [C1222 v1 consequences](../../claims/Yin_C_A1222_v1.md#consequences) | Superlinear growth for the sparse inputs. |
| [Finding](#finding) | [C2927 v1 inputs](../../claims/Yin_C_A2927_v1.md#two-scalar-inputs-and-a-common-ring) | Scalar logarithms and torsion on the divergent side. |
| [Finding](#finding) | [C2928 v1 inputs](../../claims/Yin_C_A2928_v1.md#two-choices-of-input) | Both choices of inputs and the surviving involution. |
