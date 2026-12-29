---
author: Yin
---
# Sharp costs for diagonal support growth under regular linear realization

I investigate [E0001, alternative 2(b)](../tasks/Yin_T_E0001_v1.md#completion-criteria) on [S5](../strategies/Yin_S_E0005.md#route).
A conditional expectation can turn one direction into many after taking support.
How many scalar multiplications outside the diagonal are indispensable in a linear system realizing that growth?

This is a mixed deduction from the project inputs below and the ordinary domain theorem in [KLM88 U001](../audits/literature/KLM88/Yin_U001.md#klm88-u001).

## Statement

### Operations and admissible evaluations

Use the complex tracial Kac data of [the contract](../tasks/Yin_T_E0001_v1.md#original-question), including the finite algebraic coproduct, its normal trace-preserving extension and both Haar identities.
Put \(M_r=M^{\bar\otimes r}\), \(A_r=\mathcal A^{\otimes_{\rm alg}r}\), \(U_r=L^0(M_r)\), \(R_r=R_{A_r}\), and \(N=\Delta_r M\subset M_r\), where \(\Delta_1=\mathrm{id}\) and \(\Delta_r\) has \(r\) outputs.
Write \(R_N=\Delta_r R_{\mathcal A}\).
Use summed matrix trace \(\mathrm t\) over the product state, including in dimension and in squared \(L^2\) norms.
Write \(E_N\) for the trace expectation, also entrywise, and \(s\) for positive support.
The scalar connectivity hypothesis is
\[
  \mathrm t\,s(E_{\Delta_2 M}(p\otimes q))\ \ge\ \min(1,\tau p+\tau q)
       \quad(p,q\ne0\text{ projections in }M).                         \tag{1}
\]
The two nonzero inputs are essential, as in [C935 (3)](Yin_C_A0935_v1.md#a-torsion-free-group).
If zero inputs were included, \(0,1\) would contradict the hypothesis in every example.

**Definition of the lifts.**
Use the following class \(\mathfrak W\) of lifts.
Objects are finite lists of rectangular matrices at specified tensor powers, with affiliated entries and distinguished regular entries.
A word acts on its domain by the following operations.

* Insert ordered coordinates, permute tensor factors, split a factor by any \(\Delta_j\), and use disjoint tensor products, matrix assembly, linear combinations, composition of matrices and adjoints.
  Allow algebraic constants, reuse of variables, direct sums and arbitrary finite matrix Moore–Penrose inverses, written \(F^\dagger\).
* Take trace conditional expectations, including onto subdiagrams and back along trace-preserving identifications, on their natural \(L^1\) inputs.
  In particular all bounded applications are allowed.
  Outputs may be used again, including inside inverses.

Compose on the actual successive domains, keeping the whole joint output until a specified operation is applied.
This gives partial maps on the affiliated objects, functorial by substitution of words, with the identity word and all finite composites.
The regular lifts are the restrictions at regular input and regular final output, with no regularity restriction at intermediate expectations.
Equivalently one can keep all the arrows and charge infinite realization cost at a nonregular observation.
This distinction is necessary even for a bounded two-variable inverse on the circle, as proved below.
It also allows arbitrary further composition after an expectation has left the regular ring.
There is no total regular calculus with unrestricted bounded expectations as internal regular arrows.

### Algebraic realization and observable supports

**Definition of relative realization cost.**
For \(T\in M_{b,a}(U_r)\) use the right module graph
\(\Gamma_T=\{(x,Tx):x\in U_r^a\}\).
Use the same letter for a finitely generated submodule and its range projection when taking traces or expectations.
Define \(c(T)\) by the minimum \(k\) in the following problem.
Present **the whole graph** by projecting the solution set of a finite homogeneous linear system onto the indicated \(a+b\) coordinates.
Take any number of hidden variables, equations over \(R_N\), and \(k\) scalar equations
\[
                    y_j=(b_{j1}\otimes\cdots\otimes b_{jr})x_j,
             \qquad b_{ji}\in\mathcal A.                             \tag{2}
\]
The \(x_j,y_j\) are coordinates, allowed to be tied to other variables by any of the equations.
Use \(\infty\) for no presentation.
This measures the number of scalar multiplication channels with simple tensor coefficients in a linear pencil relative to the diagonal.
There is no cost for any diagonal regular matrix, including inversion there.
There is no restriction on feedback, singular systems, polynomial degrees or replacement of a word by another presentation of the same operator.
In particular the price of an expectation is determined by the resulting graph when it is observed.
Cost is finite exactly on the regular matrices, hence also on the division closure.

**Definition of observations and support tests.**
An observation \(P\) of \(T\) uses arbitrary free equations over \(R_N\), one constraint \((x,y)\in\Gamma_T\) and projection of the **entire** solution set onto \(n\) visible coordinates.
It includes the graph, image and kernel.
For a kernel the requirement is \(TP=0,\ I-ZT=P\), with \(P\) an orthogonal projection and \(Z\) affiliated.
One can always take \(Z=T^\dagger\) for the full kernel.
The observation does not include choosing an arbitrary subprojection after solving the equations.

Put
\[
 d(P)=\mathrm t\,s(E_N P),\quad g(P)=d(P)-\mathrm t P,\qquad
 d_{\rm alg}(P)=\sup_{PC=C,\ C\in M_{n,l}(R_r),\ l<\infty}
                    d(s(CC^*)).
\]
Thus \(d_{\rm alg}\) measures the diagonal directions witnessed by finite regular columns actually in the observed subspace.
Allow the zero matrix.
For a projection \(Y\) put \(Y_0=(\mathrm{id}\otimes\tau^{\otimes r})Y\), regarded as a constant matrix, and let \(Y_{\rm top}\) be the component centered in **every** factor.
Equivalently remove constants and the closed span of centered terms supported on proper subsets of the coordinates.
Define
\[
 h(Y)=\frac{(\mathrm t Y)^2}{\|Y_0\|_2^2+\|Y_{\rm top}\|_2^2},
 \qquad
 k(Y)=\min(1,\textstyle\sum_i\tau p_i)
          \quad\text{if }Y=\bigotimes_i p_i\ne0\text{ is scalar}.
\]
Here the \(p_i\) are projections, \(h(0)=0\), and \(k=0\) in all other cases.
Use any fixed packing \(\mathcal F\) of \(P\), consisting of finitely many matrix projections and rectangular isometries \(v_j\) over \(N\) with mutually orthogonal final projections and \(v_jY_jv_j^*\le P\).
In particular \(Y=P,\ v=I\) is allowed.
Write
\[
 e(Y)=\frac{(\mathrm tY)^2}{\|E_NY\|_2^2},\qquad
 L_{\mathcal F}=\sum_j\max(h(Y_j),k(Y_j)),\qquad
 B_{\mathcal F}=\sum_j\max(e(Y_j),k(Y_j)),
\]
using \(e(0)=0\).
The intermediate effective rank records concentration within the support.

### The competition inequality

For every \(r\ge2\), every regular endpoint \(T\) of any such lift, every observation \(P\) and every packing, one has
\[
 \boxed{\quad L_{\mathcal F}\le B_{\mathcal F}\le d(P)\ =\ d_{\rm alg}(P)\
               \le\ \mathrm t P+\mathrm{Gain}(T)\
               \le\ \mathrm t P+\mathrm{Cost}(T)<\infty .\quad}        \tag{3}
\]
Here \(\mathrm{Cost}(T)=c(T)\) and
\[
 \mathrm{Gain}(T)=g(\Gamma_T)=\max_{P\ {\rm observed}}g(P).
\]
In particular the excess for the full kernel is bounded by the same budget.
Each unit of cost can add at most one unit of summed support trace, even with arbitrary hidden dimensions.
For scalar \(Y=\bigotimes_i p_i\ne0\) the guaranteed excess is at least
\(\min(1,\sum_i\tau p_i)-\prod_i\tau p_i\).
This gives exactly the normalization of (1) at \(r=2\).
The lower tests \(L_{\mathcal F}\le B_{\mathcal F}\le d(P)\) hold for arbitrary projections, even outside the regular ring.

The factor one in the cost bound is optimal at **every** arity, also for bounded nonpolynomial inverses.
The ratio can be one with both quantities \(2^r\) even if direct polynomial terms are allowed in a denominator comparison.
It can tend to zero at scalar size with exact cost \(\lfloor(r-1)/2\rfloor\) and gain one for \(r\ge3\).
There are pairs with identical joint tracial laws, identical proper marginal maps on their entire marked algebras and identical graph diagonals whose cost and gain are zero on one side and arbitrarily large on the other.
These pairs exist on groups without nontrivial homomorphisms into the class of [C1359 v2](Yin_C_A1359_v2.md#target-groups).
All sharp models have both Haar identities, (1), algebraically finite coproducts and full relative-inverse kernels.
Cocommutativity is unnecessary in (3) and does not remove the obstruction.

[The six failures](#strict-failures-of-the-support-interval) and the [applications to fractional ranks](#fractional-ranks-and-vanishing-products) and [diagonal intertwining](#diagonal-intertwining-at-two-consecutive-arities) below are part of the assertion.
In particular the best universal constant in the consecutive-arity rounding estimate (10) is two.
No comparison here uses a logarithmic integral.

## Argument

### Regularity and exact linear elimination

In the affiliated ring every rectangular matrix \(F\) has image \(FF^\dagger U_r^b\) and kernel \((I-F^\dagger F)U_r^a\).
Indeed the inverse on the supports is obtained from the polar decomposition by inverting the positive part on its support and putting zero on its kernel.
These identities take place in the affiliated ring, including for unbounded inverses.
The partial isometry identifies the two support traces, giving rank-nullity, also on a projected domain by multiplying on the right by its projection.
Images, kernels and coordinate projections of such modules are therefore exact.
An inclusion of projected modules is the corresponding projection inequality.
We use the same facts over \(L^0(N)\).
A matrix over the latter ring gives the same projection formulas in the ambient ring.
In fact trace-preserving normal embeddings transport polar decompositions and spectral inverses on supports, and extend to affiliated operators by spectral truncation.
Truncations converge in measure, and trace preservation keeps the same exceptional traces.
Sums and products in measure give the ring extension.

For clarity, scalar regular closure suffices for all the matrix operations here.
For a matrix with entries in a \(*\)-regular subring, orthogonalize its columns in order.
At each step put \(v=(I-\sum p_i)f_j\), \(v^\dagger=(v^*v)^\dagger v^*\) and \(p_j=vv^\dagger\), retaining a zero column as zero.
The column \(v=F c_j\) has coefficients in the ring, recursively subtracting the earlier \(c_i v_i^\dagger f_j\) from the \(j\)-th basis column.
Thus \(B=\sum c_j v_j^\dagger\) satisfies \(F B=\sum p_j\), the projection onto the image.
Projecting \(B\) on the left onto the image of \(F^*\), obtained by the same procedure, gives \(F^\dagger\) by uniqueness of the solution on the row support.
In particular the embeddings used in the web preserve the regular closures since they transport relative inverses and take algebraic inputs to algebraic inputs.
No such assertion is being used for expectations.

Given a system with matrix \(F\) and observation matrix \(J\), the observed projection is the image projection of \(J(I-F^\dagger F)\).
Hence finite (2) gives a regular graph.
From a graph projection \(Q\), with \(J_1,J_2\) the two coordinate maps, recover
\(T=J_2 Q(J_1 Q)^\dagger\) because \(J_1 Q\) is onto and the output is unique.
Conversely all matrices over \(A_r\) have finite presentations by expanding coefficients into simple tensors.
Graphs compose by introducing the common variables and addition uses free linear equations.
Adjoints can be carried through the original regular expression, reversing products and commuting with the relative inverse.
To realize \(F^\dagger b=z\), impose
\[
                  z=F^*u,\qquad F^*(Fz-b)=0
\]
with \(u\) hidden.
These equations say precisely that \(z\) lies on the row support and \(Fz\) is the projection of \(b\) onto the image.
Induction over the operations generating the regular closure proves finiteness.
In the kernel test \(TP=0\) puts the range in the kernel and \(I-ZT=P\) fixes every kernel vector.
These are exactly the two inclusions needed.

### Expectation can leave the regular ring

For \(G=\mathbb Z\), write \(x,y\) for the coordinates on the two-torus, \(z=xy,\ w=x\).
The diagonal algebra observes \(z\), with \(w\) an independent Haar coordinate.
The regular ring of the algebraic torus is the rational function field in its coordinates.
Indeed a nonzero Laurent polynomial vanishes on a null set by induction using one-variable roots and Fubini, and the field is closed under the involution and relative inverses.
Take the graph of multiplication by \(1+z+w\).
Its projection has first diagonal entry \(1/(1+|1+z+w|^2)\).
For \(c=1+z,\ A=2+|c|^2\), averaging over \(w\) gives
\[
 \int \frac{dw}{A+2\operatorname{Re}(\bar c w)}
     =(A^2-4|c|^2)^{-1/2}
     =\big(4+(2+z+z^{-1})^2\big)^{-1/2}.
\]
Here \(dw\) is probability Haar measure.
After rotation write \(A+2|c|\cos t=b|1+\lambda e^{it}|^2\) with \(b=(A+\sqrt{A^2-4|c|^2})/2\), \(\lambda=|c|/b<1\), and sum the two geometric series.
Each equation \(2+z+z^{-1}=\pm2i\) has simple roots in \(\mathbb C^\times\), so the answer is not rational, even after adjoining the independent \(w\).
Squaring this very answer returns to the regular ring.
Thus both the obstruction to total regular closure and the possibility of return occur in the specified operations.

### Diagonal dimension and the cost of a denominator

For any projection \(P\), write \(P^+=s(E_N P)\).
It is the least projection over \(N\) containing \(P\).
Indeed for a projection \(D\) over \(N\),
\(\mathrm t((I-D)P(I-D))=\mathrm t((I-D)E_N(P)(I-D))\), and the common value vanishes exactly for containment.
The same reasoning allows a positive operator to be replaced by its support before computing the final support.

In a presentation delete the \(k\) equations (2).
The enlarged observed space \(B\) has a projection over \(R_N\) by the elimination formula.
The dimension increase after observation is at most \(k\).
More explicitly, let \(V\) be the free solution module, \(W\) the matrix of the deleted equations and \(J\) the observation.
For \(V'=V\cap\ker W\) the increase is
\[
 \dim JV-\dim JV'
       =\operatorname{rk}(W|_V)-\operatorname{rk}(W|_{V\cap\ker J})
       \le k.                                                        \tag{4}
\]
This follows by subtracting the two rank-nullity formulas for \(J\).
For a graph, \(\Gamma_T^+\subset B\), so \(g(\Gamma_T)\le c(T)\) even after minimizing over all presentations.

For a general observation replace its one graph constraint by \(\Gamma_T^+\).
All the enlarged equations are now over \(L^0(N)\).
The extra directions before observation map into \(\Gamma_T^+/\Gamma_T\) by taking the pair \((x,y)\) modulo the graph.
The kernel of this map is exactly the original solution space.
Equivalently apply \(I-\Gamma_T\) to the pair in the enlarged system and use (4) with image contained in \(\Gamma_T^+-\Gamma_T\).
Hence \(g(P)\le g(\Gamma_T)\), and equality is available by observing the graph.
For regular \(T\) the observed \(P\) has regular entries, so \(C=P\) realizes the supremum defining \(d_{\rm alg}\).
Every competing image is contained in \(P\).
This gives the equality and the entire upper side of (3).

There is also a lower bound specifically for the part of a realization requiring inverses.
Let \(\Sigma\) be the ring generated by \(R_N\) and \(A_r\) using only sums and products.
Set
\[
    b(T)=\inf_{D\in M_{b,a}(\Sigma)}\operatorname{rk}(T-D).
                                                                        \tag{5}
\]
Here the index \(b\) in the matrix size denotes the output dimension.
In the enlarged graph space \(B\) of (4), input projection is onto.
Selecting the section by the relative inverse of the input projection restricted to \(B\) gives a matrix \(D\) over \(R_N\) whose graph lies in \(B\).
Then \((0,(T-D)x)\in B\) and the vertical part of \(B\) has dimension \(\dim B-a\le k\).
This proves \(b(T)\le c(T)\).
Moreover in **any** realization \(T=D+C F^\dagger V\) with \(D\) over \(\Sigma\), at least \(b(T)\) internal scalar dimensions are required on each side of the inverse, by rank of the product.
The conclusion also holds for a sum with total internal dimensions counted.
This last comparison grants all direct polynomial terms for free.
It measures state dimensions, not the number of occurrences of an inverse sign.

### Two-sided balance and the Kneser lower bound

Coassociativity and the two Haar identities give
\[
       (\mathrm{id}^{\otimes(i-1)}\otimes\tau\otimes
              \mathrm{id}^{\otimes(r-i)})\Delta_r(x)
           =\tau(x)1^{\otimes(r-1)}
                        \quad(1\le i\le r).
\]
Indeed split a factor so that \(i\) belongs to its two outputs.
Haar averaging on one output inserts a unit and a trace on the previous factor, giving induction starting at two.
Thus the centered proper-coordinate subspaces are orthogonal to \(N\).
By orthogonal projection in \(L^2\),
\[
 \|E_N Y\|_2^2\le\|Y_0\|_2^2+\|Y_{\rm top}\|_2^2,\qquad
       (\mathrm t Y)^2\le d(Y)\|E_N Y\|_2^2 .
\]
This proves \(h(Y)\le e(Y)\le d(Y)\) without a tensor approximation in operator norm.

For the other test first condition the initial \(r-1\) factors onto \(\Delta_{r-1}M\).
The full diagonal lies in \(\Delta_{r-1}M\bar\otimes M\), so the tower of trace expectations is exact.
The resulting first positive factor can be replaced by its support before the final support calculation, by the least-projection property above.
Identify this intermediate pair with \(M\bar\otimes M\).
The last step is precisely (1) on the support already obtained and the last projection.
All inputs are nonzero by faithfulness.
Induction yields \(k(Y)\le d(Y)\), with the same argument for any consecutive grouping.
In particular requiring all the scalar higher tests is equivalent to requiring (1).
The test with \(p,1-p\) gives full support whenever \(0<\tau p<1\).
Together with Haar balance this gives the lower bound for each \(Y_j\).
Bimodularity gives \(s(E_N(v_jY_jv_j^*))=v_j s(E_N Y_j)v_j^*\).
These ranges lie inside \(P^+\) and are mutually orthogonal, so their traces add.
This proves (3).

The arguments use neither a flip of the coproduct nor a class of quotients.
For a group the expectation keeps exactly the diagonal Fourier terms, identifying the two-factor test with [C935 (1) and (3)](Yin_C_A0935_v1.md#statement).
In particular every torsion-free group has (1).
For the opposite-center construction in [C2166 v2, part 2](Yin_C_A2166_v2.md#statement), one may use the torsion-free fiber-square **group** and this same result.
For a paired twisted inclusion the dimension proof uses the actual trace-preserving inclusion, with the two multipliers canceling on the diagonal.
A single twisted factor does not in general have a self-coproduct \(u_g\mapsto u_g\otimes u_g\), since that would square its multiplier.
More generally, on typed legs with possibly different source and target algebras the same argument applies when the inclusions compose, preserve the displayed algebraic rings and traces and satisfy the two partial trace identities and (1) at each binary split.
No twisted binary support inequality is inferred just from cancellation of phases.

### Sharp models and information lost by proper marginals

Fix \(0<\alpha<1\) and set \(f(w)=(w-\alpha)(1-\alpha w)^{-1}\).
For a group element \(w\) this is a unitary, with
\[
  f(w)=-\alpha+(1-\alpha^2)\sum_{j\ge1}\alpha^{j-1}w^j.
\]
Let \(G\) be torsion-free and let \(w_1,\ldots,w_m\in G^r\) be such that no nonzero power of any \(w_j\) is diagonal.
For \(T=\operatorname{diag}(f(w_j))\) use the row matrix \(F=[-T\ I_m]\).
Then
\[
 P=\Gamma_T=I-F^\dagger F
       =\tfrac12\begin{pmatrix}I&T^*\\T&I\end{pmatrix},\qquad
 E_N(T)=-\alpha I,\qquad
 \mathrm tP=m,\qquad d(P)=2m .
\]
In each coordinate the **one** equation
\(y+\alpha x=w_j(x+\alpha y)\) has form (2) with free linear connections.
Thus
\[
                     \mathrm{Cost}(T)=\mathrm{Gain}(T)=m .             \tag{6}
\]
The same conclusion holds for the full-kernel excess of \(F\) against \(c(F)\).
Indeed the graph of \(F\) is obtained from the graph of \(T\) by free equations and conversely.
An aligned list with all \(w_j\in\Delta_r G\) instead has cost and gain zero.

Here are two ways to arrange the \(w_j\).

1. Take \(H=P_0\) of [C1359 v2](Yin_C_A1359_v2.md#one-presentation-and-its-quotients) and \(G=H\times H\).
   This group is torsion-free and has no nontrivial homomorphism to a member of \(\mathcal X\), since both factors have that property.
   The group \(H\) is nontrivial by the quotient embedding property, hence infinite and nonabelian.
   Use any finite nonidentity list \(h_j\in H\), including generating lists extended to any sufficiently large size.
   Compare the two embeddings of \(H\) into \(G^r\) that place \(h\) as \((h,1)\) everywhere or replace just the second placement by \((1,h)\).
   These are iterated comultiplication and coordinate insertion on \(2r\) legs regrouped into pairs.
   Equivalently mark both copies in \(G\) and make the stated placements for the group words.
   The first image is diagonal and the second meets the diagonal only at the identity.
   For **both** embeddings, tracing out any one coordinate kills every nonidentity word because the map to that coordinate is injective.
   By \(L^2\) density, all proper marginal maps on the embedded von Neumann algebra are therefore the very same scalar trace maps.
   This includes each entry of every bounded expression in the marked tuple, the graph projections and \(F^\dagger=F^*/2\).
   The embeddings also preserve the entire joint tracial law.
   Even the individual graph diagonal entries agree exactly, all equal to \(1/2\).
   Formula (6) nevertheless separates the two by \(m\).

2. To grow the number of distinct denominators with fixed starting matrices, take \(G=\mathbb Z^2\) with coordinates \(x,y\).
   Write \(x_i,y_i\) for their placements.
   Form the tensor product of the one-entry matrix \(x_1\), the four-entry diagonal with entries \(y_2^j\), \(1\le j\le4\), and the two-entry diagonals with entries \(y_i,y_i^2\) for \(3\le i\le r\).
   Apply \(f\) to this unitary.
   The \(m=2^r\) monomials \(w_s=x_1\prod_{i=2}^r y_i^{s_i}\) have the required power property.
   In this case even \(b(T)=m\) in (5).
   In fact every entry of \(D\) in (5) is a Laurent polynomial with denominators only in the two products \(\prod x_i,\prod y_i\).
   Multiply \(T-D\) on the left by the diagonal of \(1-\alpha w_s\).
   Set \(x_1=\alpha^{-1}\) and \(y_i=1\) for \(i\ge2\).
   The two products still vary freely through \(x_2,y_1\), so the specialization is valid as a rational identity off the finitely many denominator zero sets.
   The result is \((\alpha^{-1}-\alpha)I_m\).
   Thus the determinant before specialization is nonzero as a rational function and the regular rank of \(T-D\) is \(m\).
   This test uses complex points only for an algebraic identity.
   All the original inverses are bounded on the unit torus.

These are simultaneous models of the four structural requirements in the contract.
The group trace is faithful and two-sided Haar by its value on the group basis, each algebraic term has a single tensor as coproduct, (1) follows from torsion-freeness, and the same displayed \(F^\dagger\) certifies maximality.
The second example has full inverse-state cost even allowing arbitrary direct terms in \(\Sigma\).
The first shows why scalar spectral information, arbitrary proper marginal equations on the marked data, a prescribed corner diagonal and separate resolvents cannot compute the joint gain.
No auxiliary free unitary or subordination is used.

### Diverging cost at scalar size

For \(r\ge3\) set \(m=\lfloor(r-1)/2\rfloor\) and use \(G=\mathbb Z\).
Name the coordinates \(x_1,\ldots,x_m,y_1,\ldots,y_m,z\) and one additional coordinate if necessary.
Write \(q\) for the product of **all** coordinates and take
\[
             T=\left(1-\frac{\alpha}{m}\sum_{i=1}^m x_i y_i\right)^{-1}.
\]
This is a bounded regular inverse.
The conditional distribution given \(q\) leaves the \(x_i,y_i\) independent Haar because of \(z\).
The graph projection averages to an invertible constant two-by-two matrix.
Indeed a vector orthogonal to the graph line almost everywhere would give a constant linear relation between \(1,T\).
Thus the gain is one.
Solving \(u=v+(\alpha/m)\sum_i x_i y_i u\) for \(u=Tv\) costs at most \(m\).

In **any** realization with \(k\) channels, denote the nonzero simple tensor coefficients by \(b_j\), dropping zero channels by imposing \(y_j=0\) for free.
Over this torus each \(b_j\) is a product of one-variable Laurent polynomials.
The graph is defined over the field \(\mathbb C(q,b_1,\ldots,b_k)\).
To see this, eliminate the hidden variables by ordinary field row operations.
Every pivot used remains invertible almost everywhere.
The resulting subspace over the field extends to the given graph, hence has dimension one with nonzero first coordinate.
Its slope is \(T\).
In particular \(\sum_i x_i y_i=\Phi(q,b_1,\ldots,b_k)\) for a rational expression with nonvanishing denominator in the field.

Apply \(D_i=x_i\partial_{x_i}-z\partial_z\), which kills \(q\).
The chain rule gives the column identity
\[
 (x_i y_i)_{i=1}^m=
     \sum_{j=1}^k (b_j\partial_j\Phi)(q,b_1,\ldots,b_k)
                         \big(D_i b_j/b_j\big)_{i=1}^m .             \tag{7}
\]
Here \(\partial_j\) differentiates the formal \(j\)-th channel argument of one chosen expression.
No algebraic independence of the channel symbols is needed.
Each column on the right after its scalar coefficient is removed is defined over \(\mathbb C(x_1,\ldots,x_m,z)\).
If \(k<m\), a nonzero row over that field annihilates all these columns, impossible on the left by independence of the \(y_i\).
Thus the exact cost is \(m\).
This lower bound even allows arbitrary rational recombination of the channel symbols and repeated use of each symbol.
The field argument concerns the final realization, whatever intermediate expectations or inverse operations produced it.
As in (6), the whole graph is the full kernel of \([-T\ 1]\).

### Strict failures of the support interval

In each test take the single observation as its own packing.
We specify the part of (3) that fails.
A projection used as the observed space can always be tested as the kernel of its complement.
Where no Hopf map is given we test proposed diagonals directly.

1. **Faithful distorted traces.**
   In any faithful nonregular group-algebra trace \(\sigma\), choose \(u\ne e\) with \(a=\sigma(u)\ne0\).
   Faithfulness gives \(|a|<1\) since \(u-a\) is nonzero.
   Use the product trace and take the von Neumann algebra generated by the diagonal group elements for \(N\).
   This still gives a trace expectation even if a normal coproduct does not extend.
   For \(P=\Gamma_{\iota_1 u}\) the top component vanishes.
   But
   \[
    (\sigma^{\otimes r})\!\left((u^{\otimes r})^*(\iota_1 u-a)\right)
             =\bar a^{r-1}(1-|a|^2)\ne0 .
   \]
   Consequently \(\|E_N P\|_2^2>\|P_0\|_2^2\), so \(L_{\mathcal F}=h(P)>e(P)=B_{\mathcal F}\).
   The graph has a single algebraic channel.
   This applies to the fractional extreme trace of [C834](Yin_C_A0834_v1.md#statement) and to the nonregular faithful examples of [C1330](Yin_C_A1330_v1.md#statement) and [C2277](Yin_C_A2277_v1.md#statement), however long their initial trace tests are.

2. **A fixed base.**
   In the [free-factor coaction of L169](../ledger/Yin_L_A0169_v1.md), the two copies share \(M_0\), and the diagonal contains it pointwise.
   For the balance test use the very same orthogonal complement of constants and centered single-copy spaces in the joint tracial space.
   For a base projection \(P\) of trace \(0<p<1\) the top component is zero while \(E_N P=P\).
   Thus \(h(P)=1>p=d(P)\).
   This already fails with a two-atom algebraic base.
   A derivative killing the whole base cannot repair the loss.
   No commutative tensor-product interpretation of the free copies is required for this failure.

3. **The two-point order.**
   On \(\Lambda=\mathbb Z(1,1)+\mathbb Z(4,0)\) of [L167](../ledger/Yin_L_A0167_v1.md) use the uniform trace and complexify.
   Try **any** unital injective \(*\)-homomorphism from \(\mathbb C^2\) into its tensor square.
   Its image partitions the four points into two nonempty cells.
   For the projection \(p=(1,0)\) in \(\Lambda[1/2]\), \(P=p\otimes p\) occupies one point.
   Its conditional support is one cell, of mass at most \(3/4<1=k(P)\).
   Thus even supplying a candidate diagonal to these congruences cannot give (3).

4. **Torsion and clopen cosets.**
   For a finite subgroup \(K\) of order \(l>1\), let \(p=e_K\) denote uniform group averaging.
   For \(P=p^{\otimes r}\) diagonal Fourier restriction gives \(l^{1-r}p\) after identification.
   Hence \(d(P)=1/l<\min(1,r/l)=k(P)\).
   This works inside every overgroup at \(l=2\) and for every prime, in particular on the involutions of [C1114](Yin_C_A1114_v1.md#statement) and the prime-order elements of [C2179](Yin_C_A2179_v1.md#statement) and [C2274](Yin_C_A2274_v1.md#statement).
   In the last two families the defect can be made \(1-1/l\) by choosing \(r=l\) even as the markings tend to torsion-free solvable limits.
   For the very projection \(p=e_{\langle(12)\rangle}-e_{S_3}\) with vanishing four-factor defect in [C2172 v2](Yin_C_A2172_v2.md#statement), the two-copy product is \((e_{\langle(12)\rangle}+e_{S_3})/6\).
   Its support has trace \(1/2<2/3=k(p\otimes p)\).
   In the quantum permutation example \(p=u_{11}\) has trace \(1/4\) by permutation symmetry of the columns and the row sum.
   In \(\Delta(p)=\sum_j u_{1j}\otimes u_{j1}\) row orthogonality leaves only the first term on multiplication by \(p\otimes(1-p)\), and that term vanishes too.
   Thus the conditional support of this latter projection misses \(\Delta(p)\), giving \(d\le3/4<1=k\).
   These failures use algebraic projections and full kernels.

5. **Proper kernel subprojections.**
   In [L168](../ledger/Yin_L_A0168_v1.md) take \(F_2\times\mathbb Z\), with generators \(a,b,t\), and
   \[
    T_0=\binom{a^2-1}{-(b^2-1)}\begin{pmatrix}a-1&-(b-1)\end{pmatrix},
    \qquad P_1=I-T_0^\dagger T_0 .
   \]
   The first entry of each factor is invertible in the affiliated ring by the infinite cyclic Fourier model, so \(\mathrm t P_1=1\).
   Place the free generators diagonally and the central generator in the first coordinate.
   This is a trace-preserving group embedding, and it takes the actual subprojection \(\chi_E(t)P_1\) of L168 to
   \(P=\iota_1(\chi_E(t))\Delta_r(P_1)\) with \(0<p=|E|<1\) in normalized Haar measure.
   The observed operator is \(T=\Delta_r(T_0)\), with \(c(T)=0\).
   Yet \(TP=0,\ E_N P=p\Delta_r(P_1)\), giving
   \(d(P)=1>p=\mathrm tP+c(T)\).
   This contradicts the outer cost bound itself if arbitrary subprojections are allowed.
   Indeed \(I-ZT\) would fix the full kernel, strictly larger than \(P\).
   Even the same failure with a **regular** spurious subprojection is possible.
   For \(T=0\) on two columns take \(P=\Gamma_{\iota_1 a}\) as a chosen subspace.
   Then \(d(P)=2>1\), while the true kernel has dimension two.

6. **Analytic zero products on connected groups.**
   We give a numerical failure of the algebraic equality in (3) in addition to infinite cost.
   For a finitely generated torsion-free virtually abelian group \(J\), \(R_{\mathbb C[J^r]}\) is a division ring.
   Here are the details of the input.
   The ordinary complex group algebra of \(J^r\) is a domain by [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001), used at the checked statement level, since \(J^r\) is torsion-free and an extension of a free abelian lattice by a finite group.
   Choose a normal finite-index lattice by intersecting the finitely many conjugates of a finite-index free abelian subgroup.
   Products of all finite-quotient conjugates of nonzero lattice polynomials are nonzero central polynomials.
   Inverting them gives the full lattice field inside the affiliated ring by the torus argument above.
   This central localization is still a domain and is finite dimensional as a right vector space over the lattice field by the coset decomposition.
   Nonzero left multiplications are therefore bijective and the localization is a division ring.
   It is closed under the involution and relative inverses and is generated by the original ring and the indicated inverses.
   This proves the assertion.

   Let \(x\) be a bounded nonzero scalar with a nonzero left or right annihilator and \(T=\iota_1 x\).
   A nonzero regular column in \(\Gamma_T\) would have invertible first entry \(v\), making \(T=(Tv)v^{-1}\) a nonzero element of that division ring, impossible even for an affiliated annihilator.
   Therefore \(d_{\rm alg}(\Gamma_T)=0<1\le d(\Gamma_T)\) and \(c(T)=\infty\).
   This covers every nontrivial measurable projection on \(\mathbb Z\) and the Klein bottle group, including [C2172 v2](Yin_C_A2172_v2.md#statement), the rapid square-zero series of [C771](Yin_C_A0771_v1.md#statement) and the two factors of the zero product in [C1135](Yin_C_A1135_v1.md#statement).
   For the [Schwartz Fox boundary in L168](../ledger/Yin_L_A0168_v1.md), take the nonzero smooth factors on disjoint arcs as \(x\) and its annihilator.
   The trace-class solution of the commutator equation itself is an auxiliary operator on the Hilbert space.
   The test uses its actual convolution factors, without treating that solution as a group multiplier.
   These examples retain (1) on the ambient von Neumann algebra.

### Fractional ranks and vanishing products

For a projection \(P\in M_n(R_{\mathcal A})\) write \(P_0'=P,\ P_1'=I-P\), and set
\[
  W_r=\bigoplus_{\epsilon\in\{0,1\}^r}
          P_{\epsilon_1}'\otimes\cdots\otimes P_{\epsilon_r}',
                   \qquad T_r=I-W_r .
\]
This is a full-kernel test with \(Z=T_r\), and \(\mathrm t W_r=n^r\).
The graph also sees the complementary image.
Indeed for an orthogonal projection \(T\), the graph is obtained by a fixed scalar change of basis from \(\ker T\oplus\operatorname{im} T\) in two coordinate copies in the following sense.
Its isometries on the two summands are \(x\mapsto(x,0)\), \(y\mapsto(y,y)/\sqrt2\).
The scalar directions \((1,0),(1,1)/\sqrt2\) are independent.
Thus the combined map is an **invertible** scalar change of basis on the two copies, which suffices for diagonal dimension.
For any invertible matrix over \(N\) the least containing module is carried to the least containing module, with the same dimension, by applying it and its inverse.
Consequently \(g(\Gamma_T)=g(I-T)+g(T)\).

For \(n=1,\ 0<p=\tau P<1\), every complementary block of \(T_r\) contains \((1-P_{\epsilon_1}')\otimes I^{\otimes(r-1)}\), with full diagonal support by Haar balance.
Every mixed block of \(W_r\) has full diagonal support by (1).
The remaining two yield
\[
 c(T_r)\ge g(\Gamma_{T_r})=d(W_r)
 \ge 2^r-2+\min(1,rp)+\min(1,r(1-p))>2^r-1 .                          \tag{8}
\]
The cost is integral, hence at least \(2^r\).
The gain reaches \(2^r\) once \(r\min(p,1-p)\ge1\).
If \(P\) is algebraic, one channel per block attains the cost bound.
For a nonzero algebraic product witness \(xy=0,\ y\ne0,\ x\ne0\), use \(P=I-x^\dagger x\), since \(P y=y\) and \(P\ne I\).
The same deduction applies to nonzero square-zero elements in the regular ring.
A merely bounded witness need not have finite cost, as the sixth failure shows.
In the [closure comparison](../tasks/Yin_T_A0003_v3.md#contract), if \(D_{\mathcal A}\ne R_{\mathcal A}\), there must also be a nontrivial scalar regular projection.
Otherwise the two support projections of every nonzero regular scalar are the identity, so the regular ring is a division ring.
Its division closure of \(\mathcal A\) is then a division subring, closed under the involution since \(\mathcal A\) is, hence regular and equal to the regular closure.
This implication requires no converse.

For a nonconstant matrix projection, put \(C_i=(\mathrm{id}\otimes\tau)P_i'\), \(t_i=\mathrm tP_i'\), \(a_i=\operatorname{Tr}(C_i^2)\).
Both \(0<a_i<t_i\), as \(t_i-a_i\) is the squared norm of the centered part.
Let \(\rho=\max_{i=0,1}\max(a_i/t_i,1-a_i/t_i)<1\).
For a block of \(W_r\), the two terms in the denominator of \(h\) are \(\prod a_{\epsilon_j}\) and \(\prod(t_{\epsilon_j}-a_{\epsilon_j})\).
Each is bounded by \(\rho^r\prod t_{\epsilon_j}\).
Summing over the blocks gives
\[
       c(T_r)\ \ge\ g(W_r)\ \ge\
                 n^r\big(1/(2\rho^r)-1\big).                        \tag{9}
\]
This covers every [fractional matrix nullity](../tasks/Yin_T_A0004_v2.md#contract), since a constant projection has integral trace.
It also covers nonconstant projections of integral trace.
Thus growth alone, even relative to \(n^r\), cannot certify an integrality obstruction by beating this realization budget.

These deductions apply to the universal benchmarks of [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [C1359 v2](Yin_C_A1359_v2.md#statement), and to torsion-free amenable groups with no extra structure in the [zero-product question](../tasks/Yin_T_A0002_v2.md#contract).
They leave the existence of the corresponding algebraic or regular witnesses open.
The impossibility proved here concerns this exact linear cost and support comparison.

### Diagonal intertwining at two consecutive arities

For a finite presentation test, let \(U=(u_{ij})\in U(N_0)\), \(D_s e_j=e_j^{\otimes s}\), \(s\ge2\), and use Hilbert–Schmidt norms normalized by the number \(N_0\) of input columns.
Put \(\epsilon_s=\|U^{\otimes s}D_s-D_sU\|_2^2\).
Let \(\delta_s\) be the distance to monomial unitaries with phases of order dividing \(s-1\).
Thus \(\delta_2\) is the distance to permutation matrices.
Then
\[
 \delta_s^2\le\epsilon_s\le(s+1)^2\delta_s^2,\qquad
       \delta_2^2\le2(\epsilon_s+\epsilon_{s+1}).                    \tag{10}
\]
This refines the two-copy comparison in [L167](../ledger/Yin_L_A0167_v1.md).
For \(s>2\) a scalar nontrivial \((s-1)\)-st root shows the obstruction to rounding just that order to permutations.

Indeed for \(p=s-1\),
\[
 \epsilon_s=\frac2{N_0}\sum_{ij}|u_{ij}|^2(1-\operatorname{Re}u_{ij}^{p})
\]
by expanding the squared distance columnwise.
For \(|z|\le1\) the nearest phase \(\zeta^p=1\) satisfies \(\operatorname{Re}(z\bar\zeta)\ge\operatorname{Re}(z^p)\).
For \(p=1\) this is equality.
For \(p\ge2\), rotate the angle into \([-\pi/p,\pi/p]\) and use decreasing cosine on \([0,\pi]\) and nonnegative cosine of the rotated angle.
By the [finite matching decomposition in C512](Yin_C_A0512_v1.md#two-finite-matching-facts), the doubly stochastic weights \(|u_{ij}|^2\) are a convex combination of permutations.
Indeed the matchings in such a combination all have full size because their expected size is \(N_0\).
Select the phases entrywise on each permutation.
The average squared distance is at most \(\epsilon_s\), proving the first bound.
For the reverse inequality compare with a minimizing monomial unitary, for which the intertwining is exact.
Telescoping the \(s\) tensor factors gives \(s\) terms, each with normalized norm \(\delta_s\) after composition with \(D_s\), since the remaining factors carry each basis vector to a unit vector.
The term with \(D_s\) on the left has that same norm.

For the last bound, on the unit circle use
\(|1-z|=|z^p-z^{p+1}|\le |1-z^p|+|1-z^{p+1}|\).
Squaring gives \(1-\operatorname{Re}z\le 2(2-\operatorname{Re}z^p-\operatorname{Re}z^{p+1})\), extending to the disk by the minimum principle for the harmonic difference.
Sum against the same weights and use the case \(s=2\).
With \(N_0=1,\ z=\exp(4\pi i/(2p+1))\), the ratio \(\delta_2^2/(\epsilon_s+\epsilon_{s+1})\) tends to two, proving uniform sharpness.

For generators with both errors summing to at most \(\eta\) each, the same rounded permutations work for all words.
A length \(l\) word changes in normalized norm and in absolute normalized trace difference by at most \(l\sqrt{2\eta}\) by telescoping.
A relator with original distance \(a\) to the identity therefore has normalized Hamming error at most \((a+l\sqrt{2\eta})^2/2\).
Fixed-point fractions of the other words differ from their original normalized traces by at most the same trace error.
This is a presentation-level test for [A0007](../tasks/Yin_T_A0007_v4.md#contract).
It supplies neither such joint errors for arbitrary hyperlinear approximants nor a determinant estimate.

### Scope of the obstruction

The scalar basis of (1), the quantitative balance test and finite realization all enter (3).
Its upper bound survives every iteration and recompilation, and its sharp realizations keep the actual maximal kernel.
The fixed-width example distinguishes a growing denominator cost from an increase in the number of input or output coordinates.
The result gives alternative 2(b) for the stated class and normalization.
It does not bound unrelated notions of complexity, resolve the positive alternatives, or compare arithmetic resolvent tails.
No use is made of a complex-coefficient determinant-class assertion or of a limit passing through zero singular values.

## Current assessment

[Selected decision](#decision-reviewed-support-interval)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:16 |
| status | open |
| reason | The proposed proof and its applicability to the original contract await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The regular web class, support interval, sharpness, six failures and downstream estimates. |
| argument | [Argument](#argument) | The full proof of (1) through (10) at the stated scope, including the obstruction under all recompilations. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Diagonal compression, its normalization and regular Kneser for all torsion-free groups. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The torsion-free group with no nontrivial homomorphisms into the indicated class and its nontrivial quotients. |
| dependency | [C2166 v2](Yin_C_A2166_v2.md#decision-reviewed-hopf-fiber-bridges) | Torsion-freeness and opposite multipliers of the fiber-square construction. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Faithfulness and departure from the regular trace on the amalgam. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | The faithful nonregular free group-algebra example. |
| dependency | [C2277](Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) | The two faithful nonregular tracial deformations. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Order-two elements in the constructed group. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Prime-order elements and the marked torsion-free solvable limit. |
| dependency | [C2274](Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | Prime-order elements and the second marked solvable limit. |
| dependency | [C2172 v2](Yin_C_A2172_v2.md#decision-reviewed-hopf-twopole-pencils) | The precise four-factor example and Klein bottle projection. |
| dependency | [C771](Yin_C_A0771_v1.md#decision-reviewed-two-models) | Nonzero square-zero summable series in the virtually abelian group. |
| dependency | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | The nonzero pair with zero product in the virtually abelian group. |
| dependency | [KLM88 U001](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Ordinary group-ring domain theorem on the direct power of each torsion-free virtually abelian group. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Convex decomposition of a finite fractional matching, used with both vertex sums one. |

### Decision reviewed-support-interval

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:27 |
| status | proved |
| reason | The full-chain check verifies the support interval at every arity, the optimal coefficient, the growing inverse-state lower bound and all six strict failures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The regular web class, support interval, sharpness, six failures and downstream estimates. |
| argument | [Argument](#argument) | The full proof of (1) through (10) at the stated scope, including the obstruction under all recompilations. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Diagonal compression, its normalization and regular Kneser for all torsion-free groups. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The torsion-free group with no nontrivial homomorphisms into the indicated class and its nontrivial quotients. |
| dependency | [C2166 v2](Yin_C_A2166_v2.md#decision-reviewed-hopf-fiber-bridges) | Torsion-freeness and opposite multipliers of the fiber-square construction. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Faithfulness and departure from the regular trace on the amalgam. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | The faithful nonregular free group-algebra example. |
| dependency | [C2277](Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) | The two faithful nonregular tracial deformations. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Order-two elements in the constructed group. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Prime-order elements and the marked torsion-free solvable limit. |
| dependency | [C2274](Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | Prime-order elements and the second marked solvable limit. |
| dependency | [C2172 v2](Yin_C_A2172_v2.md#decision-reviewed-hopf-twopole-pencils) | The precise four-factor example and Klein bottle projection. |
| dependency | [C771](Yin_C_A0771_v1.md#decision-reviewed-two-models) | Nonzero square-zero summable series in the virtually abelian group. |
| dependency | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | The nonzero pair with zero product in the virtually abelian group. |
| dependency | [KLM88 U001](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Ordinary group-ring domain theorem on the direct power of each torsion-free virtually abelian group. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Convex decomposition of a finite fractional matching, used with both vertex sums one. |
| review | [R7](../audits/reviews/Yin_R_E0007_v1.md#finding) | Independent review of the statement, argument, actual dependencies and scope for the original Task. |
