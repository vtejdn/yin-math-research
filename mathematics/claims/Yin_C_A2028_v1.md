---
author: Yin
---

# Comparing the regular and augmented determinants when a matrix and its inverse have few labels

A delegated researcher for Yin obtained this estimate on 27 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is uniform over coefficient heights and over the group.

## Statement

Use entrywise left convolution on \(\ell^2(G)^k\), the regular trace \(\mathrm t\) summed over the \(k\) diagonal positions and the omitted-zero logarithm \(\mathcal P_G\) in the Task.
For a matrix or a column, its support is the union of the group labels with nonzero collected coefficient.
Write \(\varepsilon\) for augmentation.

For positive integers \(k,b,c\) there is a computable integer \(M=M(k,b,c)\ge1\) such that, for every torsion-free \(G\),
\[
 \begin{gathered}
   U\in GL_k(\mathbb CG),\qquad
   |\operatorname{supp}U|\le b,\qquad
   |\operatorname{supp}U^{-1}|\le c\\
   \Longrightarrow\quad
   \boxed{\big|\mathcal P_G(U)-\log|\det\varepsilon(U)|\big|
                                \le 2k\log M.}
 \end{gathered}                                                       \tag{1}
\]
In particular the lower bound is \(-2k\log M\) when \(U\) is integral.
If \(X\in M_k(\mathbb ZG)\) and on one strictly increasing sequence of positive exponents both \(X^{n_j}\) and its actual group-ring inverse have uniformly bounded supports, then
\[
                        \mathcal P_G(X)=\log|\det\varepsilon(X)|\ge0. \tag{2}
\]
The lower estimate also holds in the singular form below when the Moore–Penrose inverse has bounded support size.
For a product with absolutely summable inverse, (4) gives a separate conditional transfer.

## Argument

Indeed \(X\) is a unit already from one such power.
The signed difference in (1) for \(U=X^{n_j}\) is \(n_j\) times the difference for \(X\) by multiplicativity.
This proves (2), with no coefficient restriction even on the inverses.

There is also a singular version of the lower estimate.
Let \(Y\in M_k(\mathbb ZG)\) have at most \(b\) labels, with its Moore–Penrose inverse \(L\) in \(M_k(\mathbb CG)\) on at most \(c\) labels.
Then
\[
           \mathcal P_G(Y)\ge
                     -k\log M(k,b^2+bc+1,c^2+bc+1).
\]
Put \(P=I-LY\), the orthogonal kernel projection.
The pair \(Y^*Y+P,\ LL^*+P\) has the claimed support bounds by multiplication.
To see that the two operators are inverses, \(Y^*YLL^*=Y^*L^*=I-P\) by \(Y^*YL=Y^*\), and \(Y^*YP=PLL^*=0\) since \(YP=PL=0\).
The reverse identity follows by taking adjoints.
The logarithm of the first operator is \(2\mathcal P_G(Y)\) by orthogonal splitting.
Augmentation preserves the Moore–Penrose equations, including the adjoints.
Hence the ordinary determinant of the first augmented matrix is the product of the positive eigenvalues of \(\varepsilon(Y)^*\varepsilon(Y)\).
Up to sign this is the coefficient of \(z^m\) in the integral polynomial \(\det(zI-\varepsilon(Y)^*\varepsilon(Y))\), where \(m=\dim_{\mathbb C}\ker\varepsilon(Y)\).
This gives a determinant at least one, as required by (1).

### The two residues agree

