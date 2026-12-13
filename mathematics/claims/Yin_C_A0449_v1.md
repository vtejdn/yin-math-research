---
author: Yin
---

# Removing complex parameters in rank approximation by taking products with the limit group

For [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract), passage to a marked limit requires information at zero, even when the tested coefficient is an exceptional point of a pencil.
Here two fixed copies of the limit group give an operator whose kernel projection detects the exceptional specialization on **any** other group.
The same construction applies to the computability obstruction in [C447](Yin_C_A0447_v1.md#statement) for [complete deletion](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

Write \(\nu_H(T)\) for the trace of the kernel projection of the left convolution matrix \(T\) over a discrete group \(H\).
Use the canonical group trace and sum the diagonal matrix traces.
All matrices are finite and may be rectangular.
A marked limit \(G_i\to G\) means eventual agreement on each word equality, for markings of a fixed finite length.
The groups here can have torsion and need not be sofic.

* Suppose for every \(a,b\ge0\), every fixed integral matrix in the marked letters has convergent nullity, with the correct limit, along
  \[
               G_i\times G^a\times\mathbb Z^b
                         \ \longrightarrow\ G^{1+a}\times\mathbb Z^b.       \tag{1}
  \]
  Then the same holds for all fixed **complex** matrices along all these limits.
  In particular a jump of a complex nullity on \(G_i\to G\) forces a jump of one integral nullity on a sequence (1).
  In (1) use the separate product markings.
* If \(\mathcal G\) is a class of finitely generated groups closed under finite direct products and adjoining an infinite cyclic direct factor, continuity of each integral matrix nullity on the marked spaces of \(\mathcal G\) is equivalent to continuity of each complex matrix nullity there.
  For a fixed matrix and a class compact at each marking length, this also gives uniform convergence to its nullity of the decreasing trace moments in [C447, (3)](Yin_C_A0447_v1.md#word-tests-and-traces).
* Fix a finitely generated \(G\) and an oracle \(X\) deciding its word problem.
  Given **any** finite matrix \(T\) over \(\mathbb CG\), there exist \(d\ge1,b\ge0\) and a positive integral Gram matrix \(Y\) over \(G^d\times\mathbb Z^b\) such that
  \[
                    \nu_G(T)\ \le_T\ X\oplus\nu_{G^d\times\mathbb Z^b}(Y).
                                                                          \tag{2}
  \]
  Each real is given by rational approximations to any requested precision.
  The reduction is individual and need not find \(Y\) from a name of \(T\).
  In particular computability of every integral nullity in (2) in \(X\) implies computability of every complex nullity on \(G\) in \(X\), even without an oracle for its coefficients.
  The same implication holds for all matrices over the actual complex regular closure.

For the first conclusion, a single convergent integral test in (1) suffices for each complex matrix on the original sequence.
If the entries are written with \(s\) complex scalars adjoined to \(\mathbb Q\), one can take \(1+a\le3^s\), \(b\le3^s\).
The same bounds with \(d\) in place of \(1+a\) apply in (2) if these \(s\) scalars are computable in \(X\).
The auxiliary integral test may depend on the limit and the matrix.
We make no claim of an algorithm choosing it or of convergence from just the integral tests on \(G_i\to G\) alone.

## Argument

### Detecting an exceptional parameter

Take a rectangular pencil \(A-zB\) of bounded matrices over a finite von Neumann algebra in its tracial representation, with \(m\) outputs and \(n\) inputs.
Suppose
\[
             \nu(A-\lambda B)>\inf_{z\in\mathbb C}\nu(A-zB).
                                                                        \tag{3}
\]
Put
\[
             S=(A\otimes B+B\otimes A)/2,\qquad L=B\otimes B .
\]
There are actual Hilbert vectors \(e\) in the tensor input and \(f\) in the tensor output with
\[
               Se=\lambda Le,\qquad f^*S=\lambda f^*L,\qquad
                                 f^*Le=1 .                            \tag{4}
\]
Here \(f^*\) denotes the linear functional given by taking the inner product against \(f\).
The assertion allows \(B\) to be singular and the generic kernel to be nonzero.

To prove this, put \(C=A-\lambda B\) and let \(U\) denote the affiliated algebra.
For \(k\ge1\) use the block matrix \(D_k\) acting by
\[
         (D_k v)_j=Cv_j-Bv_{j-1}\qquad(1\le j\le k),\qquad v_0=0 .
\]
On right \(U\)-modules let \(V_k\) be the image of the first component of \(\ker_U D_k\).
Such images are finitely generated direct summands, with dimensions computed by their support projections.
Indeed the kernel is the image of the Hilbert kernel projection on affiliated columns, and the relative inverse of a coordinate map on this projection gives its image projection.
This is the [finite system calculation](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) using [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
For the affiliated algebra operations in the general finite tracial setting see [Anantharaman and Popa, Theorem 7.2.8](../audits/literature/Miy26/Yin_U004.md#miy26-u004).
The \(V_k\) decrease and \(V_1=\ker_U C\).
The kernel of the first component map is a copy of \(\ker_U D_{k-1}\), using the zero module for \(k=1\).

If every \(V_k=V_1\) then \(\dim\ker_U D_k=k\nu(C)\) by additivity.
Among these chains impose \(Bv_k=0\) at a cost of at most \(m\) in dimension.
The resulting polynomial
\[
                        v(t)=\sum_{j=1}^k t^{j-1}v_j
\]
satisfies \((C-tB)v(t)=0\) identically.
By (3) and upper semicontinuity of nullity, there is an open disk of parameters on which \(\nu(C-tB)\le\nu(C)-\epsilon\) for some \(\epsilon>0\).
For example this semicontinuity follows from the decreasing continuous trace moments on a bounded disk.
Evaluation at any \(k\) distinct such points is injective by the scalar Vandermonde matrix.
Thus
\[
                   k\nu(C)-m\ \le\ k(\nu(C)-\epsilon)
\]
for every \(k\), a contradiction.

Choose \(k\) with \(V_{k+1}\subsetneq V_k\).
For some \(v\in\ker_U D_k\), the column \((Bv_1,0,\ldots,0)^{\mathsf T}\) is outside the image of \(D_k\).
Otherwise every such \(v_1\) could be continued to length \(k+1\) by using a preimage as the remaining \(k\) coordinates.
Let \(P\) and \(Q\) be the Hilbert kernel projections of \(D_k\) and \(D_k^*\), respectively, and write \(Jv=(Bv_1,0,\ldots,0)^{\mathsf T}\).
The affiliated image of \(D_k\) is exactly \((I-Q)U^{km}\), so \(QJP\ne0\).
Since these matrices are bounded, we may now choose **Hilbert** columns \(v\in\operatorname{ran}P\) and \(w\in\operatorname{ran}Q\) with
\[
                            w_1^*Bv_1=\alpha\ne0.
\]
There is no claim that the original Hilbert range of \(D_k\) is closed.

We have \(Cv_j=Bv_{j-1}\) and \(w_i^* C=w_{i+1}^*B\), where \(w_{k+1}=0\).
Consequently \(w_i^* Bv_j=0\) for \(i>j\) and \(w_i^* Bv_i=\alpha\), by moving both indices down one place whenever \(i>1\).
Set
\[
        e=\sum_{j=1}^k(-1)^{j-1} v_j\otimes v_{k+1-j},\qquad
        f_0=\sum_{i=1}^k(-1)^{i-1} w_i\otimes w_{k+1-i}.
\]
Applying \(C\otimes B+B\otimes C\) to \(e\) gives cancellation of consecutive terms, with zero at both ends.
The left action of \(f_0^*\) gives the same cancellation with indices increasing in the shifted factor.
In \(f_0^*Le\) only the equal indices survive, because each off-diagonal pair has one factor below the diagonal.
Thus \(f_0^*Le=k\alpha^2\ne0\).
Rescaling the functional gives (4).
The averaging of two copies supplies this nonzero pairing even when every right eigenvector of the original pencil pairs to zero with every left eigenvector through \(B\).

### Reading a kernel by a matrix coefficient

Fix (4).
Let \(A',B'\) be any second pair of rectangular bounded matrices of the same size as each other, in a tracial group representation which may differ from that of the first pencil.
Let \(P'\) be the orthogonal kernel projection of
\[
                         W'=A'\otimes L-B'\otimes S .
\]
The bounded operator
\[
                    F'=(I\otimes f^*L)P'(I\otimes e)               \tag{5}
\]
is an idempotent onto \(\ker(A'-\lambda B')\).
Indeed applying \(I\otimes f^*\) to the equation \(W'P'=0\) puts the image of (5) in that kernel.
If \(x\) is already in the kernel, then \(x\otimes e\) belongs to \(\ker W'\) by (4), and (5) returns \(x\).
The operator commutes with the right translations of the first group, so belongs to the matrix group von Neumann algebra.
Its trace equals the desired nullity.
For if \(E'\) is the orthogonal projection onto this kernel, \(E'F'=F'\) and \(F'E'=E'\), so cyclicity gives the equality.
All norms in (5) are bounded uniformly in the second pencil, since \(\|P'\|\le1\) and \(e,f^*L\) are fixed.

### Approximation in the marked topology

Consider a marked limit \(H_i\to H\).
For a fixed matrix \(W\) in marked letters, convergence of nullities implies convergence of the matrix coefficients of its kernel projections on any fixed finite words and coordinate vectors.
To see this take a fixed integer \(D>\|W\|^2\) by using the coefficient sum, let \(U_j=(I-W^*W/D)^j\), and denote the kernel projection by \(P\).
With the unnormalized matrix trace, on every group in question,
\[
                 \|U_j-P\|_2^2=\operatorname{tr}U_{2j}-\nu(W).
                                                                    \tag{6}
\]
For \(j\) fixed, traces and prescribed word coefficients of these polynomials converge by the finite word tests.
The limit in (6) for fixed \(j\) can be made arbitrarily small by increasing \(j\), using spectral calculus on \(H\).
Each individual matrix coefficient error is at most the indicated \(2\)-norm by translation invariance and evaluation on a single input coordinate.

For a pencil evaluated on \(H\) there are two cases.

1. If (3) fails then \(\nu_H(A-\lambda B)\) equals the nullity of \(A-zB\) on \(H\times\mathbb Z\), with \(z\) the extra group generator.
   Indeed at all but countably many complex points the pencil has maximum rank by [the one-variable interpolation inequality](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration), also the conclusion for rank drops in [Jaikin-Zapirain, Proposition 5.10](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
   For the latter formulation shift the parameter by a maximizing point.
   Fourier transform and integration on the circle therefore give the minimum nullity.
   At \(H_i\) the corresponding cyclic nullity is a lower bound for \(\nu_{H_i}(A-\lambda B)\).
   If the cyclic nullities converge correctly, upper semicontinuity of the original nullity proves convergence at \(\lambda\).
2. If (3) holds use \(S,L\) from \(H\) and test
   \[
                       W_i=A_i\otimes L-B_i\otimes S
                    \quad\text{on }H_i\times H\times H .            \tag{7}
   \]
   Here \(A_i,B_i\) are the original word matrices on \(H_i\).
   Suppose their tensor test (7) has convergent nullities with the correct limit over \(H^3\).
   By (6) the matrix coefficients of the projections converge on words.
   In (5) these include vectors at the identity of the varying group, tensored with any fixed finite linear combinations of word vectors in the two fixed factors.
   Approximate \(e\) and \(L^*f\) by such finite linear combinations.
   The norm bound on \(P'\) makes the errors uniform, so the traces in (5) converge.
   These are exactly the desired nullities.

Both tests remove the scalar \(\lambda\).
In fact if a matrix is over \(K(\lambda)[H]\), where \(K\subseteq\mathbb C\) is a field, first clear scalar denominators nonzero at \(\lambda\).
Make the resulting polynomial matrix affine in the parameter by extra variables \(x_j=z x_{j-1}\), starting with each old input \(x_0\) and retaining enough powers for the output.
At any complex parameter the kernel is the graph of these coordinates over the original kernel and has the same dimension, with the original polynomial as the output equation.
The recursion uses only coefficients in \(K\) besides the single parameter.
In case 1 evaluate the new pencil at a central infinite cyclic letter, and in case 2 both \(S\) and \(L\) have coefficients in \(K\).
In either case a single new test suffices.

Starting over \(H_i=G_i\), repeat until the field is \(\mathbb Q\), then clear ordinary integer denominators.
Each step takes the varying groups and the limit group to their products with the same fixed group.
In (1) the two possible updates to \((1+a,b)\) are multiplication of both entries by three or adding one to the second entry.
This proves the stated bounds and, by starting with any of (1), the full convergence assertion.
For a product-closed class the products used all belong to the class, so the equivalence of continuities follows by sequential continuity in the metrizable marked spaces.
The uniform assertion follows by the increasing open cover from [C447](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered).

### Individual computation at computable coefficients

Suppose now that \(A,B,\lambda\) have coefficients or values computable in \(X\) and \(X\) decides the word problem of \(H\).
Use the same tests with \(H_i\) replaced by \(H\).
In case 1 equality with the extra cyclic test already suffices.
In case 2 we show that a name for the nullity of \(W=A\otimes L-B\otimes S\) suffices together with \(X\).
The issue is that (4) supplies no algorithm for its exact vectors.

Write \(F\) for the idempotent (5) in this case.
Choose **once** two finitely supported vectors \(a,b\) with rational real and imaginary parts approximating \(L^*f,e\), respectively, so well that
\[
           F_0=(I\otimes a^*)P(I\otimes b),\qquad \|F_0-F\|<1/8,     \tag{8}
\]
where \(P\) is the orthogonal kernel projection of \(W\).
Such finite choices suffice since \(\|P\|\le1\).
The vectors can be given by finite lists of words.
This needs no access to the exact vectors at progressively higher precisions.

The singular values of \(F_0\) lie in \([0,1/8]\cup[7/8,M]\) for any sufficiently large integer bound \(M\) on its norm.
Indeed for the orthogonal projection \(E\) onto the image of \(F\), one has \(FE=E\), \(EF=F\).
Hence \(FF^*=E+F(I-E)F^*\) is supported on \(E\) and bounded below there by the identity.
The selfadjoint matrix with off-diagonal entries \(F,F^*\) and zero diagonal thus has spectrum outside \((-1,1)\) apart from a possible zero, by polar decomposition.
The perturbation to \(F_0,F_0^*\) has norm less than \(1/8\), giving the claimed gap by the resolvent identity.
The trace of the upper spectral projection of \(|F_0|\) is \(\operatorname{tr}E\).
In fact on \(E\) one has \(\|F_0x\|\ge(7/8)\|x\|\) and on \(\ker F\) one has \(\|F_0x\|\le(1/8)\|x\|\).
Projection of the former space onto the upper spectral subspace and of the latter onto the lower spectral subspace is injective.
Their dimensions sum to the entire input dimension since \(F\) has image projection \(E\).
Thus both dimension inequalities are equalities.

We give details that make the trace of this upper projection computable from \(X\oplus\nu(W)\).
Choose \(M\ge1\) also bounding \(\|a\|\|b\|\) from the finite lists.
Using (6), one can find a \(j\) achieving any required positive bound on \(\|U_j-P\|_2\).
Indeed the trace of the polynomial is computable by the word problem and the coefficient algorithms, and one can search with strict inequalities.
The finite matrix \(F_j=(I\otimes a^*)U_j(I\otimes b)\) is over the group ring of \(H\) with \(X\)-computable coefficients, since the two fixed coordinates require only finitely many word tests.
Its norm is at most \(M\).
The error \(\|F_j-F_0\|_2\) is bounded by \(\|a\|\) times the sum of absolute coefficients in the list for \(b\), times \(\|U_j-P\|_2\).
For each term of \(b\) use the separate translations on the two fixed coordinates and the definition of the matrix \(2\)-norm, summing over the varying input coordinates.
The output functional has norm \(\|a\|\), proving the estimate.
It follows that the trace of every rational polynomial in \(F_0^*F_0\) is computable in the joined oracle.
Indeed telescope products using the common norm bound and use \(|\operatorname{tr}Z|\le\sqrt n\|Z\|_2\) on \(n\) inputs.

Use a continuous function on \([0,M^2]\) that is zero up to \(1/64\), one from \(49/64\) onward and affine between.
On the spectrum of \(F_0^*F_0\) this gives exactly the desired projection.
Its Bernstein polynomials after linear rescaling to \([0,1]\) have rational coefficients and uniform error at degree \(l\) bounded by the rescaled Lipschitz constant divided by \(2\sqrt l\), by the binomial variance bound.
This direct estimate is the Lipschitz case of the [Bernstein approximation used in C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit).
Multiplying the error by \(n\) bounds the trace error.
This computes \(\nu_H(A-\lambda B)\).

For a list of \(s\) computable scalars, every intermediate test has computable coefficients in \(X\).
The word problems of the products are still decidable in \(X\).
Apply the preceding reductions successively, retaining the finite data from the applicable branch each time.
After the final denominator clearing take the Gram matrix to get (2) with the stated bounds.

### Attaining an arbitrary rank with computable coefficients

Keep \(G,X\) as in (2), and fix the size and supports of \(T\).
Write \(T(z)\) with separate complex parameters for these coefficients.
For the particular rank \(r=\operatorname{rk}T\) use [C446](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) to choose a rational \(q>r\) such that
\[
                        Y_q=\{z:\operatorname{rk}T(z)\le q\}
\]
has maximal rank \(r\).
This uses the descending chain condition on the [closed algebraic rank sublevels](Yin_C_A0128_v1.md#statement).
By C446 the complement of \(Y_q\) is effectively open in \(X\) and \(r\) is lower semicomputable in \(X\).
Take rational numbers \(r_j<r\) computable in \(X\) and increasing to \(r\), allowing repetitions, by subtracting \(2^{-j}\) from increasing lower approximations.

Take an irreducible component containing a point of rank \(r\).
Use one [smooth chart of C446](Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement) on this component, with closed rational base and value boxes \(B_0,C_0\).
On \(B_0\) the section in \(C_0\) is a singleton, giving a continuous function \(v(u)\).
Over every nonempty open subbox of the base interior the graph is Zariski dense in that component.
Consequently in each such subbox there is a point with \(\operatorname{rk}T(u,v(u))>r_j\), since the lower sublevel is a proper algebraic subset of the component.
These strict conditions are open by lower semicontinuity of rank.

They can be imposed on successive nested boxes by effective search.
This is the computable Baire theorem for negatively described nowhere dense sets, [Brattka, Hendtlass and Kreuzer, Definition 1.3(1) and Fact 1.4](../literature/pdf/BHK18--arxiv-v2.pdf#page=2), with the oracle \(X\).
Here is a direct proof on the box.
For a rational closed box \(B_1\) inside the current base interior, search for a finite open cover of \(B_1\times C_0\) by boxes in the complement of \(Y_q\) or in the strict rank locus above \(r_j\).
Both are enumerable in \(X\) by [C446, (3)](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports).
A finite rational box cover is decidable by subdivision at its faces.
Run these searches together over all such \(B_1\) with nonempty interior and diameter at most \(2^{-j}\).
Some search succeeds by the strict inequality on an open part of the graph and compactness.
Retain that box as the new base and continue.
In dimension zero use the singleton section directly.

The nested boxes give an \(X\)-computable \(u\) satisfying all the requirements on its graph point.
The section \(v(u)\) is also computable in \(X\).
Indeed the excluded rational open boxes whose argument projections contain \(u\) are enumerable by strict inequalities from its name.
As in C446, search for a rational open box of the required small diameter which together with finitely many of the excluded value boxes covers \(C_0\).
Thus the rank at this \(X\)-computable tuple is precisely \(r\), since it exceeds every \(r_j\) and is at most \(r\).
Possible zero coefficients on our allowed supports do not change the matrix size.
Applying the computable coefficient argument to this one representative proves (2).

For a matrix over the complex regular closure the kernel projection belongs to matrices over that closure by matrix regularity.
By the [coordinate image description](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) its trace is the nullity of a complex group-ring system minus the nullity of the system with the retained coordinates set equal to zero.
Both are computable if all the stated integral nullities are computable.
This proves the last assertion of the implication.

### Uses and limits

In [C447](Yin_C_A0447_v1.md#statement), even the individual computability condition \(\mathsf C\) together with failure of \(\mathsf A\) now forces continuity for every complex matrix.
Indeed C447 gives integral continuity and (1) applies within the torsion-free class.
Universal complex strong Atiyah is not assumed in the change of coefficients.
The argument supplies no general continuity theorem for integral matrices.
Likewise, computing a projection trace does not show that the projection lies in the division closure of its original group.

This proof for Yin on 13 December 2026 UTC was motivated by the distinction between ordinary and exceptional parameters in [Jaikin-Zapirain's sofic coefficient argument](../audits/literature/JZ19/Yin_U001.md#base-change-proof) and the [tensor chains in C2](Yin_C_A0002_v1.md#statement).
The singular pencil argument here uses two right chains in one alternating sum and two left chains in another to obtain the nonzero pairing in (4).
It avoids a scalar algebraicity premise by allowing mixed products with the limit group.
The [alternating direct power argument in C96](Yin_C_A0096_v1.md#argument) concerns integrality of all ranks and uses a division ring, which is not required in (1) or (2).
No priority or full literature claim is made.

## Assessment history

### Decision products-with-the-limit

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:48 |
| status | open |
| reason | The mixed products, exceptional specialization and individual computation including arbitrary complex coefficients await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed marked limits, class equivalence, individual oracle reduction (2), direct power bounds and the regular closure implication. |
| argument | [Argument](#argument) | Whole proof including (3)–(8), chain extraction, the tensor pairing, marked convergence, the fixed perturbation and attainment of an arbitrary rank. |
| dependency | [Matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, images and kernels of finite affiliated matrices. |
| dependency | [Coordinate images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Module images as direct summands, regular projections from homogeneous systems. |
| dependency | [One-variable computation](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Countable exceptional set and maximal generic rank for the cyclic test. |
| dependency | [Algebraic sublevels](Yin_C_A0128_v1.md#statement) | Closed sublevels and density on a smooth open chart. |
| dependency | [Effective charts](Yin_C_A0446_v1.md#argument) | Algebraic sets with effective complement, isolation on the right, lower rank approximation, the chart and its singleton sections. |
| dependency | [Rank jumps](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Uniform moment consequence by compactness, and rational continuity under the assumptions in the application. |
| support | [Pencils](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Attribution of the one-parameter rank drop bound for regular ranks to Proposition 5.10. |
| support | [Bernstein approximation](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Comparison for the polynomial approximation, with a direct error estimate here. |
| support | [Sofic approximation](../audits/literature/JZ19/Yin_U001.md#base-change-proof) | Comparison to Theorems 10.1, 10.2 and 10.5, without using the sofic argument. |
| support | [Spectral chains](Yin_C_A0002_v1.md#statement) | Comparison with the tensor argument for the centralizer. |

### Decision reviewed-products-with-the-limit

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:59 |
| status | proved |
| reason | The independent review verifies extraction of the two chains even for a singular pencil, convergence and computation from the tensor test, and attainment with computable coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed marked limits, class equivalence, individual oracle reduction (2), direct power bounds and the regular closure implication. |
| argument | [Argument](#argument) | Whole proof including (3)–(8), chain extraction, the tensor pairing, marked convergence, the fixed perturbation and attainment of an arbitrary rank. |
| dependency | [Matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, images and kernels of finite affiliated matrices. |
| dependency | [Coordinate images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Module images as direct summands, regular projections from homogeneous systems. |
| dependency | [One-variable computation](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Countable exceptional set and maximal generic rank for the cyclic test. |
| dependency | [Algebraic sublevels](Yin_C_A0128_v1.md#statement) | Closed sublevels and density on a smooth open chart. |
| dependency | [Effective charts](Yin_C_A0446_v1.md#argument) | Algebraic sets with effective complement, isolation on the right, lower rank approximation, the chart and its singleton sections. |
| dependency | [Rank jumps](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Uniform moment consequence by compactness, and rational continuity under the assumptions in the application. |
| support | [Pencils](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Attribution of the one-parameter rank drop bound for regular ranks to Proposition 5.10. |
| support | [Bernstein approximation](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Comparison for the polynomial approximation, with a direct error estimate here. |
| support | [Sofic approximation](../audits/literature/JZ19/Yin_U001.md#base-change-proof) | Comparison to Theorems 10.1, 10.2 and 10.5, without using the sofic argument. |
| support | [Spectral chains](Yin_C_A0002_v1.md#statement) | Comparison with the tensor argument for the centralizer. |
| dependency | [Affiliated operations](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Anantharaman and Popa, Theorem 7.2.8 on multiplication and addition for a finite tracial algebra. |
| support | [Computable Baire theorem](../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Brattka, Hendtlass and Kreuzer, arXiv v2, pp. 2–3, Definition 1.3(1) and Fact 1.4 for negative descriptions, specialized and proved directly for rational boxes. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0391_v1.md#products-with-the-limit) | Complete statement, argument, product quantifiers, effective estimates, individual choices and source interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-products-with-the-limit)
