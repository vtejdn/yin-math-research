---
author: Yin
---

# Independent review of the one-column construction in C3013

## Finding

At 2027-01-02T03:27 UTC an isolated agent who had no part in developing the proof checked the full statement and argument of C3013 v1 for Yin.
The reviewer received the fixed claim, the A0006 v2 contract and the mathematical inputs specified below, without prior assessments, reviews, development discussions or defenses.
The argument establishes the stated criterion and simultaneous integral changes of basis.
I found no mathematical gap.

### The determinant and the coefficient norms

On the circle the squared modulus of \(u_i\) is \(1+4\sin^2(d_i\theta)\).
The last columns of the multiplier and its inverse therefore have norms at most \(3\sqrt h\), including the inverse entry \(u_h^{-1}\).
With \(K=1+3\sqrt h\) and \(Y=\operatorname{diag}(B(1-v),1)\), the bounds
\[
 K^{-2}Y^*Y\le X_B^*X_B\le K^2Y^*Y
\]
give a common kernel and a logarithmic error at most \(h\log K\) for the singular values in summed trace.
One can add \(\varepsilon I\) on the common support before taking logarithms and decrease \(\varepsilon\) to zero, allowing infinite loss.
The product trace calculation of C3012 for \(1-v\) is unchanged, also for singular \(B\) and \(B=0\).

The coefficient budget gives \(H^2+H\le mI\).
In the augmented factors the active eigenvalue is \(c=h^2+j-1\), with \(4\le c\le m\) since \(h=k+1\ge2\).
Each scalar series is nonnegative coefficientwise and sums to \(1+1/c\le5/4\) at \(1/m\).
The first copy retains the diagonal of \(D(mI-D^2)^{\ell-1}\).
These are exactly the inputs to the two positive tensor bounds of C3012 at \(n=q^2\), with \(h-1\) scalar factors at each site.
Its trace comparison and dyadic summation use only this dimension, the spectral bound and \(m\).
In particular the omitted-zero integral remains
\((h-\dim_{\mathrm t}\ker X_B)(1+\log m)-4\mathcal P_J(X_B)\).
The constants are independent of \(a,d_i\), and the fixed-group, template and torsion-free qualifications survive the product and shift constructions.
This tests individual finiteness and uniform bounds on the whole sum, leaving both lower-bound questions in the contract undecided by this claim.

### The basis and its restrictions

In the diagonal of \(D^p\), every term containing the height-zero summand has height at most \(2L(p-1)\).
The pure column term reaches \(2d_i+2L(p-1)\) with coefficient \((-1)^p\), since only \(j=h\) attains \(L\) in the inner sum.
For \(p=2\ell-1\) this gives sign \((-1)^\ell\) after the polynomial expansion.
Any positive length in another copy strictly reduces the first length, and forgetting those copies preserves the leading scalar unit.

At length \(\ell\) the intervals of radius \(a\) are disjoint and lie strictly between \(4L(\ell-1)\) and \(4L\ell\).
The first begins above \(a\), so length zero and all its prescribed translates are fixed.
The residue count gives the uniform density bound, which tends to zero with \(L\) at fixed \(k,a\) and fixed coefficient budget.
For each \(\Psi\), the difference from the identity lowers height and vanishes on nonpositive heights.
The geometric series for \(\Psi^{-1}\) thus terminates on finite sums over the possibly noncommutative \(R_S\).
The two maps respect the projections by their basis formulas and coincide after killing all copies of \(V\).
Their quotient maps remain invertible by the same argument.
In every finite-dimensional representation over a field, equation (2) of C2964 forces both generators of each copy to act trivially, since all relator errors have rank zero.

Substitution of \(y/(1-my)\) at parameter zero is common to every factor and gives the announced binomial coefficients for every integer \(m\).
No analytic estimate at zero is needed.
Writing each translate as \(z^t r\) with \(r\in R_S\) now gives the tensor identity termwise in C3012 (5), including \(n=q\) and \(q=1\).
The claim asserts this translation property in the height direction only for the designated vectors and bounded shifts.
Full right equivariance and a fixed unit would determine every group basis vector.

For finitely many instances, closing the union of their coordinate supports under both basis maps has finite branching and bounded descent to inactive heights.
Projection from larger sets of copies before closure in smaller ones preserves compatibility.
Ordering these finite bases by height makes both restrictions unitriangular, so their inverses and composition preserve the same lattices.
No isometry or single finite lattice for all instances follows from this argument.

### Sources and limits

The cited C3012 formulas and C2964 presentation supply the required inputs at the stated scopes.
C2928 supplies the comparison with a restricted right action only as motivation.
I found no missing source for the new deductions.
I treated upstream results as given, without a recursive audit of their proofs or a review of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3013 statement](../../claims/Yin_C_A3013_v1.md#statement) | All conclusions and simultaneous quantifiers. |
| [Finding](#finding) | [C3013 argument](../../claims/Yin_C_A3013_v1.md#argument) | Entire proof including the analytic transfer, height computation, changes of basis and finite restrictions. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and scope of the two lower-bound tests only. |
| [Finding](#finding) | [C3012 statement](../../claims/Yin_C_A3012_v1.md#statement) | Inherited data and conclusions (1)–(3) with the new dimension and constants. |
| [Finding](#finding) | [C3012 argument](../../claims/Yin_C_A3012_v1.md#argument) | Applicability of the product trace, formulas (4)–(5), norm comparisons and summation. |
| [Finding](#finding) | [C2964 presentation](../../claims/Yin_C_A2964_v1.md#a-single-presentation) | Infinite order, torsion-freeness and the exact representation case of (2). |
| [Finding](#finding) | [C2928 comparison](../../claims/Yin_C_A2928_v1.md#before-and-after-the-free-extension) | Attribution of the restricted right action only. |
