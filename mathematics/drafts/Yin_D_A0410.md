---
author: Yin
---

# DoS: Can finite rational Schur elimination retain the loss on the three labels?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), the scalar remaining after elimination in [C2849](../claims/Yin_C_A2849_v1.md#binary-words-and-two-probability-lists) would suffice as a single output.
Its matrix realization has a much larger arithmetic cost than its logarithmic integral suggests.
A collection of row differences exposes a binomial minor with denominator of logarithmic size comparable to the product of the matrix size and the depth of the small singular values.

This gives two tests of the same integral elimination, even in a nonamenable overgroup.
The supports of the auxiliary solutions must expand every finite set by a specified amount.
If a sofic quotient detects the translation, a two-sided finite rational elimination requires a large pivot even when the pivot becomes singular in the quotient.
The argument uses finite minors at the prime two.
The augmentation alone sees the identity on the target, so the loss of rank at augmentation used in [C2815](../claims/Yin_C_A2815_v1.md#triangular-transformations) would miss this cost.

## Exact transfer and the scale of the question

Let \(K=\mathbb Z[1/2]\rtimes\mathbb Z\) with doubling, \(x=(1,0)\), \(t=(0,1)\), and let \(G\) be any torsion-free overgroup of \(K\).
Take the parameters and matrices of [C2849](../claims/Yin_C_A2849_v1.md#decision-reviewed-identity-augmentation), checked in [R2838](../audits/reviews/Yin_R_A2838_v1.md#finding).
For an integer \(k\ge 1\) write
\[
  h=2^k,\quad M=h^2,\quad m=2k+1,\quad R=M+2k,\qquad
  P=2^{-R}(1+x+\cdots+x^{M-1})(1+x)^M t^m .
\]
Use either \(S=P\) or \(S=X_k=T_1^{-1}T\) of C2849, of size \(d=1\) or \(d=d_k=6h+2k-1\), respectively.
Both are injective with left regular logarithmic integral \(-R\log 2\) in the **summed** trace, unchanged on \(G\) by decomposition over right cosets of \(K\).

Test an integral matrix and a finite rational solution
\[
 W=\begin{pmatrix}A&B\\ C&D\end{pmatrix}\in M_{d+s}(\mathbb ZG),
 \qquad D\in M_s(\mathbb ZG),\qquad Y\in M_{s,d}(\mathbb QG),
 \qquad DY=C,\quad A-BY=S .                                      \tag{1}
\]
Assume \(D\) injective in left convolution.
Write \(b_i=\max(1,\sum_j\|D_{ji}\|_{\ell^1})\) and \(L=\sum_{i=1}^s\log_2 b_i\).
The factorization
\[
 W=\begin{pmatrix} S&B\\0&D\end{pmatrix}
       \begin{pmatrix} I&0\\Y&I\end{pmatrix}
\]
gives injectivity and \(\mathcal P_G(W)=\mathcal P_G(D)-R\log 2\) by [bounded triangular factorization and multiplicativity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The shear is conjugate to its inverse by a diagonal sign.
This remains valid if \(\mathcal P_G(D)=-\infty\), and injectivity allows the omitted-zero convention throughout.
Thus for \(S=P\), bounded \(s\) and bounded \(\|W\|_{\ell^1}\) as \(k\) grows would disprove uniformity, since \(\mathcal P_G(D)\le s\log\max(1,\|D\|_{\ell^1})\).
One fixed template would suffice by assigning letters to the bounded list of signed occurrences and passing to a subsequence.

## A finite minor estimate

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

## The binomial minor in the normalized system

For \(S=X_k\) let \(\ell=h/2\), let \(i=1,\ldots,\ell\), and use suffix variables \(v_\beta\) of length \(k\) with binary indices \(j=0,\ldots,\ell-1\), in order of increasing bit significance.
Use differences of output rows \(y_i-y_{i-1}\) where the indices denote the prefixes of length \(k\) in [the two trees](../claims/Yin_C_A2849_v1.md#computing-the-difference-with-two-trees).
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

## Expansion of the auxiliary supports

For \(S=P\) use the only input column, set \(r=R\) and \(J=R\).
For \(S=X_k\) use the columns in (3), its value of \(r\), and
\[
                           J=\ell r-v_2(\det H)\sim hM/2 .
\]
Let \(V_i\) be the union of supports in row \(i\) of \(Y\) over the selected columns.
Then every finite \(F\subset G\) satisfies
\[
                    \sum_i |V_i F|\log_2 b_i\ \ge\ J|F| .           \tag{4}
\]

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

## When a quotient detects the translation

Suppose \(G\) maps to a sofic group with nontrivial image of \(x\).
Use permutation approximations of the image on \(N\) sites, asymptotically multiplicative on every fixed list with each nonidentity element fixing \(o(N)\) sites.
It suffices to restrict to the countable subgroup generated by the data.
Take \(N\) to infinity for each fixed \(k\) and fixed realization (1).
Write \(B_N,D_N\) for the resulting integral matrices and put
\[
              e_N=\dim_{\mathbb Q} B_N(\ker_{\mathbb Q}D_N).
\]
Then
\[
        L+r\liminf_N e_N/N\ \ge\
        \begin{cases}
           R(1-1/q),&S=P,\\
           J/7,&S=X_k,
        \end{cases}                                                \tag{5}
\]
where \(q\) is the order of the image of \(x\), with \(1/\infty=0\).
In particular \(q\ge3\) since conjugacy to the square forces every finite such order to be odd.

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
Choose disjoint triples greedily, keeping at least \((N-o(N))/7\) of them, since each site belongs to at most three triples and a chosen triple meets at most six others.
Select the inputs at the starting sites and the outputs at their \(t\) images.
This gives disjoint copies of \(-2^{-r}H\), so (2) gives the second line of (5).

If \(B=ZD\) for any \(Z\) over \(\mathbb QG\), then \(e_N=o(N)\) by the same approximate product calculation.
This includes every pivot invertible over \(\mathbb QG\).
In this case a bounded integral template producing \(P\) forces \(x\) to die in every sofic quotient at all sufficiently large stages.
For \(X_k\), the necessary lower bound for \(L\) is of order \(hM\), even though the summed negative logarithm has size only \(R\log 2\).
A one-sided lift must instead allow the rank defect in (5) whenever the right side exceeds \(L\).

## Limits

These tests apply to the exact finite equations, including a scalar output after collapsing the trees.
They charge support expansion and denominators of finite minors, with no inference that the regular logarithm of \(D\) equals either cost.
They leave open a large expanding solution in an overgroup where no sofic quotient detects \(x\), or a one-sided solution with the indicated rank defect.
An affiliated inverse without a finite rational solution in (1), or an identity only of regular logarithms, need not give the finite equations used here.
Neither torsion-free question of A0006 is settled.
