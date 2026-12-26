---
author: Yin
---

# A logarithmic tail from two periodic automorphisms and a test by modular factorizations

On 26 December 2026 UTC a delegated researcher for Yin developed the orbit construction and the bounded pattern test on the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I checked this calculation and added the converse with six copies and an arithmetic test allowing unbounded repetition and support sizes.
Two identities for periodic automorphisms force a logarithmic tail of order at least \(1/T\) for an affiliated operator.
The identities hold in a commutative tracial model.
For integral group rings the proposed test is an exact factorization of a matrix with three rows, allowing repetitions.
Even factorizations modulo every integer with arbitrarily small ratios of widths leave the required characteristic-zero factorization open.

The tracial model supplies no group-ring counterexample.

## Statement

For two trace-preserving automorphisms of periods dividing two and three, the identities (1) below imply (3) on the two tails of the same affiliated unit.
After passing to six copies, (1) and the bounded discrepancy (2) give equivalent existence tests in the sense below.
A commutative example has both tails of exact order \(1/T\).

For group automorphisms on a torsion-free group, the factorization (4) at any indicated width over the complex group ring suffices to refute both torsion-free lower bounds of A0006, possibly on a different group.
When the input \(u\) is injective and the width is \(2s\), the same \(u\) satisfies (5) with no rank hypothesis.
The modular condition (6) suffices for the complex factorization even for composite moduli.
For every input of augmentation zero there is an equivariant torsion-free overgroup permitting factorizations at every modulus with arbitrarily small ratios of widths, with no control as in (6).
This includes a fixed example with no complex factorization.

## Argument

### Two equations and their spectral cost

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal tracial state \(\varphi\).
Let \(\alpha,\beta\) be trace-preserving normal \(*\)-automorphisms satisfying \(\alpha^2=\beta^3=\mathrm{id}\), acting also on the affiliated algebra \(L^0(\mathcal M)\).
One may take matrices and normalize the summed trace by the matrix size in this section.
Set \(d=\log 2\).
Seek an affiliated unit \(X\) satisfying
\[
           \alpha(X)=X^{-1},\qquad \beta^2(X)\beta(X)X=8 .          \tag{1}
\]
The product order matters.
For example, bounded injective \(A,B\in\mathcal M\) satisfying
\[
                        AB=2\alpha(A)\beta(B)                       \tag{2}
\]
give (1) with \(X=\alpha(A)^{-1}A=2\beta(B)B^{-1}\).
Injectivity suffices for the affiliated inverses since the polar isometries of injective operators are unitary in a finite algebra.
Applying \(\alpha\) to the first formula gives the inverse, and the three translates in the second formula telescope in the order displayed.
This is a particular discrepancy of the kind studied in [C1327 (4)–(5)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws), after scaling both inputs to contractions and exchanging the two product sides.

