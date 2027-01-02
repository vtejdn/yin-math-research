---
author: Yin
---

# A convergent sequence on one conjugation orbit with a prescribed enumerable set of divergent logarithms

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I studied on 2 January 2027 UTC the precision required to distinguish two answers in [C3016](Yin_C_A3016_v1.md#precision-below-the-critical-length).
In [C2636](Yin_C_A2636_v1.md#statement) the prime of the torsion can go to infinity as the spectral laws approach a good law.
Here we fix one group and one conjugation orbit, keep all nontrivial torsion of order two and allow the positions of divergence to be undecidable.
The construction uses an incidence operator with random edges as well as the divergent scalar of C1114.

## Statement

### A single orbit

Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, \(\mathcal P\) for the integral of the log on positive singular values, and \(b_T(u)=\mathrm t\mathbf1_{(0,u]}(|T|)\).
Let \(E_0\) be any computably enumerable set of positive integers, with a fixed enumeration in stages.
Write \(T_j\) for the first stage of entry of \(j\in E_0\), and put \(l_j=j+T_j\).
For \(j\notin E_0\), including \(j=0\), put \(l_j=\infty\).

There is one finitely presented group \(G\) in which every finite subgroup is elementary abelian of exponent dividing two.
There are \(s,x\in G\) freely generating a free group of rank two.
With \(y_j=s^j x s^{-j}\), \(j\ge0\), there are four fixed integral word templates giving injective inputs as follows.

* \(B_j\) is a positive two by two matrix, and \(W_j\) is a positive scalar.
  Their only varying label can be taken to be one involution \(z_j=s^j z_0 s^{-j}=[y_j,t]\), with \(t\) fixed and \([u,v]=uvu^{-1}v^{-1}\).
* \(Z_j=D y_j-A\) is a scalar with fixed \(D>0\) and fixed integral \(A\), with \(y_j\) outside its support.
* \(M_j=M_*-e_a y_j e_b^*\) is square with \((M_*)_{ab}=0\), with at most three signed terms per row and per column counting multiplicity.

The data, including \(s,x\), belong to one finitely generated subgroup with decidable word problem.
No such algorithm is required on the whole finite presentation.
The templates and upper bounds on the absolute coefficient sums are independent of \(j\), even of the enumerated set.
For each one of the four families \(F_j\) one has
\[
  \begin{array}{ll}
     j\notin E_0:&
     \mathcal P(F_j)\ge0,\quad\mathrm t(|F_j|^{-a})<\infty\quad(a>0),\\
     j\in E_0:&
     b_{F_j}(e^{-u})\ge c_j u^{-1+10^{-10}}
              \quad\text{for all sufficiently large }u,\qquad
     \mathcal P(F_j)=-\infty ,
  \end{array}                                                       \tag{1}
\]
where \(c_j>0\) may depend on the input.
For the positive scalar one also has
\[
              \left|\mathrm t f(W_j)-\mathrm t f(W_0)\right|
                    \le 4\,2^{-l_j}
            \quad\text{for every Borel } f\text{ with }|f|\le1.       \tag{2}
\]
Use \(2^{-\infty}=0\).
The statements concern groups with torsion.

### Precision of the integer observations

For each family fix a common coefficient bound and use the same markers at all \(j\) in [C3013](Yin_C_A3013_v1.md#a-single-central-variable).
Use the integers \(M_{N,q}(F_j;m)\) and ratios \(R_{N,q}(F_j;m)\) of [C3015](Yin_C_A3015_v1.md#a-single-positive-integer), distinguished from the matrix \(M_j\) by the two length indices.
Write \(\Delta_j\) for the value at \(j\) minus the value at zero.

* The integers are computable uniformly in \(j,N,q\) and the permitted parameters.
  One has \(\Delta_j M_{N,q}=0\) whenever \(0\le N\le l_j\), simultaneously for every \(q\ge2\) and permitted \(m\).
* At each fixed \(m\) and \(0<\epsilon<\mu=m/(h^2(h+1))\), \(h\) the size of \(F_j\) plus one,
  \[
                 \sup_{N\le(\mu-\epsilon)(q-1),\ q\ge2}
                            |\Delta_j R_{N,q}|\le C e^{-c l_j}       \tag{3}
  \]
  with constants as in C3016.
  For \(W_j\), at **all** lengths,
  \[
                         |\Delta_j R_{N,q}|
                              \le 8\, 2^{-l_j}\sqrt{N/m}.            \tag{4}
  \]
  In particular for \(N\le 2^{l_j}\) the error is at most \(8\,2^{-l_j/2}/\sqrt m\).
* The integral matrices of [C3016](Yin_C_A3016_v1.md#a-single-fixed-matrix) giving the sequence at \(N=q-1\) agree under every common finite-dimensional group representation over any field, at each fixed choice of parameters for each family.

In particular for one choice of \(E_0\), no algorithm halts exactly on the indices with finite logarithm, even on the single moving scalar term or single moving matrix entry above.
This remains the case given procedures for all the integer observations and for the word problem of the indicated subgroup.

## Argument

### A computable action

Use the free group \(F=\mathbb F(a,b)\).
Choose a large integer \(K\ge8\), specified below using only the templates.
At each integer \(j\) use the marked group \(Q_j=F\) if \(j\notin E_0\).
For \(j\in E_0\) take the finite quotient of \(F\) from [C2954](Yin_C_A2954_v1.md#two-permutations-and-two-coordinates-modulo-a-power-of-two) retaining all nonempty reduced words of length at most \(K l_j\).
This is the reduction modulo a power of two of the Sanov generators used there.
The word problem of all these \(Q_j\) is uniformly decidable.
For a word of length \(n\), run the enumeration through stage \(n\).
If \(j\) has appeared use the known finite reduction.
Otherwise test free reduction, since any later entry will preserve the answer.

Take the disjoint union \(\Omega\) of the \(Q_j\), writing \(o_j\) for the identity of component \(j\).
Use the following group and action on the abelian lamps:
\[
 \begin{split}
      L_0&=\bigoplus_{\Omega}(\mathbb Z/2)^{11},\\
      H&=L_0\rtimes\left(
            \big(\mathbb F(a,b,s,c)\rtimes\langle d\rangle\big)
                                          \times\langle t\rangle\right).
 \end{split}
\]
Both added cyclic groups are infinite.
Conjugation by \(d\) fixes \(a,b,s\) and sends \(c\) to \(c^{-1}\).
On the components \(a,b\) act by left translations, \(s\) shifts \(o_j\) to \(o_{j+1}\) and fixes every other point, and \(c,d\) act trivially.
At each point \(t\) rotates the eleven coordinates \(0,\ldots,10\) forward by one, commuting with all the permutations of points.
These actions respect the given relations.
The group is generated by the listed acting letters and the lamp \(g_0\) at coordinate zero of \(o_0\), by transitivity.
It has decidable word problem by collecting the acting letters, reducing in the free and cyclic groups and using the finite lamp lists.
In particular the origin test for \(s^{\pm1}\) uses just the uniform word algorithm above.
All torsion lies in \(L_0\) by projection.

Write \(g_j=s^j g_0 s^{-j}\), \(x=g_0 c\).
Under the projection to the acting group, \(s,x\) project to \(s,c\), a free pair.
Since \(s^j c s^{-j}\) acts trivially on lamps, we get
\[
           y_j=g_j s^j c s^{-j},\qquad d y_j d^{-1}=y_j^{-1},
                    \qquad z_j=[y_j,t]=g_j(tg_jt^{-1}).
\]
Thus the first ten translates of \(z_j\) by \(t\) are the ten successive pair sums of eleven bits.
They are independent in the binary vector space, as seen successively from coordinates zero through nine.
The homomorphism counting \(c\) modulo two kills \(a,b,d,t\) and the lamps, but takes every \(y_j\) to the nonidentity.

### Incidence on two kinds of lamp sets

At the chosen origin use
\[
     p_l=2^{-5}\prod_{i=0}^4(1+t^{i+5l} z_j t^{-i-5l})
                      \quad(l=0,1),\qquad P=\operatorname{diag}(p_0,p_1).
\]
These are commuting lamp projections on the two edge types.
Write
\[
       \partial=(a-1,\ b-1),\qquad
       K_j=32^2\big(I-P+P\partial^*\partial P\big).
\]
This is positive and integral.
We only need the subgroup generated by \(F\) and the lamp coordinates on component \(j\).
In particular the translating group is **free** even when its action on the lamps factors through a finite quotient.

We use the edge lamps of [C402](Yin_C_A0402_v1.md#half-edges-and-the-return-to-the-identity), following the bond model in [Lehner, Neuhauser and Woess, Section 3.B](../literature/pdf/LNW08/arxiv-v2.html#S3.SS2).
Here is the trace calculation for this operator.
Write the basis of the semidirect product as \(h u\) for \(h\in F\) and a lamp configuration \(u\) of finite support.
Fourier transformation of the lamp variable gives independent uniform signs at each point and bit.
Indeed the characters indexed by finite lamp configurations are an orthonormal basis by finite products and density of functions on finite coordinate sets.
The shifts \(a,b\) act by left multiplication on \(h\), and a lamp \(v\) acts by the character of \(h^{-1}v h\).
The trace is expectation of the diagonal at \(h=1\) summed over the edge types, since the identity lamp vector goes to the constant function.
The description passes from polynomials to spectral projections by bounded spectral calculus.

The column at \((h,l)\) of the incidence row corresponds to the edge from \(h\) to \(a h\) or \(b h\).
These index each undirected edge once in the four-regular tree.
The open indicator reads its five signs at \(h^{-1}o_j\).
For distinct indices with distinct pairs \((h^{-1}o_j,l)\) the indicators are independent of probability \(1/32\) by the ten independent binary vectors above.
When \(Q_j\) is finite there is an event of probability \(2^{-10|Q_j|}\) on which every edge is open.
On that event the free incidence row has kernel dimension at least one, since its target has dimension one and its source dimension two.
Hence the summed trace of the kernel of \(K_j\) is at least \(2^{-10|Q_j|}\).

For \(Q_j=F\), let \(L\) be the number of open edges in the component of the identity vertex.
If \(L\ge n\), some subtree of \(n\) edges at the identity is open.
A traversal from the root, returning along each edge once, records the subtree in \(2n\) moves with at most four choices each.
Thus
\[
                     \Pr(L\ge n)\le 4^{2n}32^{-n}=2^{-n},
                            \qquad \mathbb E L\le 1 .
\]
By translating the root all components are finite almost surely.
Closed edges have eigenvalue \(32^2\).
On an open tree of \(L\) edges the value of an edge vector at any one edge is up to sign the sum of its divergence on one side of that edge.
Cauchy–Schwarz and summation over the edges give norm at most \((L+1)\) times the norm of the divergence.
Different open components have disjoint vertex sets.
The diagonal spectral measures for both root edges are therefore supported on
\[
                       [32^2/(L+1)^2,\infty).
\]
This proves injectivity and finiteness of every positive inverse moment for \(K_j\) in this case.
The summed log is at least \(4(\log 32-\mathbb E\log(L+1))>0\).

For finite \(Q_j\), couple its indicators to those at \(j=0\) on the ball of radius \(l_j+1\) around the identity of the tree.
The sites are distinct there since \(2(l_j+1)\le K l_j\).
This gives identical indicators there, with the marginal laws required in both models.
If the root component at zero has fewer than \(l_j\) edges, every edge in it and all edges at its boundary have been tested.
The two root diagonal laws then agree exactly, also on a closed root edge.
On the other event of probability at most \(2^{-l_j}\), each root diagonal probability gives a difference of at most two on a test bounded in modulus by one.
This gives a bound \(4\,2^{-l_j}\) for the summed law of \(K_j\) compared to \(K_0\).
For \(Q_j=F\) they agree.

### Injective inputs on the same group

Take the independent factor \(\Gamma\) and its positive injective integral scalar \(X\) from [C1114](Yin_C_A1114_v1.md#statement), with its stated lower bound at zero.
Use
\[
                             B_j=X I_2+K_j .
\]
The two summands commute, with joint spectral law the product of the scalar law and the summed law.
This proves injectivity.
For \(Q_j=F\) the inverse moment and log bounds follow from the lower estimate on \(K_j\).
For finite \(Q_j\) its kernel mass gives at least \(2^{-10|Q_j|}\) times the scalar lower bound of C1114 at the same threshold.
Integrating proves (1).

To get \(W_j\), use the matrix units from [C3017](Yin_C_A3017_v1.md#common-operations) for \(N=2,D=4\) on a separate direct factor.
Write \(f=\Phi(I_2)\) and put
\[
                             W_j=4(1-f+\Phi(B_j)).
\]
It is positive integral and injective.
Its law is the law of \(4B_j\) with the summed measure divided by four, plus mass \(1/2\) at four.
In particular \(\mathcal P(W_j)=\log4+\mathcal P(B_j)/4\).
The log and tail statements follow, and the bound on differences for \(K_j\) passes to \(W_j\) by integrating and dilating the test function.
This proves (2).

To get \(Z_j,M_j\) use the two separate constructions of [C3017](Yin_C_A3017_v1.md#two-forms-of-a-single-term) on \(B_j\) written using \(y_j\), taking fresh direct factors.
Inversion is by \(d\), and the homomorphism counting \(c\) modulo two extends trivially on the other factors.
It separates \(y_j\) from the support of \(A\).
The log identities and two-sided spectral comparisons in C3017 give (1), since a fixed dilation only shifts the argument \(u\) of the exponential threshold by a constant.

The groups used so far have only torsion of order dividing two and the labels all lie in a product of finitely generated groups with decidable word problem by C1114 and the constructions.
Enumerate the trivial words of that product.
Apply [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) at the [accepted statement level](../audits/literature/Chi14/readme.md#yin), as in C1114.
The resulting finite presentation contains the product with the same set of orders of torsion elements.
Every finite subgroup is then elementary abelian since taking inverses fixes all its elements and reverses multiplication.
The inclusions preserve the spectral laws by right coset decomposition, and support disjointness holds already before embedding.

### Agreement and precision

Use the fixed labels \(a,b,d,t\), the letters from the independent factors and the single variable \(y_j\).
Neither \(s\) nor \(c\) is used as a separate fixed label.
At \(j\) and at zero all identity tests in those labels agree up to word length \(K l_j\), and at all lengths when \(Q_j=F\).
In fact \(a,b,c_j=s^j c s^{-j}\) are a free triple in the acting group by free reduction, with \(d\) fixing the first two and inverting the third.
Substitute \(y_j=g_j c_j\) and collect the lamps.
A lamp position is the image of \(o_j\) by the \(a,b\) subword in the preceding prefix, since \(c_j,d\) act trivially there.
The bit index is given by the accumulated power of \(t\).
This also works for an inverse occurrence since \(c_j\) commutes with the lamps.
Equality of two positions is tested by the subword between the two prefixes after projecting to \(a,b\), of length at most that of the original word.
The choice of \(Q_j\) gives the same answer as for \(F\).
All lamp cancellations and the final acting group test therefore agree, as do the tests in each independent factor.

Take \(w\ge1\) bounding the length of every formal monomial in all four families in these labels.
All constructions of the words, including the choices in C3017, are independent of \(K\), so use \(K=8w\).
In the notation \(D'=X_{F_j}X_{F_j}^*\) of C3013, each moment of order \(2n-1\) uses at most \((4n-2)w\) letters from these words.
The extra factors only require tests on the infinite cyclic groups generated by \(v\) and by the central marker.
Hence all such moments for \(1\le n\le l_j\) agree exactly.
The same reasoning and the word algorithms prove computability at each finite length, without deciding whether the index will ever be enumerated.
Formula (2) of C3015 and [C3016](Yin_C_A3016_v1.md#triangular-recovery) give the asserted agreement of the integers.
The uniform precision estimate of C3016 proves (3), and its representation statement gives the common evaluation at every finite dimension.

For \(W_j\) the matrix \(D'\) is of size two with scalar input.
Its entries lie in the commutative algebra generated by \(W_j\) and the two independent infinite cyclic unitaries.
Thus (2) applies after averaging any bounded test of the two eigenvalues over the two circles.
In [C3015 (5)](Yin_C_A3015_v1.md#an-exact-conditional-expectation), the conditional integer \(J_0\) is at most \(N\) and has a law independent of the input.
For \(0\le x\le\sqrt m\) the function at \(x>0\) obeys
\[
           0\le f_{J_0}(x)\le \min(Nx/m,1/x)\le\sqrt{N/m},
                       \qquad f_{J_0}(0)=0 .
\]
The averaged sum over the two eigenvalues has bound \(2\sqrt{N/m}\) on the common input interval, and may be extended by zero off it.
Applying (2) proves (4).

Finally take \(E_0\) the set of positive indices of programs halting on their own index.
If an algorithm recognized the finite cases, running it in parallel with that program would decide diagonal halting.
A program halting just when this decision is negative on its input contradicts the decision at its own index, as in the [diagonal argument of C2174](Yin_C_A2174_v1.md#the-two-recognition-obstructions).
The indicated procedures are themselves computable so do not change the conclusion.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-divergence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A prescribed enumerable divergence set on one orbit in a finitely presented group, four fixed shapes with injective evaluations, inverse moments, precise integer agreements and bounds on ratios. |
| argument | [Argument](#argument) | Computable finite or free lamp sets, a random incidence operator, the independent divergent scalar, two forms of a single moving term and quantitative control from the common short words and the root law. |
| dependency | [C3017](Yin_C_A3017_v1.md#statement) | The two single-term constructions, character matrix units, injectivity, lower and upper spectral comparisons and log formulas. |
| dependency | [C3016](Yin_C_A3016_v1.md#decision-reviewed-recovery) | Exact recovery and subcritical precision from a sequence of positive integers, and agreement under representations. |
| dependency | [C3015](Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) | The coefficient formula and expectation bound at arbitrary lengths. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column preparation and its norm bound. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The positive injective scalar with a heavy lower tail, its torsion and word-problem properties. |
| dependency | [C2954](Yin_C_A2954_v1.md#decision-reviewed-circle-block) | Effective finite quotients of the two-generator free group preserving all nonempty reduced words up to the given length. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2, embedding a recursive presentation with preservation of torsion orders. |
| support | [C402](Yin_C_A0402_v1.md#decision-reviewed-tree-tests) | Fourier model for random edges, used with a different operator. |
| support | [LNW08](../literature/pdf/LNW08/arxiv-v2.html#S3.SS2) | Section 3.B on finite edge lamps, as inspected in C402. |
| support | [C2636](Yin_C_A2636_v1.md#decision-reviewed-prime-scalars) | Earlier example with a varying prime and convergent laws. |
| support | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Conjugation orbit tests and the diagonal argument. |

### Decision reviewed-prescribed-divergence

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:10 |
| status | proved |
| reason | The free translating group stays unchanged. A finite lamp orbit gives kernel mass to the incidence test, while the independent edges on an infinite orbit give all inverse moments. The independent scalar, the two single-term constructions and the short-word comparisons give all four injective families at the stated precision. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A prescribed enumerable divergence set on one orbit in a finitely presented group, four fixed shapes with injective evaluations, inverse moments, precise integer agreements and bounds on ratios. |
| argument | [Argument](#argument) | Computable finite or free lamp sets, a random incidence operator, the independent divergent scalar, two forms of a single moving term and quantitative control from the common short words and the root law. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | The two single-term constructions, character matrix units, injectivity, lower and upper spectral comparisons and log formulas. |
| dependency | [C3016](Yin_C_A3016_v1.md#decision-reviewed-recovery) | Exact recovery and subcritical precision from a sequence of positive integers, and agreement under representations. |
| dependency | [C3015](Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) | The coefficient formula and expectation bound at arbitrary lengths. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column preparation and its norm bound. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The positive injective scalar with a heavy lower tail, its torsion and word-problem properties. |
| dependency | [C2954](Yin_C_A2954_v1.md#decision-reviewed-circle-block) | Effective finite quotients of the two-generator free group preserving all nonempty reduced words up to the given length. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2, embedding a recursive presentation with preservation of torsion orders. |
| support | [C402](Yin_C_A0402_v1.md#decision-reviewed-tree-tests) | Fourier model for random edges, used with a different operator. |
| support | [LNW08](../literature/pdf/LNW08/arxiv-v2.html#S3.SS2) | Section 3.B on finite edge lamps, as inspected in C402. |
| support | [C2636](Yin_C_A2636_v1.md#decision-reviewed-prime-scalars) | Earlier example with a varying prime and convergent laws. |
| support | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Conjugation orbit tests and the diagonal argument. |
| review | [R3012](../audits/reviews/Yin_R_A3012_v1.md#finding) | Independent review of the entire construction, word algorithms, laws, quantitative comparisons and nonrecognition, including the scope of the cited inputs. |
