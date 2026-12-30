---
author: Yin
---

# Finite root lattices and the negative spectrum of the integral part

At 2026-12-30T15:21 UTC a strategy delegate for Yin developed this comparison of the denominators from finite root lattices for [S49](../strategies/Yin_S_A0049.md#route) and the two torsion-free questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I checked the estimates and the example, and added the simultaneous endpoint test (5)–(6).

## Statement

Use the left regular representation, its trace summed on matrix diagonals \(\mathrm t\), and the omitted-zero logarithm \(\mathcal P\).
Over the integral group ring of any discrete group let \(Y=Y^*\) be of order \(h\) and \(T\) be an \(m\)-by-\(h\) matrix with rows \(t_i\).
Write
\[
 S=Y+T^*D^{-1}T,\qquad D=\operatorname{diag}(n_1,\ldots,n_m),\qquad
 R=Y+T^*T,\qquad F=\mathcal P(S)+\sum_i\log n_i .
\]
Assume the \(n_i\) are positive integers and \(S\) is positive and injective.
Absorb any terms with \(n_i=1\) into \(Y\) and arrange \(n_1\ge\cdots\ge n_m\ge2\).
The parameters to bound are \(h,m,\|Y\|_{\ell^1},\|T\|_{\ell^1}\), with the \(n_i\) unrestricted.
In applications with rational \(Y\), if \(qY\) is integral for a bounded positive integer \(q\), replace \(Y,T\) by \(q^2Y,qT\) at a cost of \(2h\log q\) added to \(F\).

The empty list \(m=0\) is allowed, and \(h\ge1\).
Here and below coefficient sums are sums of absolute values.

* The logarithm \(F\) occurs on a positive injective integral matrix of trace minus twice its order equal to \(\mathrm tR-2h\).
  The denominators may be arbitrary.
  If \(Y\ge0\), then \(F\ge\mathcal P(R)\).
  Even when \(Y\) has negative spectrum, for fixed evaluated \(Y,T\) a finite list of such comparisons after absorption and clearing denominators suffices.
  A uniform bound on the denominator needed in the first absorption in the negative case fails even over a fixed free group with one high coordinate and trace excess five.
* For \(m\ge1\), the two-sided inequality (3) separates the contributions of the ranks at each denominator scale from the negative logarithmic integral below a chosen inverse power of the smallest denominator.
  It requires no rank integrality.
* Over all torsion-free groups, individual finiteness of \(F\) is equivalent to individual finiteness in A0006.
  A finite lower bound on \(F\) uniform at each bound on the four parameters above is equivalent to the original uniform bound together with the upper bound on \(L_p-A\) below.
  On the subfamily \(Y\ge0\) the original uniform bound alone is equivalent.
  If the original uniform bound holds but the enlarged bound fails, (4) forces unbounded loss even below every fixed inverse power of the largest remaining denominator.
  There is then a sequence with \(F\to-\infty\) for which every denominator simultaneously is the last admissible integer in its coordinate.
  Its relative distance to the real endpoint tends to zero faster than any power of the inverse smallest denominator, by (6).

## Argument

### What the finite blocks cost

For the passage from a finite \(A_{n-1}\) component, identify its dual with the orthogonal projections of \(\mathbb Z^n\) off the constant vector.
Indeed the pairings with \(e_j-e_n\) are the coordinate differences.
For each translated pairing vector \(u\) subtract the nearest integer to its mean from every coordinate.
With \(\bar u\) now its mean and \(a=\sum_j(u_j-\bar u)^2\), we have \(n\bar u^2\le a\) since every \(u_j\) is integral and \(|\bar u|\le1/2\).
Thus \(\sum_j |u_j|\le\sum_j u_j^2\le2a\).
If the summed squared projection norm of the high coordinates is at most \(H\), summing over the coordinates, components and group labels gives
\[
 \sum_i\|t_i\|_{\ell^1}\le\sum_i\|U_i\|_{\ell^1}\le2H,\qquad
 \sum_i\|U_i^*U_i\|_{\ell^1}\le4H^2 ,
\]
where \(U_i\) collects those integral lifts and \(t_i\) is its row sum.
There are at most \(2H\) nonzero \(U_i\).
The orthogonal projections give Gram matrices \(U_i^*U_i-t_i^*t_i/n_i\).
An uncoupled component contributes just the nonnegative \(\log n_i\).
For a positive integral high block of trace at most \(H\) on a torsion-free group, [C2549 (2)](Yin_C_A2549_v1.md#statement) bounds its coefficient sum as well.

When \(m=0\) use the matrix \(Y\) itself.
Conversely every such \(S\) with \(m\ge1\) occurs with exactly these root costs.
For each \(i\) use the Gram matrix \(I+J\) of \(e_j-e_{n_i}\), \(1\le j<n_i\), with \(J\) the all-ones matrix.
It has determinant \(n_i\) and inverse \(I-J/n_i\).
Couple only the first root to the high block \(R\) by \(t_i\).
Eliminating the roots gives \(S\), so the entire integral matrix is positive injective with logarithm \(F\) by [bounded triangular factorization](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
Its order is \(h+\sum_i(n_i-1)\) and its trace minus twice its order is \(\mathrm tR-2h\).
If desired, add twice one fixed root to each high basis vector, choosing the sign separately to make the real cross term nonnegative at the identity.
This integral shear preserves the Schur complement and logarithm, makes every high diagonal coefficient at least eight and adds at most \(8h+4\|T\|_{\ell^1}\) to the trace.
Thus arbitrarily small negative parts of \(Y\) are relevant even with genuine finite root blocks.

### Exact comparison in bounded order

Put \(M=\max(1,\|Y\|_{\ell^1}+\|T\|_{\ell^1}^2)\).
The inequality \(R\ge S+T^*T/2\) gives a bounded map \(U\) of norm at most \(\sqrt2\) by extending \(U R^{1/2}=T\) from the dense range.
This map commutes with right translations by construction.
Set
\[
 E=(D-I)^{1/2},\qquad C=I-UU^*,\qquad B=I+ECE.
\]
Then \(B\) is positive injective, \(B\le D\), and
\[
                          F=\mathcal P(R)+\mathcal P(B).            \tag{1}
\]
In fact, with \(V=(I-D^{-1})^{1/2}U\),
\[
 S=R^{1/2}(I-V^*V)R^{1/2},\qquad
 B=D^{1/2}(I-VV^*)D^{1/2}.
\]
Congruence by a positive injective bounded operator preserves the trace dimensions of positive and negative spectral subspaces and hence the nullity.
For \(W A W\) with \(W\) positive injective and \(A=A^*\), the map \(W\) followed by projection onto the positive spectral subspace of \(A\) is injective on the positive spectral subspace of \(W A W\), by strict positivity of the form there.
Polar decomposition gives the dimension inequality, and negating \(A\) treats the other sign.
For the reverse inequality intersect the original sign subspace with the spectral range of the factor above \(\epsilon>0\), use the bounded inverse there and let \(\epsilon\downarrow0\).
Here and below the dimension lost on intersecting with a subspace is at most its codimension, by projection onto its complement.
The nonzero spectra of \(V^*V,VV^*\) agree with trace multiplicities, so the two middle operators are positive injective with equal logarithms.
[Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) proves (1), including minus infinity.

If \(Y\ge0\), then \(U\) is a contraction, \(B\ge I\) and
\[
                  F\ge\mathcal P(R),\qquad \mathcal P(S)\le\mathcal P(R).
                                                                    \tag{2}
\]
The second inequality follows by spectral comparison from \(S\le R\).
This removes all denominators at once, with \(\|R\|_{\ell^1}\le M\).
The two logarithms of \(S,R\) are finite simultaneously.
For fixed evaluated \(Y,T\), even without \(Y\ge0\), finitely many such comparisons suffice.
If \(b=\|Y_-\|>0\), positivity forces some \(n_i\le\|T\|^2/b\).
Branch over these finitely many choices of \(i,n_i\), absorb that term into \(Y\) and repeat with one fewer row.
Each terminal case uses (2) with the fixed absorbed denominators cleared, retaining their logarithms in \(F\).
The cutoffs depend on the evaluation, even on a fixed group with moving labels.

### A bound with every denominator scale retained

For any matrix \(Z\) let \(\ell(Z)\) integrate \(\max(0,-\log x)\) on the strictly positive singular spectrum with the summed trace.
For \(1\le j\le m\) put
\[
 Y_j=Y+\sum_{i>j}t_i^*t_i,\qquad r_j=j-\mathrm t\mathbf1_{\{0\}}(Y_j),\qquad
 A=\sum_{j=1}^m r_j\log(n_j/n_{j+1}),\qquad n_{m+1}=1 .
\]
These \(r_j\) are nonnegative real numbers.
For \(m\ge1,\ p>0\) define the remaining integral at the lower end of the spectrum by
\[
 L_p=\int_{(0,n_m^{-p})}\log(n_m^{-p}/x)\,d\mu_B(x),
\]
where \(\mu_B\) is the spectral measure for \(\mathrm t\).
Then
\[
 \begin{split}
 \mathcal P(R)+A-L_p-K_p &\le F\le \mathcal P(R)+A-L_p+m\log 2,\\
 K_p&=\sum_{j=1}^m\big(j\log2+\ell(Y_j)+h\log M\big)
                  +p\big(\ell(Y)+h\log M\big).
 \end{split}                                                       \tag{3}
\]
In particular there is no assumption of integer dimension or of determinant class in the inequalities.
The lower bound may itself be minus infinity.

To prove (3) let \(C_j\) be the leading \(j\)-by-\(j\) corner of \(C\), and \(U_j\) the first \(j\) rows of \(U\).
The identity
\[
 Y_j=R^{1/2}(I-U_j^*U_j)R^{1/2}
\]
shows that \(C_j=I-U_jU_j^*\) has rank \(r_j\) by the nullity argument above.
Moreover \(\ell(C_j)=\ell(I-U_j^*U_j)\le\ell(Y_j)+h\log M\).
Indeed each decreasing singular value of the product is at most \(M\) times the corresponding one of its middle factor and their ranks agree.
For the singular comparison, multiplication on the left by a bounded operator of norm \(a\) increases norms of vectors by at most \(a\), so spectral subspace comparison gives the bound, and adjoints handle the right factor.

Write \(N(Z,x)=\mathrm t\mathbf1_{(x,\infty)}(|Z|)\).
For \(n_{j+1}<x\le n_j\) we have
\[
       N(C_j,x/(n_j-1))\ \le\ N(B,x),\qquad N(B,2x)\ \le\ r_j .
\]
For the first inequality let \(E_j\) be the corresponding corner of \(E\).
The inverse norm bound \(\|E_j^{-1}\|\le(n_j-1)^{-1/2}\) gives the lower count for \(E_j C_j E_j\).
Its spectrum is above or equal to \(-1\), so singular values above \(x\ge1\) come from its positive spectrum and persist for the compression of \(B\) and hence for \(B\).
For the second inequality restrict to the direct sum of \(\ker(E_jC_jE_j)\) in the first \(j\) positions and all remaining positions.
This subspace has codimension \(r_j\).
The first diagonal compression there is the identity and the second is at most \(n_{j+1} I\).
Positivity bounds the full quadratic form on this subspace by \((1+n_{j+1})I\), by applying Cauchy–Schwarz to the two images under \(B^{1/2}\).
This proves the upper count.

Integrating with \(dx/x\) above one bounds \(\mathrm t\log^+ B\) above by \(A+m\log2\), since \(B\le D\).
In the lower bound the loss from \(r_j\) on the indicated interval is at most \(r_j\log2+\ell(C_j)\), by integrating separately for every positive singular value \(s\) the part where \(x\ge(n_j-1)s\).
This accounts for the sum in \(K_p\).
The trace mass of \(B\) below one equals that of \(Y\) below zero, by congruence first with \(E\), then the polar decomposition of \(U\) and congruence with \(R^{1/2}\).
Call this mass \(\beta\).
Since \(Y\ge-T^*D^{-1}T\ge-M I/n_m\),
\[
                \beta\log n_m\le\ell(Y)+h\log M,\qquad
             L_p\le\ell(B)\le L_p+p\beta\log n_m .
\]
Together with (1) these give (3).

### A genuine small negative part

On the fixed free group \(F(a,b,c,d)\) let \(P_l\) be the adjacency operator for
\[
                      a,b,c,d,\ a^l b a^{-l}
\]
and their inverses, with integer \(l\ge2\).
Then \(\epsilon_l=\sup\sigma(P_l)-6>0\) and \(\epsilon_l\to0\).
Here are direct estimates.

For each fixed \(l\) there is a nonempty reduced relation of length \(k=2l+2\).
In any block of \(k\) letters after a preceding letter, at least one of the \(9^k\) possible reduced continuations is forbidden in a geodesic, by cyclically starting this relation at a suitable letter.
Consequently sphere sizes have exponential growth rate at most \((9^k-1)^{1/k}<9\).
Choose \(1/3<z<1\) sufficiently close to \(1/3\) that the radial function \(f(g)=z^{|g|}\) is square summable for this generating set.
Across each edge the ratio of its two values is \(z,1\) or \(1/z\).
Summing \(2f(g)f(h)\ge 2z(f(g)^2+f(h)^2)/(1+z^2)\) over edges yields Rayleigh quotient at least \(20z/(1+z^2)>6\).

No reduced relation has length less than \(l\).
Indeed move all occurrences of \(a\) to the right, recording the current exponent as height.
At distinct heights the conjugates of \(b,c,d\) by powers of \(a\) form a free family, as seen by expanding reduced products and grouping successive letters of the same height.
The fifth letter adds \(l\) to the height for \(b\), so its height range is disjoint from the original one in a word of length less than \(l\).
Consecutive inverse letters of this free family could then only arise from adjacent inverses in the original word, since intervening \(a\)'s in a reduced word have the same sign.
Words involving only \(a\) give no relation either.

For \(s=\lfloor(l-1)/2\rfloor\ge1\), the squared coefficient norm \(\|P_l^s\|_2^2\) therefore equals the moment of order \(2s\) on the ten-regular tree and is at most \(6^{2s}\).
The tree bound and the strict increase at a nonfree marking are classical, as in [Kesten, Theorem 3, (4.5)–(4.6)](../literature/pdf/Kes59.pdf#page=12) with walk normalization removed.
For the tree bound orient toward a fixed end and apply \(2|uv|\le |u|^2/3+3|v|^2\) with \(u\) the parent and \(v\) the child, giving total coefficient six at each vertex.
In the original four generators the support radius of \(P_l^s\) is at most \(r=(2l+1)s\).
For a function \(f\) supported in a free group ball of radius \(r\), convolution norm is at most \((r+1)^{3/2}\|f\|_2\).
This follows from [Haagerup, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain), and we give the needed estimate here.
Indeed for support of length exactly \(j\) split convolution according to cancellation length \(0\le i\le j\).
For output \(uv\) with \(|u|=j-i\) the sum at that length has terms \(f(uw)\xi(w^{-1}v)\) with \(|w|=i\) and the two inputs reduced as written.
Apply Cauchy–Schwarz in \(w\) and sum over \(u,v\), dropping the condition that \(uv\) is reduced after taking the two sums of squares.
Unique splitting of each input bounds the squared norm by \(\|f\|_2^2\|\xi\|_2^2\).
Summing over \(i\), then applying Cauchy–Schwarz over \(j\), proves the ball bound.
Thus \(\|P_l\|\le6(r+1)^{3/(2s)}\to6\).

Take \(Y=6-P_l\), \(t_1=1\) and \(n=\lceil1/\epsilon_l\rceil-1\) for large \(l\).
Then \(S\) is strictly positive, \(n\to\infty\), and
\[
               \inf\sigma(B)=\frac{1-n\epsilon_l}{1-\epsilon_l}
                           \le\frac{\epsilon_l}{1-\epsilon_l}\to0 .
\]
The root realization has trace excess five with its single high diagonal coefficient seven.
This defeats both a uniform cutoff for the first absorption and a uniform positive lower spectral gap for \(B\).
It does not refute either logarithmic bound.
Indeed in this example \(F=\mathcal P(nY+1)\ge0\).
For each fixed \(l,n\), complete the partial left generator permutations of increasingly large ordinary free group balls to permutations of the balls.
Their finite image groups distinguish every fixed nonidentity word eventually by its action on the identity.
Thus regular moments of the corresponding finite convolution matrices converge, with a common norm bound, to the moments of \(nY+1\).
The product of nonzero singular values of a finite integral matrix is at least one, as its square is the sum of squares of all minors of order equal to the rank.
Apply this to the finite matrices with normalized trace and use continuity of \(\log\max(\delta,|x|)\) for \(0<\delta<1\).
For each fixed \(\delta\) the possible loss from zero eigenvalues vanishes since the limiting operator has a positive gap, by continuous approximation of the zero indicator from above in that gap.
This gives the assertion by taking \(\delta\) below that gap.

### Implications for the two questions

For a single evaluation, the integral matrix
\[
                        \begin{pmatrix}Y&T^*\\-T&D\end{pmatrix}
\]
is injective with logarithm \(F\), by triangular elimination, of order \(h+m\) and coefficient sum at most \(\|Y\|_{\ell^1}+2\|T\|_{\ell^1}+\sum_i n_i\).
Thus individual finiteness for all such data is equivalent over the torsion-free class to the original individual question, by taking \(m=0\) with \(Y\) an arbitrary injective integral Gram and applying [C461](Yin_C_A0461_v1.md#statement).
For fixed evaluated \(Y,T\) the finite branching argument also gives a bound uniform in every admissible denominator tuple under individual finiteness on that group.

The uniform assertion for \(F\) at each fixed bound on \(h,m,\|Y\|_{\ell^1},\|T\|_{\ell^1}\) over all torsion-free groups is equivalent to the conjunction of the original uniform assertion and a uniform upper bound for \(L_p-A\) for \(m\ge1\) at the same parameter bounds, for any one fixed \(p>0\).
Indeed the empty list includes every injective integral Gram \(Z^*Z\) with coefficient cost at most \(\|Z\|_{\ell^1}^2\) and twice the logarithm.
The passage to arbitrary inputs over the class is the [last step of C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions), which treats failure of integrality separately.
Also the upper estimate in (3) and \(\mathcal P(R)\le h\log M\) force the bound for \(L_p-A\).
Conversely, an original uniform bound \(-f(h,M)\) for coefficient sums at most \(M\) would give \(\mathcal P(R)\ge-f(h,M)\) and \(\ell(Y_j)\le h\log M+f(h,M)\), including \(Y_m=Y\).
Now use the lower estimate in (3).
In particular (2) alone gives equivalence to the original uniform question on the subfamily \(Y\ge0\).
If the original uniform bound holds but the enlarged test fails, one may first pass to a subsequence where each denominator is fixed or tends to infinity.
Absorb the fixed ones and clear their common denominator as above.
The remaining minimum tends to infinity and \(L_p-A\) must be unbounded for every fixed \(p>0\) along a sequence with \(F\to-\infty\).
The extra obstruction is therefore a logarithmic integral below every fixed inverse power of the smallest remaining denominator, after crediting the separate ranks at all scales.

### A necessary size of the integral even below powers of the largest denominator

Continue only in the alternative where the original uniform bound holds and \(F\to-\infty\) with all \(n_i\to\infty\).
In that alternative alone, [C1114](Yin_C_A1114_v1.md#statement) forces integer ranks of integral matrices, since a failure of complex strong Atiyah would already contradict individual finiteness.
We can discard certain rows so that \(r_1=1\), hence \(A\ge\log n_1\) since the ranks of the nested corners \(C_j\) are nondecreasing.
Indeed \(r_1\) is zero or one by its formula in terms of \(Y_1\).
If zero then \(C_{11}=0\), so \(B_{11}=1\).
For \(i>1\) positivity of \(B\) and \(B_{ii}\le n_i\) give
\[
                \|C_{1i}\|\le\sqrt{2/(n_1-1)} .
\]
Such a nonzero entry would have a uniform positive lower norm.
To see this write \(u_i\) for the individual rows of \(U\) and form
\[
 H_i=\begin{pmatrix}R&t_i^*\\t_1&0\end{pmatrix}
     =W\begin{pmatrix}I&u_i^*\\u_1&0\end{pmatrix}W,
                 \qquad W=\operatorname{diag}(R^{1/2},1).
\]
The rank is \(h+\operatorname{rank}(C_{1i})\) by elimination with pivot \(I\) since \(C_{1i}=-u_1u_i^*\).
Right multiplication by \(W\) preserves the closure of the range by density, and left multiplication preserves its dimension by injectivity and polar decomposition on that closed range.
If \(C_{1i}\ne0\), integrality of the rank of \(H_i\) gives injectivity, and
\[
   -f(h+1,M+2\|T\|_{\ell^1})\le\mathcal P(H_i)
         =\mathcal P(R)+\mathcal P(C_{1i})\le h\log M+\log\|C_{1i}\|.
\]
Use a nonnegative bound function nondecreasing in its second argument throughout.
This contradicts the small norm for all sufficiently large \(n_1\).
Hence the first row and column of \(C\) vanish in this case.
Drop \(t_1\) and replace \(Y\) by \(Y+t_1^*t_1\).
This increases \(S\), preserves \(R\) and deletes an identity summand of \(B\), keeping \(F\) unchanged by (1).
Iterate at most \(m\) times, passing to subsequences to keep the size fixed.
The empty list is impossible by the supposed bound on \(R\).

Use the resulting parameters, a common upper bound \(M\), and any fixed \(0<\theta<1\).
Then with \(c=(1-\theta)/(1+2h\log M+f(h,M))\) we obtain
\[
  \delta=\exp(-c\log n_1\log n_m),\qquad
          \int_{(0,\delta)}\log(\delta/x)\,d\mu_B(x)-\theta A
                         \longrightarrow+\infty .                    \tag{4}
\]
Indeed cutting \(\ell(B)\) down to this integral costs at most
\(\beta c\log n_1\log n_m\le(1-\theta)\log n_1\le(1-\theta)A\).
The lower estimate for \(\mathrm t\log^+ B\) in (3) and the assumed original bound give \(\ell(B)-A\to+\infty\).
This proves (4), with a cutoff smaller than every fixed inverse power of \(n_1\) eventually.
The vanishing spectral gap of the free group example alone gives no such accumulation estimate.
Neither exclusion of (4) nor the original uniform bound is proved here.

### Moving to the last admissible integers

The following applies only if the original uniform bound holds over the torsion-free class but the bound for \(F\) fails.
Take the smallest number of rows \(m\) allowing failure for some fixed finite bounds on the other data.
It is positive.
Along a sequence with \(F\to-\infty\), all denominators tend to infinity after passing to a subsequence.
Otherwise absorption and clearing a fixed denominator contradict minimality.
Each replacement of one denominator by one gives a value of \(F\) bounded below by a common \(-K\), by minimality with the increased coefficient bound for absorption.
This remains true after increasing other denominators as long as positivity and injectivity hold.

Fixing the others, write \(R_i\) for the matrix at \(n_i=1\), \(uR_i^{1/2}=t_i\) and \(C^{(i)}=1-uu^*\), using (1) with just one row.
The symbols \(R_i,u,C^{(i)}\) refer to this separate one-row application.
The other denominators are held in the constant term \(Y^{(i)}=Y+\sum_{j\ne i}t_j^*t_j/n_j\).
For a real value \(t\ge1\) the admissibility criterion is positivity and injectivity of \(1+(t-1)C^{(i)}\), by the same congruence and polar decomposition.
Throughout the admissible interval
\[
           F(t)=F(1)+\tau\log(1+(t-1)C^{(i)}).                     \tag{5}
\]
Every value at an admissible integer is finite by the integral block realization and the original hypothesis.
If \(C^{(i)}\ge0\), then \(F(n_i)\ge F(1)\), impossible once \(F<-K\).
Otherwise there is a last admissible integer.
By concavity of the integral of the scalar logarithm in (5), the value at this last integer is at most \(F(n_i)\).
Move to that integer and do this successively for all rows.
An inadmissible larger value stays inadmissible when other denominators increase, by operator order.
The new tuples therefore have \(F\to-\infty\) with every coordinate simultaneously at its last admissible integer.

At these tuples use the final \(C^{(i)}\) and put
\[
        q_i=1+\|(C^{(i)})_-\|^{-1},\qquad
        \alpha_i=\inf\sigma(1+(n_i-1)C^{(i)})=\frac{q_i-n_i}{q_i-1}.
\]
The real endpoint is \(q_i\in[n_i,n_i+1]\), and the negative spectral mass of \(C^{(i)}\) is at most \(\beta\).
Indeed it equals the negative mass for \(Y^{(i)}\ge Y\) by the congruence used in (3).
Thus \(F(n_i)-F(1)\ge\beta\log\alpha_i\), taking the vacuous lower bound for \(\alpha_i=0\).
Here \(\beta>0\) and \(\beta\log n_m\le\ell(Y)+h\log M\) after sorting, with right side uniformly bounded by some \(H>0\).
Consequently for every row at once,
\[
               \alpha_i\le n_m^{(F+K)/H},\qquad
               0\le\frac{q_i-n_i}{n_i}\le2 n_m^{(F+K)/H}           \tag{6}
\]
eventually, by solving for \(q_i\) when \(\alpha_i\le1/2\).
In fact \(q_i<n_i+1\) eventually.
Otherwise the matrix at \(n_i+1\) is positive semidefinite with kernel of dimension at least one, by clearing denominators and applying integer ranks in this branch.
On every nonzero vector in that kernel \(t_i\) is nonzero by injectivity at \(n_i\), so \(Y\) has strictly negative quadratic form there, contradicting \(\beta\to0\).
In particular these are simultaneous errors smaller than every inverse power of the smallest denominator in relative size.
After this change the estimate (4) still applies without removing rows.
Indeed removal in its proof would give the same unbounded loss with fewer rows, against minimality.
A shrinking spectral gap alone, as in the example, does not imply these conclusions.

## Current assessment

[Selected decision](#decision-reviewed-endpoints)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All denominator comparisons, the example on a fixed free group, equivalences and conditional endpoint restrictions. |
| argument | [Argument](#argument) | Root coordinates, congruences, rank and logarithm estimates, free group norm bounds, reduction of the number of rows and simultaneous extremal choices. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Coefficient bound for the high block from its summed positive trace. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Individual finiteness on the torsion-free class from the test on injective integral Gram matrices. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Extension from bounded injective inputs to arbitrary matrices over the class in the uniform test. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integer ranks forced in the branch assuming the original uniform bound. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular factorizations with bounded shears. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity of the determinant for bounded operators including zero determinant. |
| support | [Kes59, Theorem 3](../literature/pdf/Kes59.pdf#page=12) | Tree bound and free generation in the specific case proved directly. |
| support | [Haa79, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Homogeneous inequality for free groups, proved here at the needed scope. |

### Decision reviewed-endpoints

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:48 |
| status | proved |
| reason | R2546 checked the free group example, the comparisons at every denominator scale, the two class-wide reductions and the simultaneous movement to the last admissible integers. The ranks in the conditional branch are derived from the assumed original bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All denominator comparisons, the example on a fixed free group, equivalences and conditional endpoint restrictions. |
| argument | [Argument](#argument) | Root coordinates, congruences, rank and logarithm estimates, free group norm bounds, reduction of the number of rows and simultaneous extremal choices. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Coefficient bound for the high block from its summed positive trace. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Individual finiteness on the torsion-free class from the test on injective integral Gram matrices. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Extension from bounded injective inputs to arbitrary matrices over the class in the uniform test. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integer ranks forced in the branch assuming the original uniform bound. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular factorizations with bounded shears. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity of the determinant for bounded operators including zero determinant. |
| support | [Kes59, Theorem 3](../literature/pdf/Kes59.pdf#page=12) | Tree bound and free generation in the specific case proved directly. |
| support | [Haa79, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Homogeneous inequality for free groups, proved here at the needed scope. |
| review | [R2546](../audits/reviews/Yin_R_A2546_v1.md#finding) | All statements, including (1) through (6), the example and the exact hypotheses for the additional tail obstruction. |
