---
author: Yin
---

# The common field of rank loci on direct products and logarithms on free products

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the coefficient issue in [A0004](../tasks/Yin_T_A0004_v2.md#contract).
[C496](Yin_C_A0496_v1.md#statement) finds a field of definition under integral ranks on powers.
[C497](Yin_C_A0497_v1.md#statement) allows arbitrary ranks when one ranges over all groups or all torsion-free groups and can use auxiliary overgroups.
Here one can stay inside the finite direct products of a given collection, with no restriction on ranks.
The same field allows a transfer of determinant class even when different vertices have different exceptional parameters.

## Statement

Take a nonempty collection of discrete groups.
Let \(\mathcal D\) consist of their nonempty finite direct products with repetitions allowed.
Use left convolution, regular rank \(r\), kernel dimension \(\nu\) and group trace summed on matrix diagonals.
For each rectangular pencil \(A-zB\) over \(\mathbb QJ\), \(J\in\mathcal D\), and each real \(c<\sup_z r(A-zB)\), form the finite set
\[
                        Z=\{z:r(A-zB)\le c\}.
\]
Define
\[
 F=\mathbb Q\left(\text{coefficients of all }\prod_{\lambda\in Z}(u-\lambda)\right),
 \qquad k=\bigcup Z .                                                   \tag{1}
\]
Here the union and the coefficient list run over all the tests just specified.
One can equivalently test integral square pencils.

### Rank over the common field

1. \(F\) is real and \(k\) is exactly the algebraic closure of \(F\) in \(\mathbb C\).
   In particular the set of strict rank drops is itself an algebraically closed field, stable under complex conjugation.
   It is countable for a countable list of countable groups.
2. For every subfield \(L\subseteq\mathbb C\), all the rank sublevels of polynomial matrices over \(LJ\) in finitely many commuting variables on these products are Zariski closed over the compositum \(LF\).
   This is the least simultaneous field of definition, already for pencils over \(LJ\).
   The coefficient automorphisms preserving the ranks of all complex group-ring matrices on the products are exactly
   \[
                         \operatorname{Aut}(\mathbb C/F).              \tag{2}
   \]
   In particular this group can be tested using only ranks at individual parameters of rational pencils.
3. For the powers of one torsion-free group \(G\) with integer ranks of all integral matrices on all the powers, (1) gives
   \[
                F=\bigcup_{j\ge1}\big(D_{\mathbb Q}(G^j)\cap\mathbb C\big)
   \]
   using actual division closure in the affiliated algebra.
   No such scalar realization of all of \(F\) is asserted in general.

### Determinant class

Write \(\mathrm{DC}_L(J)\) for finiteness of the integral of the negative part of the logarithm on the positive singular spectrum for every matrix over \(LJ\), also using this convention for \(L=\mathbb Z\).
Then
\[
 \big(\forall J\in\mathcal D\ \mathrm{DC}_{\mathbb Z}(J)\big)
 \quad\Longleftrightarrow\quad
 \big(\forall J\in\mathcal D\ \mathrm{DC}_{k}(J)\big).                   \tag{3}
\]
The equivalence also holds for uniform lower bounds on the logarithmic determinant with zero omitted for each fixed template, with uniformity over the products and all group labels.
A template fixes the shape, all scalar coefficients and the finite list of words in the labels.
The constants can change with the template.

Under the individual hypothesis on the left of (3), the fundamental group of every connected graph of groups with injective edge maps, finite edge groups and vertex groups embeddable in members of \(\mathcal D\) has \(\mathrm{DC}_k\).
All its complex matrix ranks are invariant under \(\operatorname{Aut}(\mathbb C/k)\), even without (3).
In particular this gives integral determinant class on arbitrary free products of these subgroups.
If \(G\) contains a copy of \(G\times G\), individual integral determinant class on \(G\) alone suffices for this conclusion for vertex groups embeddable in \(G\).

This graph conclusion is individual.
No uniform bound on the graphs, determinant sign, algebraicity over \(\mathbb Q\) of all exceptional parameters or unconditional finiteness on torsion-free groups is inferred.

## Argument

### Which scalars can occur

Padding with zero rows or columns and clearing a common denominator give the square integral tests.
By [C488 (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) the sum of the rank deficits at finitely many distinct points is at most the padded size.
The sets in (1) are therefore finite and each pencil has at most countably many strict drops.
This gives the countability assertion.
Conjugation in the group basis preserves the ranks and conjugates the parameter.
Thus \(F\subseteq\mathbb R\) and \(k\) is stable under conjugation.
Every point in \(k\) is algebraic over \(F\).

Use \(R_{\mathbb Q}(J)\) for the actual star-regular closure of \(\mathbb QJ\) in the affiliated algebra.
A polynomial matrix \(M(z)=\sum_\alpha M_\alpha z^\alpha\) over this closure, in any finite number of variables, has the rank of a polynomial matrix over \(\mathbb QJ\) up to an additive constant independent of all variables.
Indeed impose separate [graph systems of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) with common input \(v\) and outputs \(y_\alpha=M_\alpha v\), and adjoin the equation
\[
                              \sum_\alpha z^\alpha y_\alpha=0 .
\]
Projection of the kernel onto \(v\) gives \(\ker M(z)\).
Its own kernel is fixed because \(v=0\) forces all outputs zero and leaves the same ambiguity of the auxiliary coordinates.
Dimension additivity gives the assertion.
In one variable linearize with successive unknowns \(v_i=zv_{i-1}\), again changing rank by a constant, as in [C2476](Yin_C_A2476_v1.md#a-singular-pencil).

Let \(k_0\) be the field generated by the set \(k\).
For a polynomial matrix in one variable over \(k_0J\), write its coefficients using a finite list from \(k\) and clear the common scalar denominator, nonzero at that list.
By [C2476](Yin_C_A2476_v1.md#decision-reviewed-scalar-summand), every strict rank drop of this specialization is a strict rank drop of a polynomial matrix over the rational regular closure on a product in \(\mathcal D\).
The graph argument puts that drop in \(k\).
In particular apply this to a nonzero scalar polynomial over \(k_0\) times the identity.
All roots belong to \(k\), so \(k\) is an algebraically closed field.
It contains \(F\) by (1), proving part 1.
We have also shown maximal rank at every \(z\notin k\) for pencils over \(kJ\).

### An operator covered in dimension by its eigenspaces

We sharpen the scalar construction used above to distinguish the individual points of \(k\).
Let \(T\) be a square matrix over \(R_{\mathbb Q}(J)\).
Use the matrix \(S\) of [C2476 (7)](Yin_C_A2476_v1.md#the-scalar-on-a-quotient) on its specified projection module \(P\), ignoring the zero extension outside that module.
Thus
\[
 X=T\otimes I,\qquad D=X-I\otimes T,\qquad
 P=\pi_{\ker D}-\pi_{\ker D\cap\operatorname{im}D},
 \qquad S=PXP .
\]
This is the action of \(X\) on the quotient of \(\ker D\) by its intersection with \(\operatorname{im}D\).
Both \(P,S\) have entries in \(R_{\mathbb Q}(J^2)\).
Set
\[
 d_{\beta,j}=\nu\big((T-\beta I)^j\big)-\nu\big((T-\beta I)^{j-1}\big),
 \qquad b_{\beta,j}=d_{\beta,j}-d_{\beta,j+1}.
\]
With all kernel dimensions of \(S\) taken on \(P\), we have
\[
 w(\beta):=\dim\ker_P(S-\beta P)=\sum_{j\ge1} b_{\beta,j}^2,\qquad
                 \sum_\beta w(\beta)=\mathrm t(P).                   \tag{4}
\]
In particular every eigenvalue of \(T\) occurs with positive mass and the finite sums of eigenspaces exhaust \(P\) in dimension.
These spaces need not be orthogonal.

Here is the proof, with right affiliated columns and the [dimension and tensor conventions of C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
For each finite list of pairs \((\beta,j)\) with \(b_{\beta,j}>0\), split off the full chain of length \(j\) with multiplicity module of dimension \(b_{\beta,j}\) by [C2476 (6)](Yin_C_A2476_v1.md#making-one-chain-a-direct-summand).
Its construction with \(s=j\) uses only positivity of that difference, and works on the remaining invariant projection module by the same kernel and complement argument.
After removing one such summand the other differences are unchanged.
Indeed on a chain of length \(j\) the successive kernel increments at \(\beta\) are the multiplicity up to \(j\) and then zero, and subtraction of any other scalar is invertible there.
All these splittings commute with \(T\).

Take the tensor square of this finite decomposition.
A pair of chains at different eigenvalues gives an invertible difference.
For two chains at \(\beta\) of lengths \(s,t\), the difference on their array of copies of the tensor multiplicity module is the difference of the two forward shifts.
Its kernel consists of arrays constant on antidiagonals, supported on \(i+j\ge\max(s,t)-1\), with indices starting at zero.
This follows by equating the two shifted entries and imposing zero at missing indices.
The scalar rows killing the difference have the reversed support condition \(i+j\le\min(s,t)-1\), again constant on antidiagonals.
Their joint kernel is the image of the difference by finite scalar linear algebra on the array indices.
Thus the kernel has \(\min(s,t)\) copies, and its image in the quotient by the range is zero unless \(s=t\).
In that case one copy survives by the pairing on \(i+j=s-1\), which multiplies by \(s\).
The first shift acts by zero there, so \(X\) induces \(\beta\) on this copy.

The full kernel dimension of \(D\) is, by [C453 (1)](Yin_C_A0453_v1.md#statement),
\[
 \sum_{\beta,j}d_{\beta,j}^2
       =\sum_{\beta,s,t}\min(s,t)\,b_{\beta,s} b_{\beta,t}.
\]
Here \(d_{\beta,j}\downarrow0\) and the equality follows by summing the products of the two tails from index \(j\).
There are at most countably many eigenvalues by the direct sum of distinct eigenspaces on any finite list.
Consequently the remaining blocks contribute arbitrarily little kernel dimension as the finite lists increase.
Since the direct sums are invariant for both \(D\) and \(X\), their kernel quotients also split and the remaining quotient has at most that remaining kernel dimension.
This proves (4).

### Reading a tuple with one parameter

Fix \(\sigma\in\operatorname{Aut}(\mathbb C/F)\).
By (1) it permutes each finite sublevel of each rational pencil, hence preserves rank at every parameter of that pencil.
By the graph and linearization arguments it preserves rank under changing \(z\) to \(\sigma z\) for any one-variable polynomial matrix over any of the rational regular closures on the products.

Take an \(m\)-tuple \(x\in k^m\) with \(m\ge1\) and a polynomial matrix \(M\) over \(\mathbb QH\), \(H\in\mathcal D\), with \(n\) inputs.
For each \(x_i\) take a witnessing pencil.
By the [singular pencil step of C2476](Yin_C_A2476_v1.md#a-singular-pencil) there is a rational \(a_i\ne x_i\) and a matrix \(T_i\) over the rational regular closure of the witnessing group with eigenvalue
\[
                              y_i=(x_i-a_i)^{-1}.
\]
Apply (4) to get \(P_i,S_i,w_i\).
In particular \(w_i(y_i)>0\).
Changing \(y_i\) to \(\sigma y_i\) preserves this weight by the one-variable test on \(S_i-zP_i\) restricted to \(P_i\), with the restriction imposed by adjoining \(1-P_i\) as extra equations.

Form the product of the auxiliary squares with \(H\) and use separate coordinates.
On the tensor projection \(P=\bigotimes_i P_i\) let \(S_i\) now denote the corresponding commuting operators, acting as the identity of the other corners on the remaining factors.
Write \(w(u)=\prod_i w_i(u_i)\) and \(\Lambda=\prod_i\{b:w_i(b)>0\}\).
The tensor products of the eigenspaces for a finite set of tuples \(u\in\Lambda\) form a direct sum, with respective dimensions \(w(u)\).
Indeed finite eigenspace sums split as projection modules in each factor, and their splittings tensor.
By (4) these tuple spaces exhaust \(P\) in dimension.

Take \(l_i\) at least the degree of \(M\) in its \(i\)-th variable and form the polynomial
\[
         N(u)=\left(\prod_i u_i^{l_i}\right)
                 M(a_1+1/u_1,\ldots,a_m+1/u_m)
\]
by expanding and cancelling the powers, also defining it at zero coordinates.
For rational \(q\) put \(h_q(u)=\sum_{i=1}^m q^{i-1}u_i\).
Let \(d_q(z)\) be the dimension of solutions \(v\) of
\[
 (1-P)v=0,\qquad (h_q(S)-zP)v=0,\qquad N(S)v=0,                          \tag{5}
\]
using \(n\) copies for the first two equations and the corner identity \(P\) in all constant terms.
This is a nullity tested by one variable over the rational regular closure.
On each tuple space with \(h_q(u)=z\), the last test has nullity \(w(u)\nu_H(N(u))\) by the separate \(H\) coordinate.
At other tuples the middle test kills the input.
Outputs from distinct tuple spaces stay in the corresponding direct sum, and restricting to any finite list costs at most \(n\) times the omitted dimension in nullity.
It follows that
\[
                  d_q(z)=\sum_{\substack{u\in\Lambda\\h_q(u)=z}}
                                      w(u)\nu_H(N(u)).                \tag{6}
\]
For \(u\ne y\) there are at most \(m-1\) rational \(q\) with \(h_q(u)=h_q(y)\).
As \(N(y)\) is a nonzero scalar multiple of \(M(x)\), this gives
\[
 0\le \sum_{q\in\mathbb Q}
       \big(d_q(h_q(y))-w(y)\nu_H(M(x))\big)
           \le (m-1)n\,\mathrm t(P),                                 \tag{7}
\]
where each summand is nonnegative.
The same reasoning applies to \(\sigma y,\sigma x\) using exactly the same \(P_i,S_i,N\).
For each \(q\) the nullities in (5) at \(h_q(y)\) and \(h_q(\sigma y)\) agree by the one-variable test.
Taking limits along distinct rationals in (7) and cancelling \(w(y)=w(\sigma y)>0\) proves
\[
                         r_H(M(x))=r_H(M(\sigma x)).                  \tag{8}
\]

### Descent from arbitrary complex tuples

We now use the multivariable induction of [C489](Yin_C_A0489_v1.md#argument) in the form for an arbitrary conjugation-stable algebraically closed \(k\) given in [C497 at (8)](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition).
Here are the hypotheses for this application.
For every \(H\in\mathcal D\) all powers \(H^{2^j}\) belong to \(\mathcal D\).
On each such power every pencil over \(k\) with group coefficients has maximal rank at every parameter outside \(k\), by the first step of the proof.
This also holds on each such power times \(\mathbb Z^b\) for any finite \(b\), by the [circle step of C489](Yin_C_A0489_v1.md#the-circle-variable).
Indeed at fixed last parameter the fiber ranks in the \(b\) Laurent variables have supremum equal both to the torus average and to the supremum over \((k^\times)^b\).
For the average, the proper rank sublevels at rational thresholds are Haar null by [C128](Yin_C_A0128_v1.md#statement) and the finite root test in each variable.
For the supremum use Zariski density.
The latter specializations have the one-variable property, proving it on the product with the free abelian group.
These are all the group extensions needed for that induction.
For the real base in C497 one may use \(k\cap\mathbb R\), since \(k=(k\cap\mathbb R)(i)\).
This supplies the countability alternative used there even if \(F\) is uncountable.

Consequently, for the zero set \(V_x^k\) of all \(k\)-polynomials vanishing at any complex tuple \(x\), and every polynomial matrix \(M\) over \(kH\),
\[
                       r_H(M(x))=\sup_{u\in V_x^k\cap k^m}r_H(M(u)).
                                                                          \tag{9}
\]
For \(M\) over \(\mathbb QH\), equations (8) and (9) give invariance on arbitrary tuples because \(\sigma\) permutes \(k\) and takes \(V_x^k\) to \(V_{\sigma x}^k\).
Treating the coefficients as parameters proves the forward rank assertion of (2).
Conversely an automorphism preserving all these ranks must permute every finite \(Z\) in (1), so it fixes \(F\).

The rank sublevels are complex Zariski closed by C128.
For rational coefficients their invariance puts them over \(F\) by [the reduced row echelon argument of C497](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition).
In each degree the unique reduced basis of vanishing polynomials is fixed by all automorphisms over \(F\), whose common fixed field is \(F\).
Allowing coefficients from \(L\) by specializing extra variables puts the corresponding sublevels over \(LF\).
Any simultaneous field of definition must contain \(L\) by the singleton tests \(z-c\) for \(c\in L\), and must contain \(F\) by the finite sets in (1).
Indeed the automorphisms over that field permute the points of each of those sets and thus fix every coefficient of its monic polynomial.
This proves minimality.
In the torsion-free integer rank case the other description of the same least field is [C496 (3)](Yin_C_A0496_v1.md#statement).

### From products to graphs

For a fixed matrix or template over \(k\), its finitely many coefficients belong to (1), each with a witnessing pencil.
The product of the squares of the finitely many witnessing groups with any \(H\in\mathcal D\) again belongs to \(\mathcal D\).
Apply [C2476 (5) and the fixed-template comparison](Yin_C_A2476_v1.md#determinant-class-and-fixed-templates) with rational ground field.
Clearing a fixed nonzero rational denominator changes the logarithm by the rank times a fixed real constant, uniformly bounded at fixed shape.
This proves the forward implication of (3) and its uniform form.
Restriction of coefficients gives the converses.

Both invariance under the automorphisms in (2) and the right side of (3) pass to subgroups by the right coset decomposition of convolution, which preserves the spectral trace.
Here we use the invariance in (2) only for automorphisms fixing \(k\).
The [finite edge theorem C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) applies with this common algebraically closed conjugation-stable field.
It gives exactly the graph assertions, including free products by taking trivial edges on a tree.
If \(G^2\) embeds in \(G\), all finite powers embed by induction, so the one group supplies the integral hypothesis on all its powers.

## Current assessment

[Selected decision](#decision-reviewed-product-field)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:07 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact common field detected by rational pencils on finite products and transfer of determinant class to coefficients and graphs. |
| argument | [Argument](#argument) | Atomic kernel quotient, coding a tuple with one parameter, descent and application to logarithms. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Finite strict sublevels of a pencil. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph systems over the group ring for coefficients in the regular closure. |
| dependency | [C2476](Yin_C_A2476_v1.md#decision-reviewed-scalar-summand) | Complemented chains, tensor quotient, pencil conversion, transport of rank drops and uniform logarithmic comparison. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Tensor module operations and the full dimension formula for the kernel of the difference. |
| dependency | [C128](Yin_C_A0128_v1.md#statement) | Complex Zariski closedness of rank sublevels. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Circle step and induction from the one-variable property on powers. |
| dependency | [C497](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | Adaptation of the induction to the field here and fixed-field descent by reduced bases. |
| dependency | [C496](Yin_C_A0496_v1.md#statement) | Least field on powers of a torsion-free group under integer ranks. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Rank invariance and determinant class for graphs with finite edge groups. |

### Decision reviewed-product-field

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:10 |
| status | proved |
| reason | R2450 verifies the atomic quotient, simultaneous one-parameter test, field descent and logarithmic consequences with the stated dependency interfaces. Subgroups inherit invariance under the same automorphisms as used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact common field detected by rational pencils on finite products and transfer of determinant class to coefficients and graphs. |
| argument | [Argument](#argument) | Atomic kernel quotient, coding a tuple with one parameter, descent and application to logarithms. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Finite strict sublevels of a pencil. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph systems over the group ring for coefficients in the regular closure. |
| dependency | [C2476](Yin_C_A2476_v1.md#decision-reviewed-scalar-summand) | Complemented chains, tensor quotient, pencil conversion, transport of rank drops and uniform logarithmic comparison. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Tensor module operations and the full dimension formula for the kernel of the difference. |
| dependency | [C128](Yin_C_A0128_v1.md#statement) | Complex Zariski closedness of rank sublevels. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Circle step and induction from the one-variable property on powers. |
| dependency | [C497](Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | Adaptation of the induction to the field here and fixed-field descent by reduced bases. |
| dependency | [C496](Yin_C_A0496_v1.md#statement) | Least field on powers of a torsion-free group under integer ranks. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Rank invariance and determinant class for graphs with finite edge groups. |
| review | [R2450](../audits/reviews/Yin_R_A2450_v1.md#finding) | Independent inspection of the full statement and proof, including the use of each declared input. |
