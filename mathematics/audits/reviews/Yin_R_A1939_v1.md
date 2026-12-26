---
author: Yin
---

# Single fractions in the division ring after adjoining two free groups

## Finding

At 2026-12-26T15:36 UTC I independently reviewed for Yin the entire [C1972 v1 candidate](../../claims/Yin_C_A1972_v1.md#decision-initial) dated 2026-12-26T15:33 UTC.
I worked in an isolated agent context and took no part in developing or repairing the proof.
I formed my mathematical judgment from the fixed statement and argument, the relevant mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) before checking the selected dependency decisions and their review findings.
I received no development dialogue, drafts, proposer defenses or prior verdict on this candidate.

The argument proves the full conditional classification and its stated consequences.
It preserves the prescribed rational \(\gamma>1\) while changing the group.
Existence of the initial triple and the determinant bounds in the Task remain open in this argument.

### Units and fractions

The geometric inverses have ratios of norm \(1/2,1/2,1/4\) after factoring the leading units from \(a,b,c\), respectively.
From \(1+T=a^{-1}c\) one gets \(MT=c^{-1}b=TM\).
In the direct product each subgroup acts on copies of its regular representation on right cosets, preserving supports, trace and affiliated inverses.
The commuting coordinates therefore give the three integral fractions using the original entries for \(P,Q,PQ\) separately, with injectivity preserved on each side.
Since \(M\) commutes with \(T\), the commutation scalar is unchanged and the product group is torsion-free.

For \(AB=\gamma^{-1}BA\) the conjugation weight on \(A^iB^j\) is \(ni-mj\) for the conjugator \(A^m B^n\).
Right multiplication by a unit preserves the image of an affiliated matrix on columns and left multiplication preserves the kernel.
Indeed the relative inverse obtained by inverting the absolute value on its support and composing with the adjoint polar isometry identifies image and kernel with the final support and the complement of the initial support.
The supports have equal summed traces.
Thus even nonunitary conjugation preserves nullity.
After separating the finitely many weights the leading coefficient is a unit.
For degree \(d>0\) the companion column on each kernel is injective by its first component, and scalar interpolation in the companion matrix separates the images at distinct parameters.
For any \(N\) distinct powers of \(\gamma\) this gives \(N\) times the common nullity at most \(d\).
The polynomial therefore has zero nullity there, hence is invertible by finiteness.
Degree zero gives a single unit term.

Multiplication on either side now preserves the dimension of a Laurent box and enlarges its radius by a fixed additive constant.
The strict inequality \(2(2N+1)^2>(2N+2C+1)^2\) for large \(N\) gives common multiples on each side.
For instance \(BE=CF\ne0\) rewrites \(B^{-1}C=EF^{-1}\), and common denominators test equality in the embedded Laurent algebra.
This proves the claimed identification and scaling actions, also over the rational base for rational scalings.
The same dimension argument over \(D\) works on the appropriate side for central variables, where iterated Laurent series give a faithful ambient division ring.
This construction of the division ring requires neither adjoining adjoints nor finding common multiples in the group ring.

### The two orders of evaluation

The finite meet of the right spectral cuts of the coefficient operators loses at most the sum of their trace losses.
After cutting, matrix coefficients in the free factor separate independent bounded convolution operators, since their values on the identity vector already distinguish the scalar series.
Letting the cuts increase to one proves the asserted algebraic tensor injection.
The finite range of \(y\)-degrees then permits induction from its lower end, since the degree-preserving term in multiplication by \(b\) is multiplication by \(2x\) on the same side.

In the first part of (5), \(Zb=-C_0\) forces finite support of \(Z\), and \((R+Z(b-az))/z\) evaluates to \(W-Za=0\).
In the second part \(bW=-aC_0\) forces finite support of \(W\) and gives \(cW=a(W-C_0)\).
The character rescaling of \(x-1,y-1\) gives \(-a/4,-c/4\).
The disjoint right ideals in the untwisted free group algebra thus apply coefficient by coefficient in a complex basis of the finite span in \(E\).
Invertibility in the larger algebra gives \(W=C_0=0\), so the shorter relation has exactly the required order.