There is a direct tail estimate using only (1).
Write \(H=\log|X|\) and \(p_T=\varphi(\mathbf1_{\{|H|>T\}})\) for \(T>0\).
The law of \(H\) is symmetric since \(\log|X^{-1}|\) is unitarily conjugate to \(-H\) by polar decomposition and \(\alpha\) preserves the trace.
For \(X=U|X|\) put \(X_T=U\exp(\max(-T,\min(T,H)))\).
Thus the logarithmic determinant of \(X_T\) is zero, and the rank of \(X-X_T\) is at most \(p_T\), using the trace of the range projection.
By [multiplicativity for bounded invertibles](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\[
             Z_T=\beta^2(X_T)\beta(X_T)X_T,\qquad
             \varphi(\log|Z_T|)=0 .
\]
Both \(Z_T\) and its inverse have norm at most \(e^{3T}\).
Expanding the product difference one factor at a time gives \(\operatorname{rk}(Z_T-8)\le 3p_T\) by subadditivity of rank and the rank bound by each factor.
On the kernel of this difference the norm ratio of \(Z_T\) is eight.
Hence the spectral space of \(|Z_T|\) strictly below eight has trace at most \(3p_T\), by intersection with that kernel.
Using \(-3T\) on this space and \(3d\) above it gives
\[
      0\ge 3d-3p_T(3T+3d),\qquad
      \boxed{\quad\varphi(\mathbf1_{(0,e^{-T})}(|X|))
        =\varphi(\mathbf1_{(e^T,\infty)}(|X|))
        =p_T/2\ \ge\ \frac{d}{6(T+d)}.\quad}                        \tag{3}
\]
In particular both logarithmic tails diverge.

If (1) holds in matrices of size \(n\) over the actual rational \(*\)-regular closure of a group ring in its regular affiliated algebra, [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) gives a fixed integral matrix with positive singular mass at least \(nd/(6(T+d))\) up to \(e^{-T}\), with the **summed** trace.
Indeed the graph test for the lower tail has threshold \(e^{-T}/\sqrt{1+e^{-2T}}\le e^{-T}\).
Padding by zeros to a square leaves that mass unchanged.
Integrating in \(T\) gives a negative infinite logarithmic integral off zero since the positive logarithm is bounded in integral for a fixed bounded matrix.
On a torsion-free group this would refute both questions, even on one fixed template.

### Bounded factors on six copies

Take the direct sum of six copies of \(\mathcal M\) with equal trace weights, indexed by \((p,q)\in\mathbb Z/2\times\mathbb Z/3\).
Let \(\widetilde\alpha\) apply \(\alpha\) to the entry at \((p+1,q)\), and let \(\widetilde\beta\) apply \(\beta\) to the entry at \((p,q+1)\).
Equation (1) on the original algebra is equivalent to (2) for these actions with the extra requirement that \(\widetilde\alpha(A)^{-1}A\) be constant across the copies.
In that case (1) holds for the common value by the first calculation.
Conversely take \(X\) from (1), put \(Y=X/2\) and initially use affiliated units
\[
  A_{0,q}=X,\qquad A_{1,q}=I,\qquad
  B_{p,0}=I,\quad B_{p,1}=\beta^2(Y),\quad B_{p,2}=\beta^2(Y)\beta(Y).
\]
Then \(\widetilde\alpha(A)^{-1}A=X\) on both rows.
The relation \(\beta^2(Y)\beta(Y)Y=I\) also holds in cyclic order \(Y\beta^2(Y)\beta(Y)=I\), by conjugation.
Thus \(\widetilde\beta(B)=YB\) at all three indices.
Bound the factors by replacing \(A,B\) with
\[
 \left(I+\sum_{j=0}^1\widetilde\alpha^j(AA^*)\right)^{-1} A,\qquad
 B\left(I+\sum_{j=0}^2\widetilde\beta^j(B^*B)\right)^{-1},
\]
respectively.
Each new factor is a contraction by comparing the indicated square to the sum including the identity and multiplying by its inverse on both sides.
They remain affiliated units and the two ratios are unchanged by invariance of the respective denominators.
This construction uses just rational constants, the given actions, adjoints, products, sums and inverses of actual units.
In particular for group automorphisms it preserves membership in the rational regular closure componentwise, since [Gram elimination as in C132](Yin_C_A0132_v1.md#argument) inverts each matrix over this closure that is invertible in the affiliated algebra using only scalar unit inverses.
Indeed the leading Gram corners have zero kernel by column independence and the successive scalar pivots are affiliated units.
Group automorphisms preserve the closure because relative inverses are taken to relative inverses.
The construction does not assert membership in the integral group ring.

### A bounded commutative realization of the discrepancy

The [commuting example of C1327](Yin_C_A1327_v1.md#a-discrepancy-and-its-size) matches two marginal laws.
Here the transformations implementing the changes of the two individual factors also have prescribed periods.

Take a probability space with independent coordinates \(h\in\mathbb Z_{\ge0}\) of mass \(2^{-h-1}\), \(j\) uniform on \(\{0,1,2\}\) and \(s\) uniform on \([0,1)\).
Let \(\beta\) act on functions by composition with \((h,j,s)\mapsto(h,j+1\bmod 3,s)\).
For \(\alpha\) use the involution interchanging
\[
            (h,0,s)\ \longleftrightarrow
            (h+1,1+\lfloor 2s\rfloor,2s-\lfloor2s\rfloor)
\]
and interchanging \((0,1,s)\) with \((0,2,s)\).
Each half interval at \((h,0)\) maps bijectively by an affine map to a whole interval at level \(h+1\) whose probability weight is halved.
This proves invariance of the measure, including the inverse branches and the equal-weight exchange at zero.

Put \(u_h=3d(2^{h+1}-1)\) for \(h\ge-1\).
Define \(F(h,0,s)=u_h\) and \(F(h,j,s)=-u_{h-1}\) for \(j=1,2\).
The signs reverse under \(\alpha\), including at the two bottom slots where \(u_{-1}=0\).
Also \(F+\beta F+\beta^2 F=3d\) since \(u_h-2u_{h-1}=3d\).
Thus \(X=e^F\) satisfies (1) in the affiliated algebra of the multiplication algebra with trace given by integration.
Both tails of \(F\) have order \(1/T\) as \(T\) tends to infinity.
Indeed for \(h\ge0\) the positive tail beyond \(u_h\) has mass \(2^{-h-1}/3\), and successive positive levels have bounded ratios.

For bounded factors put
\[
 \begin{split}
       A&=\exp(\min(F,0)),\\
       b&=(\beta^2 F-F)/3,\qquad m=\max(b,\beta b,\beta^2 b),\\
       B&=\exp(b-m).
 \end{split}
\]
These are positive contractions with zero kernel since their exponents are finite almost everywhere.
We have \(\log A-\alpha(\log A)=F\) and \(\beta b-b=(2F-\beta F-\beta^2 F)/3=F-d\).
Since \(m\) is \(\beta\)-invariant this gives \(A/\alpha(A)=e^F=2\beta(B)/B\), proving (2).
Both negative logarithmic integrals diverge.
Indeed \(\mathbb E|F|=\infty\), while integrability of either logarithm would imply integrability of \(F\) by the displayed differences.
Independent invariant uniform multipliers on \([1/2,1]\), one for each of \(A,B\) on an enlarged space, would even make both individual laws atomless by conditioning on the old variables.
They preserve the ratios and do not give a realization in the regular closure of a group ring.

### Exclusions from short relations

Two involutions would fail already in the tracial model.
For (2) with \(\beta^2=\mathrm{id}\) the second ratio gives \(\beta(X)X=4\), so \(\alpha\beta(X)=4X\).
The law of \(\log|X|\) would be a probability on the real line invariant under a nonzero translation, which is impossible by partition into translates of a half-open interval.

At periods two and three write \(P=X,\ Q=\beta(X),\ R=\beta^2(X)\), so \(RQP=8\).
If \(\alpha\beta\alpha=\beta^{-1}\), applying \(\alpha\) gives \(Q^{-1}R^{-1}P^{-1}=8\), whereas \(PRQ=8\) by cyclic permutation.
These are incompatible.
If \(\alpha\) commutes with \(\beta\), the same operation instead yields \(PQR=1/8\).
Then \(R=8P^{-1}Q^{-1}\) gives \(PQ=2^{-6}QP\).
This falls under [C1328 (3)](Yin_C_A1328_v1.md#statement) and requires cumulative absolute logarithmic loss at least of order \(\sqrt T\) for \(P\) since \(Q\) has its law.
For affiliated units \(P,Q\) with finite group-ring supports the [rectangle argument of C1334](Yin_C_A1334_v1.md#balanced-pairs) excludes this scalar commutation altogether.
Take both sets to be the group as a set with its regular actions and identify the two balanced products by ordinary multiplication.
Injectivity on finite columns follows from the affiliated inverses.
The proposed test uses automorphisms satisfying neither relation.
A change of the two factors in their original order in (2) supplies no exchange of adjacent letters for that argument.

If \(\alpha,\beta\) come from group automorphisms and \(X\) itself has entries in the complex group ring, augmentation excludes (1) directly.
The augmented matrix \(D\) would satisfy \(D^2=I\) and \(D^3=8I\).
One cannot apply augmentation to arbitrary affiliated inverses.

### A finite sufficient condition over a torsion-free group

Let \(\Gamma\) be torsion-free, acting by left convolution, and let \(\alpha,\beta\) now come from automorphisms of \(\Gamma\) of periods two and three.
They preserve the canonical trace by the unitary permutations of the group basis fixing the identity.
Take a nonzero scalar \(u\in\mathbb Z\Gamma\).
One candidate for the missing characteristic-zero identity is a factorization over \(\mathbb Q\Gamma\) of
\[
  C(u)=\begin{pmatrix}
      u &-2\alpha(u)&0\\
      0&\beta(u)&-2\beta\alpha(u)\\
      -2\beta^2\alpha(u)&0&\beta^2(u)
  \end{pmatrix},\qquad
  C(u)^{\oplus s}=UV,\quad
  U\in M_{3s,r}(\mathbb Q\Gamma),\quad V\in M_{r,3s}(\mathbb Q\Gamma).
                                                                    \tag{4}
\]
Here \(s\ge1\) and \(1\le r<3s\).
The motivating target for \(r\) is \(2s\).
The notation \(\beta\alpha(u)\) means \(\beta(\alpha(u))\).

Assume first that \(u\) is injective.
Put \(X=\alpha(u)^{-1}u\), so \(\alpha(X)=X^{-1}\).
On right affiliated columns the equations for \(C(u)\) are
\[
                 v_{i+1}=\tfrac12\beta^i(X)v_i
                             \qquad(i\in\mathbb Z/3).
\]
The first two rows determine \(v_1,v_2\) uniquely from \(v_0\).
The last row then says \((\beta^2(X)\beta(X)X-8)v_0=0\).
Projection to \(v_0\) gives an isomorphism of the two kernel modules, with inverse given by the two substitutions.
Hence the summed kernel dimension of \(C(u)\) is at most one, with equality precisely when (1) holds.
Here one can use [the affiliated column convention of C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
The kernel module of a matrix is the range of its kernel projection on affiliated columns, and inverse maps on two such ranges give equal traces by polar decomposition.
Faithfulness gives the identity projection when a scalar kernel has trace one.

The factorization in (4) forces kernel dimension at least \(3-r/s>0\) by additivity on direct sums and the rank bound by the intermediate width.
Thus \(r=2s\) suffices under injectivity alone, and \(r<2s\) is impossible under that assumption.
For \(2s<r<3s\) the extra input needed here is integrality of this kernel dimension.
Under [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) both needed inputs hold.
Indeed the scalar \(u\) is nonzero even on the vector at the group identity, so its kernel has integral trace strictly below one.
The three-row matrix also has integral nullity.
If complex strong Atiyah fails on the torsion-free class, [C1114](Yin_C_A1114_v1.md#statement) already gives a torsion-free divergence, possibly on a different group.
Consequently any example (4) would give a negative answer to both torsion-free questions by cases.
The entire implication also works with \(U,V\) over \(\mathbb C\Gamma\), since only their regular ranks are used and \(u\) remains integral.

When the preceding argument gives (1), the original \(u\) itself suffices for divergence.
For \(K=\|u\|>0\) split \(\alpha(u)^{-1}\) by its right spectral projection above \(e^T/K\).
Multiplication of the lower part by \(u\) has norm at most \(e^T\).
The other product has rank at most the trace above \(e^T/K\) for \(|\alpha(u)^{-1}|\), equal by inversion and trace preservation to the trace below \(Ke^{-T}\) for \(|u|\).
Thus [the rank perturbation estimate of C1192 (5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) and (3) give
\[
               \tau_\Gamma\mathbf1_{(0,Ke^{-T})}(|u|)
                              \ge \frac{d}{6(T+d)}.                 \tag{5}
\]
In particular a candidate with a known finite logarithm and injective \(u\) cannot work at \(r=2s\).

### Testing the characteristic-zero requirement

In (4) augmentation gives \(\epsilon(C(u))=\epsilon(u)(I-2S)\), with \(S\) the cyclic permutation of three coordinates.
Since \(\det(I-2S)=-7\), a necessary condition is \(\epsilon(u)=0\).
More generally any finite-dimensional complex representation on which \(C(u)\) is invertible excludes (4) by ordinary rank.
In fact \(u\) must vanish in every equivariant torsion-free abelian quotient.
Otherwise write \(w\) for the nonzero image divided by its scalar content.
The determinant of \(C(w)\) in that commutative group ring is
\[
       w\beta(w)\beta^2(w)-8\alpha(w)\beta\alpha(w)\beta^2\alpha(w).
\]
Modulo two the first product is nonzero, since its factors are nonzero and the finitely generated subgroup containing their supports is free abelian, giving a Laurent polynomial ring over a field.
Thus the determinant is nonzero in characteristic zero as well, contradicting (4) over the fraction field.

Seeking a nonzero column over \(\mathbb Q\Gamma\) in the kernel of \(C(u)\) has a different cost.
Divide \(u\) by its scalar content and, after clearing denominators, divide the column by its common content.
Reduction modulo two gives \(\beta^i(\bar u)\bar v_i=0\) for all three coordinates, with each first factor nonzero and some second factor nonzero.
Thus this more restrictive search needs zero divisors over \(\mathbb F_2\).
A scalar version of (2) with nonzero \(A,B\in\mathbb Z\Gamma\) has the same obstruction by separately removing the contents of \(A,B\).
A rectangular factorization in (4) requires no supplied kernel column of finite support.
The distinction is relevant because [C755](Yin_C_A0755_v1.md#statement) gives modular matrix factorizations through much smaller widths on groups whose group algebras over fields are domains.

There is a stronger limitation on any approach using congruences one at a time.
For **any** \(\Gamma,\alpha,\beta,u\) as above with \(\epsilon(u)=0\), an equivariant torsion-free overgroup can make (4) hold modulo every integer \(b>1\) with arbitrarily small \(r/s\), with \(s\) allowed to vary.
It leaves the regular spectral laws of the original matrices unchanged.

Indeed let \(E\) be the orbit under \(\langle\alpha,\beta\rangle\) of the nonidentity elements in the support of \(u\).
Use the torsion-free group \(P\) and its infinite order \(z\) in [C1091 (1)](Yin_C_A1091_v1.md#statement).
For each \(g\in E\) amalgamate a fresh copy \(P_g\) with \(\Gamma\) along the infinite cyclic groups by identifying \(z_g\) with \(g\).
The [amalgam normal form as used in C1114](Yin_C_A1114_v1.md#groups-and-word-problems) gives embeddings and torsion-freeness at each finite step, since a cyclically reduced alternating word of length at least two has all positive powers reduced.
Take the union of the finite constructions, using the presentation with just the indicated identifications.
Each of the two automorphisms extends by permuting the copies according to its action on \(E\).
The identifications are respected and the extended maps have the same periods.
Right-coset decomposition preserves all original regular laws.

Write \(u=\sum_{g\ne e}c_g(1-g)\) using its zero augmentation and put \(l=\#\{g:c_g\ne0\}\).
For fixed \(b\), C1091 gives \((1-z)I_N\) through \(M\) columns modulo \(b\) with \(M/N\) as small as desired.
Use the same sizes in every copy.
Each of the six displayed nonzero positions of \(C(u)\), tensored with \(I_N\), is then a sum of at most \(l\) such products with scalar multipliers.
Insert the row and column blocks at the required positions and concatenate the factorizations to obtain \(C(u)^{\oplus N}\), up to permutations, through at most \(6lM\) columns.
The dimensions, labels and coefficients of the factors may depend on \(b\).

For an explicit negative test take \(\Gamma\) free abelian on \(g_w\) for \(w\in\langle a,b\mid a^2=b^3=1\rangle\), letting \(\alpha,\beta\) permute the subscripts by left multiplication by \(a,b\), respectively.
Use \(u=1-g_e\).
In the resulting overgroup all these congruences hold, yet \(C(u)\) has zero regular kernel.
In fact \(u\) is injective with finite logarithm by Fourier transformation on the infinite cyclic subgroup, since \(|1-e^{it}|=2|\sin(t/2)|\) has an integrable logarithm.
To see zero kernel for the whole matrix, work first in the original free abelian group on the six relevant generators.
Fourier transformation gives a matrix of Laurent polynomials whose determinant is nonzero by the preceding calculation.
Its zero set on the torus has Haar measure zero, by induction on the number of variables and Fubini, using one nonzero coefficient in the last variable to exclude the exceptional fibers.
The matrix is therefore injective on the regular Hilbert space.
Right-coset decomposition gives the same conclusion after the amalgamations.
Hence no complex factorization through any \(r<3s\) exists for this example.

### An arithmetic test with no bound on the matrix sizes

Consider a factorization as in (4) modulo a single \(b>1\), allowing any \(s,r\) as there.
Keep the actual group and nonzero integral \(u\).
At the labels in the two factors, represent each scalar coefficient by an integral polynomial in the same list of \(p\ge1\) variables, with a simultaneous evaluation in \(\mathbb Z/b\) giving the prescribed residues.
Allow constants and repeated variables.
One can also keep positions whose coefficients happen to vanish modulo \(b\).

Form the product minus the target with these polynomials and collect equal group labels in each entry, using **integer** polynomials before evaluating.
Let \(D\ge2\) bound their degrees and \(M\ge1\) bound the absolute values of their scalar coefficients.
Set \(n=p+1\) and \(S=\binom{p+D}{D}+1\).
Then the following condition suffices for (4) over \(\mathbb C\Gamma\) at the same \(s,r\), with no new labels.
\[
  \boxed{\quad
   \log b>
   4n(n+1)D^n\big(\log M+\log S+(n+7)D\log((n+1)D)\big).
  \quad}                                                               \tag{6}
\]
The complex values can differ from the residues and some coefficients may disappear.

Take a maximal rationally linearly independent subset of the collected polynomials, with at most \(S-1\) members by the monomial count.
Their common complex zeros are exactly those of all the equations.
Use the selected polynomials themselves so their modular zeros are preserved.
Adjoin a dummy variable and the equation that its square vanishes.
If there is no complex solution, apply [Krick, Pardo and Sombra, Theorem 1](../audits/literature/KPS01/readme.md#integer-certificate), [arXiv v1, p. 2](../literature/pdf/KPS01--arxiv.pdf#page=2).
There are at most \(S\) equations in \(n\) variables of maximum degree between two and \(D\), with logarithmic coefficient height at most \(\log M\).
It supplies a nonzero integer in their integral polynomial ideal with logarithmic height at most the right side of (6), using the enlarged last term there.
The modular solution extended by zero at the dummy variable forces divisibility by \(b\), contradicting (6).
A complex solution thus exists and gives the asserted equality by collecting the same labels.

One can omit all equations on a union of \(a\) specified rows and \(c\) specified columns, even dispensing with the modular identity there, if \(a+c<3s-r\).
In (6) only the remaining polynomials count.
After lifting, restore the discarded rows by their coordinate columns times the corresponding error rows, then restore the discarded columns with zeros on those rows.
This adds at most \(a+c\) to the width, so it still yields a strict deficit.
The additional correction terms may have new labels.

In particular suppose the coefficients of the factors together take at most \(p\) distinct nonzero residue values up to sign.
Use one variable per value and degree bound \(D=2\).
A bound for \(M\) is the larger of one, twice the maximum absolute coefficient of \(u\), and the maximum number of formal product terms contributing to **one** label in **one** entry after collecting.
Here we use one term per label in each factor entry and collect \(u\) first.
For a fixed \(p\), any sequence with \(b\to\infty\) and \(\log M=o(\log b)\) therefore gives the complex factorization on every sufficiently late member.
This includes bounded \(s\), bounded support sizes in the two factors and bounded absolute coefficient sum of \(u\), with no restriction on the magnitudes of the factor residues.
Indeed these data bound the number of coefficient positions and the product multiplicities.
Even when \(M\) grows at most as a fixed power of \(\log b\), one may take
\[
                        p\le(1-\eta)\log_2\log b
\]
for fixed \(0<\eta<1\) and sufficiently large \(b\).
For then \(2^n\le2(\log b)^{1-\eta}\) and all remaining factors in (6) are bounded by a fixed power of \(1+\log\log b\).

For the abelian input above, even after the amalgamations, a modular factorization cannot satisfy (6) at any precision, even with the allowed row and column omissions.
Thus in this example the product counts or the number of different residues up to sign must grow, whatever the sizes of the repetitions and even if their ratio of widths tends to zero.
Here the product counts refer to the displayed linear parametrization by the residues.

### What remains to test

The first unsupported step is an exact characteristic-zero factorization in (4) for a nonzero \(u\) of augmentation zero, or a family meeting the boundedness conditions just proved sufficient.
A concrete test of a proposed construction is to impose on \(UV\) the six nonzero blocks prescribed by the two automorphism orbits and the three zero positions as well, after permuting the copies into blocks.
For rational factors one can clear denominators and test coefficient identities in \(\mathbb Z\Gamma\) with a single common nonzero multiplier of \(C(u)^{\oplus s}\).
Group the products of the labels in each entry by equality in the proposed presentation and check each required coefficient sum, including all cancellations off the prescribed support.
Separately verify torsion-freeness, the two actions on the relations and survival of \(u\).
Reject a presentation immediately if it has an equivariant quotient with injective image of \(u\) and with \(\alpha\beta\alpha=\beta^{-1}\) when \(r=2s\), by the short relation above.
For larger \(r<3s\) the same rejection uses integral nullity on that quotient.
No such presentation with the required factorization has been found here.

This approach uses periodic actions on the original labels without any projection of fractional trace or a passage from growing negative logarithmic losses per coordinate to a single template.
Thus it asks for a different input from [C1222](Yin_C_A1222_v1.md#statement), the [two marker lifts of C1906 v2](Yin_C_A1906_v2.md#uniform-estimate) and the [extreme-height lifts of C1908](Yin_C_A1908_v1.md#individual-lifts-of-collected-terms).
The [cycle restrictions of C1917](Yin_C_A1917_v1.md#positive-singular-values) remain necessary on a smallest sparse failure.
The present tests neither produce such a failure nor establish a positive lower bound.

## Current assessment

[Selected decision](#decision-reviewed-orbit-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:54 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The tail and six-copy assertions, the group-ring implication from the cyclic factorization, the modular criterion and the failure at uncontrolled complexity. |
| argument | [Argument](#argument) | Equations (1)–(6), the commutative model, short relations, cyclic kernels, modular overgroups, the quantitative transfer and its limitations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertibles after clipping the logarithm in a finite tracial algebra. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for matrices invertible in the affiliated algebra, applied to the rational regular closure. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | The lower-tail comparison with a fixed integral group-ring matrix, with summed traces. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | The product lower bound on truncated absolute logarithms in the case of commuting automorphisms. |
| dependency | [C1334](Yin_C_A1334_v1.md#decision-reviewed-balanced-products) | Balanced products on the group itself for the exclusion of scalar commutation in finite supports. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | The identification of kernels on affiliated columns and the trace of the corresponding support. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The conditional torsion-free matrix for failure of complex rank integrality, and the amalgam argument for torsion-freeness. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | The rank perturbation estimate (5) for arbitrary affiliated matrices. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Only the comparison between scalar domains and modular matrix factorizations. |
| dependency | [C1091](Yin_C_A1091_v1.md#decision-reviewed-line-precision) | One torsion-free group with a central difference admitting arbitrarily small width ratios at every modulus. |
| dependency | [KPS01](../audits/literature/KPS01/readme.md#integer-certificate) | The integer certificate bound in the inspected arXiv v1 Theorem 1, applied to an independent subset with a dummy square equation. |

### Decision reviewed-orbit-products

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:01 |
| status | proved |
| reason | I accept the tracial tests, the conditional group-ring conclusion and the modular comparison, including the construction that defeats an uncontrolled passage from congruences. No example meeting (4) in characteristic zero or the sufficient height inequality in (6) is supplied here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The tail and six-copy assertions, the group-ring implication from the cyclic factorization, the modular criterion and the failure at uncontrolled complexity. |
| argument | [Argument](#argument) | Equations (1)–(6), the commutative model, short relations, cyclic kernels, modular overgroups, the quantitative transfer and its limitations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertibles after clipping the logarithm in a finite tracial algebra. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for matrices invertible in the affiliated algebra, applied to the rational regular closure. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | The lower-tail comparison with a fixed integral group-ring matrix, with summed traces. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | The product lower bound on truncated absolute logarithms in the case of commuting automorphisms. |
| dependency | [C1334](Yin_C_A1334_v1.md#decision-reviewed-balanced-products) | Balanced products on the group itself for the exclusion of scalar commutation in finite supports. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | The identification of kernels on affiliated columns and the trace of the corresponding support. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The conditional torsion-free matrix for failure of complex rank integrality, and the amalgam argument for torsion-freeness. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | The rank perturbation estimate (5) for arbitrary affiliated matrices. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Only the comparison between scalar domains and modular matrix factorizations. |
| dependency | [C1091](Yin_C_A1091_v1.md#decision-reviewed-line-precision) | One torsion-free group with a central difference admitting arbitrarily small width ratios at every modulus. |
| dependency | [KPS01](../audits/literature/KPS01/readme.md#integer-certificate) | The integer certificate bound in the inspected arXiv v1 Theorem 1, applied to an independent subset with a dummy square equation. |
| review | [R1887](../audits/reviews/Yin_R_A1887_v1.md#finding) | Independent check of the two periods, the tail and bounded realization, all group and width conditions, the overgroup and the arithmetic certificate. |
