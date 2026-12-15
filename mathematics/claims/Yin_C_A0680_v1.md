---
author: Yin
---

# Compatible ranks on elementary amenable subgroups and evaluations on products of supports

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S37](../strategies/Yin_S_A0037.md#compatible-ranks-from-one-determinant-bound).
The main agent also records the simultaneous choice at the other primes for the larger coefficient ring.
The [single-group construction of C663](Yin_C_A0663_v1.md#statement) gives a rank on each coefficient ring modulo a power of a prime.
The inequality at two different precisions in [C673 (1)](Yin_C_A0673_v1.md#statement) places a stronger restriction on the first rank than the comparison just on group differences.
The [small multiplier in C646 (6)](Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two) forces every nonzero polynomial on a torsion-free group of class at most two to have rank one.
For a cyclic extension the [skew Laurent classification of Jaikin-Zapirain and López-Álvarez](../literature/pdf/JL20--arxiv-v1.pdf#page=24) reduces uniqueness to the center.
The [isolation in C646 (5)](Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) puts those central elements into fractions on a group of class at most two.

For the application, the support of a polynomial can be contained in a product \(FQ\) of a finite abelian subgroup \(F\) and a torsion-free elementary amenable subgroup \(Q\).
Neither group has to normalize the other.
A character sum on \(F\) is used only once, on the left of the polynomial.
A comparison at arbitrary further precisions then gives an integral coefficient on the character component without dividing by the order of \(F\).

## Statement

Fix a prime \(p\), write \(k=\mathbb F_p\) and use the [Sylvester matrix rank axioms of C662](Yin_C_A0662_v1.md#statement).
On a discrete group \(U\) use the logarithmic Fuglede–Kadison determinant \(\mathcal P\) of left convolution with zero singular values omitted, regular trace summed on matrix diagonals, and \(r\) for the trace of the range projection.
For a rectangle use zero padding.
Assume
\[
  \mathbb ZU\subseteq A\subseteq\mathbb Z[1/p]U,\qquad A^*=A,\qquad
          \mathcal P(W)\ge0 \quad (W\in M_n(A),\ n\ge1).               \tag{1}
\]
Write \(D(U)\) for this logarithmic bound on \(\mathbb ZU\).

1. For a torsion-free elementary amenable subgroup \(Q\le U\), every family of ranks as in [C663 (1)–(2)](Yin_C_A0663_v1.md#statement) on \(U\) restricts at the first level to the Ore division ring rank on \(kQ\).
   In particular every nonzero element of \(kQ\) has rank one.
   One can choose a family satisfying the simultaneous bound at all primes which at \(p\) factors at every height \(a\) through \(A/p^a A\).
2. Let \(F=P\times B\le U\) be finite abelian, where \(P\) is its \(p\)-primary part and \(p\nmid |B|\).
   Take \(Q\) as in part 1.
   For an element \(a\in A\) supported in \(FQ\), every character \(\chi\) of \(P\) in the \(p\)-power roots of unity, every \(b\in B\) and every \(q\in Q\), one has
   \[
                   v\left(\sum_{u\in P} a_{u b q}\chi(u)\right)\ge0 .    \tag{2}
   \]
   Here \(v(p)=1\), \(v(0)=+\infty\), on the [finite cyclotomic fields of C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros).
   Products \(f q\) have unique coordinates since \(F\cap Q=\{1\}\).
3. Suppose \(D(G)\) holds and take \(U=G\) or \(U=S\), where \(S\) is the intersection of kernels of maps from \(G\) to sofic groups.
   If each finite subset of \(U\) is contained in some such \(FQ\) with \(F,Q\le U\), then \(\mathrm{EF}_p(G)\) holds for every prime \(p\) and \(\mathrm{SF}_+(G)\) holds, in the notation of [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
   The groups \(F,Q\) can vary with the finite set.
   For example a semidirect product of a locally finite abelian group by any torsion-free elementary amenable group qualifies, including arbitrary actions and unbounded orders of finite subgroups.

## Argument

### Ranks on the larger ring

We use the following specific extension of C663.
At one fixed prime there are Sylvester ranks \(\rho_a\) on \(A/p^a A\), and their pullbacks to \(\mathbb ZU\) satisfy the compatibility and the bound of C663 at this prime.
In particular for \(f_a(X)=a\rho_a(X\bmod p^a A)\), \(f_0=0\),
\[
 \begin{split}
   f_{a+b}(p^b X)&=f_a(X),\\
   0\le a r(X)-f_a(X)&\le\mathcal P(X)/\log p,\\
   f_{a+b}(XY)&\le f_a(X)+f_b(Y).                                      \tag{3}
 \end{split}
\]
The two rank inequalities hold also for matrices over \(A\).
We use the last inequality for positive heights.
On \(\mathbb ZU\) the same formulas hold for every family on the original group as in part 1.
A square matrix over \(\mathbb ZU\) of size \(d\) with \(f_1=d\) has \(f_a=ad\) for each \(a\), by the increasing increments and the size bound.
The same is true for a square matrix over \(\mathbb Z_p U\) on using an integral lift at each requested height.
All comparisons in (3) involving just reductions can also use such lifts.

Here are the changes to the existence proof.
The [truncated polynomial estimate of C598 (2)](Yin_C_A0598_v1.md#acting-on-the-support-of-the-constant-coefficient) holds with entries in \(A\).
In its proof the coefficients of the powers, the [pencil](Yin_C_A0598_v1.md#an-integral-pencil-and-its-kernels) and the [whole matrix in (8)](Yin_C_A0598_v1.md#an-integral-test-for-all-the-kernels-at-once) use only sums, products, adjoints, integer scalar matrices and zero padding before going to the retained spaces.
They belong to the matrix rings over \(A\), so (1) gives both the sign and the finiteness of the bounded matrix logarithms used there.
All changes of spaces and triangular formulas use the same group trace as before.
For just \(q=p^b\) and congruent \(W,V\) over \(A\), the interpolation step uses \(W+z(V-W)/q\), a polynomial over \(A\).

Thus [C663, (4)–(5)](Yin_C_A0663_v1.md#comparisons-at-pairwise-coprime-moduli) hold for this one modulus with lifts in \(A\).
The shifted triangular comparison of [C662 (3)](Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal) works over \(A/qA\), and the free upper blocks have lifts by definition of this quotient.
The quotient is nonzero since \(1/p\in A\) would contradict (1).
The [ordered group construction of C663, (6)–(10)](Yin_C_A0663_v1.md#ranks-dominated-by-every-integral-lift) uses only these comparisons, sums with identities, the regular rank of lifts and compact convex separation.
Use all lifts in \(A\) there.
At height \(b\) this gives one rank bounded by the regular rank on every lift, with \(b\) times each deficit bounded by \(\mathcal P/\log p\).
The [change of precision of C663](Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) uses multiplication by a scalar power of \(p\), still in \(A\), and its prescribed logarithm.
Taking a cluster point over \(b\) gives the compatible ranks and the increasing increments.
The final inequality of (3) uses exactly the [block comparisons of C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons), which use the rank axioms and the first equality of (3).
This proves the extension without assigning a rank to a field of fractions of \(A\).

For the asserted simultaneous choice, use arbitrary pairwise coprime prime powers in place of \(p^b\) in the preceding construction.
The [coprime interpolation in C598](Yin_C_A0598_v1.md#interpolation-at-relatively-prime-moduli) works over \(A\).
Its numerator has coefficients in \(q_i A\) for every \(i\) by the displayed congruence there, so they belong to \((\prod_i q_i) A\) by Bézout's identity for coprime integers.
Division by the product in \(\mathbb Z[1/p]U\) therefore gives the polynomial over \(A\).
At \(\ell\ne p\), inclusion induces
\[
             \mathbb ZU/\ell^b\mathbb ZU\ \simeq\ A/\ell^b A.
\]
Indeed denominators in \(A\) are powers of \(p\), so injectivity follows on coefficients.
For \(x\in A\) with \(p^d x\in\mathbb ZU\), take \(r p^d\equiv1\bmod\ell^b\), giving \(x-rp^d x\in\ell^b A\).
All the quotient rings are therefore nonzero.
Apply [C663 (9)–(12)](Yin_C_A0663_v1.md#one-choice-for-all-matrices) over \(A\).
In particular the direct sums in the separation proof still use lifts from the same ring, and the changes of precision use only integer scalar factors.
This gives simultaneous ranks on all the quotients with the summed bound for every lift in \(A\), hence the required family by restriction.
For the remaining assertions only the one-prime bound is needed.

We record also a consequence for a fixed finite set \(E\subseteq U\) of size \(s\ge1\).
If \(h\) is supported on \(E\), is nonzero modulo \(p\), and has \(f_a(h)=0\), then
\[
                                      a\le s\log_p s .                 \tag{4}
\]
Indeed use an integral lift at height \(a\).
The classes of \(p^{-a}z\) modulo \(\mathbb Z^E\) with \(z\in\mathbb Z^E\) and \(f_a(z)=0\) form a subgroup of \(p^{-a}\mathbb Z^E/\mathbb Z^E\) by rank subadditivity.
Each representative has nonnegative logarithm by (3), since multiplication by \(p^{-a}\) subtracts \(a r(z)\log p\).
The same is true of every difference.
As in the [lattice count of C614](Yin_C_A0614_v1.md#a-lower-bound-from-translates), the half-open unit cube divided into \(s^s\) boxes of side \(1/s\) contains at most one representative in each box.
Otherwise a nonzero difference would have coefficient sum of absolute values less than one and hence negative logarithm.
The class of \(p^{-a}h\) has order \(p^a\), proving (4).
The lift and its nonvanishing modulo \(p\) here refer to coefficients in the group basis, even for ranks pulled back from \(A\).

### The first rank in nilpotency class at most two

Write \(\rho=f_1\) on \(kU\).
Let \(L\le U\) be torsion-free of class at most two and \(b\in\mathbb ZL\) nonzero modulo \(p\).
For \(m\ge1\) use the [lattice construction following C646 (6)](Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two), with both exponents \(a=d=1\) there, to choose
\[
               0\ne c_m\in(\mathbb ZL)b^m+p^m\mathbb ZL,\qquad
                                  \|c_m\|\le\exp(o(m)).
\]
The construction uses just the subgroup generated by the support of \(b\).
Its required inputs are polynomial growth and the domain property in \(kL\), and the same argument there gives regular rank one for each \(c_m\).
The product inequality at different heights in (3) now gives
\[
             f_m(c_m)\le f_m(b^m)\le m\rho(\bar b).
\]
Since
\[
             m-f_m(c_m)\le\mathcal P(c_m)/\log p
                                \le\log\|c_m\|/\log p=o(m),
\]
we have \(\rho(\bar b)=1\).
The power in this calculation is essential to force the full value, beyond exclusion of rank zero.

### Extension to a cyclic quotient

We show that every torsion-free elementary amenable \(Q\le U\) has \(\rho(v)=1\) for \(0\ne v\in kQ\).
Use the [elementary amenable hierarchy in C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier).
Every such group and each of its subgroups has a group algebra over \(k\) which is a domain by [Kropholler, Linnell and Moody, Theorem 1.4](../literature/pdf/KLM88.pdf#page=2).
Each of these domains has a division ring of fractions by [Linnell, Theorem 2.6](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization).
The same applies with any finite extension of \(k\).
Write \(D_J\) for the division ring at \(kJ\).

Let \(K\triangleleft L\) be such groups with \(\rho=1\) on all nonzero elements of \(kK\).
Inside \(D_L\), use the ring \(R\) of finite sums over \(L/K\) with coefficients in \(D_K\), taking one representative of each coset.
The inclusion of \(D_K\) follows by fractions.
Conjugation preserves this division ring, which proves closure under products using the original group factors for multiplication of the representatives.
Every finite matrix over \(R\) has a common nonzero left denominator from \(kK\), by [the two Ore conditions](../audits/literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions).
This also proves uniqueness of the coefficients by clearing the denominator in a relation.

By [Jaikin-Zapirain and López-Álvarez, (1), p. 6](../literature/pdf/JL20--arxiv-v1.pdf#page=6), the rank on \(kL\) extends to \(R\).
Indeed the denominators are non-zero-divisors, the displayed description gives the left Ore localization, and all denominators have rank one.
Explicitly for a matrix \(X\) put \(\rho'(X)=\rho(sX)\) using any common denominator \(s\).
Multiplication on either side by a square matrix of full rank preserves rank by the Sylvester lower and upper product bounds.
Thus a common left multiple gives independence of \(s\), and a common denominator for all blocks gives the direct sum and triangular axioms.
To check products, clear \(Y\) on the left by \(s\) and \(Xs^{-1}\) on the left by \(t\), and apply the product inequality to \((tXs^{-1})(sY)\).
The rank of \(tXs^{-1}\) is \(\rho'(X)\) since multiplication on the right by \(s\) preserves the rank of this cleared matrix.

If \(L/K\) is finite then \(R\) is a domain finite-dimensional over \(D_K\), hence a division ring by injectivity and then surjectivity of right multiplication on the left vector space.
Thus each nonzero element of \(kL\) has rank one.

If \(L/K\) is infinite cyclic, choose a generator lift \(t\).
Then \(R=D_K[t^{\pm1};\alpha]\) with \(\alpha\) conjugation by \(t\).
Set
\[
                 C=\{g\in L:[K:C_K(g)]<\infty\}.
\]
By the [group argument in C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier), \(\Delta=K\cap C\) is central in \(C\), and \(C/\Delta\) embeds in \(L/K\).
In particular \(C\) is torsion-free of class at most two.

For \(0\ne z\in Z(R)\) take \(b\in kK\setminus\{0\}\) and \(a=bz\in kL\).
Left translating \(b,a\) together we may suppose that the identity coefficient of \(b\) is nonzero.
Apply [C646 (5)](Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) to integral lifts of \(a,b\) simultaneously, then reduce modulo \(p\).
For the same coefficients and labels in that formula we have
\[
     w(a|_C)=\sum_j n_j u_j a t_j
             =\left(\sum_j n_j u_j b t_j\right)z=w(b|_C)z ,
                 \qquad 0\ne w\in kK .
\]
Here \(t_j\in K\) commutes with \(z\) in \(R\).
Cancel \(w\) in \(D_L\) to get \(a|_C=(b|_C)z\ne0\).
Both restricted polynomials have rank one by the preceding case of class at most two.
The product bound therefore gives \(\rho'(z)=1\).

Consequently \(\rho'\) restricted to \(Z(R)\) agrees with the rank from its field of fractions on every matrix, by the same denominator rule and Gaussian elimination.
This is also the restriction of the division ring rank from \(D_L\), since a matrix over a subfield reduces to its ordinary rank form there.
The [classification in Corollary 5.2, p. 20](../literature/pdf/JL20--arxiv-v1.pdf#page=20) for infinite inner order and [Theorem 5.8, pp. 24–25](../literature/pdf/JL20--arxiv-v1.pdf#page=24) for finite inner order says that the restriction to the center determines the Sylvester matrix rank.
It follows that \(\rho'\) agrees with the rank from \(D_L\) throughout \(R\).

The induction starts at the trivial group and passes through directed unions by finite supports.
At an extension step the finite quotient case was proved above.
For an abelian quotient take the preimage of a finitely generated subgroup containing the images of the labels in the test.
Adjoin its generators one at a time to the kernel, taking preimages of successive subgroups in the quotient.
Each step has finite cyclic or infinite cyclic quotient.
This proves the scalar assertion on all \(Q\), and clearing denominators in \(D_Q\) gives the asserted matrix rank as well.

### A single left character sum

Take \(a,F=P\times B,Q,\chi\) as in part 2 and choose \(j\ge1\) with \(c=p^j a\in\mathbb ZU\).
Use the ranks of (3) factoring through \(A/p^nA\) at height \(n\), so in particular \(f_j(c)=0\).

Let \(O=\mathbb Z_p[\zeta_{p^s}]\) be a finite level containing the values of \(\chi\).
Write \(e\) for its rank over \(\mathbb Z_p\) and \(\varpi=1-\zeta_{p^s}\) when \(s\ge1\).
At level \(s=0\) take \(O=\mathbb Z_p,\ e=1,\ \varpi=p\).
By [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) and the [valuation calculation of C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group), \(O/\varpi O=k\), \(\varpi^e\) is a unit times \(p\), and every nonzero element is a power of \(\varpi\) times a unit.

Use the free \(\mathbb Z_p\)-module \(O B\) of rank \(d=e|B|\).
For \(u\in P,\ b\in B\) let \(\Phi(ub)\) be the multiplication matrix of \(\chi(u)b\) on this module in a fixed basis.
Write \(\Pi\) for multiplication by \(\varpi\), so \(\Pi^e=pV\) for an invertible matrix \(V\) over \(\mathbb Z_p\).
Set
\[
        X=\sum_{f\in F}\Phi(f^{-1})f,\qquad
        W=\sum_{f\in F,\ q\in Q} c_{f q}\Phi(f)q .
\]
These are \(d\)-square matrices over \(\mathbb Z_p U\).
Since the multiplication matrices commute with each other, \(X f=X\Phi(f)\) for \(f\in F\), by changing the index of the sum.
We obtain
\[
                       X c = X W .                                    \tag{5}
\]
The right hand side uses the original order of the labels in \(FQ\).
In particular no commutation of an element of \(Q\) with an element of \(F\) was used.

Suppose (2) fails.
In the formal group algebra \(O[B\times Q]\) put
\[
                     w=\sum_{u,b,q} c_{u b q}\chi(u)b q .
\]
Its minimum coefficient valuation is \(h/e\) with \(0\le h<ej\).
Writing \(w=\varpi^h w'\) gives \(W=\Pi^h W'\), using multiplication on the coefficient module \(O B\), where \(w'\) reduces to a nonzero element of \(k[B\times Q]\) modulo \(\varpi\).

The commutative algebra \(kB\) is a product of finite extension fields of \(k\).
Indeed decompose the finite abelian group into cyclic factors and factor each \(T^m-1\) over the fields already obtained.
Since \(p\nmid m\), all irreducible factors occur with multiplicity one, giving the product by the Chinese remainder theorem.
Choose the identity idempotent of a field factor \(k'\) over which the reduction of \(w'\) is nonzero.
Lift it to an idempotent of \(\mathbb Z_p B\).
For a direct construction start with any lift \(z\) and replace \(z\) by \(3z^2-2z^3\) repeatedly.
The change is divisible by \(z^2-z\) and the new idempotence error by \((z^2-z)^2\), so the sequence converges to the desired idempotent.
Denote its multiplication matrix on \(O B\) by \(E\).
It commutes with \(W',X,\Pi\), and \(E\bmod p\) is nonzero.

The matrix
\[
                            M= E W'+I_d-E
\]
has \(f_1(M)=d\).
Indeed modulo \(p\), use the filtration by powers of \(\varpi\) on \(O B/p O B\).
Its \(e\) successive layers are copies of \(k B\), by the valuation calculation.
Multiplication on each layer is the identity on the other field factors and on \(k'\) it is the matrix over \(kQ\) of a nonzero element of \(k'Q\) in a \(k\)-basis of \(k'\).
This last matrix is injective on finite columns over \(kQ\) since \(k'Q\) is a domain by [Kropholler, Linnell and Moody, Theorem 1.4](../literature/pdf/KLM88.pdf#page=2).
It is therefore still injective on columns over \(D_Q\), by clearing a common right denominator.
Part 1 gives full rank on this block.
The triangular rank axiom on the filtration gives the assertion.
It follows from (3) that \(f_n(M)=nd\) for every \(n\), so right multiplication by \(M\) preserves the ranks at all heights.

Now fix \(n\ge1\).
For each \(l\ge0\), (3) and (5) imply
\[
 \begin{split}
 f_{n+j}\big(\Pi^{l+h}EX\big)
     &=f_{n+j}\big(\Pi^{l+h}EX M\big)\\
     &=f_{n+j}\big(\Pi^l EX c\big)\\
     &\le f_n\big(\Pi^l EX\big)+ f_j(c I_d)\\
     &=f_{n+j}\big(\Pi^{l+ej}EX\big).
 \end{split}                                                          \tag{6}
\]
The second equality uses \(EX(I_d-E)=0\), \(EXE=EX\) and \(XW=Xc\).
The last equality uses \(f_j(c I_d)=0\) and \(\Pi^{ej}=p^j V^j\).
The rank is nonincreasing as the exponent of \(\Pi\) increases.
Since \(ej>h\), repeated use of (6) makes every value starting at exponent \(h\) zero, by reaching an exponent at least \(e(n+j)\).
In particular \(f_n(EX)=0\) for every \(n\).

But \(EX\) is supported on the fixed finite group \(F\) and has coefficient \(E\) at the identity.
An entry whose identity coefficient is nonzero modulo \(p\) must then have rank zero at every height by row and column restriction, contrary to (4) once \(n>|F|\log_p|F|\).
This proves (2).
The arbitrary further height \(n\) was chosen after fixing \(F\), the actual polynomial and \(j\).
It costs no additional digits of the polynomial in the hypothesis, which is \(c/p^j\in A\).

### Recovering all coefficients with changing products of subgroups

Take the ring \(A=\mathcal A_U\) of [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) on the indicated \(U\).
For \(x\) in the kernel of the [evaluation homomorphism of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) and \(t\in G\), put \(b_u=x_{tu}\) for \(u\in U\).
Let \(N(i)\) be a nondecreasing exponential upper bound for the number of these coefficients with valuation less than \(i\), using [C597 (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup).
The sum of \(1/(1+\log_p(1+N(i)))\) therefore diverges.

Fix an integer \(l\ge1\).
Use the integer \(D(l)\) in [C601 (5)](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) for this envelope and take \(j\ge l+D(l)\).
Choose an integral lift of \(t^{-1}x\) modulo \(p^j\) supported exactly on the labels visible at that precision, and denote its restriction to \(U\) by \(c\).
By C604, \(p^{-j} c\in A\).
Choose \(FQ\) containing its support and use (2) with the identity labels of \(B\) and \(Q\).
For the \(p\)-primary subgroup \(P\) of \(F\), every character \(\chi\) of \(P\) in the \(p\)-power roots satisfies
\[
                       v\left(\sum_{u\in P} b_u\chi(u)\right)\ge j .
\]
Indeed \(c_u\equiv b_u\pmod{p^j}\) for all these labels.
By C601 (5) applied to the identity map of \(P\) with coefficients \(b_u\), there is a linear combination \(W\) of these characters with coefficient valuations at least \(-D(l)\), with \(W(1)=1\) and \(v(b_u W(u))\ge l\) for \(u\ne1\).
Thus the weighted sum has valuation at least \(j-D(l)\ge l\), and so \(v(b_1)\ge l\).
This holds for every \(l\), giving \(x_t=0\) for each \(t\).
The choice of \(P\) after fixing \(j\) needs no compatibility between different tests.

The [reverse zero test, pivots and field specialization of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) now give part 3.
In the stated example write the finitely many labels as products of elements of the locally finite abelian kernel with elements of the complement.
The finitely many kernel coordinates generate a finite abelian group, as required.

### Scope and source comparisons

This proof requires no direct powers of \(G\).
Its control of a single residue rank uses the full family through (3).
At a fixed prime the powers in (6) refer to the scalar uniformizer on a finite coefficient module.
The group elements of the polynomial are never raised to corresponding powers in that comparison.
The choice of one field factor used commutativity of \(F\).
For a general finite subgroup, a nonzero matrix over a simple component need not be invertible after going to the division ring of fractions of the other group.
The proof also needs the actual product \(FQ\) containing the support, which is not supplied by an arbitrary extension without a subgroup lifting the quotient.

On 15 December 2026 UTC the delegated researcher checked the [publisher original of Kropholler, Linnell and Moody](../literature/pdf/KLM88.pdf#page=2), pp. 675–676, using Theorem 1.4 for ordinary group algebras over the stated fields.
The same researcher checked [Jaikin-Zapirain and López-Álvarez, arXiv:2012.15844v1](../literature/pdf/JL20--arxiv-v1.pdf#page=6), pp. 3–7 and 18–25, for the rank convention, (1) on Ore localization, Corollary 5.2 and Theorem 5.8 on skew Laurent rings.
The classification is used as an established result, without an independent review of its proof or the full papers.
The search compared modular rank approximation, Hughes-free division rings, ideals of group rings and elementary amenable kernels with the specified conclusions.
No external approximation theorem is used to extend a rank on \(U\) to a different group.

## Current assessment

[Selected decision](#decision-reviewed-character-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:08 |
| status | open |
| reason | Testing powers with the compatible ranks and then one fixed character sum gives a proposed restriction for varying products of subgroups. The arguments at all primes, the cyclic localization and the uniform recovery of coefficients require independent assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rigidity at the first level on torsion-free elementary amenable subgroups, simultaneous factorization at the indicated prime, the bound for character sums and the evaluation and stable finiteness consequences. |
| argument | [Argument](#argument) | Compatibility over a larger ring, the small multiple, induction through skew Laurent rings, one character sum over a finite subgroup without a normalizer assumption and recovery with changing supports. |
| dependency | [C598](Yin_C_A0598_v1.md#acting-on-the-support-of-the-constant-coefficient) | Polynomial bound and the coprime interpolation argument over the same ring. |
| dependency | [C662](Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal) | Shift comparison in the coefficient quotients. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | The rank hypotheses and proof by ordered comparisons, simultaneous separation and changes of precision. |
| dependency | [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Product inequality at two precisions. |
| dependency | [C614](Yin_C_A0614_v1.md#a-lower-bound-from-translates) | Lattice bound on a fixed support. |
| dependency | [C646](Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two) | Small multiples in class two, finite isolation in (5) and the elementary amenable hierarchy. |
| dependency | [Kropholler, Linnell and Moody](../literature/pdf/KLM88.pdf#page=2) | Theorem 1.4 for domains over the relevant finite fields. |
| dependency | [Linnell](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Localization on both sides for an amenable group algebra that is a domain. |
| dependency | [Jaikin-Zapirain and López-Álvarez](../literature/pdf/JL20--arxiv-v1.pdf#page=20) | Localization convention (1) on p. 6, Corollary 5.2 and Theorem 5.8 for uniqueness from the center. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Division at a finite level of the cyclotomic extension. |
| dependency | [C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Uniformizer, residue and ramification. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Division after coset restriction. |
| dependency | [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Evaluation map and its stable finiteness test. |
| dependency | [C597](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential support bound on successive digits. |
| dependency | [C601](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Character combination at any requested depth, uniformly over the varying finite groups. |

### Decision reviewed-character-products

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:24 |
| status | proved |
| reason | I accept the three conclusions, with A in (1) the stated intermediate coefficient ring, in particular a subring. The simultaneous choice factoring through the indicated quotients is an existence assertion. The single-group application uses the actual covering of finite subsets, without any requirement that the two subgroups normalize one another. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rigidity at the first level on torsion-free elementary amenable subgroups, simultaneous factorization at the indicated prime, the bound for character sums and the evaluation and stable finiteness consequences. |
| argument | [Argument](#argument) | Compatibility over a larger ring, the small multiple, induction through skew Laurent rings, one character sum over a finite subgroup without a normalizer assumption and recovery with changing supports. |
| dependency | [C598](Yin_C_A0598_v1.md#acting-on-the-support-of-the-constant-coefficient) | Polynomial bound and the coprime interpolation argument over the same ring. |
| dependency | [C662](Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal) | Shift comparison in the coefficient quotients. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | The rank hypotheses and proof by ordered comparisons, simultaneous separation and changes of precision. |
| dependency | [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Product inequality at two precisions. |
| dependency | [C614](Yin_C_A0614_v1.md#a-lower-bound-from-translates) | Lattice bound on a fixed support. |
| dependency | [C646](Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two) | Small multiples in class two, finite isolation in (5) and the elementary amenable hierarchy. |
| dependency | [Kropholler, Linnell and Moody](../literature/pdf/KLM88.pdf#page=2) | Theorem 1.4 for domains over the relevant finite fields. |
| dependency | [Linnell](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Localization on both sides for an amenable group algebra that is a domain. |
| dependency | [Jaikin-Zapirain and López-Álvarez](../literature/pdf/JL20--arxiv-v1.pdf#page=20) | Localization convention (1) on p. 6, Corollary 5.2 and Theorem 5.8 for uniqueness from the center. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Division at a finite level of the cyclotomic extension. |
| dependency | [C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Uniformizer, residue and ramification. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Division after coset restriction. |
| dependency | [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Evaluation map and its stable finiteness test. |
| dependency | [C597](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential support bound on successive digits. |
| dependency | [C601](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Character combination at any requested depth, uniformly over the varying finite groups. |
| review | [R631](../audits/reviews/Yin_R_A0631_v1.md#finding) | Independent inspection of the full statement and proof, including the character fields, prime decomposition and arbitrary further precision with a fixed multiplier. |
| support | [Hungerford, II.2.1–2](../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian groups. |
| support | [Hungerford, III.2.25](../literature/pdf/Hun74.pdf#page=157) | Chinese remainders for the coefficient rings and the polynomial decompositions. |
| support | [The Stacks Project, Lemma 10.32.6](../literature/pdf/The26b/00J9--20261215.html#00J9) | Second proof for the polynomial idempotent iteration at finite precision, followed here by completeness. |