For \(rh=s\) the common scalar clearing factor evaluates to a unit and \(g_0\ne0\) since it evaluates to a unit as well.
The relation (6) uses only evaluation with coefficients on the left outside \(D[z]\).
Contracting the disjoint namesake edges gives the free Cayley tree, so an end of the minimal subtree on the selected centers has two sites unique to that center, also when the subtree is a singleton.
Their two independent scalar forms eliminate \(L_w\).
Vanishing of the first factor in (7) would kill both corresponding \(r\)-coefficients, then both \(s\)-coefficients by the invertible leading coefficient of \(g_0\), contradicting a nonzero site.
Right \(D\)-linearity therefore retains a nonzero affine denominator, with a constant denominator available when \(L=0\).
For \(hr=s\), a left fraction and the second part of (5) instead give \(f_0r_w=g_0s_w\).
A left \(D\)-linear map sending \(r_w\) to one makes \(g_0^{-1}f_0\) constant.
Neither argument cancels a possibly singular group-ring multiplier.

### The rational function in two central variables

Independent scalings give (9), and exchanging the two free factors gives the reciprocal family after \(z\mapsto-1-z\).
The Laurent denominator at \((1,1)\) is a unit.
On the line of slope \(w\ne0,1\) through that point take \(q=1-w,\ p=q/w\).
If the affine denominator vanishes at the expansion point, regularity forces the numerator to vanish there too, leaving a constant quotient.
Otherwise the coefficient recurrence follows by multiplying on the left.
Thus \(H_1=0\) forces all higher parts to vanish, including for a right multiplier.
In this case comparing a nonzero monomial coefficient of the original denominator shows the constant lies in \(\mathbb C\).

For \(H_1\ne0\) one may interchange the direction coordinates and take \(P_1\) linear of degree one.
In \(P_3=P_2P_1^{-1}P_2\) the two division remainders would leave \(rP_1^{-1}s\) polynomial at generic scalar arguments.
If both were nonzero, clearing them and multiplying by \(P_1\) would give a polynomial identity of impossible degree.
The surviving divisibility gives left powers of \(L\) or right powers of \(R\), since in the latter case the recurrence multiplier is \(P_1RP_1^{-1}\).
Homogeneity gives every coefficient from these generic lines.
Clearing the two denominators on opposite sides after summation verifies the rational identity even when the coefficients do not commute.

The univariate conversion \((z+d)^{-1}e=e(z+e^{-1}de)^{-1}\) for \(e\ne0\) permits the opposite ring in the right quotient case.
For a nonconstant left quotient with three nonzero rows, two left independent rows including \(B_0\) can be normalized by a constant matrix on the right.
The common left multiplier property survives this operation and central clearing on the reciprocal line.
In the resulting pair \(N_2C^{-1}=z+\ell\), so subtracting \((z+\ell)(z+k-\ell)\) from \(N_1\) leaves \(-\ell(k-\ell)\) in precisely this order.
It is a unit generically because \(k=\ell\) would imply \(\beta+p\alpha+q\alpha\beta=0\), which is not an identity for a nonzero remaining row.
The same subtraction after left multiplication forces the multiplier to be polynomial, incompatible with reducing the quadratic entry to degree one.
With a row absent, cancelling any common central monomial leaves dependence on just one of \(X,Y,X/Y\).

### Recovery and consequences

The scaling fixing the surviving variable gives \(f_k=hg_k\) weight by weight.
Removing the same monomial on the right for a nonzero \(g_k\) gives scalar Laurent polynomials in \(U,V\) or \(UV\), preserving rational coefficients when applicable.
For a reduced scalar quotient \(A/B\), substitution of \(tW\) preserves the polynomial Bézout identity in a commutative subring.
For a left quotient \(l^{-1}m\), multiplying the identity on the left by \(lB(tW)^{-1}\) expresses this multiplier as a polynomial, since it sends \(A(tW),B(tW)\) to \(m,l\).
Degrees add for nonzero products, giving both degree bounds, and the same argument applies from the right.
Conversely the entries \(a_0c_0+a_1d_0\) and \(b_0c_0+b_1d_0\) for (2) factor on the left by the original denominator \(c_0\), with remaining factors nonzero Laurent sums.
This gives injective entries for every nonzero listed value, integral after rational clearing.
Zero itself admits every multiplier.

