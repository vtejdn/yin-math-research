---
author: Yin
---

# Central cyclic extensions from first Tor and sofic cyclic quotients

## Statement

Let
\[
  1\longrightarrow\langle t\rangle\longrightarrow G
   \xrightarrow{\pi} Q\longrightarrow 1,\qquad
  \langle t\rangle\cong\mathbb Z,\qquad t\in Z(G).
\]
For a single prime \(p\) put \(G_j=G/\langle t^{p^j}\rangle\) for \(j\ge0\), so \(G_0=Q\).
Assume \(G_a\) is sofic for arbitrarily large integers \(a\).
Then every \(G_j\) and \(G\) are sofic.
For the [regular rank](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) with unnormalized matrix trace, the [lengths of the truncations](#the-matrix-over-a-discrete-valuation-ring) in (4)–(5) recover \(\operatorname{rk}_G A\) for every complex group-ring matrix \(A\).
In particular
\[
                       \operatorname{rk}_Q\pi(A)\le \operatorname{rk}_G A .
                                                               \tag{1}
\]

Suppose in addition that \(Q\) is torsion-free with [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract).
Write \(D\) for the division closure of \(\mathbb CQ\) in \(L^0(\mathcal N(Q))\), a division ring by [LL18, Theorem 2.3(3)](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
Assume
\[
                      \operatorname{Tor}_1^{\mathbb CQ}(D,D)=0.   \tag{2}
\]
Then \(G\) is torsion-free with complex strong Atiyah.
In particular it suffices for \(D\) to be the universal localization of \(\mathbb CQ\) at all matrices invertible over \(D\), by [NR01, Corollary 3.27](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing).
In fact (2) may be replaced by \(K_0=K_0^2\) for the kernel of this localization's map onto \(D\).
We need no higher Tor assumption, splitting, finite-dimensional representation of \(G\) separating \(t\), or bound on a section cocycle.
The [zero-divisor assertion](../tasks/Yin_T_A0002_v1.md#contract) follows from the actual division ring for \(G\), and the [unrestricted commutator criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) applies on all finitely generated subgroups.

## Argument

### Compatible models of the central quotients

We first work over a finitely generated subgroup of \(G\) containing \(t\), keeping the notation \(G,Q,G_j\) for this paragraph and the rank comparison.
Such a subgroup is the full inverse image of its projection, and its finite central quotients are subgroups of the original quotients.
Soficity restricts to subgroups by the finite tests, and ranks of supported matrices are unchanged by [the subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We apply (2) only later over the original group.

Choose a marking by \(t\) and lifts of generators of \(Q\), with left permutation actions on columns.
For a fixed available \(a\) choose a sofic approximation of \(G_a\).
The permutation for \(t\) has all but a vanishing fraction of points on cycles of length \(p^a\), by the stabilizer tests for its first \(p^a\) powers.
Keep just those cycles.
Each other generator commutes with the central permutation at all points of all but a vanishing fraction of these cycles, since their length is fixed.
On each such good cycle it maps bijectively and equivariantly onto a retained cycle.
Complete its action by any equivariant bijections between the remaining source and target cycles.
This preserves approximation since each fixed word encounters a changed or removed point on a vanishing fraction of initial points.

Writing the cycles as \(X\times\mathbb Z/p^a\), each generator acts by
\[
                   (x,u)\longmapsto(\sigma x,u+c(x)),
\]
and \(t\) adds one.
Reduction on the second coordinate gives simultaneous approximations of \(G_j\) for \(0\le j\le a\).
Indeed for a word projecting trivially to \(Q\), its value in \(G\) is \(t^v\), so on almost all cycles it acts as addition of \(v\).
A word projecting nontrivially fixes a vanishing fraction of base sites, by the tests for its products with all \(p^a\) inverse shifts.
This proves soficity at every depth.
The groups \(G_j\) converge as marked groups to \(G\), since a fixed nonzero integer power of \(t\) survives eventually.
Choosing finite approximations accurate on successive balls proves soficity of \(G\) as well.
This reasoning applies on every finitely generated part.

Fix \(A\in M_{m,n}(\mathbb CG)\) and representatives of its support by words.
Write \(R_j=\operatorname{rk}_{G_j} A_j\) for its images and \(R=\operatorname{rk}_G A\).
We use [JZ19, Theorem 1.3 and Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) for complex matrices on these finite models and marked groups.
Thus \(R_j\rightarrow R\).
As \(a\) increases along the available depths choose one model at each depth with every rank of \(A_j\), \(0\le j\le a\), within \(1/a\) of \(R_j\), and with the stabilizer tests on the ball of radius \(a\) correct simultaneously off a fraction \(1/a\) at each depth.
These are finitely many requirements for fixed \(a\).
In particular the base sets form a sofic approximation to \(Q\).
Put \(N=|X|\), suppressing the dependence on \(a\).

### The matrix over a discrete valuation ring

Choose a finitely generated subfield \(F\subset\mathbb C\) containing the coefficients, a transcendence basis \(T\) over \(\mathbb Q\) and a basis of \(F\) over \(K=\mathbb Q(T)\) of size \(e\).
Use the matrices of left multiplication in this basis and clear a fixed common nonzero polynomial denominator for \(A\).
This multiplies finite permutation ranks by \(e\), by restriction of scalars as in [C427](Yin_C_A0427_v1.md#reductions-and-finite-models).
The same is true of regular ranks by the approximation just used.
Whenever we enlarge \(F\), extend the original transcendence basis and take a basis over the compositum of the original field and the enlarged rational function field, times the original basis.
The original basis remains independent on adjoining algebraically independent variables.
Hence the matrices of the original coefficients are repeated blocks and the same denominator and row bounds for \(A\) work on all enlargements.

Replace a term's shift \(u\) on a cycle by \((1+z)^u\), using the representative \(0\le u<p^a\), keeping its base permutation.
The resulting matrix after coefficient replacement is
\[
                 P_a(z)\in M_{meN,neN}(\mathbb Z[T,z]).
\]
For a primitive \(p^j\)-th root \(\zeta\) put \(r_{a,j}=\operatorname{rank} P_a(\zeta-1)\) over \(K(\zeta)\).
This is independent of the chosen primitive root because the \(p\)-power cyclotomic polynomial stays irreducible over \(K\).
Indeed for \(j\ge1\) its translate by one is monic, reduces to a pure power modulo \(p\), and has constant term \(p\), giving irreducibility by the elementary prime divisibility test for monic factors, also over the valuation ring below.
Let \(S_{a,j}\) be the normalized complex rank in the model of \(G_j\) before coefficient replacement.
Diagonalizing each cyclic factor over \(\mathbb C\) **after** replacement and subtracting the sums for two successive depths gives
\[
 \frac{r_{a,0}}{eN}=S_{a,0},\qquad
 \frac{r_{a,j}}{eN}=\frac{pS_{a,j}-S_{a,j-1}}{p-1}
                     \quad(1\le j\le a).                         \tag{3}
\]
No equality of ranks at different primitive roots before replacement is required.
Consequently \(r_{a,0}/(eN)\rightarrow R_0\), the fixed-\(j\) limit for \(j\ge1\) is \(u_j=(pR_j-R_{j-1})/(p-1)\), and \(u_j\rightarrow R\).
Also the average of \(r_{a,j}/(eN)\) over \(1\le j\le a\) tends to \(R\), since (3) gives a uniform \(O(1/a)\) error from \(u_j\).

Put \(V=\mathbb Z[T]_{(p)}\), a discrete valuation ring with fraction field \(K\).
The valuation of an integral polynomial is the minimum of the \(p\)-adic valuations of its coefficients, by factoring out their common power of \(p\).
Set \(b=\lfloor a/2\rfloor\) and take \(a\ge2\).
At order \(k\ge1\) write
\[
 \begin{split}
       V_{b,k}&=(V/p^b V)[z]/(z^k),\\
       L_{a,k}&=\operatorname{length}_V\operatorname{im}
             (P_a:V_{b,k}^{neN}\rightarrow V_{b,k}^{meN}),\\
       J_{a,k}&=L_{a,k}/(bk eN).
 \end{split}                                                     \tag{4}
\]
We will show
\[
 \begin{split}
  \limsup_a J_{a,k}&\le R,\\
  \liminf_a J_{a,k}&\ge R_0,\qquad
  \liminf_a J_{a,k}\ge u_j-\frac{C_A p^j}{k}\quad(j\ge1).
 \end{split}                                                     \tag{5}
\]
The constant is uniform on the field enlargements just specified.
In particular this proves (1), and the two limits in \(a\) bounded in (5) both tend to \(R\) as \(k\rightarrow\infty\).

### Comparing lengths with ranks at roots of unity

For any integral matrix over a discrete valuation ring with uniformizer \(p\), the length of its image modulo \(p^b\) is
\[
                     \max_{s\ge0} (b s-\delta_s),                 \tag{6}
\]
where \(\delta_s\) is the smallest valuation of an \(s\)-rowed minor, \(\delta_0=0\) and vanishing minors have infinite valuation.
Indeed pivoting on an entry of smallest valuation clears its column and row by integral operations.
Repeating gives a diagonal form with nondecreasing valuations, whose first \(s\) valuations sum to \(\delta_s\) since invertible integral operations preserve the ideals of minors.
Each exponent \(d\) contributes \((b-d)_+\) to the length.
We use this calculation also over \(V[w]_{(p)}\) for an indeterminate \(w\).

### The upper bound on the truncation

For a polynomial matrix \(H(w)\) over \(V\), let \(l\) be its image length modulo \(p^b\) over \(V[w]_{(p)}\).
Its image over \((V/p^b V)[w]/(w^k)\) has \(V\)-length at most \(k l\).
Indeed filter the image by vanishing of the first \(d\) output degrees, \(0\le d\le k\).
For \(d<k\), take input columns giving generators of the degree-\(d\) coefficient module of this filtered image.
Lift the inputs to polynomials, form the full outputs, delete the terms of degree below \(d\), and divide by \(w^d\).
These deleted coefficients are multiples of \(p^b\), and \(w\) is a unit in \(V[w]_{(p)}\).
Thus the new polynomial columns modulo \(p^b\) lie in the image over that local ring.
Specializing these columns at \(w=0\) cannot increase length, by (6) and the minimum-coefficient valuation.
Their specializations generate the desired layer, so summing the bounds proves the assertion.

Apply this to \(H(w)=P_a(pw)\).
The substitution \(z=pw\) on the truncated output has kernel of length at most \(meN k(k-1)/2\) by its diagonal multipliers \(p^d\).
It takes the original image inside the substituted image.
Consequently
\[
                    L_{a,k}\le k l+meN k(k-1)/2.                  \tag{7}
\]
For \(1\le j\le a\), each \(s\)-rowed minor of \(P_a(z)\) is divisible by
\(\Phi_{p^j}(1+z)^{(s-r_{a,j})_+}\), where \(\Phi_{p^j}\) denotes the cyclotomic polynomial.
At every primitive root minus one, at least \(s-r_{a,j}\) rows of that minor can be made zero by constant row operations over the splitting field, giving the required order.
The conditions at all distinct roots combine, and monic division gives divisibility by the entire product in \(\mathbb Z[T,z]\).
Each \(\Phi_{p^j}(1+pw)\) is divisible by \(p\), so the minima in (6) for \(H\) satisfy
\[
                \delta_s\ge \sum_{j=1}^a (s-r_{a,j})_+
                     \ge a\bigg(s-\frac1a\sum_{j=1}^a r_{a,j}\bigg)_+ .
\]
Since \(b\le a\), this gives \(l\le (b/a)\sum_{j=1}^a r_{a,j}\).
Now (7) divided by \(bk eN\) and the average in (3) prove the first bound of (5).

### The lower bounds on the truncation

Fix \(j\ge1\), write \(q=p^j\), choose a primitive \(q\)-th root \(\zeta\) and set \(\lambda=\zeta-1\).
Let \(f=[K(\zeta):K]\) and take a square submatrix \(U(z)\) of size \(r=r_{a,j}\) whose determinant is nonzero at \(\lambda\).
The case \(r=0\) needs no estimate.
Put \(W=V[\zeta]\), free of rank \(f\) over \(V\) by monic division.
The cokernel of \(U(\lambda)\) on \(W^r\) has \(V\)-length at most \(f r\log_p C\) for a constant \(C>1\) depending only on the original cleared coefficient blocks of \(A\).
Indeed its determinant over \(V\) is the product over the \(f\) embeddings over \(K\), by diagonalizing multiplication by \(\zeta\) over a splitting field.
The product is a nonzero polynomial in \(\mathbb Z[T]\), also seen by taking the determinant on the integral power basis.
At each embedding the sum of absolute values of polynomial coefficients along a row of \(U(\lambda)\) is bounded by the fixed sum for the original group matrix, since the shifts become roots of unity.
Taking \(C\) larger than these bounds, determinant expansion and multiplication give coefficient sum at most \(C^{fr}\) for the product.
Thus its valuation is at most \(fr\log_p C\), proving the estimate by the diagonal calculation above.

Use now \(W\otimes_V V_{b,k}\).
The cokernel of \(U(z)\) there has \(V\)-length at least \(f(rbk-L_{a,k})\), since a submatrix cannot increase image length and base extension here amounts to \(f\) copies over \(V\).
As in [the fixed-root estimate of C427](Yin_C_A0427_v1.md#an-upper-bound-from-the-order-at-a-fixed-root-of-unity), filter this cokernel by powers of \(z-\lambda\).
Its power \(k+qb\) vanishes because \(\lambda^q\in pW\), by Frobenius modulo \(p\).
Each layer is a quotient of the cokernel on \(W^r\) at \(\lambda\), since constant columns times the corresponding power generate the layer and \(U(z)-U(\lambda)\) is divisible by \(z-\lambda\).
It follows that
\[
             \frac{r}{eN}\le J_{a,k}
                    +\min(m,n)\log_p C\left(\frac1b+\frac{q}{k}\right).
                                                                    \tag{8}
\]
For \(j=0\) use \(\lambda=0\), \(W=V\) and precisely \(k\) layers, omitting \(q/k\).
Taking \(a\rightarrow\infty\) in (8) proves the remaining bounds in (5).

### A ring for evaluating the truncated expressions

The comparison so far used no division ring for \(Q\).
We next explain how inverses at the quotient can be used without assuming that full asymptotic length gives an inverse over \(V/p^bV\).
For instance, multiplication by \(p\) has asymptotically full normalized length but cannot be inverted there even up to a map of negligible normalized length.

For a rectangular matrix \(Y\) over \(K\) and \(d\ge0\), set
\[
          l_d(Y)=\operatorname{length}_V
          \big((Y\Lambda+p^d\Lambda')/p^d\Lambda'\big),
            \qquad c(Y)=l_0(Y),
\]
where \(\Lambda,\Lambda'\) are the standard free \(V\)-lattices in the input and output.
Negative diagonal exponents are now allowed, and \(l_d(Y)=\sum_i(d-v_i)_+\) for its diagonal exponents \(v_i\), with zeros counted as infinite exponents.
One can first clear a common power of \(p\) to obtain the diagonal form.
All the lengths are subadditive under addition, and
\[
             l_d(YZ)\le
           \min\{l_d(Y)+c(Z),\,l_d(Z)+c(Y)\}.                       \tag{9}
\]
For the first inequality enlarge the input lattice of \(Y\) by the image of the input lattice under \(Z\), adding length \(c(Z)\).
For the second, apply \(Y\) to that latter image modulo \(p^d\) times the intermediate lattice.
Restoring the discarded part adds at most the length of the image of \(p^d\) times that lattice modulo \(p^d\) times the output lattice, which is \(c(Y)\).
Equivalently, insert \(Y(p^d\Lambda_{\rm mid})+p^d\Lambda'\) as an intermediate submodule in the output.

Form a ring \(H\) of sequences of \(eN\)-square matrices over \(K\) with \(c=o(beN)\), modulo those with \(l_b=o(beN)\).
Here and below \(a\rightarrow\infty\) along the chosen sequence.
Formula (9) makes this a unital quotient ring.
Fixed rectangular block matrices over \(H\) use the identical bounds on total lengths, by subadditivity and projection onto blocks.
Their normalized lengths \(l_b/(beN)\) are well defined up to \(o(1)\), even when a limit has not been specified.
They are invariant up to \(o(1)\) under left and right multiplication by invertible matrices over \(H\), by (9) applied also to the inverse.
A square matrix of size \(s\) over \(H\) with normalized length tending to \(s\) is invertible.
Indeed for representatives in diagonal form the negative exponents have total absolute value \(o(beN)\), so
\(\sum_i\min\{b,\max\{v_i,0\}\}=o(beN)\).
Invert the entries with \(v_i<b\), setting the others to zero, and undo the integral changes of basis in the inverse order.
The inverse so obtained has \(c=o(beN)\), and each product differs from the identity on just \(o(eN)\) diagonal coordinates up to integral changes of basis.

Use the fixed finitely generated part and field \(F\) as above, before clearing denominators.
The coefficient substitutions give a unital homomorphism
\[
                   F G\longrightarrow H[[z]],\qquad t\longmapsto 1+z .
                                                               \tag{10}
\]
Indeed each fixed scalar matrix repeated on \(N\) sites has \(c=O(N)\), and a term with shift \(u\) acts by the corresponding base permutation weighted by \((1+z)^u\).
At any fixed order the rules for sums of shifts are valid modulo \(p^b\), since
\[
          v_p\binom{p^a}{d}\ \ge a-v_p(d)\ge b
\]
for each fixed \(d\ge1\) and large \(a\), using \(\binom{p^a}{d}=(p^a/d)\binom{p^a-1}{d-1}\).
Thus \((1+z)^{p^a}=1\) at that order modulo \(p^b\).
For any fixed word relation the exceptional base sites have proportion tending to zero, by the tests at depth \(a\).
An integral matrix supported on these input sites has \(l_b=o(beN)\), and fixed coefficient factors preserve this by (9).
This proves (10) coefficient by coefficient.
Its value on \(A\), after multiplication by the fixed clearing scalar, has the coefficients of \(P_a(z)\) in \(H\).

The constant term factors through \(FQ\).
Every fixed matrix over \(FQ\) has normalized length there tending to its regular rank.
To see this clear denominators and choose a nonzero minor of full ordinary rank in the base model.
Its valuation is \(O(eN)\) by the same coefficient estimate as at \(\lambda=0\).
The diagonal formula bounds the difference between ordinary rank and \(l_b/b\) by \(O(eN/b)\).
The ordinary ranks divided by \(eN\) converge by JZ19, and the clearing scalar is a unit in \(H\) by (10).
In particular all square matrices of full quotient rank lift to invertible matrices in \(H[[z]]\), since their constant terms are invertible and the higher terms can be inverted successively.

### The role of first Tor

Return to the original \(G,Q\), with all the additional hypotheses.
Write \(S=\mathbb CQ\) and let \(B\) be the [universal localization](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) of \(\mathbb CG\) at all square matrices whose projections are invertible over \(D\).
Concretely adjoin matrix entries of formal two-sided inverses subject to the two inverse identities.
The element \(y=t-1\) is central in \(B\), since a matrix commuting with a scalar matrix also has its inverse commuting with it.
There is a surjection \(B\rightarrow D\), since every square matrix over \(S\) lifts and the actual rational closure over \(S\) equals \(D\) by the division property.
Denote the kernel by \(I\).
By the presentation, \(B/yB\) is exactly the universal localization \(S'\) of \(S\) at the matrices invertible over \(D\).
Put \(K_0=\ker(S'\rightarrow D)\).

The short exact sequence \(0\rightarrow K_0\rightarrow S'\rightarrow D\rightarrow0\) of left \(S\)-modules and (2) give an injection
\[
                        D\otimes_S K_0\longrightarrow D\otimes_S S'.
\]
For a right and a left \(S'\)-module, tensoring over \(S\) already balances every inverse matrix entry.
Indeed the balancing equations for a square matrix over \(S\), applied to a row and a column, give the equations for its inverse by replacing the row and column by their products with the inverse.
Using rows and columns each supported on a single coordinate gives the entrywise assertion.
Thus both tensor products may be taken over \(S'\).
The map is then the zero map from \(K_0/K_0^2\) to \(D\).
Hence \(K_0=K_0^2\), giving
\[
                     I=y B+I^2,\qquad I=y B+I^k\quad(k\ge1).     \tag{11}
\]
The second equality follows by taking powers modulo \(y B\).
Consequently it also suffices to assume \(K_0=K_0^2\) directly instead of (2).

In \(B/I^k\) the ideal \(I/I^k\) is nilpotent, generated by the central element \(y\), with division ring quotient \(D\).
Every element with nonzero residue is a unit, by lifting an inverse and using the finite geometric series on both sides.
Any nonzero entry is \(y^d\) times a unit for a maximal \(d<k\).
Choose an entry with smallest such exponent among the entries of the matrix.
It can be moved to the first position and normalized to \(y^d\).
Every other entry is a multiple of \(y^d\) on both sides, so invertible row and column operations clear the remaining first column and first row.
Induction transforms \(A\) into a rectangular diagonal matrix with nonzero entries
\[
                         y^{d_1},\ldots,y^{d_s},\qquad 0\le d_i<k,
                                                                  \tag{12}
\]
where the list can depend on \(k\).

### Evaluation of the finite identities

For a fixed \(k\), take a finite set of identities in \(B\) witnessing (12) modulo \(I^k\), including inverses of the two transformation matrices modulo \(I^k\).
Write the errors as finite sums of products of \(k\) elements of \(I\).
Each equality in the presented ring \(B\) uses only finitely many of the defining inverse relations, since its difference belongs to the ideal they generate.
Hence all expressions, relations and witnesses take place over one finitely generated subgroup containing \(t\) and one finitely generated field \(F\) as above, after enlarging each if necessary.
In particular the tests of zero residue are still true in \(D\), and every inverse relation used has full quotient rank on this subgroup.
For any finite collection of orders the same choices can be made simultaneously.
There is no assertion that (2) descends to these subgroups or fields.

Under (10), all formal inverses used can be evaluated.
Each chosen element of \(I\) has zero constant term after evaluation.
Here are details to justify this last assertion even if the localization \(S'\rightarrow D\) is not injective.
At the constant term each expression is a finite sum of products of entries of \(FQ\) and entries of inverses of full square matrices over \(FQ\), with \(Q\) here restricted to the projected subgroup.
Write it as \(U V_0^{-1} W\) with \(U,V_0,W\) over that group ring and \(V_0\) square of full rank.
Single entries use coordinate rows and columns or the identity denominator, sums use direct sums, and products use the inverse of
\[
               \begin{pmatrix} V_1&-W_1 U_2\\0& V_2\end{pmatrix}
\]
between the outside row and column supported on the first and second blocks respectively.
These identities hold both in \(D\) and in \(H\).
Since \(U V_0^{-1} W=0\) in \(D\), the bordered matrix
\[
                      \begin{pmatrix}V_0&W\\ U&0\end{pmatrix}
\]
has regular rank equal to the size of \(V_0\), by elimination over the actual division ring inside the affiliated algebra.
In \(H\) the same bordered matrix has that limiting normalized length by the constant-term calculation.
Eliminating \(V_0\) there preserves normalized length up to \(o(1)\), and lengths add on block diagonals.
The remaining entry has normalized length tending to zero and so vanishes in \(H\).

It follows that every error from \(I^k\) vanishes in \(H[z]/z^k\).
There (12) holds with invertible transformations and \(y\) replaced by \(z\).
Represent this truncated ring by multiplication on the coefficient columns of powers \(1,z,\ldots,z^{k-1}\), giving matrices over \(H\).
A diagonal entry \(z^{d_i}\) gives \(k-d_i\) identity blocks up to permutations.
The clearing scalar is a unit and (9) makes the transformations length preserving in the limit.
We obtain
\[
                    \lim_a kJ_{a,k}= \sum_{i=1}^{s}(k-d_i)
                                        =:\lambda_k .              \tag{13}
\]
Reduction to any order \(1\le h\le k\) gives \(\lim_a hJ_{a,h}=\sum_i(h-d_i)_+\) in these same models.
Comparing two diagonalizations in a common finite choice of coefficients and subgroup shows that the right side is exactly \(\lambda_h\), independent of every choice.
Indeed both expressions give the normalized length of the very same matrices at order \(h\) there.
For arbitrary complex coefficients (5) remains uniform in \(k\) by the repeated-block choice for the fixed input \(A\).

Set \(\lambda_0=0\).
At any finite order \(k\) the differences \(\lambda_h-\lambda_{h-1}\) for \(1\le h\le k\) count the exponents \(d_i<h\) in (12).
They are nondecreasing integers bounded by \(\min(m,n)\).
Thus the full sequence of differences is eventually a constant integer \(l\), and \(\lambda_k/k\rightarrow l\).
Using (5) and (13) gives
\[
                  l\le R,\qquad l\ge u_j\quad(j\ge1),\qquad
                  \operatorname{rk}_G A=R=l.
\]
Torsion-freeness follows from that of the kernel and quotient.
This proves the statement.

### Scope of the test

The comparison uses towers of finite central quotients at a fixed prime.
The finite approximations are permutation actions of a free generating alphabet, with the relations satisfied on a proportion tending to one.
They need not come from representations of the group.
For example it suffices to have a descending sequence of finite-index normal subgroups of \(G\) meeting the center generator subgroup in \(\langle t^{p^{a_i}}\rangle\) with \(a_i\rightarrow\infty\), and \(Q\) sofic.
Indeed the image of the corresponding subgroup in \(G_{a_i}\) embeds in \(Q\), and the quotient by that image is finite.
For this observation one can construct the models directly.
Use the finite quotient of \(G\) by the subgroup, on which the image of \(t\) has exact order \(p^{a_i}\), and take its product with an approximation of the projection to \(Q\).
Words trivial in \(G_{a_i}\) fix almost every point on both factors, and all nonidentity words with trivial projection are detected on the finite factor.
The tower hypothesis is formulated only in terms of soficity.

The [extension theorem of C399 v3](Yin_C_A0399_v3.md#conclusions) already handles every such extension over a quotient in \(\mathcal Q^+\), with neither the tower nor (2).
For [graphs in C398](Yin_C_A0398_v1.md#applications), the localization at the level of the complex group ring follows under the specified vertex localization and edge support hypotheses.
The Tor calculation over the graph of regular coefficient rings alone in [C399 v4](Yin_C_A0399_v4.md#the-two-operations) is over a different base ring and does not by itself establish (2).
Without (11) the comparison still gives (1) and (5), but the reduction to powers of \(t-1\) is missing.
No implication from soficity of \(G\) alone to the required quotient models is used.

A research agent for Yin developed this argument for the nonsplit central case left by [C428](Yin_C_A0428_v1.md#the-kernel-detected-by-unipotent-representations).
A bounded search on 2026-12-13 for strong Atiyah under central extensions, twisted ranks on sofic groups, universal localization and cyclic quotient approximations led back to the [sofic approximation theorem](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), [the split Taylor argument](Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) and the graph results just distinguished.
The local source records provide the inputs at the stated scope.
The search did not supply the nonsplit rank comparison or an automatic first Tor assertion, and no priority claim is made.

## Assessment history

### Decision central-cyclic-towers

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:50 |
| status | open |
| reason | The length estimates, the evaluation of localizations and the transfer of integrality require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Soficity, the quotient comparison, the two limits in (5), the first Tor and idempotent-ideal hypotheses, integrality, the domain and deletion. |
| argument | [Proof](#argument) | Whole proof including (1)–(13), the finite-index sufficient condition, all changes of field, finite choices, and the scope comparison. |
| dependency | [Sofic approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 and Corollary 1.4 for complex matrices on permutation models and in marked limits. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported ranks in the reductions and consequences. |
| dependency | [Taylor comparison](Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Scalar replacement, comparison of fixed roots and the filtration of cokernels, with the cyclic nonsplit estimates supplied here. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for complex strong Atiyah on a torsion-free group. |
| dependency | [Matrix localization](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Convention for universal inverses and comparison with the actual division ring. |
| dependency | [First Tor of a localization](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 only in the sufficient case of universal localization. |
| dependency | [The unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion on finitely generated torsion-free subgroups with integral ranks. |
| support | [Prior extensions](Yin_C_A0399_v3.md#conclusions) | Scope comparison for the quotient class there. |
| support | [Graph localization](Yin_C_A0398_v1.md#applications) | Comparison of localization over a group ring with localization over a graph of regular coefficient rings. |
| support | [Graph coefficient rings](Yin_C_A0399_v4.md#the-two-operations) | Base ring of the existing Tor vanishing result. |

### Decision reviewed-central-cyclic-towers

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:59 |
| status | proved |
| reason | The independent review verifies the simultaneous models, both length bounds and the evaluation of all localization identities on fixed truncations, including the first Tor condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Soficity, the quotient comparison, the two limits in (5), the first Tor and idempotent-ideal hypotheses, integrality, the domain and deletion. |
| argument | [Proof](#argument) | Whole proof including (1)–(13), the finite-index sufficient condition, all changes of field, finite choices, and the scope comparison. |
| dependency | [Sofic approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 and Corollary 1.4 for complex matrices on permutation models and in marked limits. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported ranks in the reductions and consequences. |
| dependency | [Taylor comparison](Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Scalar replacement, comparison of fixed roots and the filtration of cokernels, with the cyclic nonsplit estimates supplied here. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for complex strong Atiyah on a torsion-free group. |
| dependency | [Matrix localization](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Convention for universal inverses and comparison with the actual division ring. |
| dependency | [First Tor of a localization](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 only in the sufficient case of universal localization. |
| dependency | [The unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion on finitely generated torsion-free subgroups with integral ranks. |
| support | [Prior extensions](Yin_C_A0399_v3.md#conclusions) | Scope comparison for the quotient class there. |
| support | [Graph localization](Yin_C_A0398_v1.md#applications) | Comparison of localization over a group ring with localization over a graph of regular coefficient rings. |
| support | [Graph coefficient rings](Yin_C_A0399_v4.md#the-two-operations) | Base ring of the existing Tor vanishing result. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0373_v1.md#finding) | Whole result, proof, limits, sufficient hypotheses and comparisons with the earlier graph results. |

## Current assessment

[Selected decision](#decision-reviewed-central-cyclic-towers)
