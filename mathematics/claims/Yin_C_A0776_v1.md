---
author: Yin
---

# Ranks of weighted translations with the same support as a group convolution

On 16 December 2026 UTC a delegated researcher for Yin tested a possible use of [finite support and diagonal copies](Yin_C_A0771_v1.md#statement) in [the amenable zero-divisor problem](../tasks/Yin_T_A0002_v2.md#contract).
A rank argument can use the positions of the entries, as in the [bounds for matrices with prescribed supports](Yin_C_A0396_v1.md#weighted-support-bound), or it can use how the coefficients repeat under translation.
Here the distinction already matters on direct powers of a torsion-free virtually abelian group.
Even unit-modulus entries, periodicity and exact diagonal copies allow the normalized rank to tend to zero.
On the same supports, comparing the weights of paths of length at most two restores full rank, including for some weights that cannot be conjugated to scalar convolution.

## Statement

Let \(G\) be a countable discrete group and \(A\subset G\setminus\{1\}\) finite and nonempty.
On the vector space \(\mathbb C^{(G)}\) of finitely supported vectors consider
\[
 U_s\delta_h=w_s(h)\delta_{sh},\qquad
 w_s(h)\in\mathbb C^\times,\qquad W=\sum_{s\in A}U_s.
\]
For a finite set \(F\subset G\) write \(r_W(F)=\dim_{\mathbb C}W\mathbb C^{(F)}\).
All output rows are retained.
Set \(U_1=I\) and \(w_1=1\) for path comparisons only.
For \(s,t,u,v\in A\cup\{1\}\) with \(st=uv\), compare the weights along the two paths by
\[
 R_{st,uv}(h)=\frac{w_s(th)w_t(h)}{w_u(vh)w_v(h)}.                   \tag{1}
\]
Call these ratios constant when each is independent of \(h\), allowing different constants for different pairs of paths.

There is an explicit [fourteen-element set](#the-fourteen-labels) \(S\) generating the Promislow group \(P\).
The group is torsion-free and virtually abelian, with finite abelianization.
For every \(n\ge1\) set \(G=P^n\) and \(A=S^{\times n}\), the Cartesian power.
The set \(A\) generates \(G\), and every product in \(AA\) has at least \(2^n\) representations.

1. For any finite \(F\subset G\), a square minor with columns in \(F\) whose nonzero positions admit exactly one perfect matching has size at most
   \[
                     (13/14)^n |A^{-1}F|.                           \tag{2}
   \]
   This bound holds for the pattern itself.
2. There are weights in the sixth roots of unity, periodic under right translations by a subgroup of index \(48^n\), with \(W^2\ne0\) but
   \[
     \begin{split}
         r_W(F)&\le (47/48)^n |K F|,\\
         |\{h\in F: W^2\delta_h\ne0\}|&\le (47/48)^n |K F|          \tag{3}
     \end{split}
   \]
   for every finite \(F\), with a fixed finite \(K\subset G\) containing \(1\).
   In (2) and (3), divide by \(|F|\) and take a left Følner sequence at fixed \(n\).
   The resulting upper limits are bounded by the displayed exponential factors.
   The [unitary diagonal identity](#diagonal-copies) holds at every tensor order for these weights.
3. For **every** choice of nonzero weights with constant ratios (1), \(W\) is injective on \(\mathbb C^{(G)}\).
   In particular \(r_W(F)=r_{W^2}(F)=|F|\) for every finite \(F\).
   For \(n\ge2\), this includes shifts which no common change of basis on finite vectors can turn into nonzero scalar multiples of their respective left translations.
4. Fix \(n\), let \(F_j\) be a left Følner sequence and allow weights \(w_{s,j}\) varying with \(j\), with \(0<a\le |w_{s,j}(h)|\le b<\infty\) uniformly.
   Write \(W_j\) and \(R^{(j)}\) for the corresponding operators and ratios.
   If for every comparison in (1)
   \[
      \inf_{c\in\mathbb C}\frac{1}{|F_j|}\sum_{h\in F_j}
                          |R^{(j)}_{st,uv}(h)-c|\longrightarrow 0,
                                                                    \tag{4}
   \]
   then
   \[
        \frac{r_{W_j}(F_j)}{|F_j|}\longrightarrow 1,\qquad
        \frac{r_{W_j^2}(F_j)}{|F_j|}\longrightarrow 1.             \tag{5}
   \]
   More generally, on any countable amenable \(G\) and fixed finite \(A\) as above, the implication from (4) to (5) holds whenever all systems with constant ratios and the given bounds are injective on finite vectors.

## Argument

### The fourteen labels

Use the Klein four-group \(H=\{0,1,2,3\}\) with addition, the sum of two distinct nonzero elements being the third.
On \(\mathbb Z^3\) let \(\sigma_0=I\) and let \(\sigma_i\) fix coordinate \(i\) and negate the other two when \(i\ne0\).
Take the group of pairs
\[
 \begin{gathered}
    (i,v),\quad i\in H,\quad v\in\mathbb Z^3,\quad v\bmod 2=\pi(i),\\
    \pi(0)=000,\quad \pi(1)=101,\quad \pi(2)=110,\quad \pi(3)=011,\\
    (i,v)(j,w)=(i+j,v+\sigma_i w).
 \end{gathered}                                                     \tag{6}
\]
The parity constraint defines a subgroup of the affine group because \(\pi\) is additive and signs have no effect modulo two.
The subgroup of even translations has index four.
A pair with \(i\ne0\) squares to translation by \(2v_i\) in coordinate \(i\), with \(v_i\) odd.
This proves torsion-freeness.
Boxes in the even translations, taken in all four cosets using representatives on the left, give a left Følner sequence since a fixed left multiplier permutes the boxes and shifts their translation coordinates by bounded vectors.

Define \(S=\{s_1,\ldots,s_{14}\}\) by the following list, writing the translation coordinates in order.
\[
\begin{array}{c|r|r@{\qquad}c|r|r}
 j&i&v&j&i&v\\ \hline
 1&0&(-2,0,0)&2&0&(2,0,0)\\
 3&2&(-1,-1,0)&4&2&(1,-1,0)\\
 5&2&(1,-1,2)&6&2&(1,1,0)\\
 7&2&(1,1,2)&8&2&(3,1,0)\\
 9&3&(0,-1,-1)&10&3&(0,-1,1)\\
 11&3&(0,1,1)&12&3&(2,-1,-1)\\
 13&3&(2,-1,1)&14&3&(2,1,-1)
\end{array}
\]
Put \(b=s_6,\ c=s_{10}\).
Their squares and \((bc)^2\) translate by twice the second, third and first basis vectors respectively.
These generate the translation subgroup and the images of \(b,c\) generate \(H\).
The complete presentation is
\[
           P=\langle b,c\mid b^2 c b^2=c,\ c^2 b c^2=b\rangle.       \tag{7}
\]
Indeed (6) gives the relations.
In the abstract presentation, \(b^2,c^2\) commute, and \(bc\) inverts both by conjugation.
Also \(b(bc)^2 b^{-1}=c b^{-1}c b^{-1}=(bc)^{-2}\), where the second equality uses \(c^2 b^{-1}=b^{-1}c^{-2}\).
Since \(bc\) commutes with its square, \(c\) inverts that square as well.
Thus the three squares generate a normal abelian subgroup with quotient of order at most four.
Their independent translation images and the quotient \(H\) prove (7).
Abelianizing (7) kills the fourth powers of both generators.
The presentation and translation subgroup agree with [the group in Gardam, §3.1](../ledger/Yin_L_A0003_v1.md#retained-candidate-beyond-the-ambient-cyclic-quotient-test) after renaming the generators.

For the earlier existence of a fourteen-element set without a unique product see [Nielsen and Soelberg, author manuscript, p. 2](../literature/pdf/NS24--author.pdf#page=2), reporting Promislow's construction.
The following verification uses the displayed coordinates and needs no identification of sets up to automorphisms.
Keep the translation exponents in Laurent variables \(X,Y,Z\), and let \(\sigma_i\) act by the corresponding inversions.
In the three occupied classes \(0,2,3\) the sums of monomials are
\[
 \begin{split}
  D&=X^{-2}+X^2,\\
  B&=X^{-1}Y^{-1}+X(Y+Y^{-1})(1+Z^2)+X^3Y,\\
  C&=(1+X^2)Y^{-1}(Z^{-1}+Z)+Y(Z+X^2Z^{-1}).
 \end{split}
\]
By (6), the product counts in classes \(1,2,3\) are \(2X^{-2}BC,2DB,2DC\), since \(\sigma_3 B=X^{-2}B\) and \(\sigma_2 C=X^{-2}C\).
For class zero write \(x=X^2,y=Y^2,z=Z^2\) and \(p=x+x^{-1},q=y+y^{-1},r=z+z^{-1}\).
Multiplication gives
\[
 \begin{split}
   D^2+B\sigma_2 B+C\sigma_3 C
      &=10+2(x^2+x^{-2})+5(p+q+r)\\
      &\quad+2\left(pq+pr+qr+
        \sum_{\substack{i,j,k\in\{1,-1\}\\ijk=-1}}x^i y^j z^k\right).
 \end{split}
\]
Every positive count is at least two.
The counts multiply in Cartesian powers.

### Unique matchings and periodic weights

First consider any finite nonempty \(S,T\) in a group with every product in \(ST\) represented at least twice.
On columns \(T\) and rows \(ST\) put nonzero entries at \((st,t)\) and zero elsewhere.
Choose the nonzero entries to make every row sum zero.
This is possible with sixth roots of unity by using opposite pairs for even row sizes and one triple of cube roots followed by opposite pairs for odd sizes.
The matrix has rank at most \(|T|-1\).
Its \(n\)-fold tensor power has rank at most \((|T|-1)^n\), with exactly the translation pattern on columns \(T^{\times n}\) for labels \(S^{\times n}\).

Take a uniquely matched square minor on columns \(J\subseteq F\).
On restricting to columns \(J\cap T^{\times n}h\) and their matched rows the matching is still unique, since another matching would extend using the unchanged pairs.
Right translation back by \(h^{-1}\) gives a minor of the tensor pattern.
Its determinant is nonzero for the chosen entries by the single matching term.
Thus \(|J\cap T^{\times n}h|\le (|T|-1)^n\).
Each selected column is counted \(|T|^n\) times, and only \(h\in (T^{\times n})^{-1}F\) contribute.
Taking \(T=S\) in (6) proves (2).

Now take the normal subgroup \(L\) of translations in \(6\mathbb Z\times4\mathbb Z\times4\mathbb Z\), of index \(4\cdot3\cdot2\cdot2=48\) in \(P\).
The fourteen labels and the identity have distinct images modulo \(L\).
Indeed within each class their coordinate differences are bounded by \(4,2,2\) in absolute value.
Choose a transversal \(B_0\) for the cosets \(hL\) containing all fifteen.

Construct \(W_0\) on \(P\) with labels \(S\).
On the identity column give every edge weight one, and on columns \(S\) use the row sum construction above for \(S,T=S\).
Extend by right \(L\)-periodicity, filling the remaining columns with ones initially.
Then
\[
             W_0^2\delta_h=0\quad(h\in L),\qquad
             r_{W_0}(B_0)\le47 .
\]
The rank bound follows from the dependence on columns \(S\).
One can ensure \(W_0^2\ne0\).
Choose \(h\) outside the fifteen specified cosets and let a single outgoing edge of label \(s\) on \(hL\) vary between \(1\) and \(-1\).
No first step from \(h\) returns to \(hL\), by normality and \(S\cap L=\varnothing\).
The coefficient of \(\delta_{s^2h}\) in \(W_0^2\delta_h\) therefore depends affinely with nonzero slope on that weight, by the path with both labels \(s\).
Choose a sign giving a nonzero coefficient.

Use \(W=W_0^{\otimes n}\), which has the required labels and periodicity, and its square is nonzero by taking the tensor of the last test vector.
Partition \(G\) into \(B_0^{\times n}h\), \(h\in L^n\).
Each part has column rank at most \(47^n\), and at most \(47^n\) of its columns can survive \(W^2\), since one coordinate in \(L\) suffices for vanishing.
Every part meeting \(F\) lies in \(KF\) for \(K=(B_0 B_0^{-1})^{\times n}\).
Counting the disjoint parts of size \(48^n\) and adding the rank bounds gives (3).

### Diagonal copies

For bounded weights in the general setting let \(\lambda\) be the left regular representation.
For every integer \(k\ge1\) the unitary
\[
 V(\delta_h\otimes\xi)=\delta_h\otimes\lambda(h)^{\otimes k}\xi
 \quad\text{on }\ell^2(G)\bar\otimes\ell^2(G^k)
\]
satisfies
\[
       V(U_s\otimes I)V^*=U_s\otimes\lambda(s)^{\otimes k}.          \tag{8}
\]
Indeed the second tensor factor picks up the product \(shh^{-1}=s\) in each coordinate.
The same conjugation works simultaneously for sums, products and adjoints.
In particular the square of the sum on the right kills the entire fiber over every \(h\) for which \(W^2\delta_h=0\), since \(V\) preserves each fiber.
Under the identification \(\ell^2(G)\bar\otimes\ell^2(G^k)\cong\ell^2(G^{k+1})\), slicing the last coordinates from \(\delta_{(1,\ldots,1)}\) to \(\delta_{(s,\ldots,s)}\) recovers \(U_s\) from that sum.
There are exactly \(|A|\) independent such slices since the vectors \(U_s\delta_1\) are independent.
Thus diagonal amplification and finite tensor rank alone allow (3).
The [regular diagonal calculation](../ledger/Yin_L_A0027_v1.md#the-diagonal-map-and-the-exact-tensor-identity) there takes place in a group von Neumann algebra.
Formula (8) here is an identity of bounded operators and does not assert that the variable weights belong to that algebra.

### Recovering the group from the path ratios

Assume (1) is constant on \(G=P^n\) for \(A=S^{\times n}\).
Write \(f(\mathbf s)\) for the image of \(U_{\mathbf s}\) in the group of invertible linear maps of \(\mathbb C^{(G)}\) modulo nonzero scalars.
Every shift is invertible on finite vectors.
In this group, \(f(\mathbf s)f(\mathbf t)\) depends only on the actual product \(\mathbf s\mathbf t\), also when compared with a single label or the identity.
We show that \(f\) extends to a homomorphism from \(P^n\).

First separate the coordinates.
Connect \(s,u\in S\) when \(st=uv\) for some \(t,v\in S\).
This graph is connected.
All labels with inverses in \(S\) meet at the product \(1\).
The inverse pairs have indices
\[
        (1,2),\quad (4,6),\quad(5,7),\quad(9,10),\quad(12,13).
\]
The remaining labels connect by
\[
       s_3s_8=s_1^2,\quad s_8s_3=s_2^2,\quad
       s_{11}s_9=s_6^2=s_{14}s_{13}.
\]
Here and in the identities below the products follow from (6).

Fix a coordinate \(i\) and write \(f_i(\alpha,s)\) for \(f\) at a tuple with that coordinate \(s\) and other entries \(\alpha\).
For every edge as above and any independent choices of the other entries \(\alpha,\beta\),
\[
       f_i(\alpha,s)^{-1}f_i(\alpha,u)
                  =f_i(\beta,t) f_i(\beta,v)^{-1}.
\]
The two tuples on each side of the underlying product equality have the same entries outside \(i\) in their respective factors.
Hence the left side is independent of \(\alpha\).
By multiplying along paths the assertion holds for every pair \(s,u\).
Fix a reference label \(d\in S\) and set
\[
       B_i(s)=f_i(\alpha,d)^{-1}f_i(\alpha,s),\qquad
       D_0=f(d,\ldots,d).
\]
Changing coordinate \(i\) from \(d\) to \(s\) multiplies the value on the right by \(B_i(s)\), regardless of the other coordinates.
Making two changes in either order proves commutation between different coordinates, and
\[
                        f(\mathbf s)=D_0\prod_i B_i(s_i).
\]

Use the single-label equality \(s_2s_6=s_8\) in every coordinate.
It yields
\[
       D_0=\prod_i D_i,\qquad
       D_i=B_i(s_2)^{-1}B_i(s_8)B_i(s_6)^{-1}.
\]
Set \(V_i(s)=D_i B_i(s)\), so that the \(V_i\) commute across coordinates and \(f(\mathbf s)=\prod_i V_i(s_i)\).
In each coordinate \(V_i(s_2)V_i(s_6)=V_i(s_8)\).
To compare any other two-step product with a single label in coordinate \(i\), use this same triple in all the other coordinates and cancel their factors.
Two equal two-step products also give equal products of the \(V_i\) by fixing the other coordinates.
Finally \(s_8s_4=s_2\) gives \(V_i(s_6)V_i(s_4)=1\).
Consequently all the inverse pairs above map to inverse pairs.

Suppress \(i\).
Writing the following relations with labels for their images, the equalities
\[
    bc=s_{12}b^{-1},\quad b^{-1}c=s_{12}b,\qquad
    cb=s_3c^{-1},\quad c^{-1}b=s_3c
\]
imply \(bcb=b^{-1}cb^{-1}\) and \(cbc=c^{-1}bc^{-1}\).
These are (7).
Thus the images of \(b,c\) define a homomorphism from \(P\).
It agrees with \(V_i\) on \(s_{12}=bcb,\ s_3=cbc\), and on every remaining label using the inverse pairs and
\[
    s_9s_{11}=s_4^2,\quad s_9s_7=s_{10}s_6,\quad
    s_{12}s_8=s_3s_{10},\quad s_{14}s_8=s_3s_{11},\quad s_1s_4=s_3 .
\]
The homomorphisms commute across coordinates, proving the asserted extension.

The same argument with the labels themselves shows that \(A\) generates \(G\).
In detail, changing one entry of the reference tuple gives an element supported in just that coordinate with value \(d^{-1}s\), by multiplying on the left by the inverse reference tuple.
The identity
\[
               (d^{-1}s_2)^{-1}(d^{-1}s_8)(d^{-1}s_6)^{-1}=d
\]
then gives \(d\) in that coordinate, hence all of \(S\).
Thus each class of the extension at \(g\in G\) has a representative \(T_g\) which is a weighted shift by \(g\), obtained as a word in the original shifts and their inverses.
Take \(T_1=I\) and \(T_s=U_s\) on \(A\).
We have \(T_gT_h=\sigma(g,h)T_{gh}\) for nonzero complex scalars, and the \(T_g\) are linearly independent by evaluation on \(\delta_1\).
Their linear span is a twisted group algebra of \(G\) over \(\mathbb C\).
It is a domain by the [field case of Kropholler, Linnell and Moody, Lemma 4.1(i)–(ii)](../audits/literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors), since \(P^n\) is torsion-free and virtually abelian.
This uses the checked crossed product specialization, with no new inspection of the K-theoretic proof.
Evaluation at \(\delta_1\) identifies its left regular module with \(\mathbb C^{(G)}\).
Left multiplication by \(\sum_{s\in A}T_s\ne0\) proves part 3.

For the anticommuting example let \(\alpha,\beta:G\longrightarrow\mathbb F_2\) detect \(b\) in coordinates one and two respectively, taking \(c\) to zero as permitted by (7).
Use \(w_s(h)=(-1)^{\alpha(s)\beta(h)}\).
Then \(U_sU_t=(-1)^{\alpha(s)\beta(t)}U_{st}\) with the same definition of shifts on all labels of \(G\).
Let \(g,h\) be the elements with \(b\) in coordinate one and two respectively and identity elsewhere.
Then \(g,h\) commute, but \(U_g U_h=-U_h U_g\).
Since \(A\) generates \(G\), these two operators are scalar multiples of words in the given shifts and their inverses.
A common conjugation to scalar multiples of the respective translations on \(A\) would make these words commute, a contradiction.

### Stability on Følner sets

We prove the general assertion of part 4 under its injectivity hypothesis.
For a fixed finite nonempty \(T\subset G\) we first show that
\[
       |\{h\in F_j:r_{W_j}(Th)<|T|\}|=o(|F_j|).                    \tag{9}
\]
Choose constants for the finitely many comparisons in (4) with mean errors tending to zero.
The ratios are uniformly bounded, so these constants are bounded as well.
For any fixed finite set \(E\subset G\), the mean error over \(h\in F_j\) still tends to zero if the ratio at \(h\) is replaced by the ratio at \(xh\), for any \(x\in E\), keeping the same constant.
Indeed the difference is bounded by a constant times \(|xF_j\triangle F_j|/|F_j|\).

If (9) fails, pass to a subsequence with a positive lower proportion of deficient translates.
Exhaust \(G\) by finite sets \(E_l\).
Taking \(j_l\) large along the subsequence, choose a deficient \(h_l\in F_{j_l}\) where every error at every \(xh_l\), \(x\in E_l\), is below \(1/l\).
This follows by applying the mean bounds to the finite sum of the errors.
Pass to a further subsequence on which all comparison constants converge and all translated weights \(w_{s,j_l}(xh_l)\) converge for every \(s,x\), using the compact annulus and countability.
The limiting weights have constant ratios (1), since all translated comparisons have the same limits at every site.
Their matrix on columns \(T\) has rank less than \(|T|\).
Indeed each translated matrix has this deficiency on \(T\) by reindexing its rows and columns, and the maximal minors on the fixed rows \(AT\) vanish in the limit.
This contradicts the injectivity hypothesis.

Put \(B=A^{-1}AT\setminus T\) and let \(N_j\) be the kernel of \(W_j\) on columns \(F_j\), extending vectors by zero.
When \(Th\) is injective, a vector in \(N_j\) on \(Th\) is determined by its coordinates on \(Bh\).
The equations on rows \(ATh\) involve only columns in \((T\cup B)h\) and determine the unknown part by injectivity.
Hence the image of \(N_j\) on coordinates \(Th\) has dimension at most \(|B|\).

Choose \(\dim N_j\) pivot coordinates in \(F_j\) on which \(N_j\) projects bijectively, by taking independent rows of a basis matrix.
Each pivot is counted in exactly \(|T|\) translates \(Th\), and on any such translate the number of pivots is bounded by the dimension of the coordinate image.
All relevant \(h\) belong to \(T^{-1}F_j\), and (9) holds on this set as well since \(|T^{-1}F_j\triangle F_j|=o(|F_j|)\).
On the exceptional translates use the bound \(|T|\).
Thus
\[
           |T|\dim N_j\le |B|\,|T^{-1}F_j|+|T|\,o(|F_j|).
\]
Taking the upper limit of \(\dim N_j/|F_j|\) gives at most \(|B|/|T|\).
Now take \(T\) sufficiently invariant under the finite set \(A^{-1}A\) to make this ratio arbitrarily small.

Finally \(W_j\) sends the finite kernel of \(W_j^2\) on \(F_j\) to the kernel of \(W_j\) on \(F_j\cup AF_j\).
The first map has kernel \(N_j\) and its image has dimension at most \(\dim N_j+|AF_j\setminus F_j|\), by adding the new input columns.
This proves (5).

### Consequence for the amenable question

For an arbitrary nonzero finite convolution \(D\) of support \(A\) with \(D^2=0\), its image on \(F\) lies in its kernel on \(F\cup AF\).
Consequently \(2r_D(F)\le |F\cup AF|\).
For torsion-free amenable groups a universal lower bound strictly above one half for the upper limiting normalized column rank of each nonzero scalar convolution would therefore imply the domain conclusion, by [the square-zero reduction](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain).
No uniform positive gap above one half is needed.
The examples in (2) and (3) rule out obtaining such a bound solely from unique matchings or from bounds valid for arbitrary unit-modulus entries in these positions, even with (8).
The second construction loses the exact convolution law and does not give a square-zero scalar.
The positive argument recovers an actual twisted group algebra using the specific relations on \(S\) and then uses elementary amenability.
The compactness argument transfers injectivity to (5) but supplies no such injectivity on a general torsion-free amenable group.

## Current assessment

[Selected decision](#decision-reviewed-path-ratios)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:28 |
| status | open |
| reason | The candidate argument awaits review of the product counts, periodic weights, recovery of the projective representation and limiting ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–4 for the Cartesian powers and the general stability implication. |
| argument | [Group and products](#the-fourteen-labels) | Presentation, coordinates, group hypotheses and every product multiplicity bound. |
| argument | [Finite rank bounds](#unique-matchings-and-periodic-weights) | Unique matchings, periodic phases, nonzero square and both bounds in (3). |
| argument | [Diagonal copies](#diagonal-copies) | Unitary identity, fibers and finite slices. |
| argument | [Path ratios](#recovering-the-group-from-the-path-ratios) | Generation, commuting coordinate factors, presentation, twisted group algebra and the obstruction to conjugation. |
| argument | [Limits](#stability-on-følner-sets) | Compactness, boundary dimensions, pivot counting and the square. |
| argument | [Scope](#consequence-for-the-amenable-question) | Half-rank threshold and limits of the test. |
| dependency | [KLM88](../audits/literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) | Domain property of the twisted group algebra over a field for a torsion-free elementary amenable group. |
| dependency | [C95](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Square-zero reduction only for the final implication to the amenable question. |
| support | [Promislow group](../ledger/Yin_L_A0003_v1.md#retained-candidate-beyond-the-ambient-cyclic-quotient-test) | Source attribution for the presentation and translation subgroup, proved directly here. |
| support | [NS24](../literature/pdf/NS24--author.pdf#page=2) | Earlier existence of a fourteen-element set, with the displayed example verified directly. |

### Decision reviewed-path-ratios

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:37 |
| status | proved |
| reason | The periodic construction and tensor estimate give the two exponential bounds on the same supports. The equalities on two-step products recover a projective action there. The finite-window argument retains the boundary loss and gives the asserted convergence under the stated injectivity hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–4 for the Cartesian powers and the general stability implication. |
| argument | [Group and products](#the-fourteen-labels) | Presentation, coordinates, group hypotheses and every product multiplicity bound. |
| argument | [Finite rank bounds](#unique-matchings-and-periodic-weights) | Unique matchings, periodic phases, nonzero square and both bounds in (3). |
| argument | [Diagonal copies](#diagonal-copies) | Unitary identity, fibers and finite slices. |
| argument | [Path ratios](#recovering-the-group-from-the-path-ratios) | Generation, commuting coordinate factors, presentation, twisted group algebra and the obstruction to conjugation. |
| argument | [Limits](#stability-on-følner-sets) | Compactness, boundary dimensions, pivot counting and the square. |
| argument | [Scope](#consequence-for-the-amenable-question) | Half-rank threshold and limits of the test. |
| dependency | [KLM88](../audits/literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) | Domain property of the twisted group algebra over a field for a torsion-free elementary amenable group. |
| dependency | [C95](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Square-zero reduction only for the final implication to the amenable question. |
| support | [Promislow group](../ledger/Yin_L_A0003_v1.md#retained-candidate-beyond-the-ambient-cyclic-quotient-test) | Source attribution for the presentation and translation subgroup, proved directly here. |
| support | [NS24](../literature/pdf/NS24--author.pdf#page=2) | Earlier existence of a fourteen-element set, with the displayed example verified directly. |
| review | [R729](../audits/reviews/Yin_R_A0729_v1.md#finding) | Independent review of the group, finite product calculations, weighted examples, constant ratios, convergence, source uses and the half-rank consequence. |
