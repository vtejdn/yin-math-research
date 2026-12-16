---
author: Yin
---

# Many prime grids with common point labels and integral corrections

On 16 December 2026 UTC a delegated researcher for Yin investigated the cost of translations in [A0006](../tasks/Yin_T_A0006_v2.md#contract) following [the one-prime calculation of C782](Yin_C_A0782_v1.md#integral-corrections-on-the-lines).
We use independent matchings between two common lists of point labels.
Interpolation is done in each prime field, but the integer vectors expressing the corrections are shared across the primes.
We give the link conditions on the original triangles separately from the interface for adding more factorizations of their edge labels.

## Statement

Take a sufficiently large power of two \(P\).
Set
\[
       h=\lfloor P/\log P\rfloor,\qquad
       R=2^{24},\qquad s=\lfloor P/6\rfloor,\qquad
       \delta=1/1000000,\qquad B=\lceil P^{1/100000}\rceil.
\]
Choose any set \(\mathcal P_0\) of \(h\) primes in \((P,16P]\) and put \(Q=\prod_{p\in\mathcal P_0} p\).
There are enough primes by [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets) with \(N=16P\), and \(\log Q\asymp P\).

There is a positive integer \(S\) bounded by a polynomial in \(P\) for which the following assertions hold.
Write
\[
             m=(16P)^3S,\qquad d=s^3 S,\qquad n=R d.
\]
Thus \(n>5m\) and \(n\asymp m\).
All numbers of vertices, edges and triangles below are bounded by polynomials in \(P\).

Use a graph with vertices \(O,V_u,W_v\), where \(u,v\in\{0,\ldots,R-1\}\), with edges
\[
       \lambda_{j,u}:O\longrightarrow V_u,\qquad
       \rho_{k,v}:O\longrightarrow W_v,\qquad
       \xi:V_u\longrightarrow W_v.
\]
The two point indices \(j,k\) range over lists of length \(m\) each.
There can be many distinct edges \(\xi\) for a given \(u,v\).
The construction specifies triangular faces with boundaries \(\lambda_{j,u}\xi\rho_{k,v}^{-1}\), each with a number \(\epsilon\in\{0,1\}\).
The link at \(O\) is simple bipartite and the links at the \(V_u,W_v\) are simple bipartite graphs of girth at least eight.
These are combinatorial statements about the named edges before any group relations are imposed.

For **any** assignment of these edge symbols to a group with a central element \(\zeta\) satisfying
\[
                     \lambda_{j,u}\xi\rho_{k,v}^{-1}
                              =\zeta^{-\epsilon}                    \tag{1}
\]
on each face, there is an integral group-ring identity
\[
                          L\Pi J=Q Z+(\zeta-1)D .                  \tag{2}
\]
Here \(\Pi\) is an integer \(m\)-square matrix, \(D\) is \(n\)-square diagonal with entries among the \(\xi\), and \(L,J\) have sizes \(n\times m,m\times n\), respectively.
In row blocks of \(L\) and column blocks of \(J\) of length \(d\) their entries are
\[
                    L_{u,j}=F_j\lambda_{j,u}^{-1},
                \qquad J_{k,v}=\rho_{k,v} G_k^{\mathsf T},
                     \qquad F_j,G_k\in\mathbb Z^d .                \tag{3}
\]
All integer data are independent of the assignment.
With the coefficient norm summed over all entries and group labels, one can require
\[
                \|L\|_{\ell^1}+\|J\|_{\ell^1}+\|\Pi\|_{\ell^1}
                                         \le (2nm+2hm)Q .
\]

The \(n\)-square matrix \(Z\) is a sum of terms
\[
                      a\,U V^{\mathsf T}\zeta^e\xi,
             \qquad a\in\mathbb Z,\quad U,V\in\mathbb Z^n,
                     \quad e\in\{0,1\}.                            \tag{4}
\]
They have the following two parts.

* At most \(O(mP^{1+\delta}\log^2 P/B)\) terms may use arbitrary individual vectors.
* In all remaining terms the left vectors come from a list of \(O(mP^\delta B\log^2 P)\) positions, and likewise on the right.
  A position supplies just one fixed vector, used in at most \(O(P\log^2 P)\) terms and **at most once for each named edge \(\xi\)**, counting the two choices of \(e\) together.
  These terms number \(O(mP^{1+\delta}\log^2 P)\) in total.

We may keep each left position confined to one row block \(u\) and each right position to one column block \(v\), with the indicated endpoints for its edge \(\xi\).
The positions may be distinct even when their vectors agree.
The last assertion is a bound on the two lists and their uses.
It does not count all terms as separate translations.

## Permutations of the sheets

For a positive integer \(b\) let \([b]=\{0,\ldots,b-1\}\).
Introduce two distinct symbols \(X_{p,z},Y_{p,z}\) at each \(p\in\mathcal P_0\), \(z\in[p]^3\).
We need elements with these names in a finite group \(\Gamma\) of order polynomial in \(P\), such that no nonempty freely reduced word of length at most six in them is the identity.

Use the two-domain argument for the [Sanov pair in Morris, Exercises 4.9, 4–5](../literature/pdf/Mor15.pdf#page=92).
The integral matrices
\[
            A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
            A'=\begin{pmatrix}1&0\\2&1\end{pmatrix}
\]
freely generate.
Every nonzero power of \(A\) sends \(|y|>|x|\) into \(|x|>|y|\) on column vectors \((x,y)^{\mathsf T}\), and the powers of \(A'\) have the reverse property.
An alternating product of nonzero powers beginning and ending in the same type is therefore nonidentity.
A product beginning and ending in different types can be conjugated to this form by a power of the last type, choosing it to avoid cancellation of the last power.

The three conjugates of \(A\) by \(1,A',(A')^2\) freely generate by reduction between successive powers.
Call them \(a,b,c\).
For \(M\) required symbols choose \(M\) distinct positive words \(w\) in \(a,b\) of length \(\ell=\lceil\log_2 M\rceil\).
The \(w c w^{-1}\) freely generate, again by reduction.
Any word of length at most six in them uses at most \(30(2\ell+1)\) letters in \(A,A'\) and their inverses.
The maximum absolute row sum of each of those matrices is at most three.
Reduction modulo \(3^{30(2\ell+1)}+2\) thus preserves every required inequality with the identity.
Take for \(\Gamma\) the generated matrix group after reduction.
Its order \(S\) is at most the fourth power of this modulus, which is polynomial in \(P\) since \(M=2\sum_p p^3\).

Both lists of point indices are copies of \([16P]^3\times\Gamma\).
At prime \(p\) and sheet \(\gamma\in\Gamma\), for each \(z\in[p]^3\) take
\[
            j=(z,X_{p,z}\gamma),\qquad k=(z,Y_{p,z}\gamma).
                                                                    \tag{5}
\]
These are bijections from the pairs \((z,\gamma)\) onto their respective active subsets with first coordinate in \([p]^3\).
Let \(\Pi_p\) have a one at each such pair \(j,k\) and zeros elsewhere.
Choose \(a_p\in[p]\) inverse to \(Q/p\) modulo \(p\).
Then \(\sum_p(Q/p)a_p=1+t_*Q\) for an integer \(0\le t_*<h\).
Start with \(c_p=a_p\) and subtract \(t_*p\) from one of the \(c_p\).
This gives \(\sum_p(Q/p)c_p=1\) and \(\sum_p|c_p|/p<2h\).
Use
\[
                         \Pi=\sum_p (Q/p)c_p\Pi_p.
\]
Since each partial permutation matrix has at most \(m\) ones, \(\|\Pi\|_{\ell^1}\le 2hmQ\).

## Triangles and links

Identify \([p]^3\) with \(\mathbb F_p^3\) by the integer representatives.
Fix \(p,\gamma,u,v\) and put \(t=v-u\) in \(\mathbb F_p\).
Use all affine lines \(i\) of direction \((1,t,t^2)\).
For \(t\ne0\) take a separate edge \(\xi\) for each \(p,\gamma,u,v,i\).
For \(t=0\) we have \(u=v\).
A line then fixes the last two coordinates \(z_2,z_3\).
In this case use just one edge for \(\gamma,u,z_2,z_3\) over **all** primes at which this line occurs.
For each \(z\) on the line make a face with this \(\xi\) and the point edges from (5).
Set \(\epsilon=1\) precisely when \(u=v\) and \(z\in\mathcal D=[s]^3\).

At \(O\), a repeated pair of incident edges would have the same \(u,v,z\) and the same two physical sheet indices.
The change from the left to the right index is left multiplication by \(Y_{p,z}X_{p,z}^{-1}\).
These elements are distinct as \(p\) varies by the word condition, and the action is regular.
Thus \(p,\gamma\) and then the entire face are determined.
At \(V_u\), a repeated \(\lambda,\xi\) pair would specify \(z,\gamma\) and \(X_{p,z}\gamma\), so again \(p\) and the whole face are determined.
The same proof at \(W_v\) uses \(Y_{p,z}\).
All the links are simple and bipartite.

Consider a simple circuit of length four or six at \(V_u\).
The vertices of type \(\xi\) carry the sheets \(\gamma\) before the permutations.
Passing through a vertex \(\lambda\) at \(z\) from an incidence at prime \(p\) to one at \(p'\) changes that sheet by
\[
                         X_{p',z}^{-1}X_{p,z}.                     \tag{6}
\]
The product in traversal order fixes the starting sheet, so it is one.
A factor (6) is empty after free reduction when \(p=p'\), and otherwise has length two.
Two consecutive nonempty factors with no intervening empty factor cannot cancel at their common \(\xi\).
Cancellation there would use the same \(p,z\) for both incidences at this \(\xi\), making their \(\lambda\) vertices identical.
If any factors are nonempty, a cyclic starting point can be chosen so that all of them occur consecutively, since there are at most three factors in all.
This gives a nonempty freely reduced identity of length at most six, a contradiction.

Consequently every passage through a \(\lambda\) keeps the prime and all the original sheets are equal.
The prime can change only through a \(\xi\) of direction zero.
Two such vertices in this short circuit would have a common intervening \(\lambda\), where the prime is unchanged and the line of direction zero is unique.
Thus at most one change is possible, and on a circuit there is none.
For a single prime and sheet, the vertices and incidences belong to the point-line graph of [C754](Yin_C_A0754_v1.md#the-euclidean-example).
At fixed \(u\) distinct \(v\)'s give distinct directions.
Two points determine at most one line and three different directions are independent by the Vandermonde determinant, ruling out both circuit lengths.
At \(W_v\) use \(Y\) instead of \(X\) and the distinct values of \(v-u\) as \(u\) varies.
This proves the link assertions.

## Interpolation and the identity

Index the coordinates in a block of length \(d\) by \((\gamma,b)\in\Gamma\times\mathcal D\), with coordinate vectors \(e_{\gamma,b}\).
At prime \(p\) let \(f_{p,\gamma}(z)\) be the column over \(\mathbb F_p\) supported on the sheet \(\gamma\) whose entry at \((\gamma,b)\) is
\[
             \prod_{\nu=1}^3\ \prod_{\alpha\in[s]\setminus\{b_\nu\}}
                             \frac{z_\nu-\alpha}{b_\nu-\alpha}.
\]
At a grid point \(z\in\mathcal D\) this is \(e_{\gamma,z}\).
On every line each entry has degree at most \(3(s-1)\) in the first coordinate, and \(6(s-1)<p-1\).
Thus on every line \(i\)
\[
                    \sum_{z\in i} f_{p,\gamma}(z)
                                      f_{p,\gamma}(z)^{\mathsf T}=0
                                                                    \tag{7}
\]
by [the field sum in C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks).

Choose common integral columns \(F_j,G_k\) by the [Chinese remainder theorem](../literature/pdf/Hun74.pdf#page=157), with both reducing to \(f_{p,\gamma}(z)\) at each active pair (5) and to zero at inactive positions for that prime.
Take representatives in \([Q]\) and use (3), so that \(\|L\|_{\ell^1}+\|J\|_{\ell^1}\le 2nmQ\).
For each \(p,\gamma,u,v,i\) set
\[
             E_{p,\gamma,i}=\frac1p\sum_{z\in i} F_j G_k^{\mathsf T},
        \qquad
             K_{p,\gamma,z}=
               \frac{F_jG_k^{\mathsf T}-e_{\gamma,z}e_{\gamma,z}^{\mathsf T}}p
                       \quad(z\in\mathcal D).
\]
These are integral by (7) and the values on the grid.

For (1) the product \(\lambda_{j,u}^{-1}\rho_{k,v}\) is \(\zeta^\epsilon\xi\).
Define \(D\) at \((u,\gamma,z)\) on its diagonal by the edge of direction zero through \(z\in\mathcal D\) on sheet \(\gamma\) for this \(u\).
The identification of those edges across primes makes \(D\) independent of \(p\).
In block \(u,v\) put
\[
 Z_{uv}=\sum_p c_p\sum_{\gamma,i}
       \left(E_{p,\gamma,i}
             +(\zeta-1)\mathbf1_{\{u=v\}}
                         \sum_{z\in i\cap\mathcal D}K_{p,\gamma,z}
       \right)\xi .                                               \tag{8}
\]
Here each \(\xi\) belongs to the indicated line and indices.
Indeed the ordinary line sum gives \(pE_{p,\gamma,i}\), and each additional factor \(\zeta-1\) at a grid point multiplies \(pK_{p,\gamma,z}+e_{\gamma,z}e_{\gamma,z}^{\mathsf T}\).
The latter coordinate projections, with their edge labels, give \(D\) at each prime.
Multiplication by \((Q/p)c_p\) and summation give (2).

We now need integral rank-one decompositions of the matrices in (8) with a common supply of vectors.
We work within a block, extending the vectors by zero to the indicated row and column blocks at the end.
There are only \(R^2\) choices of \(u,v\), a constant independent of \(P\).

## A permutation used at several primes

We use the [permutation network of C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps).
On \(w\) positions, where \(w\) is a power of two, a fixed sequence of \(O(\log w)\) layers of disjoint two-position switches can perform any permutation by deciding separately at each switch whether to exchange the two signals.
Include the two straight and the two crossing edges as available edges of each switch.
A partial matching of inputs to outputs extends to a permutation by arbitrary pairing of the remainders.

Suppose columns at the inputs and outputs are fixed integers and the columns at matched positions agree modulo \(p\) for the matching chosen at each prime \(p\).
Route each prime independently.
At internal vertices choose integer columns by simultaneous lifting of the residues transported along the matched paths, using zero for unused residues.
Only the matched paths matter, even when the extension to a permutation uses further paths.
At every edge \(e:v\to w'\) of a matched path let \(Q_e\) be the product of the primes using the edge on such a path.
For the columns \(A_v,A_{w'}\) store
\[
                          H_e=\frac{A_v-A_{w'}}{Q_e}.
\]
This column is integral.
Along the path for a prime \(p\) the difference of the endpoint columns divided by \(p\) is the sum of \((Q_e/p)H_e\).
Each edge occurs in at most one matched path for each prime.
The entire list of edge columns has size \(O(w\log w)\).

For paired columns \(A_v,B_v\) transported together, with both components agreeing modulo \(p\) along the path, one may instead telescope their outer products.
Write \(H'_e=(B_v-B_{w'})/Q_e\).
Then on this path
\[
 \frac{A_vB_v^{\mathsf T}-A_{w'}B_{w'}^{\mathsf T}}p
       =\frac{Q_e}{p}\left(H_e B_v^{\mathsf T}
                                    +A_{w'}(H'_e)^{\mathsf T}\right). \tag{9}
\]
The columns on the right are again common to all primes using that edge.

Apply the first procedure to the two matchings \(j\mapsto(\gamma,z)\), \(k\mapsto(\gamma,z)\) on the grid in (5) with output columns \(e_{\gamma,z}\).
Use the next power of two at least \(m\), padding unused positions.
This expresses
\[
 K_{p,\gamma,z}
          = \frac{F_j-e_{\gamma,z}}p\,G_k^{\mathsf T}
                 +e_{\gamma,z}\left(\frac{G_k-e_{\gamma,z}}p\right)^{\mathsf T}
                                                                    \tag{10}
\]
by the common lists with \(O(\log P)\) terms per grid point and prime.

For the matrices \(E_{p,\gamma,i}\) first align the right columns with the left indices.
At each \(j\) choose an integer column \(G^0_j\) reducing to \(G_k\) for each prime with the matching (5), and to zero at inactive positions.
Route \(k\mapsto j\) with endpoint columns \(G_k,G^0_j\).
On line \(i\) we obtain the identity
\[
 E_{p,\gamma,i}
      =\sum_{z\in i} F_j\left(\frac{G_k-G^0_j}{p}\right)^{\mathsf T}
                    +\frac1p\sum_{z\in i}F_j(G^0_j)^{\mathsf T}.    \tag{11}
\]
The first sum has the same type of decomposition as (10).
In these applications each endpoint is used on at most one path per prime for the fixed block.
Its column is used at most \(O(\log P)\) times per prime, including its use as an unchanged factor in a telescoping sum.
Each such network uses \(O(m\log P)\) vector positions.

## A linear change of coordinates on a line

We describe a computation over \(\mathbb F_p\) for the last sum in (11).
For now fix \(p,\gamma,i\).
Denote by \(A_0,B_0\) the two arrays of columns \(F_j,G^0_j\) on this line reduced modulo \(p\) and ordered by \(x=z_1\in[p]\).
In this section only, subscripts on the arrays will also indicate restriction to sets of column indices.
Write
\[
           r=3(s-1)+1,\qquad I=[r],\qquad J_*=[p]\setminus I,\qquad
           H(X)=\prod_{a\in I}(X-a).
\]
Use the matrix
\[
                  M_{a,x}=\frac{H(x)}{H'(a)(x-a)}
                                   \quad(a\in I,\ x\in J_*).
\]
Interpolation gives \(A_{0,J_*}=A_{0,I}M\).
Moreover
\[
                         B_{0,I}+B_{0,J_*}M^{\mathsf T}=0.
\]
Indeed at the column for \(a\) this is the sum of the columns of \(B_0\) weighted by the Lagrange polynomial at \(a\), whose values on \(I\) are the corresponding coordinate vector.
Each entry being summed has degree at most \(2(r-1)<p-1\) in \(x\).
Thus the shear
\[
                  A_{J_*}\longleftarrow A_{J_*}-A_I M             \tag{12}
\]
and its inverse transpose on \(B\) leave the two arrays supported on disjoint positions.

We need an implementation of (12) with \(O(p^{1+\delta})\) positions and \(O(\log P)\) layers of simultaneous disjoint two-position operations.
The constants may depend on \(\delta\).
Up to diagonal scalings, multiplication by \(M\) is a convolution with the fixed sequence \(1/j\), \(1\le j<p\).
Indeed \(x-a\) is an ordinary integer between \(1\) and \(p-1\).
Use coefficient extraction from multiplication of a variable polynomial by a fixed polynomial, each with at most \(p\) coefficients, taking the kernel's constant coefficient zero.

Use the [Toom–Cook polynomial multiplication in Nissim, Schwartz and Spiizer, §2.3](https://epubs.siam.org/doi/pdf/10.1137/1.9781611978971.190#page=4) with distinct constants in the field.
We give the size and depth details for this application.
Choose a fixed integer \(b\ge2\) with \(\log_b(2b-1)<1+\delta\), and take \(P>2b\).
Pad to a power \(b^j\) with \(p\le b^j<bp\).
At a recursive step of size \(b^j\) split both polynomials into \(b\) blocks of length \(D_*=b^{j-1}\).
Temporarily replace \(X^{D_*}\) marking successive blocks by a new indeterminate.
Evaluate in that indeterminate at \(2b-1\) distinct field elements, multiply the resulting polynomials recursively, interpolate in the new indeterminate and restore \(X^{D_*}\), adding overlapping coefficients.
The degree in the new indeterminate is at most \(2b-2\), so the procedure is exact.
Every recursive product has one fixed operand.
All operations on the variable coefficients are linear, including the scalar multiplications at the leaves.
At size \(b^j\) the nonrecursive work uses \(O_b(b^j)\) scalar operations in bounded depth with bounded fan-out, since evaluation and interpolation apply fixed-size matrices separately at each coefficient index.
With parallel recursive calls the depth is \(O_b(j+1)\), and summing the work over the recursion gives \(O_b((2b-1)^j)=O(p^{1+\delta})\).

Make this an invertible computation on the columns by giving each new scalar linear combination a fresh position initially zero.
Add each required multiple of an earlier position into the fresh one by a two-position shear.
One can include copy positions at each recursive call so a position is read only a bounded number of times in each layer.
Explicitly, evaluation writes the child inputs in fresh positions and interpolation writes the return values in fresh positions.
Splitting one parallel layer of additions into a bounded number of disjoint layers is possible by greedily separating pairs sharing an endpoint, since the number of pairs at each position is bounded in terms of \(b\).
After producing the columns of \(A_I M\), subtract them from \(A_{J_*}\), then undo the computation on the fresh positions in reverse order.
On the subspace where those positions are zero this acts exactly by (12), returning all fresh positions to zero.

Apply each inverse transpose to the current \(B\) array in the same chronological order as the corresponding operation on \(A\).
Initially all its fresh positions are also zero.
The restriction of the final \(B\) to the original positions is the inverse transpose of (12) applied to \(B_0\).
Indeed the full invertible map and its inverse preserve the subspace of original positions, so pairing with vectors in that subspace gives this restriction.
Whatever the final \(B\) on the auxiliary positions, the final \(A\) there is zero.
The two full arrays now have disjoint supports.

## Simultaneous integer lifts of the layers

For each prime run the last construction on all its lines and sheets simultaneously for the fixed block.
There are \(p^2 S\) such lines counting sheets and each active \(j\) is on just one of them.
Give each line an even number of positions by padding with a zero if necessary.
Use a common width \(w\) which is a power of two of order \(O(mP^\delta)\), large enough to retain the first \(m\) positions for the original indices and all needed fresh positions.
This is possible since \(p^2 S\,O(p^{1+\delta})=O(mP^\delta)\).
Inactive original positions and unused padding have residue zero.
All primes can use the same number \(O(\log P)\) of layers after inserting identity operations.

At a given layer each prime has disjoint pairs of positions for the operations.
Pair the remaining positions **within each line** for identity operations, and pair the unused positions separately.
This is possible by the even sizes, including the even number of unused positions.
Permute to put all pairs in the common consecutive positions \((1,2),(3,4),\ldots,(w-1,w)\) in one-based numbering.
Route that permutation by the fixed network.
After the operations the inverse permutation can be routed in the same way.
These permutations move both arrays together and are allowed to differ from prime to prime.
For each prime the positions retain their line assignments as they move, so that totals on a single line can be followed through all the operations.
In particular, no switch in the routing network needs to treat its two paths as belonging to one line.

Lift the column pairs at every stage to common integer columns by the Chinese remainder theorem, using the actual \(F_j,G^0_j\) at the original inputs and zero for the initial extra columns.
At each fixed consecutive pair use an integral \(2\times2\) matrix \(C_*\) lifting its operation at all primes, including the identity for unused pairs.
Let \(A^-,B^-\) be the two integer arrays on that pair before the operation and \(A^+,B^+\) the arrays afterwards.
They have two columns each.
The arrays
\[
              U_*=(A^- C_*-A^+)/Q,\qquad
              V_*=(B^- - B^+ C_*^{\mathsf T})/Q
\]
are integral by the chosen operations and inverse transposes at every prime.
Over the integers
\[
      A^-(B^-)^{\mathsf T}-A^+(B^+)^{\mathsf T}
                   =Q\big(A^- V_*^{\mathsf T}+U_*(B^+)^{\mathsf T}\big).
                                                                    \tag{13}
\]
For any prime using the pair on a line, divide by \(p\) and charge the resulting four outer products with multiplier \(Q/p\) to that line.
The two columns in a pair always belong to the same line when they are used.

For each routing layer take (9) along each path separately.
Sum (9) and the divided identities (13) for a fixed prime and line.
Intermediate outer products cancel, since every position assigned to that line at an intermediate stage is counted once on each side.
It remains to decompose the final outer products divided by \(p\).
At a fixed final position with integer columns \(A_f,B_f\), each prime has at least one of \(A_f,B_f\) zero modulo that prime, by disjoint support or inactivity.
Let \(Q_f\) be the product of primes for which \(A_f\) is zero modulo the prime.
Then
\[
              \frac{A_f B_f^{\mathsf T}}p
                     =\frac Qp\,\frac{A_f}{Q_f}
                                     \left(\frac{B_f}{Q/Q_f}\right)^{\mathsf T}
\]
is a product of common integral columns with an integer multiplier.
This finishes the decomposition of the last sum of (11), including the division by \(p\).

## Counts and repeated uses on one edge

The \(O(\log P)\) arithmetic layers and their routing networks take \(O(\log^2 P)\) layers in total because \(w\) is polynomial in \(P\).
Each layer uses \(O(w)\) vector positions on either side.
Count different roles or different layers separately even for equal vectors.
In (9) a switch has boundedly many edges, and for each prime each position is on only one path.
In (13) each pair is used at most once per prime, and the same count applies at the final positions.
Including (10) and the first sum of (11), each vector position is used in at most \(O(h\log^2 P)\) terms.
For the total number of terms one can count \(O(w)\) per layer per prime, and \(O(m\log P)\) per prime in the separate endpoint routings.
Multiplying by \(c_p\), extending by zeros into the chosen \(u,v\) blocks and expanding the factor \(\zeta-1\) in (8) give the terms (4).
Using separate lists for the bounded number of blocks, the sizes of the two lists and the total term count are respectively
\[
                O(mP^\delta\log^2 P),\qquad
                O(mP^{1+\delta}\log^2 P).                          \tag{14}
\]

A single edge \(\xi\) can occur at many primes in direction zero.
First group terms by left position, named edge \(\xi\) and exponent \(e\).
Whenever the group has more than \(B\) terms, replace it by one individual term by summing the right columns with their integer multipliers.
Set that term aside.
On the remaining terms do the same with right positions and sums of left columns.
The total number set aside is at most the original number of terms divided by \(B\).
For the rest, each position on each side occurs at most \(2B\) times for a given \(\xi\).
Take \(2B\) copies of each position and choose different copies for those occurrences, independently on the two sides.
This does not increase the total uses per original position.
Together with (14) these bounds give exactly the two parts of (4).

## Current assessment

[Selected decision](#decision-reviewed-many-primes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:23 |
| status | open |
| reason | Check the shared lines of direction zero in the links and in (2), the independent matchings, the reversible shear and the integer telescoping on each line, including both counts in (14). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sizes, link conditions, the integral identity and coefficient bounds, and the two parts of the vector lists for (4). |
| argument | [Sheets](#permutations-of-the-sheets) | Finite group, matching matrices and integer multipliers. |
| argument | [Links](#triangles-and-links) | Original vertices and circuits, including edge identifications across primes. |
| argument | [Interpolation](#interpolation-and-the-identity) | Lifts of the two point lists, the diagonal and (8). |
| argument | [Permutation differences](#a-permutation-used-at-several-primes) | Common columns along independently selected paths and the endpoint corrections. |
| argument | [Shear](#a-linear-change-of-coordinates-on-a-line) | Two disjoint final supports, complexity of fixed convolution and reversible implementation. |
| argument | [Integer lifts](#simultaneous-integer-lifts-of-the-layers) | Common pairs, line assignments, telescoping and final divisibility. |
| argument | [Counts](#counts-and-repeated-uses-on-one-edge) | The sizes and uses in (14), grouping and copying. |
| dependency | [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets) | Supply of primes in the chosen interval. |
| dependency | [C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Fixed network of logarithmic depth realizing every permutation. |
| dependency | [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Polynomial grid and vanishing line sums. |
| support | [C754](Yin_C_A0754_v1.md#the-euclidean-example) | Link calculation within a single prime and sheet. |
| support | [C782](Yin_C_A0782_v1.md#integral-corrections-on-the-lines) | One-prime form of the integral correction. |

### Decision reviewed-many-primes

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:33 |
| status | proved |
| reason | The sheet permutations exclude mixed-prime short circuits while the common edges in direction zero give one diagonal term. The reversible interpolation and simultaneous lifts preserve the line identities, with both vector lists and the exceptional terms inside the stated bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sizes, link conditions, the integral identity and coefficient bounds, and the two parts of the vector lists for (4). |
| argument | [Sheets](#permutations-of-the-sheets) | Finite group, matching matrices and integer multipliers. |
| argument | [Links](#triangles-and-links) | Original vertices and circuits, including edge identifications across primes. |
| argument | [Interpolation](#interpolation-and-the-identity) | Lifts of the two point lists, the diagonal and (8). |
| argument | [Permutation differences](#a-permutation-used-at-several-primes) | Common columns along independently selected paths and the endpoint corrections. |
| argument | [Shear](#a-linear-change-of-coordinates-on-a-line) | Two disjoint final supports, complexity of fixed convolution and reversible implementation. |
| argument | [Integer lifts](#simultaneous-integer-lifts-of-the-layers) | Common pairs, line assignments, telescoping and final divisibility. |
| argument | [Counts](#counts-and-repeated-uses-on-one-edge) | The sizes and uses in (14), grouping and copying. |
| dependency | [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets) | Supply of primes in the chosen interval. |
| dependency | [C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Fixed network of logarithmic depth realizing every permutation. |
| dependency | [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Polynomial grid and vanishing line sums. |
| support | [C754](Yin_C_A0754_v1.md#the-euclidean-example) | Link calculation within a single prime and sheet. |
| support | [C782](Yin_C_A0782_v1.md#integral-corrections-on-the-lines) | One-prime form of the integral correction. |
| review | [R738](../audits/reviews/Yin_R_A0738_v1.md#finding) | Independent review of the main links, integrality, permutation and interpolation layers, all counts and the source attributions. |
