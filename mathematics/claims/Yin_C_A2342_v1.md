---
author: Yin
---

# Separating the output labels of a zero product can recover almost every coordinate

On 29 December 2026 UTC for Yin a delegated strategy researcher on [S10](../strategies/Yin_S_A0010.md#route) proposed testing all output labels of a zero product separately on pairs of Følner sets.
The proposed argument used primitive families of factors and an incidence forest in each characteristic.
I refine it to one fixed pair on the original group, with bounds on every nonzero coordinate index and on the full Euclidean covolume.
The distinction matters for determinant arguments in [A0002](../tasks/Yin_T_A0002_v2.md#contract) because separation discards the requirement that all slices have common factors.

## Statement

### A single pair

Let \(G\) be countable, torsion-free and amenable.
Use a number field \(K\subset\mathbb C\), its ring of integers \(\mathcal O\) and its degree \(D\).
Suppose \(0\ne x\in K[G]\) has a nonzero right annihilator in \(K[G]\).
Put
\[
           U=xK[G]\cap\mathcal O[G],\qquad
           V=\{v\in\mathcal O[G]:x^\vee v=0\},\qquad
                  x^\vee=\sum_g x_g g^{-1}.
\]
Thus \(u^\vee v=0\) for \(u\in U,\ v\in V\).
Write \(r\) for the regular rank of \(x\) under left convolution, with group trace.
Then \(0<r<1\).

There is one pair of nonzero \(u\in U,\ v\in V\) with the following properties.
For finite nonempty \(F,E\subset G\), put \(P=F\times E,\ N=|P|\).
Take all translates \(u s,v t\) supported in \(F,E\), respectively.
From each tensor \((u s)\otimes(v t)\in\mathcal O^P\) take each of its slices
\[
            \left(\mathbf1_{\{i^{-1}j=z\}}\,(u s)_i(v t)_j
                            \right)_{(i,j)\in P},\qquad z\in G.       \tag{1}
\]
Every such vector has sum zero.
Let \(B\) be the \(\mathcal O\)-span of all these slices.

There is a fixed finite set \(A\subset G\) containing \(1\) such that, writing
\[
         I=\{(s,t)\in P: A s\subset F,\ A t\subset E\},\qquad
                                  c=N-|I|,
\]
one has
\[
           B|_I=\mathcal O^I,\qquad
           N-c\le m:=\dim_K K B\le N-|F^{-1}E|.                       \tag{2}
\]
In particular the same coordinates are attained modulo **every** ideal.
There is a fixed constant \(C>1\) such that for every selection \(J\subseteq P\), \(|J|=m\), on which restriction is injective on \(B\),
\[
    [B^{\rm sat}:B]\ \le\ [\mathcal O^J:B|_J]\ \le\ C^c,
          \qquad B^{\rm sat}=K B\cap\mathcal O^P.                     \tag{3}
\]
These are additive indices, with the empty case allowed.
In particular
\[
            [B^{\rm sat}:B]\,m_{\mathcal O}(B^{\rm sat})\le C^c        \tag{4}
\]
in the notation of [C2165 v2](Yin_C_A2165_v2.md#statement).
In the ordinary Euclidean norm on integer coordinates in any fixed integral basis of \(\mathcal O\), increasing \(C\) for that basis if necessary,
\[
           0\le \log\operatorname{covol}_2(B)
                    \ \le\ C c \log(2+N/c).                          \tag{5}
\]
Use the volume in the real span and volume one for rank zero.
Here \(c\ge1\) by (2).

### Dimension before slicing

Along any two left Følner sequences, independently tending to invariance, \(c=o(N)\).
The logarithms of all indices in (3) and the upper bound in (5) are \(o(N)\).
Before slicing, even if one uses **all** tensors from \(U,V\) supported on the two sets, the dimension over \(K\) of their span is
\[
                         r(1-r)N+o(N)\le N/4+o(N).                   \tag{6}
\]
For just the translates of one pair it is at most that dimension.
Given any \(\alpha>0\), on a finite direct power of \(G\) there is even a fixed pair with both regular ranks below \(\alpha\) satisfying (1)–(5) and with dimension of the unsliced translate span at most \(\alpha^2 N\).
This last construction uses the pair on separate additional coordinates.

Consequently failure of A0002 would already give this phenomenon with \(K=\mathbb Q\) and finitely generated \(G\), by [C96, part 1](Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power).
Conversely two nonzero integral factors satisfying the zero-sum slice condition on all finite rectangles give a zero product by including their supports.

## Argument

### Finite windows in every characteristic

Use \(a\odot b\) for pointwise product and the ordinary bilinear pairing \(\sum_g a_g b_g\) of finite vectors.
For a space \(W\) write \(W[F]\) for vectors supported on \(F\) and \(W|_F\) for restrictions.
The group trace is faithful and the nonzero right annihilator gives a nontrivial Hilbert kernel, so \(0<r<1\).
The rank of \(x^\vee\) equals \(r\) by adjoint and coefficient conjugation.
By [C1092 (6)–(7)](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), along left Følner sets the dimensions of \(K U[F], K V[F]\) divided by \(|F|\) tend to \(r,1-r\).
Indeed the finite-support kernel equations are over \(K\).
For \(xK[G]\) restrict the input to an arbitrary finite support and impose zero output off \(F\), again a finite linear system over \(K\).
These finite calculations commute with extension to \(\mathbb C\), and taking their increasing union gives the assertion for the whole ideal.
Clearing denominators gives the integral lattices.
Multiplication of dimensions now proves (6).

Let \(k\) be \(K\) or any residue field at a nonzero prime ideal of \(\mathcal O\).
Write \(U_k,V_k\subset k[G]\) for the corresponding spans or reductions.
They are right translation invariant and orthogonal for the bilinear pairing.
For a residue field the reductions of \(U[F]\), \(V[F]\) have dimensions equal to their original \(K\)-ranks.
Indeed these lattices are saturated in \(\mathcal O^F\) since defined by intersection with a \(K\)-space.
Locally at the prime they are direct summands by elementary divisors over the discrete valuation ring.
Thus the lower density bounds \(r,1-r\) on the dimensions of \(U_k[F],V_k[F]\) hold also in the residue case.
Orthogonality forces the corresponding upper bounds, so both limits are exact.

Let \(Y_k\) be the space of finitely supported vectors pairing to zero with \(U_k\).
Then \(V_k\subseteq Y_k\), and \(\dim Y_k[F]/|F|\) tends to \(1-r\) since \(\dim Y_k[F]\le |F|-\dim U_k[F]\).
For every finite \(T\subset G\),
\[
                            V_k|_T=Y_k|_T.                            \tag{7}
\]
Indeed if \(y\in Y_k\) has restriction outside \(V_k|_T\), take a finite \(L\) containing \(T,1,\operatorname{supp}y\).
In a large left Følner set \(F\) a maximal disjoint packing of \(L t\subset F\) has size at least \(|\bigcap_{l\in L}l^{-1}F|/|L^{-1}L|\), since every admissible center lies in one of the corresponding \(L^{-1}L t\).
The \(y t\)'s are independent modulo \(V_k[F]\) by restriction to the disjoint \(T t\)'s.
This contradicts the equal limiting densities.
The argument adapts [C1092](Yin_C_A1092_v1.md#from-a-missing-product-to-equal-dimensions-on-every-finite-set) to arbitrary residue fields.

### One edge at each prime

Choose a nonzero \(w\in Y_k\) of minimal support size and put \(T=\operatorname{supp}w\).
There are at least two sites in \(T\), since a nonzero translation invariant space \(U_k\) is nonzero at every site.
The orthogonal space of \(U_k|_T\) on \(T\) is exactly the line spanned by \(w\), since a second independent relation would allow cancellation of a coordinate.
Choose distinct \(i,j\in T\).
Hence there is \(a\in U_k\) with restriction to \(T\) equal to \(\delta_i/w_i-\delta_j/w_j\).
By (7) there is \(b\in V_k\) matching \(w\) on the whole support of \(a\).
It follows that \(a\odot b=\delta_i-\delta_j\).
Translate both on the right by \(i^{-1}\) to move the first site to \(1\).
In particular this construction of an edge works even over the field of two elements.

At \(k=K\) clear denominators of the two factors by positive rational integers.
We obtain
\[
                a_0\odot b_0=d(\delta_1-\delta_{g_0}),\qquad
           a_0\in U,\quad b_0\in V,\quad d\in\mathbb Z_{>0},\quad
                                  g_0\ne1.                            \tag{8}
\]
For each of the finitely many prime ideals dividing \(d\) choose a pair of lifts \(a_j\in U,b_j\in V\) with product an edge \(\delta_1-\delta_{g_j}\) after reduction, with \(g_j\ne1\).
For all other primes (8) already gives a nonzero multiple of an edge.
The directions need not agree.

### Putting the factors into one pair

Take an infinite-order element \(a\in G\), for instance \(g_0\).
Choose integers \(M_j,N_j\) such that all differences \(M_i-N_l\) for ordered pairs of indices are distinct, for example \(M_i=i,\ N_l=B_0 l\) with \(B_0\) larger than the number of indices.
Multiply all these exponents by a sufficiently large positive integer and set
\[
                     u=\sum_i a_i a^{M_i},\qquad
                     v=\sum_l b_l a^{N_l}.
\]
For every selected index \(j\) we obtain exactly
\[
             (u a^{-M_j})\odot(v a^{-N_j})=a_j\odot b_j.              \tag{9}
\]
Indeed an intersection from indices \(i,l\) requires \(a^{M_i-N_l-M_j+N_j}\in(\operatorname{supp}a_i)^{-1}\operatorname{supp}b_l\).
Only exponent zero can occur after scaling, and it forces \(i=l=j\).
This gives nonzero factors by (8), and translation invariance keeps them in \(U,V\).

Let \(A\) contain \(1\), all the \(g_j\), and the supports of the two translated factors on the left of (9) for every \(j\).
For any \((s,t)\in I\) use the translates \(u a^{-M_j}s,v a^{-N_j}t\).
Their slice at \(s^{-1}t\) has value \((a_j)_h(b_j)_h\) at \((h s,h t)\), by (9).
Thus in each residue field the span of the slices contains the columns
\[
                     \delta_{(s,t)}-\delta_{(g s,g t)}
                                  \quad ((s,t)\in I)                 \tag{10}
\]
for a single \(g\ne1\) depending on the prime.
Each graph of these edges is a forest of paths since the action of \(g\) is free along its infinite cyclic orbits.
Restricting (10) to \(I\) gives a triangular matrix with unit diagonal after ordering the vertices along these paths.
Consequently \(B|_I\) is onto modulo every maximal ideal.
The finitely generated quotient \(\mathcal O^I/(B|_I)\) is zero, since otherwise it has a simple quotient.
This proves the first assertion and the lower bound of (2).
For the upper bound, the sum on each slice vanishes by the coefficient of \((u s)^\vee(v t)\) at the slice label, and the \(|F^{-1}E|\) nonempty sets of coordinates are disjoint.

### Indices and covolume

Take the integral forest (10) at \(g=g_0\) and denote by \(S\) its free \(\mathcal O\)-span.
Thus \(d S\subset B\) and \(\operatorname{rank} S=N-c\).
Put \(C_0=B+S\).
By (2) the module \(\mathcal O^P/B\) is generated by the \(c\) sites off \(I\), since one can subtract an element of \(B\) matching any given vector on \(I\).
Consequently its additive group is generated by at most \(Dc\) elements.
The subgroup \(C_0/B\) is killed by \(d\), so
\[
                            [C_0:B]\le d^{Dc}
\]
by the structure theorem for finitely generated abelian groups.

Complete the forest columns to a basis of \(K B\) by choosing \(m-(N-c)\le c\) actual generators (1).
Write \(L\subset C_0\) for the free \(\mathcal O\)-module on this basis.
Use the fixed integral basis for each copy of \(\mathcal O\).
The integer matrix giving a basis of \(L\) then has \(D(N-c)\) forest columns, forming \(D\) copies of the incidence matrix, and at most \(Dc\) further columns of uniformly bounded sum of absolute coefficients.
This bound holds because the fixed finite coefficients in \(u,v\) give only finitely many multiplication matrices and the slice supports have bounded size.
All square minors of the forest columns have absolute value at most one.
Indeed expand by a column with at most one nonzero entry, or use the dependence from row summation if each column has two entries.
Expanding successively on the further columns thus bounds **every** maximal minor in absolute value by \(C_1^{Dc}\) for a fixed \(C_1>1\).

For each \(J\) in (3) this bounds \([\mathcal O^J:L|_J]\) by using the corresponding \(Dm\) rows.
The same bound holds for \(C_0|_J\), which contains \(L|_J\).
Restriction is injective on the common \(K\)-span, hence preserves the indices of full lattices in one another.
Multiplying by the bound on \([C_0:B]\) gives (3).
For the restriction of \(B^{\rm sat}\) the index is the norm of the ideal of that coordinate minor in C2165 v2.
Indeed locally at each prime the valuation of the determinant in a free basis is the length of the cokernel by elementary divisors.
This gives the ideal and norm formula by the local description of the determinant lattice.
Taking the minimum yields (4).

By the Gram determinant and Cauchy–Binet,
\[
           1\le\operatorname{covol}_2(B)
             =[C_0:B]\operatorname{covol}_2(C_0)
             \le d^{Dc}\operatorname{covol}_2(L)
             \le (d C_1)^{Dc}{D N\choose D m}^{1/2}.
\]
The lower bound holds for all integer lattices in these coordinates.
Use \(0\le D(N-m)\le Dc\) and the bound \(\binom{n}{j}\le(\mathrm e n/j)^j\) for \(j>0\), with \(j\log(\mathrm e n/j)\) increasing up to \(n\), to obtain (5).
Since \(A\) is fixed, Følner invariance gives \(c=o(N)\), proving the asymptotic statements.

### Making both ranks small

By the residue dimension bounds, for every prime some element of \(U\) has a coefficient outside that prime, and the same holds for \(V\).
The ideals of values at \(1\) thus both equal \(\mathcal O\) by translation invariance.
Choose \(u_0\in U,v_0\in V\) with identity coefficients one.
They have regular ranks at most \(r,1-r\), respectively, by the image and kernel definitions.
On \(G^{1+2l}\) take
\[
           \widetilde u=u\otimes u_0^{\otimes l}\otimes1,\qquad
           \widetilde v=v\otimes1\otimes v_0^{\otimes l},
\]
using group identities on the unused blocks.
This is the separate-coordinate construction used for [C2336 (1)](Yin_C_A2336_v1.md#arbitrarily-prescribed-products-on-one-subgroup).
The reversal product still vanishes.
The pointwise products (9) with shifts on the first coordinate alone are unchanged on that coordinate and supported at the identity on the other blocks.
Thus (8)–(10) and the entire forest proof still apply with an enlarged finite set \(A\).
The ranks are bounded by \(r^l,(1-r)^l\) by the product trace, so choose \(l\) sufficiently large.
The spans of the supported translates have dimensions bounded by \(\alpha |F|,\alpha |E|\) by [C1092 (6)](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), which gives the asserted bound before slicing.
These estimates control the span of the slices, leaving open which combinations can retain a common tensor factorization.

## Current assessment

[Selected decision](#decision-reviewed-output-slices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:56 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single pair, simultaneous coordinate surjectivity and all index, volume and dimension bounds. |
| argument | [Argument](#argument) | Reduction and packing, edges, finite shifts, integral forests, volume and direct powers. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite dimensions for ideals and kernels under the regular trace and the restriction argument. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Definition of the intrinsic coordinate minor norm. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Integral zero products on a finite direct power from a complex witness. |
| support | [C2336](Yin_C_A2336_v1.md#decision-reviewed-spectral-encoding) | Separate coordinates for the small ranks, calculated here. |

### Decision reviewed-output-slices

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:00 |
| status | proved |
| reason | The restriction argument supplies an edge in each residue field, and (9) recovers the finitely many required pairs by shifts. A common interior gives surjectivity and controls all lattice indices by the boundary size. R2310 confirms the dimension and volume estimates and both zero product implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single pair, simultaneous coordinate surjectivity and all index, volume and dimension bounds. |
| argument | [Argument](#argument) | Reduction and packing, edges, finite shifts, integral forests, volume and direct powers. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite dimensions for ideals and kernels under the regular trace and the restriction argument. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Definition of the intrinsic coordinate minor norm. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Integral zero products on a finite direct power from a complex witness. |
| support | [C2336](Yin_C_A2336_v1.md#decision-reviewed-spectral-encoding) | Separate coordinates for the small ranks, calculated here. |
| review | [R2310](../audits/reviews/Yin_R_A2310_v1.md#finding) | Independent inspection of the entire statement and argument and the direct input interfaces. |
