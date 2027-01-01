---
author: Yin
---

# Denominators in an integral Schur realization on the three affine labels

The scalar left after the elimination in [C2849](Yin_C_A2849_v1.md#binary-words-and-two-probability-lists) would suffice as a single output.
The large matrix used to realize it has a stronger arithmetic obstruction.
Differences of rows expose a binomial minor whose denominator costs about half the product of the binary width and the depth of the small singular values.
The augmentation of the large matrix is the identity, so its rank at augmentation does not detect this obstruction.

The parallel investigation for Yin on S49 supplied the minor, the expansion bound and the finite permutation tests.
On 1 January 2027 UTC I developed these into the following result for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), including the exact rank defect in the image and the full cost when the translation survives with infinite order.

## Statement

Let \(K=\mathbb Z[1/2]\rtimes\mathbb Z\) with doubling, \(x=(1,0)\), \(t=(0,1)\), and let \(G\) be any torsion-free overgroup of \(K\).
Use the matrices of [C2849](Yin_C_A2849_v1.md#computing-the-difference-with-two-trees).
For an integer \(k\ge 1\) write
\[
  h=2^k,\quad M=h^2,\quad m=2k+1,\quad R=M+2k,\qquad
  P=2^{-R}(1+x+\cdots+x^{M-1})(1+x)^M t^m .
\]
Use either \(S=P\) or \(S=X_k=T_1^{-1}T\) of C2849, of size \(d=1\) or \(d=d_k=6h+2k-1\), respectively.
Indeed the normalized system keeps \(2k\) reference variables, two extra variables for \(V\), \(4h-2\) nonempty suffixes and \(2h-1\) prefixes.
Both are injective with left regular logarithmic integral \(-R\log 2\) in the **summed** trace, unchanged on \(G\) by decomposition over right cosets of \(K\).

Test an integral matrix and a finite rational solution
\[
 W=\begin{pmatrix}A&B\\ C&D\end{pmatrix}\in M_{d+s}(\mathbb ZG),
 \qquad D\in M_s(\mathbb ZG),\qquad Y\in M_{s,d}(\mathbb QG),
 \qquad DY=C,\quad A-BY=S .                                      \tag{1}
\]
Assume \(D\) injective in left convolution.
Write \(b_i=\max(1,\sum_j\|D_{ji}\|_{\ell^1})\) and \(L=\sum_{i=1}^s\log_2 b_i\).

Then \(W\) is injective and
\[
                        \mathcal P_G(W)=\mathcal P_G(D)-R\log 2 .
\]
For \(S=P\) put \(r=J=R\) and select the only column.
For \(S=X_k\) put
\[
 \begin{split}
 \ell&=h/2,\qquad
 r=R-\lfloor m/32\rfloor-\lceil 2m/3\rceil+\mathbf1_{3\nmid k+1},\\
 H_{ij}&=\binom M{i+2hj}\quad(1\le i\le\ell,\ 0\le j<\ell),\\
 J&=\ell r-v_2(\det H)\sim hM/2 ,
 \end{split}
\]
where \(v_2\) is the valuation at two.
Select the columns of the suffix variables \(v_\beta\) of length \(k\) with indices \(0,\ldots,\ell-1\), the first digit being least significant.
Every exponent of two clearing all the dyadic coefficients of \(X_k\) is at least \(r-2k=M-O(k)\).

* Write \(V_i\) for the union of supports in row \(i\) of \(Y\) over the selected columns.
  Then every finite \(F\subset G\) satisfies
  \[
                   \sum_i |V_i F|\log_2 b_i\ \ge\ J|F| .                   \tag{4}
  \]
* Suppose a homomorphism to a sofic group sends \(x\) to an element of order \(1<q\le\infty\).
  Use bars for the images of matrices and write \(\Delta\) for the regular rank of \(\binom{\bar D}{\bar B}\) minus that of \(\bar D\), with summed traces in the image.
  Then
  \[
         L+r\Delta\ \ge\
           \begin{cases}
            J(1-1/q),& S=P,\\
            J/7,& S=X_k,\ q<\infty,\\
            J,& S=X_k,\ q=\infty .
           \end{cases}                                                       \tag{5}
  \]
  Here \(1/\infty=0\) and every finite such \(q\) is odd by conjugacy to the square.
  In particular \(\Delta=0\) if \(\bar D\) is injective or \(\bar B\) vanishes on its kernel.
  The latter holds if \(B=ZD\) over \(\mathbb QG\), even when \(\bar D\) is singular.

## Argument

### Logarithm and finite minors

The factorization
\[
 W=\begin{pmatrix} S&B\\0&D\end{pmatrix}
       \begin{pmatrix} I&0\\Y&I\end{pmatrix}
\]
gives injectivity and \(\mathcal P_G(W)=\mathcal P_G(D)-R\log 2\) by [bounded triangular factorization and multiplicativity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The shear is conjugate to its inverse by a diagonal sign.
This remains valid if \(\mathcal P_G(D)=-\infty\), and injectivity allows the omitted-zero convention throughout.

Suppose a rational square matrix \(Q=2^{-r}U\) of size \(a\), with \(r\ge0\) integral and \(U\) integral nonsingular, differs by rank at most \(e\) from
\[
                       A'-B'E^{-1}C'
\]
with integral blocks and \(E\) square nonsingular.
Use rational ranks and write \(v_2\) for the exponent of two.
Then
\[
                ar-v_2(\det U)\le \log_2|\det E|+er .              \tag{2}
\]
Indeed integral unimodular row operations put the error into its last \(\min(e,a)\) rows.
To see this, clear denominators of the error and reduce one nonzero column to its greatest common divisor in the last row by the Euclidean algorithm, then repeat above that row.
Every square minor of the transformed Schur complement has denominator dividing \(\det E\), by bordering \(E\) with the selected rows and columns after applying the same row operations to \(A',B'\).
Expand the transformed determinant of \(Q\) along the last rows.
Their minors cost at most \(er\) further powers of two, proving (2).
The empty pivot has determinant one.

### The binomial minor in the normalized system

For \(S=X_k\) let \(\ell=h/2\), let \(i=1,\ldots,\ell\), and use suffix variables \(v_\beta\) of length \(k\) with binary indices \(j=0,\ldots,\ell-1\), in order of increasing bit significance.
Use differences of output rows \(y_i-y_{i-1}\) where the indices denote the prefixes of length \(k\) in [the two trees](Yin_C_A2849_v1.md#computing-the-difference-with-two-trees).
The resulting block of \(X_k\) is
\[
 2^{-r}\sum_{b=0}^1 H_b(1-u_b),\qquad
 (H_b)_{ij}=\binom M{i+h(2j+b)},\quad u_0=t,\quad u_1=xt,
 \qquad
 r=R-\lfloor m/32\rfloor-\lceil 2m/3\rceil+\mathbf1_{3\nmid k+1}.
                                                                    \tag{3}
\]

Here the normalization \(T_1^{-1}\) matters.
Each row of the middle matrix \(E'\) of C2849 sums to zero, since both probability lists are uniform modulo \(h\) by the independent uniform summand of length \(M\).
In \(X_k=I+T_1^{-1}(T-T_1)\), a column \(v_\beta\) as above gives forcing only in the two leaf equations \(v_{b\beta}\), with values \(r_{k+1}(1-u_b)\).
When solving at augmentation, the further contribution of the unknown input \(z\) to the leaves is constant across the leaves and disappears under \(E'\).
Thus each selected \(y\) row receives exactly the indicated leaf forcing multiplied by \(E'\).
Between indices \(i-1+h(2j+b)\) and \(i+h(2j+b)\) the reference mass is constant, since its endpoints are multiples of \(h\) and \(1\le i<h\).
Both indices are below \(M\), so differencing the cumulative binomial mass gives the binomial coefficient divided by \(M2^M\).
The multiplier \(\gamma 2^{\lceil2m/3\rceil}\) of \(E'\) and \(r_{k+1}\) now give (3).

Put \(H=H_0\) and \(y_j=1+2hj\).
Then
\[
 |\det H|=
 \prod_{j=0}^{\ell-1}
       \frac{\binom M{y_j}}{\prod_{u=1}^{\ell-1}(y_j+u)}
 \prod_{u=1}^{\ell-1}(M+u)^{\ell-u}
 \prod_{j<j'}(y_{j'}-y_j).
\]
Indeed remove the displayed column factors.
In row \(a=0,\ldots,\ell-1\) the remaining polynomial at \(y\) is
\[
        \prod_{v=0}^{a-1}(M-y-v)
        \prod_{u=a+1}^{\ell-1}(y+u).
\]
Its degree is at most \(\ell-1\), so the evaluation determinant is a constant times the Vandermonde determinant by expansion in the monomial basis.
At \(y_j=M-j\) the evaluation matrix is triangular with diagonal \(j!\prod_{u=1}^{\ell-1-j}(M+u)\), while the absolute Vandermonde is \(\prod_j j!\).
This proves the formula and nonsingularity.
Each \(y_j\) is odd, so \(v_2\binom M{y_j}=2k\) by the factor \(M/y_j\) and the odd coefficients of \((1+z)^{M-1}\) obtained by dividing \(1+z^M\) by \(1+z\) modulo two.
In particular
\[
 0\le v_2(\det H)\le 2k\ell+\ell(\ell-1)\log_2(2M)=o(hM).
\]
Even the single entry \(i=1,j=0\) at label \(t\) in (3) forces any common dyadic clearing exponent for \(X_k\) to be at least \(r-2k=M-O(k)\).

### Expansion of the auxiliary supports

Use the selected inputs at sites \(F\).
The auxiliary variables used by \(Y\) lie at sites \(V_iF\) in coordinate \(i\).
The restriction of \(D\) to these columns with all their output rows has full column rank by injectivity.
Choose an invertible square minor \(E\) using all these columns.
By the Euclidean column norm bound on its determinant,
\(\log_2|\det E|\le\sum_i |V_i F|\log_2 b_i\).
On the selected inputs the restriction of \(Y\) is recovered exactly by solving the corresponding rows of \(DY=C\).
Consequently (2) applies with \(e=0\) to every square output selection, including integral row differences.

For \(P\) take outputs at \(t^m F\).
Inside each right coset of \(\langle x\rangle\) order these sites by increasing exponent of \(x\).
With each input paired to its \(t^m\) translate, the selected matrix is triangular with diagonal \(2^{-R}\) by the constant coefficient and the nonnegative powers of \(x\).
For (3) take outputs at \(tF\), indexing them by \(F\).
After left translation by \(t^{-1}\) the term at \(t\) gives the diagonal block \(-2^{-r}H\).
The other shifts are \(t^{-1}\) and \(t^{-1}xt\).
Within each right coset \(K g\) order the sites \((a,n)g\) by decreasing \(n\), then increasing \(a\).
The first shift lowers the height and the second adds \(1/2\) at constant height.
Both move strictly forward.
The determinant therefore has precisely the valuation needed for (4).

Taking left Følner sets in any amenable subgroup \(H'\le G\) replaces \(|V_i F|/|F|\) in (4) by the number of distinct cosets \(vH'\) meeting \(V_i\).
Indeed the finite translates within a coset differ by \(o(|F|)\) sites and different cosets are disjoint.
In particular arbitrary support inside boundedly many such cosets per coordinate cannot pay for (4) when \(L=o(J)\).

### When a quotient detects the translation

Use permutation approximations of the image on \(N\) sites, asymptotically multiplicative on every fixed list with each nonidentity element fixing \(o(N)\) sites.
It suffices to restrict to the countable subgroup generated by the data.
Take \(N\) to infinity for each fixed \(k\) and fixed realization (1).
Write \(B_N,D_N\) for the resulting integral matrices and put
\[
              e_N=\dim_{\mathbb Q} B_N(\ker_{\mathbb Q}D_N).
\]

We have \(e_N/N\longrightarrow\Delta\).
Indeed \(e_N\) is the corresponding difference of the finite ranks.
For either of the two matrices \(D_N,\binom{D_N}{B_N}\) its normalized singular measure, using the summed trace divided by \(N\), converges weakly to the regular one by the trace test on words and polynomial approximation on a common bounded interval.
The finite product of its positive singular values is at least one, since its square is the absolute value of a nonzero coefficient of the integral Gram characteristic polynomial.
Thus the mass in \((0,\varepsilon]\) is \(O(1/|\log\varepsilon|)\) for \(0<\varepsilon<1\), by the common norm and size bounds.
Approximating the indicator of zero by continuous functions supported near zero now gives convergence of nullities and ranks.

To verify (5), the two equations of (1) hold in the permutation models up to errors of rank \(o(N)\) over the rationals, by discarding the exceptional columns for finitely many products.
Choose a maximal nonsingular minor \(E=(D_N)_{I,J'}\).
Its determinant costs at most \(NL\) in base two by the column bounds.
The matrix
\[
              Y_N-\iota_{J'} E^{-1}(C_N)_{I,*}
\]
has image modulo \(\ker D_N\) of dimension \(o(N)\).
Indeed applying the independent rows \(I\) gives just the error in \(DY=C\) on those rows, and they have kernel \(\ker D_N\).
Here \(\iota_{J'}\) embeds the selected coordinates by zero extension.
Thus the target differs from the Schur expression with this minor by rank at most \(e_N+o(N)\), also after any of the row and column selections used below.

For \(P\) use the displayed polynomial evaluated on the permutation matrices \(X,T'\) of \(x,t\), which changes the model by rank \(o(N)\).
Modulo two its numerator is \((I+X)^{2M-1}(T')^m\).
If \(q\) is finite, all but \(o(N)\) sites lie on cycles of length \(q\), by the approximations of the first \(q\) powers.
On an odd cycle the kernel of every positive power of \(I+X\) has dimension one over \(\mathbb F_2\), since the constants and the invariant subspace of vectors of sum zero are complementary and the restriction to the latter is injective.
For \(q=\infty\) the number of cycles is \(o(N)\) by excluding every bounded length, and the kernel dimension is at most \(2M-1\) per cycle by successive applications of \(I+X\).
Select an odd minor of the numerator of size at least \((1-1/q)N-o(N)\) and apply (2).

For \(X_k\) use (3).
The three labels \(1,t,xt\) remain distinct in the image, since \(t=1\) or \(xt=1\) would make \(t\) commute with \(x\), forcing \(x=1\).
At all but \(o(N)\) sites the three corresponding images are distinct.
For finite \(q\) choose disjoint triples greedily, keeping at least \((N-o(N))/7\) of them, since each site belongs to at most three triples and a chosen triple meets at most six others.
Select the inputs at the starting sites and the outputs at their \(t\) images.
This gives disjoint copies of \(-2^{-r}H\), so (2) gives the second line of (5) for finite \(q\).

For \(q=\infty\) the homomorphism embeds \(K\).
Indeed if \((a,n)\) is killed with \(n\ne0\), its conjugation on \(x\) kills the nonzero translation by \(2^n-1\).
Every nonzero dyadic translation generates a subgroup containing some nonzero integral translation.
This also rules out a kernel element with \(n=0,\ a\ne0\).

Fix a small \(\delta>0\).
For \(a=t^{-1},t^{-1}xt\) choose a common nonempty finite \(F\subset K\) with
\(|aF\triangle F|\le\delta |F|\), by amenability.
Use permutation models \(\sigma\) of the image, writing \(\sigma(e)=I\).
For a site \(u\) put \(C_u=\{\sigma(f)^{-1}u:f\in F\}\) and assign \(u\) to the earliest member of \(C_u\) in a uniformly random ordering of the model sites.
Except at \(o(N)\) sites the sets \(C_u,C_{\sigma(a)u}\) have size \(|F|\) and at least \(|F\cap aF|\) common elements.
Indeed for \(f,af\in F\) the two candidates \(\sigma(f)^{-1}u\) and \(\sigma(af)^{-1}\sigma(a)u\) agree off the exceptional sites by approximate multiplication.
The candidates for different \(f\)'s at one site are distinct there by injectivity on \(K\).
The earliest candidate in the union is common with probability at least \(1-2\delta\).
On this event, if \(u=\sigma(f)v\) with assigned site \(v\), then \(\sigma(a)u=\sigma(af)v\) and \(af\in F\), after excluding the \(o(N)\) sites violating the same finite multiplication and separation tests on \(F\cup aF\).

There is therefore an ordering giving at least \((1-4\delta)N-o(N)\) sites with these properties for both shifts.
Also discard the \(o(N)\) sites where either \(\sigma(t)^{-1}\) or \(\sigma(t)^{-1}\sigma(xt)\) differs from its indicated shift.
Take these remaining input sites and their \(\sigma(t)\) images as output sites in (3).
After identifying each output by its input site, the contribution from \(t\) is the diagonal with blocks \(-2^{-r}H\).
All other contributions within the selection stay in the same assigned class and move strictly forward in the order of its coordinates \(f\in F\) used in (4).
This gives a triangular minor with cost \(J\) per retained site.
Apply (2), take \(N\) to infinity and then let \(\delta\) decrease to zero.
This proves the remaining case of (5).

### Consequences

Thus for \(S=P\), bounded \(s\) and bounded \(\|W\|_{\ell^1}\) as \(k\) grows would disprove uniformity, since \(\mathcal P_G(D)\le s\log\max(1,\|D\|_{\ell^1})\).
One fixed template would suffice by assigning letters to the bounded list of signed occurrences and passing to a subsequence.

Every pivot invertible over \(\mathbb QG\) allows \(B=ZD\).
Under this latter condition a bounded integral template producing \(P\) forces \(x\) to die in every sofic image at all sufficiently large stages.

For \(X_k\), if a sofic image detects \(x\) and \(\Delta=0\), the necessary lower bound for \(L\) is of order \(hM\), even though the summed negative logarithm has size only \(R\log 2\).
A one-sided lift must instead allow the rank defect in (5) whenever the right side exceeds \(L\).

These tests apply to the exact finite equations, including a scalar output after collapsing the trees.
They charge support expansion and denominators of finite minors, with no inference that the regular logarithm of \(D\) equals either cost.
They leave open a large expanding solution in an overgroup where no sofic quotient detects \(x\), or a one-sided solution with the indicated rank defect.
An affiliated inverse without a finite rational solution in (1), or an identity only of regular logarithms, need not give the finite equations used here.
Neither torsion-free question of A0006 is settled.

## Current assessment

[Selected decision](#decision-reviewed-schur-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:16 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Denominator exponent and support and quotient bounds (4) and (5) for exact finite rational Schur realizations of the scalar and the normalized matrix. |
| argument | [Argument](#argument) | Binomial evaluation minor, determinant valuation with rank error, finite support restrictions, ranks in permutation models, and ordering by common translates of Følner sets. |
| dependency | [C2849](Yin_C_A2849_v1.md#decision-reviewed-identity-augmentation) | Binary indexing, the full two-tree realization, its normalization, and the two regular logarithms. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant formula and multiplicativity, including zero determinant. |

### Decision reviewed-schur-denominators

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:21 |
| status | proved |
| reason | The selected differences preserve a full binomial minor after normalization. The loss at singular pivots in permutation models is controlled by the image rank difference, and the common-center selection retains asymptotically all sites for infinite-order translations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Denominator exponent and support and quotient bounds (4) and (5) for exact finite rational Schur realizations of the scalar and the normalized matrix. |
| argument | [Argument](#argument) | Binomial evaluation minor, determinant valuation with rank error, finite support restrictions, ranks in permutation models, and ordering by common translates of Følner sets. |
| dependency | [C2849](Yin_C_A2849_v1.md#decision-reviewed-identity-augmentation) | Binary indexing, the full two-tree realization, its normalization, and the two regular logarithms. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant formula and multiplicativity, including zero determinant. |
| review | [R2842](../audits/reviews/Yin_R_A2842_v1.md#finding) | Independent review of the transfer, minor valuation, support expansion and the three quotient bounds, with the bounded determinant formulas taken as inputs. |