In a Laurent sum the only possible pole of a nonconstant Möbius function is zero or infinity.
The six resulting directions give exactly (3), with the inverse product reordered by a rational scalar.
Adding two distinct nonzero lattice monomials violates this support restriction.
The three fields intersect pairwise in the scalars by independent scaling.
For a fixed multiplier, a sum from distinct fields could lie in the third only if every rescaling difference of each function were scalar.
A finite nonzero pole moves for a suitable scaling, and the two remaining pole locations give nonconstant differences directly.
Within one field different poles survive addition, while a common simple pole can be cancelled by a scalar linear combination.
This gives the space spanned by one and any nonconstant member, attained by a denominator of \(P'\).

For \(|n|\ge2\), if \(h^n\) were scalar, factorization over \(\mathbb C\) would force \(h\) scalar.
Otherwise a fractional linear inverse recovers \(W\) from a listed \(h^n\), so \(h\) commutes with \(W\).
Conjugation has the respective weights \(-j,i,i-j\) and supplies infinitely many parameters, enough to repeat the weight comparison.
The degree of a nonconstant rational function of \(W\) grows by \(|n|\) on taking the power, including negative powers.
For a pair of nonzero listed elements with commutation scalar different from one, both functions are nonconstant and their letters must be distinct.
The rational inverse of \(f\) puts \(g(B)^{-1}Ag(B)=f^{-1}(\eta f(A))\) in \(\mathbb C(A)\), so \(g(\rho B)/g(B)\) lies in both fields.
Its constancy rules out zeros or poles away from zero and infinity by the infinite orbit under \(\rho\).
Both functions are therefore scalar multiples of their letters or inverses, and the determinant of their exponent vectors is \(1\) or \(-1\).
This preserves the absolute logarithm and gives no new powers outside the six original points.
If the reselected product is also a fraction, its exponent is their sum, so the two vectors, their sum and the three negatives exhaust those same points.

Finally \(rh=s\) separates in left cosets after right cuts of \(|h|\), and \(hr=s\) separates in right cosets after left cuts of \(|h^*|\).
Orthogonality in trace square norm and convergence of the cuts to one recover each affiliated equation over \(K\).
A single nonzero coefficient of \(r\) works for its entire multiplier space, preserving the dimension bound in every overgroup.

### Source scope

I checked the selected decisions and the relevant independent coverage in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1282](Yin_R_A1282_v1.md#finding) and [R340](Yin_R_A0340_v1.md#whole-finding).
The subgroup and column arguments apply at the scopes used above, and the change from a circle action to inner conjugation was checked directly.
I accept the free-group input from the [Lin06 inspection](../literature/Lin06/Yin_U001.md#free-subgroup-obstruction) of Proposition 2.2, published pp. 42–43 and arXiv v2 p. 3.
I checked the recorded proof in the untwisted case without reinspecting the original editions.
I found the source coverage adequate for these uses.
C1960 supplies the conditional problem and C1961 supplies a comparison requiring an unbounded sequence of lattice exponents.
Neither supplies existence or a premise in the classification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1972 v1 statement](../../claims/Yin_C_A1972_v1.md#statement) | Entire conditional statement at fixed rational scale, both multiplier orders, forms over both fields, powers, dimension, commutation and overgroups. |
| [Finding](#finding) | [C1972 v1 argument](../../claims/Yin_C_A1972_v1.md#argument) | Whole proof including (1)–(9), the two free factors, left and right division, reciprocal lines, scalar recovery and every consequence. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace and inverse preserving subgroup inclusions and separation on both sides by bounded cuts. |
| [Finding](#finding) | [C1329 v1](../../claims/Yin_C_A1329_v1.md#decision-reviewed-common-division-ring) | Companion columns, interpolation and common multiples with the actual inner conjugations and two box counts checked here. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated column kernels and images, equality of summed support traces and invariance of rank under units. |
| [Finding](#finding) | [Lin06 U1](../literature/Lin06/Yin_U001.md#free-subgroup-obstruction) | Disjoint principal right ideals from Proposition 2.2 in the untwisted complex free group algebra and the rescaling for (5). |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#statement) | Context for the hypothesis on the three ordinary fractions only. |
| [Finding](#finding) | [C1961 v1](../../claims/Yin_C_A1961_v1.md#statement) | Comparison with the bounded support test in part 3 along unbounded lattice exponents only. |
