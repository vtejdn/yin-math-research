---
author: Yin
---
# Prescribing small spectral counts with bounded error in the logarithmic threshold

For an injective positive operator with finite logarithmic integral, write \(F(t)\) for its spectral mass below \(e^{-t}\).
This is a nonincreasing integrable function of \(t>0\).
Within a bounded displacement of the argument and an exponentially small error in mass, these two conditions suffice for a fixed integral group ring word on solvable groups.
In particular **every positive integrable decreasing function with \(f(t+1)/f(t)\rightarrow1\)** occurs up to asymptotic equivalence.

I developed this construction for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
It uses [the binary intervals of C1237](Yin_C_A1237_v1.md#choosing-the-periods-and-joining-intervals) and [the two estimates for the counter in C1242](Yin_C_A1242_v1.md#the-group-ring-matrix).
A pair of linear recurrences selects a prescribed position within each interval.
The large part of the inverse then factors through one site.
The size at that site can be measured by a corner, and a polynomial factor in the length allows us to retain its size up to **constant** factors through conversion to the group ring.

## Statement

There is a fixed element \(x\) of the integral group ring of a free group on finitely many generators, with constants \(c,C>0\), for which the following holds.
Let \(f:[1,\infty)\rightarrow[0,\infty)\) be eventually nonincreasing and integrable near infinity.
There is a finitely generated solvable marked group \(G\) of derived length at most four, with all finite subgroups in a single normal elementary abelian \(2\)-subgroup, such that
\[
 \begin{split}
         &B=x^*x\ \text{is injective on }\ell^2(G),\qquad
                              0\le\tau\log B<\infty,\\
         & f(t+C)-C e^{-ct}\le
               F_B(t):=\tau\mathbf1_{(0,e^{-t})}(B)
                             \le f(t-C)+C e^{-ct}                    \tag{1}
 \end{split}
\]
for all sufficiently large \(t\), with onset allowed to depend on \(f\).
Here \(x\) is evaluated on the marking, operators act by left convolution, and \(\tau\) denotes the group trace.
Every countable list of targets can use the same group with varying markings.
There is no effectiveness requirement on the targets or markings.

Consequently, if \(f\) is eventually positive and \(f(t+1)/f(t)\rightarrow1\), then
\[
                                F_B(t)\sim f(t).                     \tag{2}
\]
This covers \(e^{-t^\beta}\) for \(0<\beta<1\), as well as all integrable eventually nonincreasing regularly varying tails.
Conversely an equivalent (2) for an eventually nonincreasing positive \(f\) and an injective \(B\) with finite logarithmic integral requires integrability near infinity.
The conclusion places no restriction on the growth of finite subgroups beyond the specified group structure.
It does not settle the torsion-free case.

## Argument

### Prescribing a single position

Use the notation of [C1242](Yin_C_A1242_v1.md#data-from-the-counter), with the further group \(D\) and compression specified below.
We recall the interval coordinates.
The first two groups \(J,J'\) of [C1237](Yin_C_A1237_v1.md#reading-a-prefix-during-addition) implement the counter and a test for a prefix on an independent row of bits.
At list index \(r\ge1\) prescribe any probabilities \(w_k\) at \(k\ge1\) such that \(2^k w_k\) are integers.
This is done by [the count following C1237 (14)](Yin_C_A1237_v1.md#choosing-the-masses) with \(2^k w_k\) words of length \(k\).
The index is supplied by one marked power of a fixed group generator.
The step \(V=U S_\xi\) in \(e\) increments the counter and moves an independent binary lamp row in \(C_2\wr\mathbb Z\).
The cut \(p\) marks the last position in each interval of length \(\ell=2^k\).
The projection \(\alpha=V p V^*\) marks the first, and \(L=V(e-p)\) is a forward shift killed at the last.

Put \(h=\ell-1\).
The destination bits at positions \(1,\ldots,h\) give a word \(\omega\) of length \(h\).
We prescribe for every such word and index a position
\[
          \ell/2\le m=m(r,k,\omega)\le h,\qquad d=h-m,               \tag{3}
\]
using just the first \(\ell/2\) bits of \(\omega\).
Thus the chosen position already has all the required bits available.
The choices across \(r,k\) and the permitted prefixes are arbitrary.

To implement (3), take
\[
       P=(\mathbb Z[1/2]\rtimes\mathbb Z)\times\mathbb Z\times\mathbb Z,
   \qquad
       (a,n,s,v)(b,j,t,w)=(a+2^n b,n+j,s+t,v+w).
\]
Use \(g_\epsilon=(\epsilon,1,0,0)\), \(\epsilon=0,1\), and the last two coordinate generators \(z_0,q\).
For a binary word \(\eta=\eta_1\cdots\eta_i\) write
\(G(\eta)=g_{\eta_i}\cdots g_{\eta_1}\), with empty product one.
It records its length and binary number, including leading zeros.
Let \(\mathcal D\subset P\) consist of
\[
                  (z_0^r q^h)^{-1}G(\eta)^{-1}
\]
for \(r\ge1,\ h=2^k-1,\ k\ge1,\ \ell/2\le i=|\eta|\le h\) for which the first \(\ell/2\) bits of \(\eta\) prescribe \(m=i\).
These indices have no collisions because the last two coordinates recover \(r,h\) and the remaining coordinates recover \(\eta\).

For \(D\) use the array group in the construction of \(J'\) of C1237 with this \(P,\mathcal D\) and central involution \(z''\).
Explicitly use two finitely supported integer arrays on \(P\) and one coordinate modulo two.
The group law adds coordinates with an extra bilinear term \(\sum_{a^{-1}b\in\mathcal D}A_a\widetilde B_b\) in the last coordinate, pairing the first array of the left factor with the second of the right.
Extend by simultaneous left translation of \(P\), which preserves this pairing.
For the coordinate generators \(a_i,b_j\) this gives
\[
              a_i b_j a_i^{-1}b_j^{-1}
                           =(z'')^{\mathbf1_{\mathcal D}(i^{-1}j)} .
\]
This group is finitely generated by the generators of \(P\), the two generators at the identity \(o\) and \(z''\).
Its quotient by the last involution is an extension of a torsion-free metabelian group by the torsion-free abelian arrays, hence torsion-free of derived length at most three.

Compress the counter by \((1-z'')/2\).
Thus \(\tau(e)=\kappa=1/16\) by [C1237 (5)](Yin_C_A1237_v1.md#choosing-the-periods-and-joining-intervals).
In interval coordinates a nonzero start at given \(k,\omega\) has trace
\[
                         \lambda_{k,\omega}
                           =\kappa w_k\,2^{-h}/\ell .                \tag{4}
\]
Using \(V^i\) from a start to the respective positions gives matrix units as in C1237.
All counts on the interval use the trace summed on the positions, times (4), with normalized trace on the remaining corner of \(D\).
The \(D\)-coordinate action is independent of the bit tests after conditioning on its central sign.
Positions, strings and lengths give orthogonal blocks with total site mass \(\kappa\).
If needed we split the starts further according to the bit at position zero, which does not change any count summed at \(k,\omega\).

### Two recurrences

Write \(b=b_o\) and form
\[
 \begin{split}
       D_1&=(\xi_0 g_0+\xi_1 g_1)L,\qquad R=\alpha(1-D_1^*)^{-1},\\
       H&=z_0^r\alpha(1-L^*)^{-1}p(1-qL)^{-1}\alpha,
                                      \qquad a=H a_o H^* .           \tag{5}
 \end{split}
\]
The two \(\xi\)'s denote the lamp bit projections at the current position.
All displayed inverses use the full identity and are finite sums on each interval, with the identity off \(e\).
On the start \(H\) is \(z_0^r q^h\), a unitary in that corner.
Thus \(a\) there is the translated generator \(a_{z_0^r q^h}\).
On an interval write \(G_i=G(\omega_1\cdots\omega_i)\), including \(G_0=1\).
The row \(R\) on this interval, with output at the start, has entries \(G_i^{-1}\).
Indeed the forward step \(D_1\) uses the bit at the destination and multiplication by the new letter on the left.
Consequently \(b_i'=G_i^{-1} b G_i\) satisfies in the negative central corner
\[
                     a b_i'-b_i'a=
                       \begin{cases}
                        2a b_i'& i=m,\\
                        0& i\ne m ,
                       \end{cases}                                 \tag{6}
\]
where \(a\) denotes its coefficient at the start.
This is exactly the relative index test in the definition of \(\mathcal D\).

Take \(M=2\).
On two input components \(u,v\) define the following affiliated matrix \(Y\).
Use the identity off \(e\).
On \(e-\alpha\) its outputs are
\((e-\alpha)(1-M D_1)u,(e-\alpha)(1-M D_1)v\).
On \(\alpha\) they are
\[
                      R p v-a R p u,\qquad a R b u-R b v .
\]
On each interval change both input and output coordinates at \(i\) by the unitary \(G_i^{-1}\), denoting the new input variables by \(u_i,v_i\).
The equations with the outputs as right sides are then
\[
 \begin{split}
      f_i&=u_i-Mu_{i-1},\qquad g_i'=v_i-Mv_{i-1} \quad(1\le i\le h),\\
      r_0&=w_h,\qquad s=2a b_m' u_m-\sum_{i=0}^h b_i'w_i,
                               \qquad w_i=v_i-a u_i .               \tag{7}
 \end{split}
\]
Here (6) was used in the second start equation.
No approximate cancellation is required.

The \(w_i\) are determined backwards by \(r_0\) and \(g_i'-a f_i\).
This map has uniformly bounded norm on Hilbert space columns of any length, by summing the norms of shifts with the geometric coefficients \(M^{-j}\).
The second start equation determines \(u_m\).
Thus
\[
 \begin{split}
   u_h &= M^d(2a b_m')^{-1}\Big(s+\sum_{i=0}^h b_i'w_i\Big)
                       +\sum_{j=m+1}^h M^{h-j}f_j,\\
   u_i &=M^{i-h}u_h-\sum_{j=i+1}^h M^{i-j} f_j .
 \end{split}                                                       \tag{8}
\]
These formulas give the inverse, also in the full affiliated algebra by the orthogonal sum over the intervals.
Split \(Y^{-1}\) into the part coming from the single row \(u_h\) in the second formula of (8), using \(v_i=w_i+a u_i\), and the rest.
The first part factors through one site and has norm at most \(C\sqrt\ell M^d\), by the norm of the row of unitaries in (8) and the square sum of the geometric factors.
The rest is uniformly bounded, since it solves backwards with \(u_h\) replaced by zero.
The entry from \(s\) to \(u_h\) is \(M^d/2\) times a unitary and the rest is zero in this entry.
Outside \(e\) put the identity entirely in the rest.
Throughout the proof positive constants \(c,C\) can vary between bounds, independently of lengths and prescriptions.

### Keeping a specified corner of the inverse

We first convert \(Y\) to a bounded matrix \(X_0\) with entries polynomial over the dyadic coefficients in the counter operators of C1242 and the independent factors.
Use [C1242 (1)–(2)](Yin_C_A1242_v1.md#realization-by-finite-systems) in its elementary path form for the inverses in (5) and their adjoints, leaving \(U,p,V,L,\alpha\) as symbols.
In particular its top left inverse corner is \(Y^{-1}\).
The construction uses only the algebraic path equations there, which apply to (5) since all its inverse operands are affiliated units.

We give precise bounds on the other entries.
Each inverse in (5) has norm at most \(\ell\) on an interval and has a uniform bound \(C e^{-ct}\) on the trace of the singular projection above \(e^t\) for \(t\ge1\).
Indeed the steps are forward or backward shifts with unitary edge labels.
Cutting a chain into lengths at most \(\lfloor e^t\rfloor\) costs at most \(\ell/\lfloor e^t\rfloor\) in summed rank while the new inverse has norm at most \(e^t\), as in [C1237 (10)](Yin_C_A1237_v1.md#eliminating-the-inverses).
Multiply by (4) and sum.
The same exponential bound, with new constants, holds for fixed finite sums, products and block matrices of such factors and bounded terms, by the truncation proof of [C1242 (3)](Yin_C_A1242_v1.md#realization-by-finite-systems).

By (2) of C1242 and the split after (8), write
\[
                          X_0^{-1}=Z_0+B_0 .
\]
Here \(Z_0\) is the lift of the part factoring through \(u_h\).
It still factors through one site on each interval and is zero off \(e\).
There is a fixed integer \(b_0\ge1\) such that
\[
          \|Z_0\|_{k,\omega}\le C\ell^{b_0} M^d,\qquad
          \mathrm t\mathbf1_{(e^t,\infty)}(|B_0|)\le C e^{-ct}.        \tag{9}
\]
The norm subscript means restriction to this interval type.
Indeed the two multiplying columns and the inverse of the auxiliary pivot are fixed expressions in the bounded terms and the indicated chain inverses.
They are bounded by a fixed power of \(\ell\) on each interval.
For the remainder the middle term is uniformly bounded.
Keep the entire factors \(D_1,L\) and their adjoints together in this construction.
The matrix and these estimates are then blockwise for the indicated interval coordinates.
In the original variables let \(P\) extract \(p\) of the first component and \(Q\) inject \(\alpha\) into the second component, with zeros elsewhere.
The adjoint changes of coordinates at the ends in (8) preserve unitarity, so
\[
              P B_0 Q=0,\qquad
           P Z_0 Q=\tfrac12 M^d\,\mathcal V_{k,\omega}               \tag{10}
\]
on the interval, with \(\mathcal V_{k,\omega}\) a unitary from the first site onto the last.

Fix an integer \(a_0>b_0+4\).
Let \(D_0\) be the \(a_0\)-by-\(a_0\) upper bidiagonal matrix with \(1-L^*\) on the diagonal and \(-1\) immediately above it.
Using column inclusions \(e_i\) into its coordinates numbered \(1,\ldots,a_0\), form
\[
                X_1=\begin{pmatrix}
                    D_0&e_{a_0}P&0\\
                    0&X_0&Q e_1^*\\
                    0&0&D_0
                    \end{pmatrix}.
\]
It is bounded, polynomial in the same data and invertible in the affiliated algebra.
In its upper triangular inverse write
\[
                  X_1^{-1}=Z+B_1
\]
where \(Z\) consists of all terms involving \(Z_0\).
The exponential estimate in (9) holds for \(B_1\) by the same argument because \(D_0^{-1}\) uses only fixed powers of one of the chain inverses.
Explicitly
\[
        Z=
           \begin{pmatrix}-D_0^{-1}e_{a_0}P\\ I\\0\end{pmatrix}
             Z_0
           \begin{pmatrix}0&I&-Q e_1^*D_0^{-1}\end{pmatrix}.        \tag{11}
\]
On each interval this still has rank at most one with summed trace on the positions and the other matrix indices.
Here and below rank one on such a block means trace one with the coefficient algebra trace normalized.

Denote by \(Z_*\) just the upper right block of (11), padded by zeros.
In that block it is also exactly the corresponding part of \(X_1^{-1}\), by (10).
Put
\[
             F_0=D_0^{-1}e_{a_0}p,\qquad
             F_1=(D_0^{-1})^*e_1\alpha,
\]
viewed as columns in the upper and lower groups of \(a_0\) coordinates respectively.
Equation (10) gives there
\[
              Z_* = F_0 \big(M^d\mathcal V_{k,\omega}/2\big) F_1^* .
                                                                        \tag{12}
\]
On each interval the entries of \(F_0\) are \((1-L^*)^{-j}p\) for \(1\le j\le a_0\), in reverse order, and those of \(F_1\) are \((1-L)^{-j}\alpha\) in increasing order.
At distance \(i\) from the respective endpoint the coefficient is \(\binom{i+j-1}{j-1}\), by the product of \(j\) geometric sums.
In particular the norm into any one position is at most \(C\ell^{a_0-1}\).
Each column is a scalar times an isometry on its endpoint, with scalar between \(c\ell^{a_0-1/2}\) and \(C\ell^{a_0-1/2}\).
For the lower bound sum the squares for \(j=a_0\) at distances at least \(\ell/2\).
Consequently on every interval
\[
 \begin{split}
      &Z_*\text{ has one singular value of size between }
                c M^d\ell^{2a_0-1}\text{ and }C M^d\ell^{2a_0-1},\\
      &\|Z-Z_*\|_{k,\omega}\le C M^d\ell^{b_0+a_0}.                  \tag{13}
 \end{split}
\]
The second inequality follows from (9), since each remaining block uses at most one inverse of \(D_0\) of norm \(O(\ell^{a_0})\).
The first statement means the nonzero singular measure is a unit point mass, before multiplication by (4).

### Returning to the marked generators

We now apply the full conclusion of [C1242](Yin_C_A1242_v1.md#the-group-ring-matrix) to \(X_1\).
This gives a bounded dyadic group ring matrix \(X\) on a fixed list of words, with inverse in the affiliated algebra,
\[
                 X^{-1}= S Z T^* + B_2,\qquad
              \mathrm t\mathbf1_{(e^t,\infty)}(|B_2|)\le C e^{-ct}.  \tag{14}
\]
Indeed \(B_2=S B_1 T^*+\operatorname{diag}(0,A^{-1})\) in the notation of C1242, so the estimate follows by (3) there and the truncation argument.
All powers and numbers of terms in this proof are fixed before any probabilities or positions are chosen.
The inverse \(X^{-1}\) has \(X_1^{-1}\) as a corner, hence has (12) as a further corner.

We detail the upper estimate because a factor growing polynomially with \(t\) in front of (12) could affect the desired conclusion.
For \(t\ge1\) take the cuts \(P(t)\) of C1242 on the inputs of \(S,T\).
Since \(Z\) is supported on \(e\) on both sides, replacing it in (14) by \(P(t)ZP(t)\) costs rank at most \(C e^{-ct}\).
The same is true of truncating \(B_2\) at norm \(e^{t/4}\).
For any collection \(\mathcal I\) of the interval types, use a subscript \(\mathcal I\) to keep just their blocks in \(Z\) or \(Z_*\).
Then
\[
 \begin{split}
  \|S P(t) Z_{\mathcal I} P(t)T^*\|
      \le C\sup_{(k,\omega)\in\mathcal I}
        M^d\left[\ell^{2a_0-1}(1+t/\ell)
                        +(1+t)\ell^{b_0+a_0}\right].                \tag{15}
 \end{split}
\]
For \(Z-Z_*\) this is (13) and [C1242 (4)](Yin_C_A1242_v1.md#the-group-ring-matrix).
For (12) apply (6) there to each of the two padded columns \(F_i\), multiplying each on the right at its endpoint by the scalar \(M^{d/2}\) of its interval type.
Use zero on excluded types.
The endpoint projections for different lengths are orthogonal and each position norm is bounded by
\(C\ell^{a_0-1}\sup_{\omega:(k,\omega)\in\mathcal I}M^{d/2}\), with empty supremum zero.
Thus the resulting norm of either lifted column is at most
\[
            C\sup_{\mathcal I} M^{d/2}\ell^{a_0-1/2}
                                                 \sqrt{1+t/\ell}.
\]
The middle direct sum of unitaries between endpoints has norm at most one.
These estimates apply first to finite collections and then to any collection with finite right side in (15), since the columns there are bounded and the orthogonal sums converge strongly.
If the bound is infinite there is no assertion of boundedness.
This proves (15).
For discarded whole types the rank cost in (14), **for the \(Z\) term only**, is at most the sum of their weights (4), by the factorization (11).
This remains true after either cut.

Let \(l\) be the size of \(X\).
Take the rational matrix units \(P_{ij}\), \(0\le i,j<l\), of [C1228 (11)](Yin_C_A1228_v1.md#one-integral-group-ring-element) in a final independent \(C_2\wr\mathbb Z\), each diagonal of trace \(2^{-l}\).
For a fixed power of two \(b_{\rm int}\) clearing the formal dyadic denominators put
\[
              x=b_{\rm int}\left(1-\sum_i P_{ii}
                                       +\sum_{i,j} X_{ij}P_{ij}\right).
\]
It is a fixed integral group ring word.
For \(B=x^*x\) we have injectivity and for \(t>0\)
\[
           F_B(t)=2^{-l}\,
               \mathrm t\mathbf1_{(b_{\rm int}e^{t/2},\infty)}
                                                     (|X^{-1}|).   \tag{16}
\]
This follows by the corner trace and polar decomposition, with strict inequalities also at atoms.
The complementary corner has spectral value \(b_{\rm int}^2\ge1\).

The group is the direct product of \(J,J'\), the independent lamp row group, \(D\) and the matrix unit group.
By [C1237](Yin_C_A1237_v1.md#a-fixed-integral-word-and-the-common-group) and the construction of \(D\) these are finitely generated solvable groups of derived length at most four, each torsion-free modulo a normal elementary abelian \(2\)-subgroup.
All codes and all positions can be chosen simultaneously for countably many list indices in the two relative index predicates, with a fixed set of generators and two further marked powers selecting the index, one in \(J'\) and \(z_0^r\) in \(D\).
Thus the marking still generates the group for each index.

### Weights and positions for a prescribed tail

For all large integers \(n\) put \(p_n=f(n-1)-f(n)\ge0\).
Then \(f(n)\rightarrow0\), and \(\sum_n n p_n<\infty\) on this tail by summation by parts and the integral test.
For each such \(n\) let \(\ell=\ell(n)=2^{k(n)}\) be the least power of two at least \(8n\), so \(8n\le\ell<16n\).
Prescribe
\[
          d_n=\text{an integer nearest to }
           \frac{n/2+\log b_{\rm int}-(2a_0-1)\log\ell}{\log M}.
\]
It lies in \([0,\ell/2-1]\) for all sufficiently large \(n\), and
\[
             M^{d_n}\ell^{2a_0-1}
                          \asymp b_{\rm int}e^{n/2} .                \tag{17}
\]
All comparison constants in this proof are independent of \(f\).

Start at a sufficiently large \(n_0\).
With \(I_k=\{n\ge n_0:k(n)=k\}\) put
\[
            c_*:=2^{-l}\kappa,\qquad
                  B_k'=c_*^{-1}2^k\sum_{n\in I_k}p_n .
\]
The starting point can be chosen so that
\(\sum_k B_k'+\sum_{k:I_k\ne\varnothing}2^{-k}<1\), since the first sum is bounded by the tail of \(16 c_*^{-1}\sum n p_n\).
As in [C1237 (14)](Yin_C_A1237_v1.md#choosing-the-masses) round each \(B_k'\) up to a multiple of \(2^{-k}\), then add the binary digits of the remaining mass to give probabilities \(w_k\ge B_k'\) satisfying \(2^k w_k\in\mathbb Z\).
If the remaining mass is one, take its expansion with all fractional digits one.

For \(n\in I_k\) use the position \(m=h-d_n\) on exactly
\[
                  N_n=\left\lfloor
                 2^{\ell/2}\ell p_n/(c_* w_k)\right\rfloor
\]
distinct prefixes of length \(\ell/2\), using zero prefixes if \(w_k=0\).
These choices can be disjoint for all \(n\in I_k\), since their total is at most \(2^{\ell/2}\).
Refer to these interval types as assigned to \(n\).
On all unused types take \(m=h\), so \(d=0\).
These choices are precisely of the form (3).
After multiplication by the weight \(2^{-l}\) in (16), the sum of (4) over the types assigned to \(n\) is
\[
           q_n=\frac{c_* w_k}{\ell}2^{-\ell/2}N_n,\qquad
                 0\le p_n-q_n\le C e^{-c n}.                       \tag{18}
\]
Indeed each prefix leaves \(h-\ell/2\) unrestricted bits.
No lower bound on the positive \(p_n\)'s is needed.

### Counting the singular values

Write \(b(t)=b_{\rm int}e^{t/2}\).
A compression of an operator cannot increase its singular count above a fixed positive threshold.
For the input restriction this follows by intersecting the larger operator's low spectral subspace with the high subspace for the restriction, and for output compression by the norm inequality.
For an unbounded operator one can first restrict the high subspace to a finite upper bound and then let it increase, or apply the claim on finite collections of the blocks in (12).

For every type assigned to \(n>t+C_1\) the nonzero singular value in (12) exceeds \(b(t)\) by (13) and (17) for a fixed sufficiently large \(C_1\).
In particular these types alone give
\[
                          F_B(t)\ge\sum_{n>t+C_1}q_n .                \tag{19}
\]
We apply compression to \(X^{-1}\) and its **actual** corner (12), prior to any of the cuts used for the upper estimate.

For the upper bound keep in \(\mathcal I\) in (15) the types assigned to \(n\le t-C_1\) and the unused types with \(\ell\le e^{\epsilon t}\), for a sufficiently small fixed \(\epsilon>0\).
On the assigned types with \(t/2<n\le t-C_1\), the bracket in (15) is bounded by a fixed multiple of \(\ell^{2a_0-1}\), since \(\ell\) is comparable to \(t\) and \(a_0>b_0+4\).
Thus the bound there divided by \(b(t)\) is at most \(C e^{-C_1/2}\).
For \(n\le t/2\) the extra factors in (15) relative to (17) are \(O(1+t)\) and the exponential ratio is at most \(e^{-t/4}\).
On the unused types in \(\mathcal I\), \(M^d=1\) and the polynomial bound in (15) is \(o(e^{t/2})\) by choosing \(\epsilon\) small.
Increasing \(C_1\) if necessary and taking \(t\) large makes the norm in (15) at most \(b(t)/2\).
Adding the truncated remainder in (14) still gives norm below \(b(t)\).

The types removed from \(Z\) cost rank at most one per interval.
For the unused types with \(\ell>e^{\epsilon t}\), the sum of their weights (4) is at most
\(\kappa\sum_{\ell>e^{\epsilon t}}w_k/\ell\le\kappa e^{-\epsilon t}\), with \(\ell=2^k\) in the sum.
The total of the other removed weights after multiplication by \(2^{-l}\) is \(\sum_{n>t-C_1}q_n\).
The remaining cuts in (14)–(15) cost \(C e^{-ct}\).
By the singular count comparison under rank perturbations used in C1237,
\[
                         F_B(t)\le\sum_{n>t-C_1}q_n+C e^{-ct}.        \tag{20}
\]
The estimates are uniform over all prescriptions once \(t\) is sufficiently large, with \(t-C_1\ge n_0\).
Since \(\sum_{n>v}p_n=f(\lfloor v\rfloor)\) for \(v\ge n_0\), (18)–(20) give (1) after adjusting the constants.

### Logarithmic determinant and equivalence

For clarity the determinant can be computed without any group approximation assertion.
On an interval, the summed logarithmic determinant of (7) is
\[
                         (h+m)\log M+\log 2 .                        \tag{21}
\]
Indeed passing from \(v_i\) to \(w_i\) in the inputs and replacing \(g_i'\) by \(g_i'-a f_i\) in the outputs are unit triangular operations.
The equations for \(w_h,w_{h-1},\ldots,w_0\) have diagonal entries one and \(h\) copies of \(-M\).
In the other block first solve for \(u_m\), with coefficient \(2a b_m'\).
The \(m\) steps toward the left have coefficient \(-M\), the remaining ones toward the right have coefficient one.
Unitary coordinate changes and permutations preserve the summed logarithm.
This proves (21) by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The positive logarithm is integrable over all the blocks by the exponential upper tail estimate for fixed expressions in the operands of (5).
Since (21) is nonnegative, the negative part is integrable as well, by summing with (4).

Every auxiliary diagonal operand used in (1) of C1242 or in the first conversion to \(X_0\) has zero logarithmic determinant, as does \(1-L^*\) in \(D_0\).
These are the identities minus finite chain shifts considered in [C1237 (10)](Yin_C_A1237_v1.md#eliminating-the-inverses).
The upper triangular pivot eliminations and the two Schur eliminations preserve the logarithm by [HS07, affiliated multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), since the relevant factors have integrable positive logarithm.
Indeed the shears use the indicated inverse operands and bounded data and have the exponential estimates above.
For \(X_1\) eliminate the two end blocks using just \(D_0^{-1}\).
A unit shear has zero logarithm since it is unitarily conjugate to its inverse.
Thus
\[
         \tau\log B=2\log b_{\rm int}
                 +2^{1-l}\sum_{k,\omega}\lambda_{k,\omega}
                                 \big((h+m)\log M+\log 2\big)
\]
is finite and nonnegative.
All group choices for different indices use disjoint entries of the predicates, as required for the countable assertion.

Finally if \(f(t+1)/f(t)\rightarrow1\), monotonicity and a finite number of unit shifts give \(f(t\pm C)\sim f(t)\).
Telescoping at integers gives \(\log f(t)=o(t)\).
This proves (2) by (1).
The stretched exponential example has these properties directly.
For a regularly varying \(f\), squeeze the unit ratio between ratios at \(1\) and \(1+\delta\), then let \(\delta\downarrow0\).
Conversely integrating \(F_B(t)\) on \(t>0\) gives the finite negative logarithmic integral by the spectral theorem.
This proves the necessity assertion.

## Current assessment

[Selected decision](#decision-reviewed-threshold-shift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:59 |
| status | open |
| reason | The two recurrences, the amplification feeding a single corner, the effect of the unbounded inverse lifts and the uniform errors need independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison (1), all group and countable assertions, finite nonnegative logarithmic integral, equivalence (2), examples and necessity. |
| argument | [Argument](#argument) | Relative indices, interval coordinates, elimination and singular counts (3)–(16), rounding, thresholds (17)–(20), logarithmic determinants and (21). |
| dependency | [C1237](Yin_C_A1237_v1.md#decision-reviewed-critical-tails) | Counter, codes, coordinate shifts, array pairing, interval measures, (3)–(5), (10), (14) and the bounds on the retained factors. |
| dependency | [C1242](Yin_C_A1242_v1.md#decision-reviewed-counter-graphs) | Both conversions to bounded matrices, the inverse corners, cuts, exponential estimates and both lifted column bounds (1)–(6). |
| dependency | [C1228](Yin_C_A1228_v1.md#one-integral-group-ring-element) | Rational matrix units (11), with the disjoint lamp projections and trace normalization. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in the bounded interval factors. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Block elimination and multiplicativity for affiliated factors with integrable positive logarithm under summed matrix trace. |

### Decision reviewed-threshold-shift

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:05 |
| status | proved |
| reason | The inverse factors through one prescribed position up to a remainder with exponentially small count. The two column estimates keep the displacement bounded uniformly in the target. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison (1), all group and countable assertions, finite nonnegative logarithmic integral, equivalence (2), examples and necessity. |
| argument | [Argument](#argument) | Relative indices, interval coordinates, elimination and singular counts (3)–(16), rounding, thresholds (17)–(20), logarithmic determinants and (21). |
| dependency | [C1237](Yin_C_A1237_v1.md#decision-reviewed-critical-tails) | Counter, codes, coordinate shifts, array pairing, interval measures, (3)–(5), (10), (14) and the bounds on the retained factors. |
| dependency | [C1242](Yin_C_A1242_v1.md#decision-reviewed-counter-graphs) | Both conversions to bounded matrices, the inverse corners, cuts, exponential estimates and both lifted column bounds (1)–(6). |
| dependency | [C1228](Yin_C_A1228_v1.md#one-integral-group-ring-element) | Rational matrix units (11), with the disjoint lamp projections and trace normalization. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in the bounded interval factors. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Block elimination and multiplicativity for affiliated factors with integrable positive logarithm under summed matrix trace. |
| review | [R1194](../audits/reviews/Yin_R_A1194_v1.md#finding) | All conclusions and the full construction including the two matrix realizations, traces, threshold shifts, determinant and source inputs. |
