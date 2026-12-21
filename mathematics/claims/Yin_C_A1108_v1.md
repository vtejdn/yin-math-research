---
author: Yin
---
# A logarithmic loss larger by a power than the number of signed additions

This project deduction was developed for Yin by a delegated researcher on 21 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The main researcher and another delegated researcher supplied the arithmetic and simultaneous recovery results used below.
In [C1103](Yin_C_A1103_v1.md#statement) the factors of a modular compression have short circuits, leaving the cost of the integral quotient.
We give separate scalar pivots to sets of primes.
The sum of their logarithms per inner position is still the logarithm of the full product.
This allows the integer computations at the different sets to start from the same outer inputs.
A finite difference in one coordinate gives a division where every coefficient is integral.
The other coordinates permit convolutions even when the directions of the lines vary with the prime.

## Statement

Use left convolution, the group trace summed on matrix diagonals and the logarithmic integral \(\mathcal P_G\) on the positive singular values, omitting zero.
Use the [signed circuits of C482](Yin_C_A0482_v1.md#statement) with at most two signed translates per gate.

For arbitrarily large powers of two \(P\) there are a polynomially bounded positive integer \(n\), a finitely presented torsion-free group \(G\) and an injective square matrix \(X\) over \(\mathbb ZG\) of size \(k\) with a circuit of \(s_X\) gates such that
\[
           k+s_X=O(nP^{1-10^{-9}}),\qquad
           -\infty<\mathcal P_G(X)\le -c nP                       \tag{1}
\]
for an absolute \(c>0\).
The construction is effective given the fixed algorithms in the arithmetic estimates below.

Consequently there is a finitely generated group with an injective positive integral Gram matrix of determinant zero, hence with logarithmic integral \(-\infty\).
If complex strong Atiyah fails on torsion-free groups, such a group can be taken torsion-free.
If it fails already on finitely presented torsion-free groups, the finitely presented torsion-free universal group of [C1099](Yin_C_A1099_v1.md#summation-over-descriptions) fails individual determinant class.
The last two assertions are conditional.
The finite matrices in (1) are over torsion-free groups without any assumption about ranks.

## Argument

### Parameters and the split weights

Write \([a]=\{0,\ldots,a-1\}\).
Take \(P=2^m\) with \(m\) a sufficiently large multiple of \(2000\).
Use
\[
 \begin{split}
       d&=20,\quad \delta=10^{-9},\quad \beta=10^{-6},
             \quad s=\lfloor P^{1-\delta}\rfloor,\quad R=\lfloor P^\beta\rfloor,\\
       r_0&=2(d+1)(s-1)+1,\qquad N=2r_0,\qquad S=32PR+1,\\
       n_0&=R S s^{d+1},\qquad m_0=S N(16P)^d.
 \end{split}
\]
These are outer size and main inner size per set of primes before repetitions.
In particular
\[
                         m_0/n_0=O(P^{d\delta-\beta}).              \tag{2}
\]
Take \(h=\lfloor P/\log_2 P\rfloor\) primes in \((P,16P)\), available by [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets), and let \(Q\) be their product.
Then \(\log Q\asymp P\).

Split the binary digits of the integer \(p\) itself into four consecutive parts
\[
     p=p_*(g,c)+L a+b,\qquad
       L=P^{0.4455},\quad a,b\in[L],\quad c\in[P^{0.009}],
                                \quad g\in[16P^{0.1}].
\]
Here \(p_*(g,c)=(gP^{0.009}+c)L^2\).
Use a table for each \(g\) and a square array for each \(\tau=(g,c)\) in it, leaving the cells without a chosen prime empty.
Write \(Q_g,Q_\tau\) for the corresponding prime products, and \(Q_{\tau,a}^{\rm row},Q_{\tau,b}^{\rm col}\) for the row and column products, with empty products equal to one.
Omit empty tables.
We use the following two bit bounds with sufficiently large absolute constants
\[
                  H=O(P^{0.9}\log P),\qquad H_0=O(P^{0.891}\log P).
\]
They are taken of the indicated orders.

In each row choose an integer \(\rho_{\tau,a}\in[Q_{\tau,a}^{\rm row}]\) so that for every prime in that row, setting
\[
       w_p=\rho_{\tau,a}
              \prod_{\substack{q\ {\rm in}\ \tau\\
                           {\rm row}(q)\ne a,\ {\rm col}(q)\ne b}} q,
       \qquad
                       (Q/p)w_p=1\bmod p,                          \tag{3}
\]
the displayed congruence holds.
This is possible by the Chinese remainder theorem since all factors other than \(\rho_{\tau,a}\) are units at \(p\).
Each \(w_p\) has at most \(H_0\) bits.

We will use products \(Q_e\) of subsets of the primes of one table.
Suppose in each array the subset consists of full rows or of full columns, always counting only the chosen primes.
For primes in that subset we have an exact factorization
\[
            (Q_e/p)w_p=X_{e,\tau,a}Y_{e,\tau,b}                     \tag{4}
\]
with each factor of at most \(H\) bits.
For a row subset use
\[
  X_{e,\tau,a}=\rho_{\tau,a}\frac{Q_e}{Q_{\tau,a}^{\rm row}},
       \qquad Y_{e,\tau,b}=\frac{Q_\tau}{Q_{\tau,b}^{\rm col}} .
\]
For a column subset use
\[
  X_{e,\tau,a}=\rho_{\tau,a}\frac{Q_\tau}{Q_{\tau,a}^{\rm row}},
       \qquad Y_{e,\tau,b}=\frac{Q_e}{Q_{\tau,b}^{\rm col}} .
\]
Only the selected rows or columns require the respective division.
The formulas follow by counting the two occurrences of the intersection prime in the denominators.
They apply in particular to \(Q_e=Q_g\).
There are at most \(P^{0.4545}\) indices \((c,a)\) per table on one side and the same number of \((c,b)\) on the other.

### Partitions and their incidence graphs

Take points \(z=(t,y)\) with \(t\in[N]\), \(y\in B=[16P]^d\).
At prime \(p\) use the active points \(y\in[p]^d\).
For blocks \(u,v\in[R]\), \(u\ne v\), partition these points into the sets
\[
             (t,\,y_0+t\alpha_{p,u,v}\bmod p),\qquad t\in[N],
                                  \quad y_0\in[p]^d .               \tag{5}
\]
Use ordinary integer representatives.
We call the sets lines of color \((p,u,v)\).
For \(u=v\) use one common partition for all primes, by lines of fixed \(y\in B\) with the same range of \(t\).
At each fixed \(u\) form the bipartite graph between points and their incident lines over all \(p,v\), with the diagonal lines counted just once.
Use the analogous graph at fixed \(v\).

One can arrange girth at least eight in all these graphs by deleting \(O(P^8)\) off-diagonal lines in total.
For this and a later routing step we specify how to choose the directions.
For each ordered pair \(u\ne v\) and coordinate independently choose three uniform dyadic numbers in \([0,1)\) of denominator \(P^{10}\).
For this coordinate use the direction entry
\[
                  \lfloor p\phi_p\rfloor,\qquad
               \phi_p=\{a_0+a_1 p+a_2 p^2\},
\]
where the braces denote fractional part and the \(a_j\) are the chosen numbers.
For up to three distinct primes in one pair and coordinate the probability of prescribed entries is \(O(P^{-j})\) for \(j\) entries.
Indeed start with continuous uniform coefficients and round each down.
The continuous fractional parts are independent and uniform for those primes, since the integer evaluation matrix has full row rank by Vandermonde.
For instance every nonconstant Fourier character pulls back to a nonconstant one on the coefficient torus.
Rounding changes each value on the circle by \(O(P^{-8})\), so the probability is bounded by the product of the lengths of the enlarged intervals.
Thus prescribing a complete direction at each of up to three distinct off-diagonal colors costs \(O(P^{-dj})\).

In a simple cycle of length \(2j\), \(j=2,3\), consecutive lines have different colors, hence all the colors are different.
Any two distinct incident points on a line have distinct \(t\)'s with difference invertible at the indicated prime and prescribe the direction uniquely.
There are \(O(P^{(d+1)j})\) point lists, reduced by a factor \(P^d\) if a diagonal line occurs since then one pair has equal \(y\)'s.
The probability bounds for the off-diagonal colors therefore give expected total number of cycles
\[
                  O\left(R\sum_{j=2}^3(1+hR)^j P^j\right)=o(P^8).
\]
Choose directions by finite search with at most \(P^8\) such cycles.
Each cycle includes an off-diagonal line.
Remove all off-diagonal lines appearing in any such cycle, in both graphs of their endpoints.

### Triangles and interpolation

Take vertices \(O,V_u,W_v\), with point edges \(a_{z,u,k}:O\to V_u\) and \(b_{z,v,k}:O\to W_v\) for sheets \(k\in\mathbb Z/S\).
For a retained line \(i\) of (5) take an edge \(\xi_{i,k}:V_u\to W_v\) per sheet.
For each of its points attach the triangle imposing
\[
             a_{z,u,k}^{-1}b_{z,v,k+p(v-u)}=\xi_{i,k}.             \tag{6}
\]
On a diagonal line use an edge \(\xi_{u,y,k}:V_u\to W_u\) and impose
\[
             a_{z,u,k}^{-1}b_{z,u,k}
                         =\zeta^{\delta_z}\xi_{u,y,k},\qquad
                  \delta_z=\mathbf1_{[s]^{d+1}}(z).                \tag{7}
\]
The generator \(\zeta\) is central.
There is just one such face per point, block and sheet on the diagonal.

The link at \(O\) is simple bipartite.
In the off-diagonal case the pair of point edges determines \(p\) by the sheet difference and \(0<|p(v-u)|<S\), since the sign is fixed.
It then determines the line.
The other links are disjoint copies of the incidence graphs just constructed, one per local sheet.
At a right endpoint the index \(k+p(v-u)\) simply reindexes the copies for that line.
We will add faces in several copies of this construction before using [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) to obtain the desired torsion-free group with \(\zeta\) of infinite order.
The matrix identities only require the indicated relations.

For the interpolation use the integer-valued polynomial
\[
       f(x)=(-1)^{s-1}\binom{x-1}{s-1}\binom{x+s-1}{s-1},
\]
with generalized binomial coefficients.
It is one at zero and zero at all other integers of absolute value below \(s\).
Write \([r]_{Q_g}\) for the least nonnegative representative of an integer \(r\) modulo \(Q_g\).
Put
\[
 \begin{split}
       F_g(t,b_0)&=[f(t-b_0)]_{Q_g},\\
       J_g(y,b')&=\left[\prod_{j=1}^d f(y_j-b'_j)\right]_{Q_g},\\
       c_t&=(-1)^t\binom{N-1}{t},\qquad c_{g,t}=[c_t]_{Q_g}.
 \end{split}
\]
Here \(b_0\in[s]\), \(b'\in[s]^d\).
Regard the rows
\[
           A_{g,z}=F_g(t,\cdot)\otimes J_g(y,\cdot),\qquad
           B_{g,z}=c_{g,t} A_{g,z}                                 \tag{8}
\]
as vectors on the \(s^{d+1}\) grid.
The variables \(y\) can be arbitrary integer vectors when a translated kernel is used.
At a chosen prime the factorials in \(f\) are units.
On a line, each entry of \(A\) reduces to a polynomial in \(t\) of degree at most \(r_0-1\).
Thus for each line at that prime, including the active diagonal ones,
\[
                 \sum_{z\in i} A_{g,z}^{\mathsf T}B_{g,z}=0\bmod p. \tag{9}
\]
Indeed the entries are sums with weights \(c_t\) of polynomials of degree at most \(2r_0-2<N-1\), hence vanish by the finite difference of order \(N-1\).
At grid points \(A_{g,z}\) is the corresponding coordinate row exactly over the integers.

### The integral matrix to be computed

For each table define two outer maps from \(n_0\) inputs to arrays indexed by \((u,t,y,k)\) of size \(R m_0\).
On each block and sheet separately apply the rows of (8), using \(A\) for the first map \(U_g^0\) and \(B\) for the second \(V_g^0\).
Let \(a,b\) denote the diagonal matrices of their respective point labels.
We use
\[
                      \widetilde U_g=(U_g^0)^{\mathsf T}a^{-1},
                 \qquad \widetilde V_g=b V_g^0.
\]

Let \(C_p\) be the vertical stack over \(u\) of the sheet permutations \((C_{p,u}x)_k=x_{k-pu}\) and put \(M_p(y)=\mathbf1_{[p]^d}(y)\).
Extend the stacked maps over \(t,y\) by the indicated pointwise operations.
The nonzero positions of \(C_p C_p^{\mathsf T}\) join \((u,k)\) to \((v,k+p(v-u))\).
In table \(g\) use two integral stacks \(L_g,J'_g\) with circulant blocks on the sheets and the reductions
\[
           L_g\equiv (Q_g/p)w_p M_p C_p,\qquad J'_g\equiv C_p
                    \pmod p\qquad (p\text{ in }g).
\]
Choose kernel coefficients in \([Q_g]\).
Take the main factors \(\widetilde U_g L_g,(J'_g)^{\mathsf T} \widetilde V_g\) of inner width \(m_0\).

For every removed line in the table, every point and every sheet take one extra inner position.
The extra column selects the column \((u,t,y,k)\) of \(\widetilde U_g\), multiplied by \(-(Q_g/p)w_p\).
The extra row selects the row \((v,t,y,k+p(v-u))\) of \(\widetilde V_g\).
Call the resulting factors \(U_g,V_g\) of inner width \(m_g\).
The total number of extra positions is \(O(SP^9)\).

Put
\[
        W_g=\frac{L_g(J'_g)^{\mathsf T}
                    -\sum_{p\ \mathrm{in}\ g}(Q_g/p)w_p M_p C_p C_p^{\mathsf T}}
                   {Q_g}.                                         \tag{10}
\]
This is integral by the reductions.
On the outer coordinates put \(D_g\) diagonal with entry \(c_{g,b_0}\xi_{u,b',k}\) at \((u,b_0,b',k)\).
Define \(D\) with \(c_{b_0}\) in place of \(c_{g,b_0}\).
For each prime \(p\) sum over the retained lines and active diagonal lines and their sheets to obtain \(Z_p\).
For each such line include the matrix
\[
                \frac1p\sum_{z\in i} A_{g,z}^{\mathsf T} B_{g,z}    \tag{11}
\]
times its edge label, in the block of rows \((u,k)\) and columns \((v,k+p(v-u))\), with the diagonal convention for \(u=v\).
This is integral by (9).

Inserting (10) in the main product and using the extra positions to cancel exactly the removed terms gives
\[
       U_gV_g/Q_g= \widetilde U_g W_g \widetilde V_g
                       +\sum_{p\ \mathrm{in}\ g}w_p
                           \left(Z_p+(\zeta-1)D_g/p\right).          \tag{12}
\]
Here (6) makes the label constant along each off-diagonal line.
For (7) the difference from using the constant label is supported exactly at the grid coordinates by (8).
Let
\[
       Z=\sum_g \widetilde U_g W_g \widetilde V_g +\sum_p w_p Z_p
                    +(\zeta-1)\left(\sum_g\sum_{p\ \mathrm{in}\ g}w_pD_g/p-D/Q\right).
\]
The parenthesis is integral by (3), since \(Q_g\mid Q\) and \(D_g\equiv D\bmod Q_g\).
Its coefficients have \(O(H)\) bits, using \(|c_t|\le 2^N\) and \(N=o(P)\).

Concatenate the \(U_g\) horizontally into \(U\) and the \(V_g\) vertically into \(V\).
With \(B_*=\bigoplus_g Q_g I_{m_g}\), the matrix
\[
                          K=\begin{pmatrix} B_*&V\\ U&Z\end{pmatrix}
\]
has Schur complement
\[
                            Z-U B_*^{-1} V=-(\zeta-1)D/Q .         \tag{13}
\]
We bound the cost including the division in (11).

### Circuit conventions and the scalar middle matrix

We count the costs per copy for polynomially many identical computations on independent inputs, as in [C1107](Yin_C_A1107_v1.md#statement).
Throughout, a fixed number of families of such computations can be taken on a common polynomial number of copies by taking a common multiple of the required batch sizes.
We allow a common positive integer multiplier of size \(P^{O(1)}\) on a computed matrix.
The estimates in C1107 give common multipliers within a family with fixed padded dimensions.
We use identical bounds and padded dimensions at all repeated uses, including the routing steps below.
Scalar computations can be transposed at cost bounded by a constant times the original gates plus the input and output sizes, by summing backward along the wires as in [C1103](Yin_C_A1103_v1.md#simultaneous-integer-operations).
When a scalar circuit is applied after a group translation it acts on the translated inputs by the same formulas.
We account for all common multipliers at the end.
Use \(\nu=10^{-10}\) when a fixed arbitrarily small exponent is available.

We first describe the size estimate for an outer map used repeatedly below.
Per fixed block and sheet, on input \(x_{b_0,b'}\), we may compute all tables of
\[
             \lambda_{g,j,t}
             \left[T_g\, \mathcal D_g F_g x\right]_{t,y}/q_g       \tag{14}
\]
on the required sets of \(t\)'s provided the resulting coefficients are integral.
Here \(F_g\) acts in the first coordinate, \(\mathcal D_g\) is diagonal in \(t\) and acts by a \(d\)-dimensional convolution in the remaining coordinates with a kernel allowed to vary with \(t\), and \(T_g\) is Toeplitz in \(t\).
The sides of the boxes are \(O(P)\).
We may take \(q_g=1\) or \(Q_g\), omit \(T_g\), and take up to \(P^{0.455}\) scalars per table at each \(t\).
All scalar data have \(O(H)\) bits.
The part of C1107 on these products gives a simultaneous bound
\[
                       O(P^{d+1}P^{1-10^{-5}}).                    \tag{15}
\]
In particular this covers the maps (8) together across all tables.
They can be used after transposition to add outputs over the tables.
When (15) is used \(O(R^2 S)\) times with a factor polynomial in \(\log P\), the total divided by \(n_0P\) is
\[
                     O(P^{\beta+(d+1)\delta-10^{-5}}
                                      (1+\log P)^{O(1)}).          \tag{16}
\]

For each \(g,z\) compute the part of (10) on sheets and blocks.
Write \(A=L_g\), \(B' = J'_g\) for the corresponding \(RS\) by \(S\) stacks.
Use base \(b_*=2^\ell\) for \(\ell=\lceil P^{0.89}\rceil\).
Expand the kernel coefficients
\[
                    A/Q_g=\sum_{i\ge1} b_*^{-i} A_i,\qquad
                    B'=\sum_{j=0}^{J} b_*^j B'_j,\qquad
                    J=O(1+H/\ell)
\]
with digits between zero and \(b_*-1\).
Compute
\[
                         \sum_{1\le i\le j\le J} b_*^{j-i}
                                                  A_i (B'_j)^{\mathsf T}.
\]
On an input \(x\) form \(x_{J+1}=0,\ x_i=(B'_i)^{\mathsf T}x+b_*x_{i+1}\) down to \(i=1\) and sum \(A_i x_i\).
Each stack applies \(R\) simultaneous circulants to a common input.
Its transpose sums the corresponding maps on different inputs.
By [the simultaneous convolution estimate](Yin_C_A1107_v1.md#statement), or [C1103 (10)](Yin_C_A1103_v1.md#simultaneous-integer-operations), these cost \(O(S^{1+\nu}\ell)\) per stack since \(R\le\ell^{1/13}\).
The recurrence can use the same common multiplier on every \((B'_i)^{\mathsf T}x\), and the \(A_i\)'s give one additional common multiplier at the output.
The shifts \(b_*x_{i+1}\) use ordinary doublings.
Thus the total per \(g,z\) is \(O(S^{1+\nu}H)\).

The difference from (10) is an integral matrix of \(R^2\) circulants with \(O(H_0)\)-bit kernel coefficients.
Indeed the omitted terms in the product have entries bounded by \(O(S(J+1)b_*)\) by summing the geometric tails, and the subtracted terms in (10) have coefficients bounded by \(\sum_p |w_p|/p\).
Compute these circulants directly at cost \(O(R^2 S^{1+\nu}H_0)\).
This proves the required bound on the scalar middle.

The two stacks in the original factors cost \(O(S^{1+\nu}H)\) each by the same simultaneous convolution estimate.
Point translations cost \(O(RS)\) per point and table.
Use (15) for the outer maps.
The extra positions can select their entries from common arrays before summation or add back into those arrays before transposition, at cost \(O(SP^9 H)\) in total.
The pivot costs \(O(\sum_g m_g H)\) and the last diagonal term of \(Z\) costs \(O(n_0 H)\).
Together, apart from costs already covered by (16), the bound is
\[
       O\left(P^{0.1}m_0 S^\nu (H+R^2 H_0)
                         +SP^9 H+n_0 H\right)
                                =O(n_0P^{1-10^{-8}}).              \tag{17}
\]
Here (2), \(S^\nu=O(P^{2\nu})\) and \(d\delta-\beta+2\nu<-10^{-8}\) give the saving.

### Moving rows to line coordinates

We construct an exact sum of integral outer products for \(w_p\) times (11).
The rows used in all products will be computable by (14).
A line index in (5) is its intercept \(y_0\).
First we move the rows of (8) from the physical coordinate \(y\) to \(y_0\), keeping \(t\) fixed.
Because the lines for different primes have different directions we implement the moves with a prescribed type of switch.

For an off-diagonal pair let \(\Delta_p(t)\) be the vector of representatives in \([p]^d\) of \(t\alpha_{p,u,v}\).
From \(y\) to \(y_0\) the displacement has the form
\[
                        -\Delta_p(t)+p e,\qquad e\in\{0,1\}^d.
\]
Use a separate route for every \(e\), following for each actual point just its required route.
Each route is a sequence of permutations on the five states of a register and integer translations of the spatial coordinate.
The move from a state at a step is unconditional or selected by one bit of \(p\).
We require the initial state \(1\) to return to itself after giving exactly the indicated displacement.
The number of steps can be bounded by a polynomial in \(\log P\) and every intermediate displacement by \(O(P)\).

Here are the details.
The individual bits of each required nonnegative shift \(\Delta_p(t)_j\) have Boolean formulas of depth \(O(\log\log P)\) with binary operations and negation.
Indeed use the dyadic definition of \(\phi_p\) to obtain the coordinate \(a=\lfloor p\phi_p\rfloor\) and \(b=\lfloor t\phi_p\rfloor\).
Then \(ta-pb\) lies strictly between \(-p\) and \(p\), since \(t<p\).
Add \(p\) if negative.
These operations on \(O(\log P)\) bits need only a constant number of multiplications, shifts, additions and comparisons.
For \(l\)-bit multiplication form the \(l\) shifted rows of partial products, replacing triples of rows by two rows of equal total with the binary sum bit and the carry bit at each place in bounded depth.
After \(O(\log l)\) levels add the last two rows using a balanced tree for each incoming carry, composing the Boolean functions of the carry on consecutive intervals.
This also gives comparisons by subtraction.
Duplicating gates to obtain formulas leaves the stated depth.

We give [Barrington's five-state argument](../audits/literature/Bar89/readme.md#five-states) for such a formula.
A bit test can give a prescribed five-cycle for true and the identity for false.
Negation follows by inverting the program and composing with the prescribed cycle.
For conjunction use a commutator of two programs.
The commutator of \((1\,2\,3\,4\,5)\) and \((1\,3\,5\,4\,2)\), in the order \(A B A^{-1} B^{-1}\), is a five-cycle, and simultaneous conjugation gives any desired five-cycle.
Use negation and conjunction for all operations.
Inverting, repeating and concatenating give length at most exponential in the formula depth.
To apply a translation conditional on a true bit, move state \(1\) to state \(2\) by such a program on true, translate only at state \(2\), and undo the program.
Treat each binary shift of the displacement separately, with negative signs for \(\Delta_p(t)\).
The sum of the absolute sizes of all possible translations in a coordinate is \(O(P)\).
This proves the routing assertion.
We may pad by identical steps for different \(t\)'s.
At a given step and \(t\) a group of primes using a specified transition can therefore be taken to be the whole table or one bit class.
It is a row or column subset in each array.
In counting transitions we distinguish test outcomes even if the resulting moves agree.

At every step use lifted rows indexed by the state and spatial coordinate \(y\), of the form
\[
                    F_g(t,b_0)\,K_{g,t}(y-b').                    \tag{18}
\]
The right rows may also incorporate \(c_{g,t}\) in the kernel.
Here and below the kernel can depend on the route and step.
At the start use (8) in all states.
At an intermediate step, for each \(p\) invert the preceding permutations and translations to find the original coordinate at the current state.
It is \(y\) plus an offset independent of \(y\).
Use the corresponding translated kernel from (8) modulo that prime and take representatives by the Chinese remainder theorem modulo \(Q_g\).
At the end, in state \(1\), use the same lifted rows for all routes, with kernel given by
\[
                 J_g(y+\Delta_p(t),b')\pmod p
\]
for each \(p\), or this times \(c_{g,t}\) on the right.
Indeed the inverse displacement there differs from \(\Delta_p(t)\) by a multiple of \(p\).
We can use the polynomial congruences at all integer coordinates.
All required offsets and coordinates lie in fixed boxes of side \(O(P)\).
This construction uses complete permutations on the states and translations on the integer lattice even where particular paths are not used in (5).

For a transition denoted by \(e'\), take \(Q_{e'}\) for the whole table or bit class just described, without restricting to the primes whose actual paths visit that coordinate.
Write \(A^-,B^-\) for the two rows before the transition and \(A^+,B^+\) for the rows at its destination.
The rows
\[
                     H_A=(A^--A^+)/Q_{e'},\qquad
                     H_B=(B^--B^+)/Q_{e'}
\]
still have form (18) with integral \(O(H)\)-bit kernels.
In fact the congruence holds at the level of kernels for every prime in that class by the inverse permutations.
On a path for \(p\) the difference of the outer products, multiplied by \(w_p/p\), is
\[
        \frac{Q_{e'}}p w_p\left(H_A^{\mathsf T}B^-
                                      +(A^+)^{\mathsf T}H_B\right). \tag{19}
\]
Use (4) to put the two scalar factors on the two rows.
Summing (19) telescopes, leaving only the final products to treat.
Every row in (19) including its assigned scalar is obtained by (14) with the identity Toeplitz matrix in place of \(T_g\) and denominator one.
If a destination row is used at the source index, include its prescribed displacement in the kernel.
For diagonal lines simply keep (8) without routing.

### Dividing the aligned sum

Fix \(u,v,g,y_0\) and assemble the final left and right rows of (18) into arrays \(A,B_1\) with \(N\) rows indexed by \(t\).
On the diagonal use \(y_0=y\).
For every \(p\) of the table, even when \(y_0\) is outside the active box, the left array reduces to a polynomial sequence of degree at most \(r_0-1\), and the right to such a sequence multiplied by \(c_t\).

Let \(T\) on \([N]\) be convolution from below by the coefficients of \((1-x)^{r_0}\), truncated at length \(N\).
Its inverse is the same kind of triangular Toeplitz matrix using \((1-x)^{-r_0}\).
Let \(T_g,S_g\) be their respective lifts with entries reduced to \([Q_g]\) and set
\[
                     E_g=(S_g T_g-I)/Q_g .
\]
This is an integral triangular Toeplitz matrix with entries of \(O(H)\) bits.
For every prime of the table the entries in rows \(t\ge r_0\) of \(T_g A\) vanish by finite differences.
In rows \(t<r_0\) the entries of \(S_g^{\mathsf T} B_1\) vanish as well.
Indeed the column of \(T^{-1}\) at \(a<r_0\) is the polynomial sequence
\(\binom{r_0+t-a-1}{r_0-1}\), including the initial zeros.
Its weighted pairing with a polynomial of degree at most \(r_0-1\) vanishes by the same calculation as (9).

Write \(X=T_g A\), \(Y=S_g^{\mathsf T} B_1\).
Thus the following is an integral decomposition at the given intercept
\[
 \begin{split}
      \frac{A^{\mathsf T}B_1}{Q_g}
           ={}&\sum_{t\ge r_0}(X_t/Q_g)^{\mathsf T}Y_t
                       +\sum_{t<r_0}X_t^{\mathsf T}(Y_t/Q_g)\\
               &-\sum_t A_t^{\mathsf T}(E_g^{\mathsf T}B_1)_t .
 \end{split}                                                       \tag{20}
\]
It follows from \(X^{\mathsf T}Y=A^{\mathsf T}(I+Q_g E_g^{\mathsf T})B_1\).
Every row in this expression is of type (14), now including the divided rows.
In particular the arithmetic estimate applies to a whole family of integral rows although divisibility was obtained after multiplication by \(F_g\).

For an off-diagonal line, multiply (20) by \((Q_g/p)w_p\) using (4) on the two sides.
Together with (19) this accounts for its complete contribution to \(\sum_p w_p Z_p\).
For a diagonal line combine all its uses within one table, multiplying (20) by the single scalar
\[
                    \sum_{p\ \mathrm{in}\ g,\ y\in[p]^d}
                                             (Q_g/p)w_p .         \tag{21}
\]
The diagonal edge and the aligned arrays in (20) are independent of \(p\) in that table.

### Computing the diagonal lines

The multiplier (21) depends on \(y\).
We give a separate cost argument since the scalar in (14) is independent of \(y\).
For each of the three products in (20) incorporate (21) on the right.
The scalar has \(O(H)\) bits, independently of \(y\).
Let \(l\) be the least power of two at least \(P^{10^{-6}}\) and let \(b=\lceil C H/l\rceil\) with \(C\) large enough for these bit lengths.
On the input to the right map make the \(l\) shifted inputs \(2^{ib}x\), \(0\le i<l\), by \(O(H)\) doublings per original coordinate in total.
Use the right map of (20) on each of them via (14), without (21) so far.
This increases (15) by a factor at most \(l\).

At each resulting output position we have the \(l\) shifts of the same value.
Use the \(b\)-by-\(l\) signed digit matrix of (21), with entry \((j,i)\) the digit at \(ib+j\).
Multiply the vector of shifts by this matrix and recombine the \(b\) outputs by successive doublings and additions.
Tile into \(l\)-square matrices with zero padding.
By [C1107 (3a)](Yin_C_A1107_v1.md#statement) for volume one, on repeated copies this costs
\[
                        O(b l^{0.26}P^\nu)
\]
per position, with a common multiplier.
There are \(O(Rm_0 P^{0.1})\) positions in all, so their total is \(O(n_0 P^{1-10^{-8}})\) by (2).
Translate by the individual diagonal edge, apply the transpose of the left maps of (20) and sum the three signed terms.
These operations and the preceding shifts and uses of (15) fit the same bound.

### Organizing all off-diagonal terms

We now verify the exact matching hypotheses for [C1110](Yin_C_A1110_v1.md#statement).
Each off-diagonal term of (19) or (20) uses a left row, a right row, a sign and a line label.
The rows include the assigned factors of (4).
We specify common positions for the scalar rows independently of the group labels.

First fix \(u,v,g,c\) and a role.
A role distinguishes the terms of (20), or in (19) the displacement choice, step, incoming state, outcome and term.
There are only \((1+\log P)^{O(1)}\) such roles.
Include \(t\) and a spatial coordinate, the coordinate before the step in (19) and \(y_0\) in (20).
In a role, the right and left rows evaluated there depend on the prime cell only through \(b\) and \(a\), respectively.
Indeed the fixed transition specifies the destination displacement, the common lifted kernels serve the entire table and (4) gives just those two scalar dependencies.
Finally, instead of \(k\) or \(k'=k+p(v-u)\), include the common sheet index
\[
                  k_0=k+La(v-u)=k'-(p_*(g,c)+b)(v-u)\pmod S .
\]
This determines the left sheet from \(a\) and the right sheet from \(b\).
All fixed data just listed including \(k_0\) constitute an index \(w\).
The left position \((w,a)\) and right position \((w,b)\) are now well defined.
Upon reverting to physical sheets the maps to all these scalar positions and the required transposes cost at most (16) relative to \(n_0P\).
Indeed for each role, block pair and physical sheet we apply (14) with the indices \((c,a)\) on the left or \((c,b)\) on the right, and then just reindex.
Unused positions may be padded by zeros.

For each triple \((w,a,b)\) there is at most one assignment to a retained line with sheet.
The cell determines the prime.
In (20) the intercept is given, and in (19) the current state and coordinate determine the original point by inverting the path up to that step.
This decides whether the path is actually used, and if so it fixes the intercept.
The physical sheets are also determined.
Moreover on one line with sheet the assigned pairs constitute a partial matching.
That line specifies the prime and the block pair.
At a given \(t\) and role only one term is possible on it, since it has just one point at that \(t\).
Different \(t\)'s or roles have different \(w\).
Allow arbitrary omissions of triples, including nonprimes and deleted lines.
The signs and assignments can be repeated identically in all copies.

There are at most
\[
          W=O\left(R^2 S P^{d+1} P^{0.109}(1+\log P)^{O(1)}\right)
\]
indices \(w\), since the combined table and array count is \(O(P^{0.109})\).
Pad each row or column index set to the least \(D_*=2^{32767 j}\) with \(D_*\ge L\), writing \(K_*=2^j\).
Thus \(D_*=O(L)\) with an absolute constant.
Use the \(T\) copies prescribed by C1110 with \(q=W D_*\), padding \(W\) if necessary.
This \(T\) is polynomially bounded in \(P\).

Keep one common \(V_u\) and \(W_v\) for each block on the respective sides, with separate original apices, point edges and line edges in all copies.
In the two incidence graphs for a copy use the disjoint unions of the corresponding links on each side.
The line vertices are precisely the line edges with sheets, and the main vertices correspond to the point edges.
Apply C1110 to these two graphs in the copies with the triples just specified.
Use a new common apex and edges \(\mu,\lambda\) from it for the left and right auxiliary labels to \(V_u,W_v\), respectively.
The endpoint is well defined since each auxiliary vertex serves one fixed position, including its blocks.
For every auxiliary pair assigned on a line \(\xi\), add the face
\[
                               \mu \xi\lambda^{-1}=1.
\]
There are no repeated pairs, hence this apex has simple bipartite link.
On each line the auxiliary pairs are a matching, and the two incidence assertions of C1110 give the required simple bipartite links of girth at least eight at the tips.
There is no change to the original apex links.
Omit unused auxiliary labels and an unused extra apex if necessary.
The complex is connected since the original point edges join every original apex to all tips.

Take the group \(G\) presented by all edge generators, (6), (7), the added faces and the central generator \(\zeta\).
The [central extension of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) applies with central weights \(-\delta_z\) on the faces of (7) and zero elsewhere.
It gives a finitely presented torsion-free group with \(\zeta\) of infinite order.
In particular the auxiliary relation gives \(\mu^{-1}\lambda=\xi\).
By [C1110 (2)–(4)](Yin_C_A1110_v1.md#statement) the signed map between the lists, including all the required line translations, costs
\[
             O(T W D_*^2 K_*^{-1.7} P^\nu)
                             =O(T n_0 P^{1-10^{-8}}).              \tag{22}
\]
Indeed \(0.109+2(0.4455)=1\) and
\[
           1.7(0.4455)/32767>\beta+(d+1)\delta+\nu+10^{-8}.
\]
This estimate includes the integer matrix between the auxiliary translations.
The formal signed identity in C1110 ensures that between different copies the extraneous scalar terms cancel.
Substituting the computed right rows before this map and applying the transposed left rows after it therefore gives the direct sum of all the required off-diagonal contributions.

### Cost, logarithmic integral and consequences

Take \(J\) further independent repetitions of the whole \(T\)-copy construction for all arithmetic batch requirements, using the same group.
We spell out the uniformity of the multipliers.
All operations of (14) can use fixed common box bounds and the same coefficient and list bounds, putting zeros in unused places.
The families with or without division or a final Toeplitz operation can be padded to these same parameters, or treated as a fixed number of families.
The arbitrary number of routing steps enters as separate summands (19), each computed from the original input via its own precomputed kernel.
There is no composition of circuit multipliers along these paths.
The successive shifts in (10) combine already equally scaled outputs and use no division.
The uses of (21) have fixed tile dimensions and (22) uses one common batch as well.
Hence there are only a fixed number of different batch requirements and products of clearing factors.
Their common multiples \(J\) and \(D_0\) respectively can be taken polynomially bounded in \(P\).
Scale each summand to give the same multiplier \(D_0\), using at most \(O(\log P)\) extra gates per affected output by binary expansion.
One can first sum all equally scaled contributions to the same block.
These costs are absorbed by the available powers in the estimates.

Set \(n=JT n_0\).
Let \(X\) be \(D_0\) times the direct sum of the \(JT\) matrices \(K\), each with its assigned labels.
Its size is \(k=JT(n_0+\sum_g m_g)=O(nP^{0.1})\).
By (15)–(17), the diagonal-line calculation and (22), including the repeated copies and the sums of the blocks, we obtain the cost in (1).

In each copy the bounded shears giving (13) preserve injectivity and contribute zero logarithm.
The operator \(1-\zeta\) is injective with logarithmic integral zero by [the circle calculation of C791](Yin_C_A0791_v1.md#the-grid-in-the-original-matrix).
All \(c_{b_0}\) are nonzero and the edge labels on the diagonal of \(D\) are unitary.
Thus the Schur complement and \(K\) are injective.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [the triangular formula](../audits/literature/HS07/Yin_U001.md#block-trace-weights), with the trace summed on matrix diagonals, in each copy we have
\[
 \begin{split}
       \mathcal P_G(K)
        &=\sum_g m_g\log Q_g-n_0\log Q
                            +\sum_{u,b_0,b',k'}\log |c_{b_0}|\\
        &\le(m_0-n_0)\log Q+O(SP^9\log Q+n_0 N).
 \end{split}
\]
In particular the large total width of the different tables costs only \(m_0\log Q\) on their main positions.
The error is \(o(n_0P)\) and multiplying the direct sum by \(D_0\) adds \(k\log D_0=o(nP)\).
This proves (1).

Everything can be constructed by finite calculations and searches for all sufficiently large permitted \(P\).
For example the mixed directions use the finite dyadic choices, the paths use only integer operations, and all integrality checks in the scalar computations are ordinary coefficient identities.
The existence of a sufficiently large fixed starting threshold suffices for the use of computable descriptions below.

The negative logarithmic integral \(L(X)\) in [C482](Yin_C_A0482_v1.md#statement) satisfies \(L(X)\ge-\mathcal P_G(X)\).
With \(N_X=2k+3s_X\), (1) gives
\[
           \frac{L(X)}{N_X(1+\log N_X)^a}\longrightarrow\infty
                                             \qquad(a>0)
\]
for every fixed \(a\), since \(N_X\) is polynomially bounded in \(P\).
Thus the unbounded-ratio conclusion of C482 gives the stated finitely generated example.
Under failure of complex strong Atiyah on torsion-free groups, [C491, part 2](Yin_C_A0491_v1.md#statement) gives the torsion-free conclusion.
Finally under the finitely presented failure, apply [C1099 (1)](Yin_C_A1099_v1.md#summation-over-descriptions) to the program taking the ordinary binary expansion of \(m=\log_2 P\) to the constructed circuit and presentation on the permitted exponents.
The description factor in that sum is polynomially bounded in \(1+\log P\), as are the factors beyond \(N_X\) in its \(H(N_X)\).
The displayed power saving makes the summands unbounded, contrary to the conclusion under individual determinant class on the universal group.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-divergence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:50 |
| status | open |
| reason | The proposed power saving and consequences require independent review, including the arithmetic and recovery inputs C1107 and C1110. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective injective finite matrices with (1), unconditional determinant-class failure on the unrestricted class and the two conditional torsion-free conclusions. |
| argument | [Argument](#argument) | Prime weights, line partitions, face relations, circuits including the quotient, repeated computations and the determinant calculation. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Elementary supply of primes. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Central extension theorem for triangle complexes with the stated links. |
| dependency | [C1103](Yin_C_A1103_v1.md#decision-reviewed-short-factors) | Simultaneous convolutions and scalar transposition in the signed circuit model. |
| dependency | [C1107](Yin_C_A1107_v1.md#statement) | Simultaneous integral quotients in (14), repeated copies, common clearing factors and matrix multiplication for the digits in (21). |
| dependency | [C1110](Yin_C_A1110_v1.md#statement) | Auxiliary pair matching, girth, integer identity and signed circuit bound for (22). |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Logarithmic integral at an infinite order generator. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplication. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and the trace convention. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition and promotion of unbounded ratios on all groups. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Conditional promotion on the torsion-free class. |
| dependency | [C1099](Yin_C_A1099_v1.md#decision-reviewed-program-weights) | Conditional summability over descriptions for the finitely presented assertion. |
| support | [Bar89](../audits/literature/Bar89/readme.md#five-states) | Attribution for the five-state construction proved here, Section 3, Theorem 1 and Lemmas 1–3. |

### Decision reviewed-divergence

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:04 |
| status | proved |
| reason | The split prime weights and finite differences give integral quotients on the required rows. The short circuits and signed incidences of C1107 and C1110 now have independent support. The resulting logarithmic loss exceeds the transfer threshold for general groups. The single-matrix conclusions within torsion-free classes retain their stated hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective injective finite matrices with (1), unconditional determinant-class failure on the unrestricted class and the two conditional torsion-free conclusions. |
| argument | [Argument](#argument) | Prime weights, line partitions, face relations, circuits including the quotient, repeated computations and the determinant calculation. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Elementary supply of primes. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Central extension theorem for triangle complexes with the stated links. |
| dependency | [C1103](Yin_C_A1103_v1.md#decision-reviewed-short-factors) | Simultaneous convolutions and scalar transposition in the signed circuit model. |
| dependency | [C1107](Yin_C_A1107_v1.md#statement) | Simultaneous integral quotients in (14), repeated copies, common clearing factors and matrix multiplication for the digits in (21). |
| dependency | [C1110](Yin_C_A1110_v1.md#statement) | Auxiliary pair matching, girth, integer identity and signed circuit bound for (22). |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Logarithmic integral at an infinite order generator. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplication. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and the trace convention. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition and promotion of unbounded ratios on all groups. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Conditional promotion on the torsion-free class. |
| dependency | [C1099](Yin_C_A1099_v1.md#decision-reviewed-program-weights) | Conditional summability over descriptions for the finitely presented assertion. |
| support | [Bar89](../audits/literature/Bar89/readme.md#five-states) | Attribution for the five-state construction proved here, Section 3, Theorem 1 and Lemmas 1–3. |
| review | [R1065](../audits/reviews/Yin_R_A1065_v1.md#finding) | All statements and proofs, the link and determinant arguments, both new circuit inputs, the unconditional example and the two conditional transfers. |