Write \(V=U^{-1}\).
First take \(U(z),V(z)\) with supports contained in fixed finite lists of elements of \(G\) and coefficients meromorphic at zero, satisfying both inverse identities.
Let
\[
            U(z)=\sum_{n\ge-h}U_n z^n,\qquad
            V(z)=\sum_{n\ge-l}V_n z^n
\]
with \(h,l\ge1\).
We claim
\[
          \operatorname{Res}_{0}\mathrm t(V U')\,dz
             =\operatorname{Res}_{0}
                 \operatorname{Tr}_k(\varepsilon(V)\varepsilon(U)')\,dz .
                                                                        \tag{3}
\]
This calculation uses a finite quotient of the formal Laurent series on columns, in the spirit of the local orders in [C1052](../claims/Yin_C_A1052_v1.md#local-orders).
Put \(E=(\mathbb CG)^k\) and let \(\pi_+\) keep the nonnegative powers of \(z\) in \(E((z))\).
The idempotent \(U\pi_+ V\) preserves \(z^{-h}E[[z]]\) and acts identically on \(z^l E[[z]]\).
Indeed \(\pi_+\) removes every negative term and \(V\) takes the second subspace into \(E[[z]]\).
The induced idempotent \(J\) on their quotient is a matrix of size \(k(h+l)\) over \(\mathbb CG\).
Its diagonal block at index \(n\), \(-h\le n<l\), is
\(\sum_{q=-h}^{n}U_q V_{-q}\), by applying the three maps to a column at degree \(n\).
Consequently
\[
    \mathrm t(J)
       =\sum_{q=-h}^{l}(l-q)\mathrm t(U_q V_{-q})
       =lk-\operatorname{Res}_{0}\mathrm t(V U')\,dz .
\]
Here the trace on \(J\) is summed in its own size.
The second equality uses the constant term of \(UV=I\) and cyclicity.
Augmentation commutes with the finite coefficient calculations, so the same formula computes \(\operatorname{Tr}_{k(h+l)}\varepsilon(J)\) with the second residue in (3).
These traces agree by [Ope26g, Corollary 1.2(i)](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001), giving (3).
The support theorem proof is checked in [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).

### Constancy along algebraic branches

On a disk where the coefficients are holomorphic, put
\[
                    h(U)=\mathcal P_G(U)-\log|\det\varepsilon(U)|.
\]
Its differential is the real part of the holomorphic differential
\[
                \omega=\big(\mathrm t(V U')-
                  \operatorname{Tr}_k(\varepsilon(V)\varepsilon(U)')\big)\,dz.
\]
Indeed along a real parameter \(x\) differentiate \(\tfrac12\mathrm t\log(U^*U)\) by the [traced derivative in FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Cyclicity gives \(\operatorname{Re}\mathrm t(V\partial_x U)\), and the numerical trace gives the augmented term.
Thus \(h(U)\) is harmonic.
At a meromorphic puncture it has growth \(O(1+|\log|z||)\) by the polynomial norm bounds on \(U,V\) and their augmentations.
By (3) the differential \(\omega\) has zero residue there, so it admits a meromorphic primitive by termwise integration.
The real part of that primitive differs from \(h(U)\) by a constant.
A pole would violate the logarithmic growth along a ray where its leading term has nonzero real part.
Hence \(h(U)\) extends harmonically across the puncture.

In particular consider all branches of a root \(y\) of a monic polynomial of fixed positive degree with coefficients rational in one complex variable \(t\), and nonzero discriminant as a rational function.
Let all coefficients of \(U,V\) be polynomials in \(y\) with rational functions of \(t\) as coefficients.
Assume the inverse identities on all branches away from the finite exceptional set of poles and discriminant zeros, in which we also include infinity and any additional finitely many omitted points.
Then \(h(U)\) is constant on each continued branch.
Here are details to handle collisions and poles.

Off that finite set the roots are locally holomorphic by the implicit function theorem.
They can be continued along paths by these local descriptions since the number of simple roots is constant.
Around each exceptional point use a centered local coordinate and replace it by \(z^N\), where \(N\) is the factorial of the degree.
A loop around the puncture permutes the roots, so on this cover the roots are single valued.
Their moduli have at most polynomial growth in \(1/|z|\), by the root bound \(1+\max_i |a_i|\) for a monic polynomial with lower coefficients \(a_i\), obtained by comparison with a geometric series.
Thus these roots are meromorphic there by removal of bounded singularities after multiplication by a power of \(z\).
So are the coefficients of both matrices.
The preceding argument extends each branch of \(h(U)\) harmonically on this cover.

The sum of the squares of the values of the harmonic functions over all branches is single valued on the sphere and extends continuously across the exceptional set by these extensions.
On an ordinary disk or a local cover its Laplacian is twice the sum of the squared real gradient norms.
By the subharmonic maximum principle on those disks, the nonempty set where the sum has its global maximum is open as well as closed on the sphere, so the sum is constant.
Its Laplacian on every ordinary disk then gives zero gradients on every branch, as claimed.

### A finite list of coefficient choices

For the finitely many possible list lengths up to \(b,c\), specify the equality pattern among all products of one label from each list in both orders, and the identity.
This finite data gives rational polynomial equations on the coefficient arrays for \(UV=VU=I\).
For a pattern realized by actual labels, any complex solution gives an inverse pair on those very labels, allowing zero coefficients.
There is no need to decide which patterns are realized.
We explain why each solution of each pattern can be compared on the same labels to one of finitely many coefficient choices, with the same value of \(h\).

For a finite system of rational polynomial equations in coordinates \(x\), use finitely many descriptions of the following kind.
Take a sublist \(u\) of the coordinates, a rational linear form \(y\) in the coordinates and a monic polynomial \(f(u,Y)\) in \(Y\) over \(\mathbb Q(u)\).
Express all coordinates by polynomials \(x_i=R_i(u,y)\) in \(y\) over \(\mathbb Q(u)\).
Require a nonzero polynomial \(D(u)\) to be nonvanishing, with the denominators and the numerator of the nonzero discriminant among its factors.
For every such \(u\) and every root \(y\) of \(f\), the displayed coordinates must solve the original system.
A point is covered if its selected \(u,y\) satisfy these conditions, \(f(u,y)=0\), and all coordinate expressions.

For completeness, existence of a finite cover follows by Noetherian induction on closed sets defined over \(\mathbb Q\) inside the solution set, using [Noetherianity of a polynomial algebra](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras).
For an empty set there is nothing to cover and a union of two proper closed subsets is handled separately.
Otherwise the ring of polynomial coordinate functions over \(\mathbb Q\) is a domain, since a zero product would give such a union unless one factor vanished identically.
Choose a maximal algebraically independent sublist \(u\) in this ring.
The fraction field is a finite separable extension of \(\mathbb Q(u)\).
Following the [specialization in C1348](../claims/Yin_C_A1348_v1.md#algebraic-points-and-the-uniform-list), choose a primitive element \(y\), here linear in the coordinates by separating the finitely many embeddings of [The26b, Lemma 9.12.11](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) with a rational linear form.
For the trivial extension take \(y=0\).
Use its minimal polynomial for \(f\) and express the coordinates in the power basis.
Substitution in each original equation gives a polynomial divisible by \(f\) over \(\mathbb Q(u)\).
Include the denominators of the quotients in \(D\) as well.
After clearing denominators the coordinate identities and the minimal polynomial identity hold on the entire closed set.
The chosen description now covers it except on \(D(u)=0\), a proper closed subset by independence.
This proves existence.

For each description choose one rational parameter tuple \(u_0\) with \(D(u_0)\ne0\).
There are only finitely many resulting sets of coordinates, one for each root.
For any covered point restrict the parameters to the complex affine line from its \(u\) to \(u_0\).
The chosen endpoints avoid the exceptional set and the discriminant is not identically zero.
Continue the given root between the endpoints along a path avoiding the finitely many exceptional points.
The constancy just proved gives equality of \(h\) with its value for one of the finite choices.
If the parameters already agree there is no need for continuation.

The cover can be found by enumeration.
Check the polynomial divisibilities, cleared denominators and nonvanishing discriminant as rational identities.
To verify coverage, express failure of all descriptions together with the original equations as finitely many systems of polynomial equations and inequations over \(\mathbb Q\), turning \(g\ne0\) into \(vg=1\) with one more variable.
For each system lacking complex solutions there is a representation of \(1\) in its polynomial ideal over \(\mathbb Q\), by the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
Indeed a proper ideal would be contained in a maximal ideal with a finite extension of \(\mathbb Q\) as residue field, giving a complex point.
Enumerate the descriptions and these finite certificates together.
Existence ensures termination even for unrealized patterns, including the empty solution set.

Finally choose an integer \(M\ge1\) bounding both coefficient sums at all finite choices, over all patterns.
This is computable by the root bound at \(u_0\) and the triangle inequality in each \(R_i\).
For an actual realization both the regular operator norms and the numerical augmented norms of each chosen pair are bounded by \(M\).
Their two logarithms therefore lie in \([-k\log M,k\log M]\).
This proves (1).

### A product with invertible value in the absolutely summable group algebra

Here is a further transfer conditional on [Ope26h, Theorem 1.1](../audits/literature/Ope26h/Yin_U001.md#trace-support).
The linked inspection checks the statement and its torsion-free consequence only.
The argument for (1) used the separately checked algebraic input Ope26g and is independent of this additional premise.

Suppose \(G\) is torsion-free, \(U,V\in M_k(\mathbb CG)\) have at most \(b,c\) labels respectively and
\[
                 UV=W\in M_k(\mathbb ZG),\qquad
                 \|W\|_{\ell^1}\le L,\qquad
                 W^{-1}\in M_k(\ell^1(G)).
\]
There is a computable integer \(M'=M'(k,b,c,L)\ge1\) such that
\[
 \boxed{
 \mathcal P_G(W)-2k\log M'
 \ \le\ \mathcal P_G(U)-\log|\det\varepsilon(U)|
 \ \le\ 2k\log M'-\log|\det\varepsilon(W)|.}                        \tag{4}
\]
In particular a lower estimate on \(W\) passes to an integral left factor with the indicated support restrictions, with no bound required on the heights of either factor.
The same reasoning applies to a right factor by taking adjoints.

Indeed \(V W^{-1}\) is a right inverse of \(U\).
The regular representation is faithful on the absolutely summable algebra by evaluation at the identity vector, and a right inverse in the finite von Neumann algebra is two-sided by equality of the two support traces.
Thus \(U^{-1}=V W^{-1}\) in the absolutely summable algebra, and \(V\) is a unit there too.

Use all equality patterns of the products of the two lists with one another and the labels of \(W\), together with the finitely many integer coefficient arrays for \(W\) allowed by \(L\).
In the resulting rational polynomial equations vary \(U,V\) with the fixed \(W\), imposing just \(UV=W\).
The same finite cover and choice of representatives apply.
On a continued branch the inverse \(V(z) W^{-1}\) of \(U(z)\) is meromorphic with values in \(M_k(\ell^1(G))\), since \(W^{-1}\) is fixed.
In (3) replace the inverse series by this one and use formal columns over \(\ell^1(G)\).
Every entry of the finite idempotent \(J\) lies in \(\ell^1(G)\) and augmentation still commutes with the finite coefficient calculations.
The only additional premise is that the two traces agree on this idempotent, as supplied by Ope26h for torsion-free groups.
The norm bounds on each branch near the puncture still have at most polynomial growth since \(\|W^{-1}\|_{\ell^1}\) is finite for the given realization.
The constancy proof therefore applies to \(h(U)\).

Choose \(M'\) bounding the coefficient sums of both factors at the finite representatives.
At such a pair \(U_*,V_*\), multiplicativity gives
\[
 \mathcal P_G(W)-k\log M'\le\mathcal P_G(U_*)\le k\log M',\qquad
 \log|\det\varepsilon(W)|-k\log M'
              \le\log|\det\varepsilon(U_*)|\le k\log M'.
\]
Subtract and use constancy to get (4).
For example, the scalar \(W=2-g\) with \(g\) of infinite order has inverse \(\sum_{n\ge0}2^{-n-1}g^n\) and logarithm \(\log 2\).
Indeed \(g\) has Haar spectral law by the traces of its powers, and the absolutely convergent expansion of \(\log(1-z/2)\) has mean zero on the circle.
This example permits inverses with infinite support in the factor estimate.

### Limits

The uniform estimate (1) requires a bound on the support of an actual group-ring inverse, and its singular version imposes this restriction on the Moore–Penrose inverse.
Even an injective integral scalar such as \(2-g\) for a generator of an infinite cyclic group need not have its inverse in the group ring.
The conditional transfer (4) requires a known lower estimate on a product with absolutely summable inverse to give one on its factors.
None of these arguments decides the lower bound for unrestricted integral matrices on torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-support-estimate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound (1), powers (2), Moore–Penrose case, and the distinct conditional transfer (4). |
| argument | [Argument](#argument) | All arguments including (3), extension at singular points, constancy, effective choice of representatives, singular case and the conditional extension. |
| dependency | [Ope26g U001](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) on traces of algebraic idempotents over a torsion-free group. |
| dependency | [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Scope of the support theorem proof check for the algebraic trace comparison. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced differentiation and multiplicativity for boundedly invertible matrices after trace normalization. |
| dependency | [The26b polynomial algebras](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for finitely many variables. |
| dependency | [The26b finite extensions](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Finite separable extensions, embeddings and a primitive element. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite type residue fields in the certificate search. |
| dependency | [C1348](Yin_C_A1348_v1.md#decision-reviewed-uniform-rank-loci) | Separating embeddings by a rational linear form. |
| dependency | [Ope26h U001](../audits/literature/Ope26h/Yin_U001.md#trace-support) | Only the conditional transfer (4) uses Theorem 1.1 for absolutely summable coefficients at statement depth. |
| support | [C1052](Yin_C_A1052_v1.md#local-orders) | Analogy with local orders only. |

### Decision reviewed-support-estimate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:29 |
| status | proved |
| reason | I accept the bounds and the separate conditional transfer after R1995. I corrected the attribution in the sentence on the primitive element and limited the scope of C1348 below. The selection by a rational linear form is the elementary separation checked in R1995. The proof and hypotheses are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound (1), powers (2), Moore–Penrose case, and the distinct conditional transfer (4). |
| argument | [Argument](#argument) | All arguments including (3), extension at singular points, constancy, effective choice of representatives, singular case and the conditional extension. |
| dependency | [Ope26g U001](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) on traces of algebraic idempotents over a torsion-free group. |
| dependency | [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Scope of the support theorem proof check for the algebraic trace comparison. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced differentiation and multiplicativity for boundedly invertible matrices after trace normalization. |
| dependency | [The26b polynomial algebras](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for finitely many variables. |
| dependency | [The26b finite extensions](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Finite separable extensions, embeddings and a primitive element. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite type residue fields in the certificate search. |
| dependency | [C1348](Yin_C_A1348_v1.md#decision-reviewed-uniform-rank-loci) | Primitive-element specialization with denominators. Rational linear separation here follows by avoiding the finitely many proper subspaces for distinct pairs of embeddings, as checked in R1995. |
| dependency | [Ope26h U001](../audits/literature/Ope26h/Yin_U001.md#trace-support) | Only the conditional transfer (4) uses Theorem 1.1 for absolutely summable coefficients at statement depth. |
| support | [C1052](Yin_C_A1052_v1.md#local-orders) | Analogy with local orders only. |
| review | [R1995](../audits/reviews/Yin_R_A1995_v1.md#finding) | Independent review including effective specialization, the singular case and the additional premise of (4). |
