---
author: Yin
---
# One random permutation model for all coefficient fields

Choose independent uniform permutations for the generators of a free group.
With probability tending to one exponentially fast, they compute the greatest rank within a prescribed error on every matrix of bounded complexity, simultaneously over all fields.
The field and all coefficients may be chosen after seeing the permutations.

I developed this comparison of exact points on 21 December 2026 UTC for Yin in applying [A0009](../tasks/Yin_T_A0009_v2.md#decision-reviewed-intrinsic-spectrum) to [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
At a fixed prime the passage from one finite field to varying coefficients uses orders of vanishing in a finitely generated algebra.
For increasing characteristic we use mixed matrices on independent tensor positions, following [C997](Yin_C_A0997_v1.md#two-representations) and [C1001](Yin_C_A1001_v1.md#the-two-tests), with a separate finite-dimensional proof.

## Statement

### Uniformity before the coefficients are chosen

Fix positive integers \(g,k\), let \(F\) be free on \(x_1,\ldots,x_g\) and let \(K\) range over all commutative fields.
Write \(r_K\) for the greatest normalized Sylvester rank on \(K[F]\) extending ordinary rank on \(K\), as in [C1125](Yin_C_A1125_v1.md#uniform-finite-tests).
For a tuple \(P\) of \(g\) permutations of \(N\) objects substitute their permutation matrices.
Define
\[
           d_K(P)=\sup_Z \left(r_K(Z)-
                         \frac{\operatorname{rank}_K Z(P)}{N}\right)
\]
where \(Z\) ranges over matrices with at most \(k\) rows and columns and word lengths at most \(k\), allowing inverses.
The differences are nonnegative by greatestness.
The rank \(r_K\) is integer-valued by [C1125 (2)](Yin_C_A1125_v1.md#formula-and-dependence-on-the-coefficient-rank).

For every \(\epsilon>0\) the following hold.

1. For independent uniform permutations there are \(c,C>0\) depending only on \(g,k,\epsilon\) with
   \[
          \boxed{\quad
           \Pr\{\text{some field }K\text{ has }d_K(P)>\epsilon\}
                                     \le C e^{-cN} .\quad}           \tag{1}
   \]
   Almost surely the errors tend to zero uniformly in the field and the coefficients, for every fixed \(k\) at once.
   This holds under any coupling across \(N\).
2. There are an integer \(l\) and a finite list of finite fields such that the following two tests suffice deterministically for \(d_K(P)\le\epsilon\) in **all** fields.
   Every nonempty reduced word of length at most \(l\) must fix at most \(N/l\) sites.
   Each field on the list must have error at most \(\epsilon/2\).
   These are finite tests since the coefficient slots are bounded in number.
3. For any deterministic sequence of permutation tuples for which each nonidentity word eventually fixes a proportion tending to zero, one has \(d_{K_n}(P_n)\rightarrow0\) if the characteristics tend to infinity, counting characteristic zero as infinity.
   Along such a sequence, convergence for every fixed finite field separately is equivalent to convergence uniformly over all fields.
   In particular the latter equivalence holds for regular quotients in which each nonidentity word eventually survives.

We do not deduce the small characteristic tests for arbitrary deterministic sequences just from their word traces.

### Limits on a sofic group

Let \(G\) be a marked quotient of \(F\), and let \(P_n\) on \(N_n\) sites approximate it in trace.
This means that the proportion of sites fixed by each word tends to one or zero according as that word is or is not the identity in \(G\).
Let \(K_n\) have characteristics tending to infinity as in part 3.
Fix any rectangular matrix \(Z(z)\) of words in \(F\) with entries depending polynomially with integer coefficients on finitely many scalar slots \(z\).
Suppose \(z_n\) over \(K_n\) and \(z_*\) over \(\mathbb C\) satisfy
\[
  \text{for each } f\in\mathbb Z[z],\qquad
          f(z_n)=0\ \Longleftrightarrow\ f(z_*)=0
                         \quad\text{eventually}.
\]
Then
\[
                 \frac{\operatorname{rank}_{K_n} Z(z_n)(P_n)}{N_n}
                    \ \longrightarrow\
                  \operatorname{rk}_G Z(z_*) ,
\]
using regular rank with summed trace on the right.
Every sequence of scalar choices has a subsequence of this kind for some complex tuple.

Consequently, for a positive integer \(d\), all complex group ring ranks on \(G\) lie in \(d^{-1}\mathbb Z\) if and only if on one such permutation approximation the normalized ranks approach this lattice uniformly in the field coefficients at each fixed word bound and matrix size as the index and characteristic tend to infinity.
For the reverse implication it suffices to test all finite fields of arbitrarily large prime characteristics, in the sense of a uniform bound once both index and characteristic are large.
In particular one can test \(d=1\) for torsion-free \(G\) or the least common multiple of the orders of finite subgroups for \(G\) of bounded torsion.

### A uniform specialization statement

For a fixed prime \(p\) and fixed \(s\) let \(z=(z_1,\ldots,z_s)\) vary in arbitrary fields of characteristic \(p\).
For \(D\ge1\) and \(\delta>0\) there is a finite list of polynomials in \(\mathbb F_p[z]\) such that tuples with the same zero tests on the list satisfy
\[
        \big|\operatorname{rank} A(z)-\operatorname{rank} A(z')\big|
                                  \le\delta n                       \tag{2}
\]
for **all** matrices over \(\mathbb F_p[z]\) with both sizes at most \(n\), of total degree at most \(D\) in each entry, simultaneously for all \(n\).
The two ranks use the respective fields.
Every occurring test pattern has a representative in a finite field.
No bound on row sparsity is needed for (2).

## Argument

### Fixed characteristic

Let \(I\) be a prime ideal in \(\mathbb F_p[z]\), put \(R=\mathbb F_p[z]/I\) and \(L=\operatorname{Frac} R\), and use \(z_j\) also for their images.
We first construct finitely many zero and nonzero tests true at this generic tuple so that every passing tuple has rank loss at most \(\delta n\) compared with it.
Ranks cannot increase once the tuple satisfies \(I\).
It takes only finitely many tests to ensure this.
Indeed the leading monomials of an ideal in graded lexicographic order are generated by finitely many under divisibility, and subtraction of matching multiples then gives finite generation.
For the monomial assertion every infinite sequence of nonnegative exponent vectors has two in order, by taking a nondecreasing subsequence in one coordinate at a time.
An infinite sequence successively outside the previous upward closures is therefore impossible.

Select \(u_1,\ldots,u_d\) from the coordinates so their monomials \(u^\beta\), \(0\le\beta_i<p\), are a basis of \(L\) over \(L^p\).
Indeed start with \(L^p\) and adjoin coordinates outside the preceding field.
Each increases degree by \(p\), since its \(p\)-th power is already present and a proper nonconstant monic divisor of \(T^p-a^p\) has next coefficient \(-j a\) with \(1\le j<p\).
For each \(\gamma\) with \(0\le\gamma_i<p\) write
\[
                  z^\gamma=\sum_\beta u^\beta
                         (g_{\gamma\beta}/h)^p
\]
with a single nonzero denominator \(h\) and polynomial numerators in \(R\).
Fix representatives and let \(C_0\) bound the degrees of the numerators.
Work on \(h\ne0\).
Every polynomial \(f\) of degree \(b\) then has
\[
                 h^p f=\sum_\beta u^\beta f_\beta^p,
                 \qquad \deg f_\beta\le b/p+C_0                    \tag{3}
\]
in \(R\), by separating the exponents modulo \(p\).
If \(f\ne0\) in \(R\), some \(f_\beta\ne0\) in \(R\).

Suppose the tuple of a passing point is \(\alpha\) in an algebraically closed field \(K\), enlarging the field if necessary.
In \(K\otimes_{\mathbb F_p} R[1/h]\) let \(\mathfrak m\) be the ideal generated by the \(z_i-\alpha_i\).
For \(f\) as in (3) and an integer \(m\ge0\),
\[
 f\in\mathfrak m^{m}\ \Longrightarrow\
       f_\beta\in\mathfrak m^{\max(0,\lfloor m/p\rfloor-s)}
                     \quad\text{for all }\beta .                   \tag{4}
\]
Indeed \(R[1/h]\) is free over its \(p\)-th powers on the displayed monomials in \(u\), by the basis over the field and (3), clearing powers of \(h\) in multiples of \(p\).
After tensoring with \(K\) the same decomposition holds over \(K\otimes R[1/h]^p\).
The map from the full algebra onto this coefficient algebra by Frobenius is bijective, since \(K\) is perfect and Frobenius identifies \(R[1/h]\) with its \(p\)-th powers.
In a product of \(m\) coordinate differences one can extract at least \(\max(0,\lfloor m/p\rfloor-s)\) factors of the form \((z_i-\alpha_i)^p\), by grouping equal coordinates.
Hence each coefficient in the basis belongs to that power of the image of \(\mathfrak m\) under Frobenius.
This applies also after multiplication by \(h^p\), proving (4).

Take a minor \(f\) of the generic rank \(r>0\) nonzero in \(R\).
It has degree at most \(Dn\).
If the rank drops by \(m>\delta n\) at \(\alpha\), then \(f\in\mathfrak m^m\).
In the determinant expand each column as its value at \(\alpha\) plus the difference.
Every term with more than \(r-m\) value columns vanishes, and every difference column costs one factor of the ideal.

Iterate (3) and (4), retaining a coefficient nonzero in \(R\) at each step.
After \(j\) steps its degree is at most \(Dn/p^j+2C_0\) and its order of vanishing is at least \(m/p^j-2(s+1)\), by summing geometric series.
Take the largest \(j\ge0\) with \(p^j\le m/(2s+3)\), using \(j=0\) also when \(m<2s+3\).
The resulting polynomial vanishes at \(\alpha\) and has degree at most
\[
                        Dp(2s+3)/\delta+2C_0 .
\]
This follows directly from \(m\ge1\) if no step was used.
Include nonvanishing of every polynomial of at most this degree nonzero in \(R\) among the tests.
There are finitely many over \(\mathbb F_p\).
This contradiction bounds all rank losses on that neighborhood of \(I\).

Prime ideals form a compact space for pointwise membership, since all ideal and primality conditions are closed in the product of the two-element spaces.
Here one can also extract subsequences by diagonal selection over the countable polynomial ring.
Use a finite subcover by the neighborhoods just found.
Two tuples agreeing on the combined tests share one such neighborhood, so both ranks lie between its generic rank and that rank minus \(\delta n\).
This proves (2).

To realize a finite test pattern at a finite field, start with any realizing tuple and take its finitely generated field over \(\mathbb F_p\).
This is a finite extension of a rational function field in a maximal algebraically independent subset of the coordinates.
Use the matrices of multiplication in a basis over the rational function field, including the inverses of all required nonzero polynomial values.
Evaluate the independent variables in an algebraic closure of \(\mathbb F_p\) avoiding the finitely many denominators, possible by infinitude and univariate root counting in succession.
The matrices still commute, and all required zero and inverse identities persist.
A common eigenvector exists by taking an eigenspace and continuing inside it with the other commuting operators.
Its eigenvalues give the required tuple, contained in a finite subfield since they are finitely many algebraic elements.

For the bounded word matrices in the statement, use a coefficient slot for each entry and each word on the fixed ball, padding with zero rows and columns if needed.
All entries of a permutation evaluation are linear in the slots over the prime field.
Apply (2) with \(n=kN\) and \(\delta k\le\epsilon/4\).
Thus the ranks divided by \(N\) vary by at most \(\epsilon/4\) on each pattern.
The same is true of \(r_K\) by [the uniform finite models of C1125](Yin_C_A1125_v1.md#uniform-finite-tests) and passage to the limit.
For this characteristic, testing error at most \(\epsilon/2\) on the finitely many representative fields suffices.

### Scalar tests in large characteristic

We give the finite matrix argument for passing to arbitrarily large characteristics.
Use algebraically closed fields, since scalar extension does not change ordinary matrix ranks.
Consider a fixed finite list of polynomial matrices \(T_i\) in \(s\) scalar variables over the same field.
The degrees and list length are bounded.
For each index let \(n_i\) be a positive normalizing integer, with both matrix sizes at most \(b n_i\) for a fixed \(b\), and take signs \(\eta_i\in\{1,-1\}\).
Write \(\nu\) for ordinary nullity.
We use
\[
                         \sum_i\eta_i\,\nu(T_i)/n_i .               \tag{5}
\]
The following reduction applies along a sequence in characteristics tending to infinity.
If the absolute value of (5) stays bounded away from zero at some choices of all the scalar slots, the same is true after eliminating the last slot with a fixed construction and retaining the other choices.
The new signed sum uses ordered pairs \(i,j\), with normalization \(n_i n_j\) and signs \(\eta_i\eta_j\) times signs independent of \(i,j\).
Every new matrix uses just signed coefficients of the old matrices, identities, zeros, transpose, and two independent tensor positions.
In particular its degree bound in the remaining slots stays fixed.

To prove this, linearize in the last slot \(z\) to pencils \(A_i-z B_i\).
For degree at most \(d\ge1\) introduce \(x_l=z x_{l-1}\), \(1\le l<d\), and use the final equation \(\sum_{l<d}T_{i,l}x_l+zT_{i,d}x_{d-1}=0\) for coefficients \(T_{i,l}\) of \(z^l\).
Nullity is unchanged, and the sum of input and output dimensions is at most \(b' n_i\) for a fixed \(b'\).

We recall the elementary block facts for a pair of arrows \(A,B:U\rightarrow V\) in any algebraically closed field.
Decompose it into indecomposables by taking common direct sums until no further splitting is possible.
For such a block its nullity at any \(z\) is at most one.
Among blocks of total dimension at most \(m\) only a bounded number of isomorphism classes can have nonzero nullity at that particular \(z\), with bound depending only on \(m\).
Here are details.

* With a nonzero polynomial kernel choose a shortest chain
  \(u_0,\ldots,u_l\) from a polynomial vector for \(A-zB\).
  Thus \(Au_0=Bu_l=0\), \(Au_j=Bu_{j-1}=v_j\) for \(1\le j\le l\), and \(u_0\ne0\).
  For \(l=0\) split off a common kernel line.
  Otherwise choose forms \(h_1,\ldots,h_l\) on \(V\) with \(h_i A=h_{i+1}B\) for \(i<l\), \(h_1(v_1)=1\).
  Such forms exist because \((v_1,0,\ldots,0)\) is outside the image of
  \[
               (y_1,\ldots,y_{l-1})\longmapsto
                       (A y_i-B y_{i-1})_{i=1}^l,\quad y_0=y_l=0 .
  \]
  Membership would give the shorter chain \(u_0,y_1,\ldots,y_{l-1}\).
  The relations and the two endpoints give \(h_i(v_j)=\mathbf1_{i=j}\) by shifting indices together.
  The forms \(h_1 B,h_1 A,\ldots,h_l A\) are dual to the \(u_j\).
  Together the two lists of forms give a retraction of the chain, since they commute with the arrows in these bases.
  Thus it is the entire indecomposable.
  It has nullity one at every scalar and one type for each \(l\).
* A chain for the transpose gives the dual blocks with zero nullity at every scalar.
  Otherwise both kernels over the rational function field vanish by clearing denominators.
  The pair is square and \(A-cB\) is invertible for some \(c\).
  On changing output basis the pair becomes \(I+cT,T\) with \(T=(A-cB)^{-1}B\).
  An indecomposable \(T\) is one Jordan block.
  Indeed the kernel and image of a sufficiently high power of \(T-\lambda I\) split the space for an eigenvalue \(\lambda\), so \(T-\lambda I\) is nilpotent.
  A longest chain for this nilpotent operator splits off by taking a form equal to one on the last chain vector and zero on the earlier ones, and composing it with successive powers of the operator.
  If \(T\) is singular the pencil has zero nullity at every finite scalar.
  Otherwise the pair is equivalent to \(T^{-1}+cI,I\), with the first arrow again an indecomposable endomorphism.
  It contributes one only at its eigenvalue and has just one isomorphism class for that eigenvalue and size.

For two pencils put
\[
      d_{ij}(S,T)=(A_j S-T A_i,\ B_j S-T B_i),
          \qquad S:U_i\rightarrow U_j,\quad T:V_i\rightarrow V_j .
\]
Its kernel consists of morphisms.
Pair it with the reverse kernel by \(\operatorname{Tr}(S'S)+\operatorname{Tr}(T'T)\).
The ordinary rank \(a_{ij}\) of this pairing is
\[
       a_{ij}=\sum_C m_{i,C}m_{j,C}
                     \mathbf1_{\dim C\ne0\ \mathrm{in\ the\ field}}, \tag{6}
\]
where \(m_{i,C}\) is the multiplicity in the chosen decomposition and \(\dim C\) is the total dimension.
Indeed for nonisomorphic indecomposables a composite is noninvertible, since invertibility would give a splitting.
A noninvertible endomorphism of an indecomposable is nilpotent by the same kernel and image argument applied at the two spaces.
Hence its trace is zero.
For an isomorphic pair identify the two blocks.
Every endomorphism is a scalar times the identity plus a nilpotent by subtracting an eigenvalue on the direct sum.
In products all terms containing a nilpotent factor are noninvertible endomorphisms and have trace zero.
Thus the pairing has rank one if the identity has nonzero trace, and zero otherwise.
Blockwise pairing now proves (6).

In the entry bases dual to each other for this trace pairing,
\[
       a_{ij}=\nu(d_{ij})+\nu(d_{ji}^{\mathsf T})
          -\nu\begin{pmatrix}d_{ij}&0\\-I&d_{ji}^{\mathsf T}\end{pmatrix}.
\]
Indeed project the block kernel onto its first variable.
This gives the part of \(\ker d_{ij}\) in the image of \(d_{ji}^{\mathsf T}\), which is the radical on the first side, and the remaining kernel is \(\ker d_{ji}^{\mathsf T}\).
The matrices have the asserted tensor form by writing left and right multiplication in coordinate bases.

Consequently the next signed sum is
\[
  \sum_{i,j}\frac{\eta_i\eta_j a_{ij}}{n_i n_j}
    =\sum_{C:\,\dim C\ne0\ \mathrm{in\ the\ field}}
              \left(\sum_i\eta_i m_{i,C}/n_i\right)^2 .              \tag{7}
\]
The right side uses ordinary real squares of signed normalized multiplicities.
Fix a lower bound \(\theta>0\) on the absolute value of (5).
Blocks of total dimension greater than \(m\) contribute at most \(b'\) times the list length divided by \(m\) to its absolute value, since each has nullity at most one at \(z\).
Choose \(m\) making this less than \(\theta/2\).
In characteristic zero or greater than \(m\) every smaller block is detected by (7).
Only boundedly many of their types contribute at \(z\).
Cauchy–Schwarz gives a positive lower bound on (7) independent of the matrices and of the scalar choices.
This proves the reduction.

### Eliminating a discrepancy between permutation tuples

Call a sequence of permutation tuples separating in trace if the proportion of fixed sites tends to zero for each nonempty reduced word.
Let \(P_n,Q_n\) be two sequences approximating the same marked group \(G\) in trace, on possibly different numbers of sites.
Let the characteristics of \(K_n\) tend to infinity as in the statement.
We claim that the difference of the two normalized \(K_n\)-ranks on any of the indicated word matrices tends to zero uniformly in the coefficients.

Otherwise choose witnesses with a difference bounded away from zero along a subsequence.
Pad to fixed size and write a separate scalar slot for each entry and each word.
Use the two tuples as the list in (5) with signs \(+1,-1\) and normalization by their respective numbers of sites.
The signed normalized nullity is the negative of the rank difference, since the normalized widths agree.
Pass to the algebraic closures to use the reduction.

After eliminating all \(s\) slots we have a fixed signed list of integral word matrices over a direct product of \(2^s\) copies of \(F\).
More explicitly, each resulting matrix template is evaluated at every assignment of \(P_n\) or \(Q_n\) to those positions on the tensor product of the site spaces.
Take nullity divided by the product of those site counts, with sign equal to the sign of the template times the product of the assigned signs.
This description follows inductively.
Linearization introduces only coefficient blocks and identities.
In \(d_{ij}\), left multiplication uses one of the two tuples and right multiplication uses the transpose on the other tensor position.
Use the entry identification of a space of rectangular maps with the target tensored with the dual of the source.
Order the dual bases for \(d_{ji}\) by the trace pairing in the same site order as \(d_{ij}\).
Interchanging the two positions for the reverse maps identifies the two orders and makes the connecting identity an ordinary identity.
Transposition reverses words and inverts the permutation letters.
Row and column permutations grouping the fixed block labels outside the site spaces leave the ranks unchanged.
Thus for each choice of the preceding two templates and one of the three nullities, the new template and its own sign are independent of every assignment of the tuples.
All assignments occur by taking all ordered pairs.
The reduction implies that the resulting signed sum stays bounded away from zero.

For any one of these integral templates, normalized ranks in \(K_n\) and over \(\mathbb C\) differ by a quantity tending to zero, uniformly in the assignments.
Indeed row norms are at most a fixed \(B\ge1\) by the absolute coefficient sums.
If the rational rank is \(r\), take a nonzero minor of that size, with absolute value at most \(B^r\) by the volume bound for its rows.
A rank drop of \(l\) modulo a prime \(p\) makes that minor divisible by \(p^l\), by row reduction modulo \(p\) and lifting row operations with determinants prime to \(p\).
Thus the drop is at most \(r\log B/\log p\).
In characteristic zero the ranks are equal.

Over \(\mathbb C\) the normalized ranks converge for every assignment to the same value for that template, its regular rank on the corresponding product of copies of \(G\).
Indeed the joint word traces factor across tensor positions and converge to the product trace, even when the same permutation tuple is used at several positions.
This gives a finite permutation approximation of that product.
Apply [C974, part 1](Yin_C_A0974_v1.md#local-comparison), or [C1128 (1)](Yin_C_A1128_v1.md#tensor-products-with-free-groups) when \(G=F\).
The same is true of nullities.
The product of the signs sums to zero over all assignments, contradicting the lower bound.
This proves the comparison.

For \(G=F\) take as \(Q_n\) the finite regular models of [C1125 (1)](Yin_C_A1125_v1.md#uniform-finite-tests) with \(j=n\) at any one fixed auxiliary prime.
They are separating in trace.
Indeed the regular complex rank of \(1-w\) is one for each nonidentity \(w\in F\), since a nonempty cyclically reduced word has nonempty powers and a square summable vector fixed along infinite orbits is zero.
By C1128 this is the greatest rank and by C1125 the ranks at the regular models tend to it.
Thus \(w\) eventually survives and has zero fixed sites there.
C1125 also compares these models to \(r_{K_n}\) uniformly in all coefficients.
This proves the assertion in increasing characteristic.

It follows that for the given error there are \(l\) and \(p_0\) such that the word test in part 2 alone suffices for characteristic zero or \(p>p_0\).
Otherwise take failures for \(l=p_0\rightarrow\infty\), contradicting the preceding result.
For each remaining prime use the finite list from (2).
This proves parts 2 and 3.

### Identifying the limit at moving slots

The mixed comparison also applies to a fixed polynomial dependence on the slots, by treating the individual word coefficients as independent before specializing.
Given \(P_n\) approximating \(G\) and the tuples in the statement, compare \(P_n\) to \(P_j\) in the same field \(K_n\) with the same slots \(z_n\).
For every tolerance the two normalized ranks agree within that tolerance for all sufficiently large \(n,j\).
Indeed failure would give two subsequences of models tending to the same marked group, contradicting the comparison.

Fix a sufficiently large \(j\).
The rank at \(P_j\) with the moving coefficients eventually equals its complex value at \(z_*\) by the finitely many minor tests.
The latter normalized values tend to the regular rank of \(G\) as \(j\) increases by [C974](Yin_C_A0974_v1.md#local-comparison).
This proves the asserted limit.

To obtain such a tuple after passage to a subsequence, stabilize the countably many polynomial zero tests by diagonal selection.
The polynomials eventually zero form a prime ideal disjoint from the nonzero integers.
The fraction field of the quotient embeds into \(\mathbb C\), by choosing a finite algebraically independent tuple over \(\mathbb Q\) there and extending over the remaining algebraic generators.
This gives \(z_*\).
It also proves the forward lattice assertion by contradiction using any sequence of violations.

Conversely every complex tuple has matching finite field choices in characteristics tending to infinity.
For any finite set of tests repeat the matrix of multiplication argument after (4), now with a finite extension of a rational function field over \(\mathbb Q\).
First clear denominators in the identities and representations.
At all sufficiently large primes the finitely many nonzero denominator polynomials remain nonzero as polynomials.
Specialize away from them over the algebraic closure of the prime field and use a common eigenvector as before.
Taking increasing finite lists and increasing primes proves the assertion.
The lattice is closed, so the limit comparison proves the reverse implication.

### Random tuples

At each fixed finite field there are only finitely many matrices to test, and [C1132 (4)](Yin_C_A1132_v1.md#the-linear-case) gives an exponential bound for the failure of any fixed positive error, absorbing the polynomial prefactor by decreasing the exponent.
Use this for the finite list in part 2.

For clarity, the failure probability of the fixed word test is also exponentially small.
For a fixed reduced word of positive length \(b\), follow its successive steps from a given site.
Until the first collision, each step asks a fresh permutation value or inverse value, since the immediate reverse is excluded.
Thus for \(N>b\) the probability of a fixed site is at most \(b(b+1)/(N-b)\), by summing collision probabilities.
The expected count of fixed sites is bounded in \(N\) for this word.

Expose the \(g\) permutations one entry at a time.
Two choices for the next image have completions in bijection by interchanging two image labels in that permutation.
Changing it this way alters the number of fixed sites of the word by at most \(2b\), by considering the occurrences one at a time.
Thus the successive differences of the conditional expectations of the count have conditional mean zero and absolute value at most \(2b\).
For a difference \(Y\) the conditional expectation of \(e^{tY}\) is at most \(\cosh(2bt)\le e^{2b^2t^2}\), by the secant bound and the exponential series.
Iteration over at most \(gN\) entries and the exponential Markov inequality give probability at most \(\exp(-u^2/(8b^2gN))\) for an excess of \(u>0\) over the mean.
Taking \(u=N/(2l)\) for sufficiently large \(N\) and summing over the finite word list proves (1), with \(C\) enlarged for the other sizes.
The event in (1) is measurable on the finite sample space.
Summing the bounds for each positive rational error and each integer \(k\) gives the almost sure assertion.

## Current assessment

[Selected decision](#decision-reviewed-field-uniformity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:09 |
| status | open |
| reason | The uniform field assertion, the fixed characteristic specialization and the deterministic reduction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent permutations for all fields, the deterministic finite tests, convergence in increasing characteristic and the uniform specialization estimate and the limit and lattice tests on a sofic group. |
| argument | [Argument](#argument) | Equations (1)–(7), Frobenius expansion, finite realizations, indecomposable types and pairing, mixed comparison and probability bounds. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Complex ranks on finite permutation approximations for a sofic group and its finite products. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Uniform regular models for the greatest rank and the integer value assertion. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Rank convergence for complex permutation models of products of free groups. |
| dependency | [C1132](Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) | Random permutation bound (4) at any fixed finite field. |
| support | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | Precedent for the two-arrow pairing, here computed over fields of varying characteristic. |
| support | [C1001](Yin_C_A1001_v1.md#the-two-tests) | Elimination on tensor positions for complex tracial algebras as precedent for the finite-dimensional calculation. |

### Decision reviewed-field-uniformity

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:27 |
| status | proved |
| reason | The fixed characteristic tests have no size restriction, and the tensor comparison controls increasing characteristic on sofic models. Both inputs are needed in passing to simultaneous random permutation tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent permutations for all fields, the deterministic finite tests, convergence in increasing characteristic and the uniform specialization estimate and the limit and lattice tests on a sofic group. |
| argument | [Argument](#argument) | Equations (1)–(7), Frobenius expansion, finite realizations, indecomposable types and pairing, mixed comparison and probability bounds. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Complex ranks on finite permutation approximations for a sofic group and its finite products. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Uniform regular models for the greatest rank and the integer value assertion. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Rank convergence for complex permutation models of products of free groups. |
| dependency | [C1132](Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) | Random permutation bound (4) at any fixed finite field. |
| support | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | Precedent for the two-arrow pairing, here computed over fields of varying characteristic. |
| support | [C1001](Yin_C_A1001_v1.md#the-two-tests) | Elimination on tensor positions for complex tracial algebras as precedent for the finite-dimensional calculation. |
| review | [R1085](../audits/reviews/Yin_R_A1085_v1.md#finding) | Full specialization, comparison, lattice and probability statements, including the source identifications for the finite-dimensional arguments. |
