---
author: Yin
---

# Central detection of a polynomial kernel over a division ring

Jaikin-Zapirain and López-Álvarez give a general [restriction theorem for Sylvester ranks](../audits/literature/JL20/readme.md#yin) on polynomials over a simple Artinian ring.
We give a direct argument in the tracial representation.
It compares the size of an observed kernel with the number of copies of a simple module that a single vector can generate.
This yields a degree bound and a test for changing the field of coefficients.

## Statement

### One variable

Let \(U=L^0(\mathcal M)\) for a von Neumann algebra with a faithful normal tracial state \(\tau\).
Let \(D\subset U\) be a unital division subring, with the same unit, and put \(F=Z(D)\).
Neither finite dimension over \(F\) nor stability of \(D\) under the adjoint is required.
Let \(x\in U\) commute with \(D\).
Write \(R=D[t]\) with central variable \(t\), and \(\nu(b)=\tau(\pi_{\ker b})\) for \(b\in U\).

Let \(f\in R\) be monic irreducible of degree \(n\ge1\).
If \(a=\nu(f(x))>0\), there is a monic irreducible \(p\in F[t]\) and a positive integer \(m\) with
\[
          p\in R f,\qquad
          \deg p=nm,\qquad
          \nu(p(x))=m a,\qquad  m\le 1/a .                         \tag{1}
\]
The polynomial \(p\) generates the two-sided annihilator of the simple left module \(R/Rf\).
It is unique with this normalization.

In particular, under evaluation at \(x\) every nonzero polynomial in \(D[t]\) becomes an affiliated unit if and only if this holds for every nonzero polynomial in \(F[t]\).
In that case \(D[t]\) embeds and its ordinary division ring of fractions embeds by the same evaluation.

### A finite test for an atom

For \(b\in D\) and a complex eigenvalue \(\lambda\) of positive kernel trace \(a=\nu(b-\lambda I)\), the element \(b\) is algebraic over \(F\) of degree at most \(1/a\).
Its monic minimal polynomial \(p\) satisfies \(\nu(p(\lambda I))=a\deg p\).
In particular, if \(F\) consists of scalars, \(\lambda\) is algebraic over that scalar field, and \(a=1/\deg p\).

Explicitly, for every integer \(l>1/a\) and all \(y_1,\ldots,y_l\in D\), the square matrix
\[
                        (y_j b^i)_{0\le i<l,\ 1\le j\le l}
\]
is singular over \(D\).
The conclusion uses no value of \(\lambda\) in the entries.
For a transcendental \(b\) over \(F\) one can choose such rows and columns giving an invertible matrix for every \(l\).

## Argument

### How many copies can be generated

The right and left division algorithms in \(D[t]\) follow by cancelling leading terms.
Thus every left ideal is principal, \(V=R/R f\) is a simple left module by irreducibility, and its left \(D\)-dimension is \(n\), with representatives of degree less than \(n\).
Let \(K=\operatorname{End}_R(V)^{\rm op}\).
A nonzero endomorphism is invertible by simplicity.
We regard \(V\) as a right vector space over this division ring, with right multiplication given by applying the endomorphism.

If \(y_1,\ldots,y_l\) are right \(K\)-independent in \(V\), then the tuple \(y=(y_1,\ldots,y_l)\) generates \(V^l\) as a left \(R\)-module.
Here is the finite form of the density argument.
If \(R y\) were proper, the nonzero quotient \(V^l/R y\) would have a simple quotient, by finite left \(D\)-dimension.
The composite map from \(V^l\) to this simple quotient would be an isomorphism on some coordinate copy of \(V\).
After identifying the target with \(V\), its restrictions to the coordinates would be endomorphisms giving a nontrivial right \(K\)-relation on the \(y_j\).
This is impossible.

In fact the first \(nl\) vectors \(t^i y\), \(0\le i<nl\), already span over \(D\).
As soon as a new vector lies in the preceding left span, that span is stable under \(t\) by centrality, so the sequence cannot stop growing before it spans \(V^l\).

### Testing this span on affiliated columns

Choose degree less than \(n\) representatives \(Y_j\) of the \(y_j\).
Put \(P=\pi_{\ker f(x)}\).
We use [right affiliated columns and the summed trace](Yin_C_A0837_v1.md#systems-on-affiliated-columns), so the kernel on columns is \(P U\).
For \(b_j\in P U\) consider the single output
\[
                            \sum_{j=1}^l Y_j(x)b_j .
\]
This map on \((P U)^l\) is injective.
In fact if the output vanishes, multiplication on the left by \(x^i\) gives the same vanishing with \(Y_j\) replaced by \(t^i Y_j\).
Subtracting a left multiple of \(f\) from any of these polynomials leaves the value on \(b_j\) unchanged.
Taking left \(D\)-combinations and using the spanning result gives zero for every tuple of representatives, in particular the unit in any one coordinate and zeros elsewhere.
Thus all \(b_j=0\).
The target has dimension one, so
\[
                                l a\le1.                            \tag{2}
\]
Consequently \(m=\dim_K V\) is finite and \(m\le1/a\).

Apply the generating result to a right \(K\)-basis of \(V\).
We can prescribe the images of that basis arbitrarily by one element of \(R\), so the action maps \(R\) onto \(\operatorname{End}_K(V)\simeq M_m(K)\).
Its kernel \(J\) is nonzero, since \(R\) has the nonzero proper two-sided ideal \((t)\) whereas the matrix ring is simple.
A monic element \(p\in J\) of least degree generates \(J\) as a left ideal by division.
For \(d\in D\), \(pd-dp\) belongs to \(J\) and has smaller degree if nonzero.
Thus \(p\in F[t]\).
It is irreducible there, since a proper factorization would give two nonzero central elements of the simple matrix ring with zero product.
Also \(J\subseteq Rf\) by applying the action to the class of the unit.
The dimension of \(R/J\) over \(D\) on the left is both \(\deg p\) and \(nm\), since a \(K\)-linear map is described by the images of the \(m\) basis vectors and \(D\) acts on all outputs by left multiplication.

### The exact ratio

Write \(Q=\pi_{\ker p(x)}\).
The right module \(Q U\) contains \(P U\), and is stable under the left action of \(R\) by evaluation because \(p\) is central in \(R\).
This action factors through \(R/J\).
No assertion that \(Q\) commutes with \(D\) is needed.

In \(\operatorname{End}_K(V)\) the image of \(f\) has right kernel exactly \(\overline{1}K\), with \(\overline{1}\) the class of the unit in \(V\).
It kills this line.
Every endomorphism killing \(\overline{1}\) comes from an element of \(Rf\) and therefore kills the whole kernel of this image of \(f\).
The intersection of the kernels of all endomorphisms killing \(\overline{1}\) is the line itself, by extending a basis.
Hence invertible row and column changes over \(K\) reduce the image of \(f\) to \(\operatorname{diag}(0,I_{m-1})\).

On \(Q U\) these changes are invertible module maps.
The \(m\) diagonal matrix units of \(R/J\) split \(Q U\) into \(m\) isomorphic right summands, with isomorphisms supplied by the off-diagonal matrix units.
Their dimensions are all \(\tau(Q)/m\) by additivity and invariance under module isomorphism.
The kernel of \(f(x)\) on \(Q U\) has that dimension by the diagonal form, and is exactly \(P U\).
This proves (1).

Every nonzero polynomial is a product of units and irreducibles by induction on the degree.
One may normalize a factor to be monic by a left scalar.
If all central polynomials other than zero evaluate to units, (1) excludes a kernel in every irreducible factor.
Zero kernel is equivalent to being an affiliated unit in finite trace by polar decomposition.
The converse is immediate.
The fraction construction applies because nonzero polynomials have common nonzero right and left multiples, by the dimension count on degree-bounded polynomials on either side as in [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations).
Evaluation of fractions therefore embeds the division ring.

### The linear polynomial

Use \(f=t-b\) and \(x=\lambda I\).
Now \(V\) is identified with \(D\) by left remainders, and the action of \(t\) on \(V\) is right multiplication by \(b\).
For \(p\in F[t]\) the action is right multiplication by \(p(b)\).
This identifies the generator of \(J\) with the minimal polynomial in the atom assertion.
If \(F\) consists of scalars, positive nullity of \(p(\lambda I)\) forces the scalar to vanish, giving the asserted equality for \(a\).

For the matrix test the \(i\)-th output on \(l\) copies of \(\ker(b-\lambda I)\) equals \(\lambda^i\) times the first output.
The kernel dimension is at least \(la-1\).
An inverse over \(D\) would be an inverse in the affiliated algebra, giving a contradiction if \(la>1\).
If \(b\) is transcendental over \(F\), \(J\) must vanish by the central polynomial argument above.
Then \(V\) has infinite right dimension over \(K\), since otherwise the same surjectivity argument would give a nonzero \(J\).
Take \(l\) independent \(y_j\).
The first \(l\) vectors in the spanning argument are the rows in the statement and give an invertible matrix.

## Current assessment

[Selected decision](#decision-reviewed-central-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:55 |
| status | open |
| reason | Check the finite kernel test, including the orientation of the simple module and the two dimensions occurring in the degree and trace identities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any division subring of a finite tracial affiliated algebra, a commuting variable, positive kernel trace, central detection, the extension to fractions and the finite atom test. |
| argument | [Argument](#argument) | A cyclic vector in a direct sum of simple left modules, injection on affiliated columns, a central annihilator and matrix units on the larger kernel. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Right column modules, dimensions of their images and kernels, and polar support. |
| dependency | [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Elementary degree count and Ore fractions. |
| support | [JL20](../audits/literature/JL20/readme.md#yin) | Prior general uniqueness and restriction results, Propositions 4.2 and 5.9, for comparison. |

### Decision reviewed-central-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:00 |
| status | proved |
| reason | The number of independent inputs for the cyclic module is bounded by the reciprocal kernel trace. The resulting matrix units in the action quotient divide the larger central kernel into equal summands. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any division subring of a finite tracial affiliated algebra, a commuting variable, positive kernel trace, central detection, the extension to fractions and the finite atom test. |
| argument | [Argument](#argument) | A cyclic vector in a direct sum of simple left modules, injection on affiliated columns, a central annihilator and matrix units on the larger kernel. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Right column modules, dimensions of their images and kernels, and polar support. |
| dependency | [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Elementary degree count and Ore fractions. |
| support | [JL20](../audits/literature/JL20/readme.md#yin) | Prior general uniqueness and restriction results, Propositions 4.2 and 5.9, for comparison. |
| support | [Hun74](../audits/literature/Hun74/readme.md#density-and-simple-artinian-rings) | Jacobson density, IX.1.12 and the subsequent remark, with the finite instance proved here. |
| review | [R855](../audits/reviews/Yin_R_A0855_v1.md#finding) | Independent full check of the simple left module, both dimension counts, the right kernel, the fraction assertion and the atom matrix. The classical density attribution was checked separately. |
