---
author: Yin
---

# Link spectra and the finite quotients of the group of matrix labels

On 16 December 2026 UTC a delegated researcher for Yin investigated the following question.
For [A0008](../tasks/Yin_T_A0008_v2.md#original-question), consider the full triangle group \(Q\) of [C756](Yin_C_A0756_v1.md#statement).
Do the finite quotients of the group of matrix labels detect the successive rational augmentation terms of the free kernel?
The degrees on the labels distinguish finite chains.
The question here is which rational first homology classes of the free kernel survive in the kernels of the finite label maps.

## Conclusions

Use \(k=\mathbb F_q\), \(b=50\), \(d=4b=200\) and \(q\ge32(8d)^d\), as in [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth).
In \(R=k[U]/(U^{b+1})\) write
\[
  Z=I_2+U M_2(R),\qquad
  P=\{g\in Z:\det g=1\},\qquad
  N_t=\binom{1}{t}(-t,1),\qquad
  a_t(c)=I_2+cU N_t .
\]
The lines of color \(t\in k\) in the point set \(Z\) are the sets \(z\{a_t(c):c\in k\}\).
Use all the faces in the based complex of [C754](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words), with these points and lines.
Thus \(Q\) is the fundamental group of the full complex \(\mathcal X\).
Let \(\beta:Q\to B\) be its map to the group of matrix labels, with \(B\) restricted to its image.
The labels use the original untruncated variable \(T\), distinct from \(U\).
Write \(F=\ker\beta\), a free group by [C756](Yin_C_A0756_v1.md#statement).

For \(h\in1+U R\) let \(\mathcal X_h\) contain all the tips \(V_u,W_v\), the apex vertices \(O_z\) with \(\det z=h\), and their legs, lines, hypotenuses and triangles.
Use \(Q_h=\pi_1(\mathcal X_h)\), based at one common tip.
The following facts hold in every characteristic.

1. At each tip of \(\mathcal X_h\) the link is a connected \(q\)-regular bipartite graph.
   Its normalized adjacency has simple eigenvalues \(1,-1\), and all other eigenvalues have absolute value less than \(1/\sqrt8\).
   The determinant levels are exactly the components of a tip link in the entire \(\mathcal X\).
   At each apex the link is the complete bipartite graph on two parts of size \(q\).
2. The group \(Q_h\) has property \((T)\).
   Every finite connected cover of \(\mathcal X_h\) has zero first cohomology over \(\mathbb R\), so every finite index subgroup of \(Q_h\) has finite abelianization.
   Both conclusions persist after the omissions of C755 on this level.
   The group \(Q\) is the free product of the groups \(Q_h\) and a free group of rank \((q^b-1)(2q-1)\).
   In particular the vanishing assertion is for the individual \(\mathcal X_h\).
3. Each \(Q_h\) has nontrivial intersection \(F_h=F\cap Q_h\) with the free kernel.
   There are elements \(g_j\in F_h\) for \(j\ge0\) with independent classes in \(V=F_{\mathrm{ab}}\otimes\mathbb Q\).
   Each \(g=g_j\) has zero class in the two spaces
   \[
               V_{\beta(L)},\quad L_{\mathrm{ab}}\otimes\mathbb Q
                \qquad (F\le L\le Q,\ [Q:L]<\infty).               \tag{1}
   \]
   The first space takes coinvariants for the conjugation action.
   More generally, if \(I_L\) is the augmentation ideal of \(\mathbb Q L\), then
   \[
         g-1\notin I_F^2,\qquad
         g-1\in\bigcap_{a\ge1}I_L^a
                 \quad\text{for every \(L\) in (1)}.              \tag{2}
   \]
   Consequently projection through finite quotients of \(B\) followed by rational augmentation truncation on their inverse images fails already on the first degree of \(F\).
   The same obstruction applies to every homomorphism of \(Q\) into an extension of a finite group by a subgroup of \(1+\mathfrak n\) for a nilpotent ideal \(\mathfrak n\) over a characteristic-zero field, when the map to the finite group factors through \(B\).
4. On at least one determinant level the punctured group of C755 and the infinite cyclic central extension of C756 both have property \((T)\), are diffuse, pass the stable finiteness tests on all powers and fail \(D\).
   On this level the punctured group is also word-hyperbolic.
   The cyclic central quotients of the extension have property \((T)\) and the same direct versus stable finiteness conclusions as in C756.
5. The same \(g_j\) can be chosen so that an additional homomorphism to a finite \(p\)-group sends them all to the same central element of order \(p\).
   A second construction separates every finite sublist by another finite \(p\)-group.
   In fact for the kernels of reduction of the original labels modulo \(T^r\), the two spaces in (1) with coefficients replaced by \(k\) retain independent images of \(g_0,\ldots,g_J\) whenever \(r\ge2J+1\).

The vanishing in (1) is over the rationals, even for the finite \(p\)-group quotients of the labels at every congruence level.
The separation in part 5 uses extra coordinates over the finite field.
These results give no decision on residual finiteness of \(Q\).
They also leave open the following question on extension of scalars.
In the \(p\)-adic coefficient completion of \(\mathbb ZQ\) with \(p\) subsequently inverted, take the rational algebra generated by \(\mathbb ZQ\) and entries of inverses of integral matrices invertible modulo \(p\).
Must any finite list of its elements independent over \(\mathbb Q\) remain independent over \(\mathbb Q_p\)?

## A random product with a large regular part

The group \(P\) has \(q^{3b}\) elements.
Indeed for a matrix
\(\left(\begin{smallmatrix}A&B'\\C&D\end{smallmatrix}\right)\in P\)
choose the coefficients of the first three entries beyond their constant terms independently.
The fourth entry is \((1+B'C)/A\) in \(R\).
Every determinant level is a coset of \(P\) since the determinant surjects onto \(1+UR\) by diagonal matrices.
Each \(a_t(c)\) has determinant one and \(a_t(c)a_t(c')=a_t(c+c')\).

Use \(n=2b=100\) and take all the \(t_j,c_j\) independently uniform in \(k\).
The distribution \(\nu\) of
\[
                     \prod_{j=1}^n a_{t_j}(c_j)                   \tag{3}
\]
on \(P\) decomposes into two nonnegative measures \(\nu_{\rm good}+\nu_{\rm bad}\) with
\[
         \|\nu_{\rm bad}\|_1\le 45000/q,\qquad
         \max_{g\in P}\nu_{\rm good}(g)
                       \le 301^{150}/|P| .                         \tag{4}
\]
We prove this for all prime powers in the stated range.

### A nonzero Jacobian minor

First work before truncation, over a field of independent indeterminates \(t_j,c_j\) over \(k\).
The matrix \(M(U)\) in (3) then has degree \(n\), constant term the identity and determinant one.
Write \(M_j\) for the coefficient of degree \(j\) in this paragraph.
The formula for the leading coefficient in [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) gives
\[
           M_n=\left(\prod c_j\right)
                 \left(\prod_{j<n}(t_{j+1}-t_j)\right)
                 \binom{1}{t_1}(-t_n,1).
\]
Its first row determines \(t_n\).
Since \(M(U)(I_2-c_n U N_{t_n})\) has degree less than \(n\), one has
\[
                            M_n=c_n M_{n-1}N_{t_n}.
\]
The rightmost matrix product without \(c_n\) is nonzero, so a ratio of two entries determines \(c_n\).
Strip this factor and repeat for the shorter products.
All parameters are rational functions of the entries of \(M\).

Now consider the first row \((A,B')\) of \(M\).
It is coprime by the determinant equation and has maximum degree \(n\).
The second row \((C,D)\), of degree at most \(n\) and constant term \((0,1)\), is determined uniquely by
\(A D-B'C=1\).
Indeed the difference of two solutions is a polynomial multiple of \((A,B')\) by coprimality.
It must be a constant multiple by degrees, hence zero by the constant term.
The \(2n\) coefficients in the second row beyond degree zero solve a square linear system from degrees \(1,\ldots,2n\) of the determinant, invertible by this uniqueness.
They are rational functions of the first row.
It follows that the \(2n\) nonconstant coefficients of the first row are algebraically independent, since they generate the field of all \(2n\) parameters.
The map from the parameters to these coefficients has invertible generic Jacobian by differentiating its rational inverse.
This last step works in positive characteristic because the inverse is rational on these very coordinates.

It remains to check the rank of the map from the first row to the first \(b\) nonconstant coefficients of \(A,B',C\).
The rational solution for the second row is defined also at the point
\[
                      M_*=\begin{pmatrix}
                           1+U^{2b}&U^b\\ U^b&1
                           \end{pmatrix}.
\]
Both coprimality and the degree condition hold there.
The \(2n\) variations of the first row with fixed constant term correspond bijectively to the matrix variations \(V\) of degree at most \(n\), constant term zero and
\[
                     \operatorname{Tr}(\operatorname{adj}(M_*)V)=0 .
\]
This follows from the same invertible linear system for the variations of the second row.
A variation in the kernel of the truncation map is divisible by \(U^{b+1}\) in all four entries, since the low coefficients of \(D\) follow from the other three by the determinant.
Write \(V=U^{b+1}W\), where \(W\) has degree at most \(b-1\).
The linear map
\[
             W\longmapsto
           W_{11}-U^b W_{12}-U^b W_{21}+(1+U^{2b})W_{22}
\]
maps onto all polynomials through degree \(3b-1\).
Indeed its scalar multipliers span \(1,U^b,U^{2b}\).
Its kernel has dimension \(4b-3b=b\).
Thus the derivative of the truncation has rank \(2n-b=3b\) at this point.
It has the same maximal rank over the field of the independent first-row entries.
The chain rule with the preceding invertible Jacobian proves that the polynomial map from (3) to the \(3b\) truncated coordinates has a nonzero \(3b\)-square Jacobian minor.

### Counting regular inputs

The coordinates of (3) have total degree at most \(3n=300\) in the parameters.
The fixed minor has total degree at most \(3b\cdot300=45000\).
The fraction of its zeros is at most \(45000/q\) by the [Schwartz–Zippel bound in Rote, Corollary Q2](../literature/pdf/Rot23--arxiv-v1.pdf#page=6).
For the elementary argument, use induction on the number of variables, bounding the probability that the leading coefficient in one variable vanishes by its degree divided by \(q\).
Otherwise that variable contributes at most its own degree divided by \(q\), and the sum of these degrees is at most the total degree.

On the inputs where the minor survives, fix the other \(2n-3b\) variables and fix the output.
There are at most \(301^{3b}\) solutions with this minor nonzero.
For comparison, [Bafna, Sudan, Velusamy and Xiang, arXiv v1, Definition 1.1 and Corollary 1.3, p. 2](../literature/pdf/BSVX21--arxiv-v1.pdf#page=2) give the sharper product of degrees bound for these roots over every field.
For the bound used here, take the resulting \(3b\) equations \(f_i(X)=0\) of degree at most \(300\), and perturb them to
\[
                           f_i(X)+v X_i^{301}=0 .
\]
Each of the indicated roots lifts over \(k[[v]]\) by choosing the next coefficients successively using the same invertible Jacobian at the initial root.
At order \(j\ge1\) the new coefficients enter only through that linear map, and all lower coefficients are already determined.
Over the fraction field \(k((v))\) the perturbed quotient algebra has dimension at most \(301^{3b}\), since each \(X_i^{301}\) can be replaced by terms of strictly smaller total degree.
Evaluation on any finite set of distinct lifts is surjective onto the product of those copies of the field, by multiplying affine linear factors separating one given lift from all the others.
Thus the number of initial roots is at most the claimed dimension.
Multiplying by the number of choices of the other variables and dividing by \(q^{2n}\) proves (4).

## The spectrum of the links

Let \(\mu\) be the distribution of \(a_t(c)\) with independent uniform \(t,c\in k\).
We prove that on the orthogonal complement of the constants in \(\ell^2(P)\), averaging by right multiplication with this law has norm less than \(1/8\).
The \(n\)-fold convolution of \(\mu\) is the measure in (4).

### Small irreducible representations

Every irreducible complex unitary representation of \(P\) of dimension less than \(q\) is a character.
We give details including the extra coordinates in characteristic two.
Write
\[
  x(u)=\begin{pmatrix}1&u\\0&1\end{pmatrix},\qquad
  y(v)=\begin{pmatrix}1&0\\v&1\end{pmatrix},\qquad
  h(w)=\begin{pmatrix}w&0\\0&w^{-1}\end{pmatrix}
       \quad(u,v\in UR,\ w\in 1+UR).
\]
Every element has a unique factorization \(y(v)h(w)x(u)\) by the unit top left entry.
Put \(\epsilon=1\) if the characteristic is odd and \(\epsilon=2\) otherwise.
Conjugation by \(h(1+cU)\) multiplies the upper parameter by \((1+cU)^2\) and the lower parameter by its inverse.

Restrict an irreducible unitary representation of dimension less than \(q\) to the commuting upper subgroup and simultaneously diagonalize.
If any occurring character is nontrivial on \(x(U^j k)\) for some \(j\ge1+\epsilon\), take the largest such \(j\) for this character.
Conjugation by \(h(1+cU)\) gives \(q\) distinct occurring characters.
Indeed, on parameters \(aU^{j-\epsilon}\) the changes in degree \(j\) are \(2ca\) in odd characteristic and \(c^2a\) in characteristic two, with higher terms invisible to the character.
For different \(c\)'s the differences run through \(k\) as \(a\) varies.
The character spaces are orthogonal, contradicting the dimension.
Use the inverse diagonal elements to give the identical argument for the lower subgroup.
Thus the representation kills \(x(U^{1+\epsilon}R)\) and \(y(U^{1+\epsilon}R)\).

Consequently every diagonal element acts by a scalar, since it commutes in the representation with both root groups and all diagonals.
Here any eigenspace of such a central unitary is invariant, so irreducibility suffices.
Using
\[
       x(u)y(v)=y\left(\frac{v}{1+uv}\right)h(1+uv)
                                      x\left(\frac{u}{1+uv}\right),
\]
the two changed root parameters agree with the originals through degree two.
Thus the represented commutator is the scalar of \(h(1+uv)\).
If the diagonal character is nontrivial on \(1+U^2 R\), take the largest \(j\ge2\) for which it is nontrivial on \(1+U^j R\).
Its restriction there is a nontrivial additive character on the degree \(j\) coefficient by triviality at the next level.
Using \(u=aU,\ v=c U^{j-1}\), translation of an upper weight space by each \(y(v)\) gives \(q\) distinct upper weights as \(c\) varies, since the scalar commutator sees \(ac\).
This is again impossible.
So the diagonal character kills \(1+U^2R\), the entire image is abelian, and simultaneous diagonalization gives dimension one.

For a character the only surviving possible parameters are therefore the coefficients \(u_1,v_1,w_1\) of \(U\) in the three entries \(u,v,w\), together with \(u_2,v_2\) of \(U^2\) in characteristic two.
Fix a nontrivial additive character \(\psi\) of \(k\).
All additive characters are \(c\mapsto\psi(\alpha c)\) for \(\alpha\in k\), since these \(q\) characters are distinct and mutually orthogonal among functions on \(k\).
For \(a_t(c)\) we have
\[
                   w=1-ctU,\qquad
                   u=cU/w,\qquad v=-ct^2U/w .
\]
In odd characteristic the character on \(a_t(c)\) is therefore \(\psi((A+Bt+Ct^2)c)\), with \(A,B,C\in k\).
If the character is nontrivial these three coefficients do not all vanish.
There are at most two values of \(t\) for which the average over \(c\) is nonzero.

In characteristic two the character takes the form
\[
               \psi\big((A+Bt+Ct^2)c+(D t+E t^3)c^2\big)
\]
because \(u_2=c^2t,\ v_2=c^2t^3\).
For some nonzero \(\gamma\in k\), \(\psi(y^2)=\psi(\gamma y)\) for all \(y\in k\), since squaring is additive and bijective.
Thus the average over \(c\) vanishes unless
\[
                    (A+Bt+Ct^2)^2+\gamma^2(Dt+Et^3)=0 .
\]
The exponents \(0,2,4,1,3\) are distinct.
For a nontrivial character the polynomial is nonzero and has at most four roots.
In either characteristic the norm of the average in any nontrivial character is at most \(4/q\).

### The other representations and connectedness

For any irreducible unitary representation \(\rho\) of dimension \(D\ge q\), put \(A_\rho=\sum_g\mu(g)\rho(g)\).
This operator is positive and selfadjoint since it averages the orthogonal projections given by averaging the individual subgroups \(a_t(k)\).
For unit vectors \(u,v\) in the representation space one has
\[
                    \sum_{g\in P}|\langle\rho(g)u,v\rangle|^2
                                           =|P|/D .
\]
Indeed the sum of the conjugates of the projection onto \(u\) commutes with the representation, hence is scalar by invariance of its eigenspaces, and has trace \(|P|\).
Use Cauchy–Schwarz on the good part of (4), whose total mass is at most one, and the total mass bound on the other part.
Then
\[
            \|A_\rho\|^{100}=\|A_\rho^{100}\|
                      \le \frac{45000}{q}+\frac{301^{75}}{\sqrt q}
                      < 2^{-300} .
\]
For the last inequality \(q>2^{2000}\), \(301^{75}<2^{675}\) and \(45000<2^{16}\).
Thus \(\|A_\rho\|<1/8\).
The same bound for all nontrivial irreducible subspaces of the regular representation follows by the character calculation and orthogonal decomposition into invariant summands.
In particular the \(a_t(c)\) generate \(P\), since otherwise a nonconstant function constant on the left cosets of their subgroup would be fixed by all the averages.

At a tip \(V_u\) the link in \(\mathcal X_h\) is the incidence graph of the points and lines at determinant \(h\) by [C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links).
The same is true at \(W_v\) by taking the index \(v-t\) on a line of color \(t\).
Each point lies on one line per color and each line has \(q\) points.
Every determinant level identifies with \(P\) by left translation.
The operator taking a point to a uniform incident line and then a uniform point on that line is precisely the average for \(\mu\).
It fixes only the constants, so the incidence graph is connected, since every line meets points.
The normalized adjacency matrix on the bipartite graph has off-diagonal blocks \(B_0,B_0^*\) and zero diagonal blocks, with \(B_0B_0^*\) this two-step operator.
Thus the positive singular values of \(B_0\) give the pairs of opposite eigenvalues of the normalized adjacency, and zero singular values give zeros.
In particular \(1,-1\) are simple and all other eigenvalues have absolute value less than \(1/\sqrt8\).
For the normalized Laplacian \(I-\operatorname{Adj}/q\), the negative adjacency eigenvalue \(-1\) after normalization contributes the top eigenvalue \(2\).
The spectral gap above the constants is therefore greater than \(1/2\).
At an apex the complete bipartite link gives normalized adjacency eigenvalues \(1,-1,0\) with the two extreme eigenvalues simple, and gap one for the Laplacian.

## Removing the marked triangles

Let \(\mathcal X_h^-\) be the subcomplex after the omissions from [C754 (4)](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection), restricted to the determinant level.
In the notation of C755 the point coordinates begin with
\[
           \pi(z)=((Z_1)_{12},-(Z_1)_{11},-(Z_1)_{21}),\qquad
                   z=I_2+\sum_{j=1}^b U^j Z_j .
\]
Let \(z_0\) be the first coordinate.
At each marked \(z\) omit the triangles with \(v-u=z_0\).
The graph of the edges is unchanged, and the omitted triangles have disjoint edge sets.
Indeed at any fixed point their pairs of tips form a matching.
On any given line of color \(t\) there is just one point with first coordinate \(t\), and a given hypotenuse of that line also fixes \(u\).
This checks the disjointness for all three edge types.
In every link we have therefore deleted at most a matching.

For completeness let \(f\) be a function on one link with values in a Hilbert space, and let \(f_0\) be its unweighted mean.
By the full graph spectrum, the sum of \(\|f(i)-f(j)\|^2\) over its unoriented link edges is at least
\[
                  q(1-1/\sqrt 8)\sum_i\|f(i)-f_0\|^2 .
\]
This follows by expanding in the finite scalar eigenbasis, with vector coefficients.
Removing a matching costs at most \(2\sum_i\|f(i)-f_0\|^2\).
The resulting graph is still connected and its normalized Laplacian still has gap at least \(1-1/\sqrt 8-2/q>1/2\).
Indeed the variance weighted by the new degrees is the minimum over constants \(c\) of \(\sum_i\deg(i)\|f(i)-c\|^2\), which is at most \(q\sum_i\|f(i)-f_0\|^2\).

### The Hilbert space estimate

We give the exact case of [C760 (10)–(19)](Yin_C_A0760_v1.md#linear-maps-for-two-tuples) with the new incidence matrix.
The local spectral criterion for property \((T)\) is attributed to Żuk and Ballmann–Świątkowski following Garland in [Bekka, de la Harpe and Valette, draft of 23 February 2007, Chapter 5, p. 229](../literature/pdf/BHV08--draft-2007.pdf#page=235).
See [Example 5.5.1 and Theorem 5.5.2, pp. 250–251](../literature/pdf/BHV08--draft-2007.pdf#page=256), and [Theorem 5.5.4, p. 254](../literature/pdf/BHV08--draft-2007.pdf#page=260), for the link walks and the threshold \(1/2\).
For scalar cohomology [Babson and Welker, arXiv v4, Section 4.1 and Corollary 4.1, pp. 6–7](../literature/pdf/BW23--arxiv-v4.pdf#page=6) treat simplicial posets, keeping track also of disconnected links.
Here the complexes have parallel edges.
We verify the operators directly, with the full graph weights even when the omissions change the number of incident triangles.

Take \(Y=\mathcal X_h\) or \(\mathcal X_h^-\), and put \(M_h=q^{3b}\).
There are \(M_h\) points and \(M_h\) lines, since both sides of their incidence graph have degree \(q\).
On one Hilbert space use unitaries \(U_{z,u},V_{z,v},W_{i,u}\) on the three edge types \(l,r,x\), with
\[
             U_{z,u} W_{i,u}=V_{z,v}
\]
on each triangle of \(Y\), where \(i=i(z,v-u)\).
In particular these can be obtained from any unitary representation of the fundamental group by taking based edge loops along a spanning tree.
Use ordinary Hilbert sums on edges and on triangles.
Use weights \(2q\) at each apex and \(2M_h\) at each tip for the squared norm on vertices.
These are exactly the numbers of incident edges, since each tip has one leg for each point and one hypotenuse for each line.

Label edge arrays as \((x,y,w)\) in the order \(l,r,x\) of the edge types.
Use \(D\) on edge arrays and \(L,J\) on vertex arrays with
\[
  \begin{split}
        D(x,y,w)&= x+U w-y ,\\
        L(f,g,k)&= (f-Ug,\ f-Vk,\ g-Wk),\\
        J(f,g,k)&= (f+Ug,\ -f-Vk,\ g+Wk).
  \end{split}                                                     \tag{5}
\]
Here \(f,g,k\) take the entries at \(O_z,V_u,W_v\), and \(x,y,w\) those at \(l_{z,u},r_{z,v},x_{i,u}\).
Each formula uses the edges or triangles at the indicated indices.
Then \(DL=0\) and
\[
         q^{-1} D^* D+LL^*=I+JJ^*+E,\qquad
                       \|E\|\le\delta=2/\sqrt8+3/q<1 .            \tag{6}
\]

To prove (6) first include every triangle with the quadratic form
\[
    \|x\|^2+\|y\|^2+\|w\|^2+
       2\operatorname{Re}\big(
          -\langle x,y\rangle+\langle U^*x,w\rangle
                       -\langle V^*y,W^*w\rangle\big).
\]
On each actual triangle this equals \(\|x+Uw-y\|^2\).
After division by \(q\) the sum of the diagonal terms gives \(I\) since each edge lies in \(q\) full triangles.
For the cross terms compare with \(JJ^*-LL^*\).
The difference of the two sign choices in (5) cancels the blocks within each edge type.
It gives exactly the block between \(x,y\) at each apex, with entries \(-1/q\) from twice the reciprocal weight with negative sign.
At each \(V_u\) the compared blocks between \(U^*x\) and \(w\) are the normalized incidence matrix and the constant matrix with entries \(1/M_h\), respectively.
At \(W_v\) the blocks between \(V^*y\) and \(W^*w\) have exactly the same description with opposite sign, using \(u=v-t\) on a line of color \(t\).
The difference for either tip type has norm at most \(1/\sqrt8\) by the singular value estimate, also with Hilbert entries by the finite singular value decomposition.
Each pair of adjoint blocks has the same norm bound as one block.
Finally each removed quadratic form costs at most \(3(\|x\|^2+\|y\|^2+\|w\|^2)\).
The removed edge sets are disjoint, giving the last \(3/q\) in (6).

In particular \(\ker D=\operatorname{ran}L\).
Indeed the left side of (6) is selfadjoint and bounded below by \(1-\delta>0\), hence has closed range with zero orthogonal complement.
For any element of \(\ker D\) write it as the image of \(v\) by this operator.
The summand \(q^{-1}D^* Dv\) is orthogonal to \(\ker D\), and \(LL^*v\) belongs to that kernel by \(DL=0\).
The first summand is therefore zero.
If the labels obey the triangle identities also on the omissions, define \(D_{\mathrm{om}}\) by the first line of (5) on those positions.
Projection off \(\ker D\) in (6) gives
\[
             \|D_{\mathrm{om}} a\|^2
               \le \frac{3}{q(1-\delta)}\|Da\|^2                   \tag{7}
\]
for every edge array \(a\).
Indeed \(D_{\mathrm{om}}\) kills \(\operatorname{ran}L\), has squared norm at most three by disjointness, and \(L^*\) vanishes on the orthogonal complement of \(\operatorname{ran}L\).

### Property (T) and finite covers

We now apply (6) to the labels from a unitary representation of \(\pi_1(Y)\).
On the vertex space let \(M=I-L^* L/2\).
The two-term squared norm bound on each edge gives \(\|L\|\le\sqrt 2\).
Writing \(a=Lf\) for the image of an entire vertex array \(f\), we have
\[
  \begin{split}
         \|LM f\|^2
          &=\|a-LL^*a/2\|^2\\
          &\le \|a\|^2-\|L^*a\|^2/2
           \le (1+\delta)\|a\|^2/2.
  \end{split}
\]
The last step uses \(Da=0\) in (6).
As \(\|Mf-f\|\le\|Lf\|/\sqrt2\), summation with \(\theta=\sqrt{(1+\delta)/2}<1\) shows that \(M^jf\) converges to an element of \(\ker L\) at distance at most
\(\|Lf\|/(\sqrt2(1-\theta))\) from \(f\).
Take \(f\) to have the same unit vector at every vertex.
If that vector moves by less than \(2(1-\theta)\) on each based edge generator, then \(\|Lf\|<\sqrt2(1-\theta)\|f\|\), since the total vertex weight is twice the number of edges.
The limiting array is nonzero.
The spanning tree forces its components to be identical and the remaining edges fix this common vector.
This proves property \((T)\) by the finite testing condition of [C533](Yin_C_A0533_v1.md#statement).

Every finite connected cover of \(Y\) has zero first cohomology over \(\mathbb R\).
Indeed its links and vertex degrees are the same locally, so the scalar proof of (6) with all unitaries equal to the identity applies using the lifted edges, each counted separately.
When some triangles were omitted one can fill their **link graphs** in the calculation by the missing pairs of incident edge germs at each vertex.
The missing corners need not close up to triangles in the cover.
For precision, in the scalar calculation the diagonal change costs at most \(1/q\), since each lifted edge has lost at most one incident triangle.
At each vertex the cross terms of the removed link matching cost at most the sum of the squared norms of the incident edges divided by \(q\), by the two-term bound.
Summing at all vertices costs at most \(2/q\) because each edge has two endpoints.
This gives the same \(3/q\).
Thus the closed scalar edge arrays are vertex differences, proving the cohomology assertion.
In particular a real-valued homomorphism on the fundamental group of the cover is zero.
Its values on based edge generators form a closed array vanishing on a spanning tree, and any such vertex difference is zero.
By [Hatcher, Theorem 1.38](../literature/pdf/Hat02--author-electronic.pdf#page=76) the connected covers for finite index subgroups exist, as these finite triangle complexes are locally contractible.
The fiber cardinality equals the subgroup index by path lifting, since the base group acts transitively on the fiber with stabilizer the subgroup of closed lifts.
The fundamental groups of these finite covers are finitely generated by the non-tree edges.
Their abelianizations are therefore finite.

## Free factors and the matrix labeling

All the \(\mathcal X_h\) are connected, since every point joins all the tips by its legs.
The same is true after the omissions.
The pieces of different determinant share exactly the \(2q\) tips.
In either case their union has fundamental group the free product of the individual fundamental groups and a free group of rank
\[
                             (q^b-1)(2q-1).
\]
To see this, first keep the pieces disjoint and connect the copies of each tip by a tree of new edges.
Contracting all these pairwise disjoint trees returns the original complex and preserves the fundamental group.
This also follows by extending their union to a spanning tree and using the based edge presentation.
Alternatively choose a spanning tree in each piece and connect these trees only by the tree of the common base tip.
Each unused connecting edge then gives a generator in no relation, and the remaining relations each belong to a single piece.
This gives the displayed rank and the based injections of all the factors.
Here the presentation by a maximal tree and the face words uses [Hatcher, Proposition 1A.2](../literature/pdf/Hat02--author-electronic.pdf#page=93) and [Proposition 1.26(a)](../literature/pdf/Hat02--author-electronic.pdf#page=59).

In the rest of this section take the full complex and base it at \(V_u\) for one fixed \(u\in k\).
On edge paths multiply the labels of [C754 (5)](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection), in path order, with inverse labels on reversed edges.
On loops this is the homomorphism \(\beta\).
The three labels are
\[
  \begin{split}
         L_{z,u}&=I_4+T N_u\otimes A_u(\pi(z)),\\
         R_{z,v}&=I_4+T B_v(\pi(z))\otimes N_v,\\
         X_{i,u}&=L_{z,u}^{-1}R_{z,v}\quad (z\in i,\quad v=u+t),
  \end{split}                                                     \tag{8}
\]
where the linear maps satisfy \(A_u(1,t,t^2)=N_{u+t}\), \(B_v(1,t,t^2)=N_{v-t}\).
By [C753 (5)–(6)](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) these are matrices over \(k[T]\) satisfying every triangle relation.
For each integer \(j\ge1\) reduction modulo \(T^j\) gives a finite \(p\)-group image, since the successive kernels of reduction by one degree have additive matrix quotients over \(k\).
The intersection of the kernels in \(B\) is trivial by polynomial degrees.
We always use the full untruncated labels when defining \(F\) or taking the leading coefficient of an element of \(B\).

### Classes undetected by finite quotients of the label group

Set \(V=F_{\mathrm{ab}}\otimes_{\mathbb Z}\mathbb Q\) with the action of \(B\) by conjugation through arbitrary lifts.
For \(L\) as in (1), write \(V_{\beta(L)}\) for the quotient of \(V\) by all differences \(bv-v\) with \(b\in\beta(L)\).
It will suffice to use normal \(L\), since the normal core of any such \(L\) still contains \(F\) and its quotient of \(V\) maps onto \(V_{\beta(L)}\).
For normal \(L\) this quotient is equivalently the base change
\[
                \mathbb Q[B/\beta(L)]\otimes_{\mathbb Q B} V.        \tag{9}
\]
Indeed \(1\otimes v\) identifies each of the indicated differences with zero, and \(\bar b\otimes v\mapsto [bv]\) gives the inverse on taking the quotient.

Fix a determinant \(h\) and take
\[
       z_*=\operatorname{diag}(1,h),\qquad
       A=\{a\in P:\pi(a)=0\},\qquad
       Z_{h,0}=\{z:\det z=h,\ \pi(z)=0\}=A z_* .
\]
The first coefficient of a product is the sum of the first coefficients, so \(A\) is a subgroup of \(P\).
Left multiplication by \(a\in A\) preserves the colors, the determinant and the three projected coordinates.
It therefore gives an automorphism \(\varphi_a\) of the full complex, fixing the tips and preserving each label in (8).
In particular on \(Q\) it satisfies \(\beta\varphi_a=\beta\).

For every \(L\) under consideration the map
\[
     L\cap Q_h\ \longrightarrow\ V_{\beta(L)},\qquad
           x\ \longmapsto\ [\varphi_a(x)x^{-1}]                    \tag{10}
\]
is an additive homomorphism.
Indeed the group element in brackets belongs to \(F\), and the product rule for \(xy\) introduces only conjugation by \(x\) on the contribution from \(y\).
That conjugation disappears in the quotient.
By the finite abelianization result the image in this rational vector space is zero.
In particular \(\varphi_a(f)\) and \(f\) have equal classes in (9) for every \(f\in F_h\).

Choose two further distinct rows \(u',u''\), both different from \(u\), and choose distinct \(z,z'\in Z_{h,0}\).
For example take \(z=z_*\) and \(z'=(I_2+U^b E_{12})z_*\).
Take the loop
\[
          f=l_{z,u}^{-1}l_{z,u''}l_{z',u''}^{-1}l_{z',u}.          \tag{11}
\]
All four labels are the identity.
Each path \(l_{y,u}^{-1}l_{y,u''}\) with \(y\in Z_{h,0}\) has the same endpoints and label one.
Append its fixed return path via \(z_*\) to form a loop \(f_y\in F_h\).
Then \(f=f_z f_{z'}^{-1}\) and \(\varphi_a(f)=f_{az} f_{az'}^{-1}\).
As \(a\) ranges over \(A\), the two point lists run once through the same fiber.
Thus the sum of the classes of \(\varphi_a(f)\) in \(V\) is zero.
By (10) the class of \(f\) in (9) is zero.
For normal \(L\) every conjugate of \(f\) gives zero there as well, by the remaining \(B\)-action.

### Independence in the free kernel

There are infinitely many such conjugates with independent classes in \(V\).
Choose \(y\) of determinant \(h\) with \(\pi(y)=(0,1,0)\), for instance \(y=\operatorname{diag}(1-U,h/(1-U))\).
Take the loop
\[
              \gamma=l_{y,u}^{-1}l_{y,u'}l_{z_*,u'}^{-1}l_{z_*,u}.
\]
It has label \(\Delta=L_{y,u}^{-1}L_{y,u'}\).
The matrices \(A_v(\pi(y))=\left(\begin{smallmatrix}-1&0\\-2v&1\end{smallmatrix}\right)\) are invertible for all \(v\), also in characteristic two.
For \(j\ge1\) the coefficient of degree \(2j\) in \(\Delta^j\) is
\[
                 (-1)^j(N_u N_{u'})^j\otimes
                             (A_u(\pi(y))A_{u'}(\pi(y)))^j .
\]
Its first tensor factor is a nonzero multiple of \(\binom{1}{u}(-u',1)\), by \(u\ne u'\).
Hence \(\Delta^j\) has degree \(2j\) and the leading coefficient kills \(\binom{1}{v}\otimes\binom{1}{w}\) exactly when \(v=u'\).
For \(j=0\) the leading coefficient is the identity.

Use the embedding into \(K\rtimes B_0\) from [C754](Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling), with all faces retained and with \(B_0\) the group of all raw edge labels containing \(B\).
Its restriction to \(F\) takes values in \(K\).
In \(K_{\mathrm{ab}}\) the image of
\[
                             g_j=\gamma^j f\gamma^{-j}
                                   \qquad(j\ge0)                   \tag{12}
\]
is the signed sum of the four letters in (11), with first index \(\Delta^j\) on every letter.
Indeed the contributions of the two opposite paths cancel in the abelianization since the middle word has trivial matrix label.
The four intervening labels are themselves trivial.
By [the free basis calculation of C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group), none of these \(l\)-letters can be assigned to a triangle.
Such an assignment could only come from the row and column forest at that first index and point, and the rows \(u,u''\) have no edges in the forest by the leading coefficient calculation.
The letters are consequently members of the free basis of \(K\).
Their supports are disjoint for different \(j\), since the degrees differ, and each signed sum has four distinct entries.
Thus the \(g_j\) already give independent classes in \(K_{\mathrm{ab}}\otimes\mathbb Q\), proving independence in \(V\).

This shows that the joint kernel of all the maps in (9) is infinite dimensional, even on the image of one \(F_h\).
It also gives nonzero independent vectors in \(K_{\mathrm{ab}}\otimes\mathbb Q\) killed under every finite quotient base change for \(B_0\).
Indeed the map of abelianizations is \(B\)-equivariant by the semidirect product formula, and any finite quotient of \(B_0\) restricts to a finite image of \(B\).
More explicitly, \(K_{\mathrm{ab}}\otimes\mathbb Q\) is the cokernel of the map of free left \(\mathbb Q B_0\)-modules
\[
             [z,v,w]\longmapsto
            e^l_{z,v}+L_{z,v} e^x_{i(z,w-v),v}-e^r_{z,w}.
\]
This follows by abelianizing the full list of relations [C754 (6)](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group).
Imposing the additional identifications of the first indices modulo any normal finite index subgroup of \(B_0\) gives the cokernel of the projected map.
The four-letter sums above lie outside the image before projection and inside the image after every such projection.
In particular this applies to every precision \(T^r\) on the labels, while the coefficients for (9) remain rational.

### All rational augmentation truncations on the inverse images

For any group \(D\) there is a natural isomorphism
\[
           D_{\mathrm{ab}}\otimes\mathbb Q
                  \longrightarrow I_D/I_D^2,\qquad
                     [x]\longmapsto x-1\bmod I_D^2 .
\]
Indeed \(xy-1=(x-1)+(y-1)+(x-1)(y-1)\) gives the forward map.
Sending \(x-1\) for \(x\ne1\) to \([x]\) on this vector space basis of \(I_D\) kills all the products and gives the inverse.
In particular the classes of (12) are independent in degree one for \(F\).
More generally for every \(s\ge1\) the products
\[
           (g_{j_1}-1)\cdots(g_{j_s}-1)
                     \qquad(j_1,\ldots,j_s\ge0)
\]
are linearly independent modulo \(I_F^{s+1}\).
To see this, map the free group \(K\) to units in the algebra of noncommutative polynomials on \(X_j\), truncated above degree \(s\).
For each \(j\) send one basis letter of positive sign from (12) to \(1+X_j\), and send every other basis letter to one.
The inverses are finite geometric sums in the truncation.
Composing with \(F\to K\), the linear term for \(g_j\) is exactly \(X_j\) by the abelianization calculation.
All terms from \(I_F^{s+1}\) vanish, and the indicated products map to distinct monomials of degree \(s\).
On the other hand, \(D=L\cap Q_h\) has finite abelianization.
Thus \(I_D=I_D^2=I_D^s\) for every \(s\ge1\).
Since \(g_j\in D\), inclusion in \(\mathbb Q L\) gives the second vanishing of (1) and proves (2) for every \(g_j\).
The same inclusion annihilates all the displayed products after taking any rational augmentation truncation on \(L\).

For a homomorphism of \(Q\) to a group with finite quotient factoring through \(B\) and kernel in \(1+\mathfrak n\), let \(L\) be the kernel of the composite to that finite group.
If \(\mathfrak n\) is a nilpotent ideal in an algebra over a characteristic-zero field, the restriction to \(L\) extends linearly on \(\mathbb Q L\) and maps \(I_L^s\) into \(\mathfrak n^s\).
Taking \(s\) large shows that every \(g_j\) maps to the identity.
An action of the labels on such a unipotent group through a finite quotient gives this situation by taking the semidirect product with that quotient.
The computation also gives zero at every degree in the rational augmentation completion of each \(L\).
The assertion on coinvariants in (9) is separate, because the map from the coinvariants into \(L_{\mathrm{ab}}\otimes\mathbb Q\) need not be injective for a general extension.

## One determinant level with the compression

Take \(G_h=\pi_1(\mathcal X_h^-)\), and let \(C_h\) be the group on the same based edges with a central generator \(\zeta\).
Impose the original relations on retained triangles and
\[
                    g_l g_x g_r^{-1}=\zeta^{-1}
\]
on the omissions, in the notation of [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces).
For a nonempty list of omissions this is a quotient of \(G_h\) since any such triangle determines \(\zeta\).
Setting \(\zeta=1\) gives \(Q_h\).
Hence \(Q_h,G_h,C_h\) and \(C_h/\langle\zeta^l\rangle\) for every \(l\ge1\) all have property \((T)\) in this case, since representations of a quotient pull back with the same invariant vectors.

There is an embedding of \(C_h\) into the central extension \(H\) of C756 sending \(\zeta\) to the central generator there.
Indeed use the map on the based edges of the punctured complex induced by its inclusion, followed by the quotient to \(H\).
A different spanning tree changes a based triangle word by conjugation by the change of path to the apex, so the relations hold by centrality.
The resulting map induces the based inclusion of \(Q_h\) into \(Q\).
Its kernel is therefore contained in \(\langle\zeta\rangle\), on which it is injective by infinitude of the central generator in C756.
The same reasoning embeds \(C_h/\langle\zeta^l\rangle\) into \(H_l\) since the central order there is exactly \(l\).

Write \(\mathcal D\) for the grid in C755 and put
\[
        \mathcal D_h=\{z\in\mathcal D:\det z=h\},\quad
        m_h=M_h,\qquad n_h=q|\mathcal D_h|.
\]
The sums of the \(m_h\) and of the \(n_h\) are \(m\) and \(n\), respectively.
Hence at least one determinant level satisfies
\[
                n_h/m_h \ge n/m\ge32
\]
for the parameters \(n,m\) in C755.
Use any such level.
All the sums over a line in [C754](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) use points of just one determinant.
Restrict the original grid polynomials \(f_a\) to this level and use only \(a\in\mathcal D_h\) as indices.
Their products still sum to zero over each line by the same degree bound \(2d(s-1)<q-1\), where \(s\) is the original grid side length.
Their values on \(\mathcal D_h\) still give the identity matrix by interpolation.
In the product of the two rectangular arrays the entry at \((a,u),(a',v)\) is
\[
         \sum_{\det y=h} f_a(y) f_{a'}(y)
                             g_{l_{y,u}}^{-1}g_{r_{y,v}} .
\]
Subtract \(g_{x_{i,u}}\) inside the weighted sum on each line \(i\) of color \(v-u\).
By the triangle relations only the marked incidences survive, forcing \(a=a'\) and \(v=u+a_0\).
Thus the same column permutation and right multiplication as in C754 give a factorization over \(kG_h\) of
\[
                \operatorname{diag}(1-h_{a,u})
                     \quad\text{through \(m_h\) columns},\qquad
             h_{a,u}=g_{l_{a,u}}^{-1}g_{r_{a,u+a_0}}
                                   g_{x_{i(a,a_0),u}}^{-1}.
\]
Each of these elements maps to \(\zeta\) in \(C_h\) by the marked relation, so all have infinite order.
In particular over \(kC_h\) this gives a factorization of \((1-\zeta)I_{n_h}\) of the same width.

The following consequences use the earlier constructions with these restricted parameters.

* Both \(Q_h\) and \(G_h\) are torsion-free, diffuse and word-hyperbolic.
  Diffuseness and torsion-freeness follow by inclusion in the respective groups of C756 and C755.
  For hyperbolicity apply the [link and metric argument of C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) to each finite subcomplex, whose links are subgraphs of the original links.
  The same finite shapes and angular bounds give a proper \(\mathrm{CAT}(-1)\) universal cover and proper cocompact deck action.
  The inclusion in \(H\) gives torsion-freeness and diffuseness of \(C_h\).
  All three groups have stably finite group rings over any stably finite coefficient ring, also on arbitrary finite mixed products, by inclusion and the coefficient iteration of C755 and C756.
* For \(G_h\) and \(C_h\) the [integral construction of C753 (10)](Yin_C_A0753_v1.md#the-integral-logarithm) gives an injective integral matrix of size \(a(m_h+n_h)\) with logarithm \(-a(n_h-m_h)\log p\), where \(q=p^a\).
  The proof uses only the displayed factorization and infinite orders.
  In particular both groups fail \(D\).
* For every \(l\ge1\), the direct finiteness and central idempotent conclusions on all powers of \(C_h/\langle\zeta^l\rangle\) over commutative unital coefficients follow by inclusion into the corresponding powers of \(H_l\), with the same cyclic central subgroups.
  For a field of characteristic \(p\) stable finiteness on these powers holds when \(l\) is a power of \(p\), also by inclusion.
  Otherwise it fails by [the central idempotent calculation of C756](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) applied to \((1-\zeta)I_{n_h}\) above, since \(n_h>m_h\) and the central order is exactly \(l\).

The claims on property \((T)\) are local to the individual pieces and their indicated quotients.
The original full and punctured groups both have a nontrivial free quotient by the free product decomposition.

## Finite groups which see the same classes

Keep \(z=z_*\), \(z'=(I_2+U^b E_{12})z_*\) in (11).
The rational conclusions above concern maps obtained from the matrix labels and rational invariants.
The family (12) can itself be detected by other finite \(p\)-group maps.
In fact the coinvariant test for the very same finite label group quotients separates its span when the coefficient field has characteristic \(p\).

### A finite quotient with a central image of the family

Use \(w_t=\binom{1}{t}\) and write
\[
           S_u=\begin{pmatrix}1&0\\u&1\end{pmatrix},\qquad
           J_v=\begin{pmatrix}1&0\\v&-1\end{pmatrix}.
\]
Thus \(S_u w_t=w_{u+t}\), \(J_v w_t=w_{v-t}\) and \(S_u N_t S_u^{-1}=N_{u+t}\).
For any point \(y\in Z\) set
\[
                  Y(y)=\operatorname{diag}(1,\det y)^{-1}y\in P.
\]
We have \(Y(ya_t(c))=Y(y)a_t(c)\).
Take alternate matrix labels in \(P\) given by
\[
            L'_{y,u}=S_uY(y)^{-1}S_u^{-1},
                     \qquad R'_{y,v}=a_v(-y_0).
\]
Along a line of color \(t=v-u\), replacing \(y\) by \(ya_t(c)\) multiplies both labels on the left by \(a_v(-c)\).
Hence \(X'_{i,u}=(L'_{y,u})^{-1} R'_{y,v}\) is well defined.
Their products on based loops define a homomorphism of \(Q\) to \(P\), a finite \(p\)-group by its order.
For the two points in (11) one has \(Y(z)=I_2\) and \(Y(z')=I_2+U^b E_{12}\), since conjugation by an element of \(Z\) fixes this last matrix.
Thus (11) maps to
\[
                    I_2+U^b(N_{u''}-N_u).
\]
The difference is nonzero already on the diagonal, and \(U^b M_2(k)\) has square zero and annihilates \(U M_2(R)\).
The displayed image is central in \(P\) and has order \(p\), so every \(g_j\) has this same nonidentity image.
No finite quotient through \(\beta\) alone can detect even one of them.

### A cocycle separating the conjugates

For a stronger conclusion let \(M=k[T]^4\) with the usual left action of \(B\) from (8), using the tensor coordinates of \(k^2\otimes k^2\).
Use \(e_2=\binom{0}{1}\), and define vectors
\[
 \begin{split}
      d(y)&=[U^b](Y(y)^{-1}e_2),\\
      \alpha_{y,u}&=w_u\otimes S_u d(y),\\
      \eta_{y,v}&=J_v d(y)\otimes w_v .
 \end{split}
\]
These are constant in \(T\).
For \(t=v-u\) one has
\[
      d(ya_t(c))-d(y)
          = -c w_t\,(-t,1)\,[U^{b-1}](Y(y)^{-1}e_2).
\]
Consequently \(\alpha_{y,u}\) and \(\eta_{y,v}\) gain the very same multiple of \(w_u\otimes w_v\) along the line.
Also \(N_u\otimes N_v\) kills each of the two vectors, since \(N_u w_u=N_v w_v=0\).
The formula \(L_{ya_t(c),u}=(I_4+cT N_u\otimes N_v)L_{y,u}\) now shows that
\[
                  \xi_{i,u}=L_{y,u}^{-1}(\eta_{y,v}-\alpha_{y,u})
                        \qquad(y\in i,\quad v=u+t)
\]
is independent of the chosen point on \(i\).

Thus the edge labels
\[
         (\alpha_{y,u},L_{y,u}),\qquad
         (\eta_{y,v},R_{y,v}),\qquad
         (\xi_{i,u},X_{i,u})
\]
satisfy all triangle identities in the semidirect product with the group of raw matrix labels.
Indeed \(\alpha_{y,u}+L_{y,u}\xi_{i,u}=\eta_{y,v}\), and the matrix identity holds by (8).
Restricting to based loops gives a homomorphism \(Q\to M\rtimes B\) with first component \(D\) satisfying
\[
                   D(xy)=D(x)+\beta(x)D(y).
\]
In particular \(D\) restricts to a \(B\)-equivariant homomorphism on \(F\), and conjugation by \(\gamma^j\) there acts by \(\Delta^j\) on the vectors.
In (11) the four matrix labels are the identity, \(d(z)=0\) and \(d(z')=-\binom{1}{0}\).
Hence
\[
            D(f)=w_{u''}\otimes w_{u''}-w_u\otimes w_u,\qquad
                       D(g_j)=\Delta^j D(f).                      \tag{13}
\]
For \(j\ge1\) the leading matrix of \(\Delta^j\) calculated above takes \(D(f)\) to a nonzero vector.
Indeed contraction in the first factor with \((-u',1)\) gives
\[
                        (u''-u')w_{u''}-(u-u')w_u\ne0
\]
by independence of the two columns, and the second matrix factor is invertible.
Therefore \(D(g_j)\) has degree exactly \(2j\), also for \(j=0\).

For every \(r\ge1\) let \(B_r\) be the image of \(B\) modulo \(T^r\) and \(L_r=\ker(Q\to B_r)\).
Reduce the entire homomorphism modulo \(T^r\), obtaining an image in the finite \(p\)-group
\[
                  (M/T^r M)\rtimes B_r .
\]
For every \(J\ge0\), taking \(r\ge 2J+1\) makes the images of \(g_0,\ldots,g_J\) linearly independent over \(k\) in the additive subgroup, by their distinct degrees.
The restriction to \(L_r\) is additive, and that to \(F\) descends to the \(\beta(L_r)\)-coinvariants.
After extending the induced maps \(k\)-linearly we obtain independence of these classes in both
\[
           (F_{\mathrm{ab}}\otimes_{\mathbb Z} k)_{\beta(L_r)}
              \quad\text{and}\quad
                       (L_r)_{\mathrm{ab}}\otimes_{\mathbb Z} k .    \tag{14}
\]
In particular each fixed finite list survives over \(k\) at every sufficiently high label precision.
In \((F_{\mathrm{ab}})_{\beta(L_r)}\) and \((L_r)_{\mathrm{ab}}\) the corresponding classes are torsion by (1), since passage to coinvariants commutes with extension of scalars.
Their orders in both integral groups are divisible by \(p\) by (14).
This gives a distinction at the same finite label levels with different coefficients.
The group map to \(B_r\) alone kills the whole list, whereas the cocycle augments this map by the additive coordinates.
These arguments do not establish separation for arbitrary elements of \(Q\) or an unbounded sequence of orders for an individual torsion class.

At every fixed degree \(s\) one also gets a family visible after augmentation truncation in characteristic \(p\).
For \(r\ge2J+1\) let \(I\) be the augmentation ideal of \(k L_r\).
The ordered products
\[
                 \prod_{i=0}^J(g_i-1)^{a_i},
                  \qquad 0\le a_i<p,\qquad \sum_i a_i=s,
\]
with indices taken in increasing order, are independent in \(I^s/I^{s+1}\).
Indeed choose an \(\mathbb F_p\)-linear map from \(M/T^r M\) sending the independent images to the standard basis of the additive group \(E=\mathbb F_p^{J+1}\).
The induced homomorphism on \(L_r\) gives a map of group algebras taking each \(g_i\) to the \(i\)-th group generator \(x_i\).
In \(k E\) the elements \(X_i=x_i-1\) give the truncated polynomial algebra
\[
                     k[X_0,\ldots,X_J]/(X_0^p,\ldots,X_J^p),
\]
since the displayed relations hold, the variables generate and both dimensions equal \(p^{J+1}\).
Thus the products map to distinct monomials of degree \(s\) independent modulo higher degrees.
This test uses the indicated exponent bounds and order of multiplication.

## Current assessment

[Selected decision](#decision-reviewed-determinant-levels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:34 |
| status | open |
| reason | Check the nonzero minor in all characteristics, the exact constants in the spectral argument, the component and the full group separately, and the difference between rational and finite characteristic at the same finite levels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conclusions](#conclusions) | All five parts in arbitrary characteristic, including the distinction between full and component groups. |
| statement | [Rational products](#all-rational-augmentation-truncations-on-the-inverse-images) | All ordered products of the independent classes and the unipotent target restriction. |
| statement | [Positive characteristic](#a-cocycle-separating-the-conjugates) | Every indicated finite sublist at every sufficiently high precision and the bounded powers in the graded algebra. |
| argument | [Generic rank](#a-nonzero-jacobian-minor) | Rational inverse before truncation and the differential at the specified matrix. |
| argument | [Regular inputs](#counting-regular-inputs) | Zero bound and lifting the nonsingular fibers. |
| argument | [Characters](#small-irreducible-representations) | Weights of the upper and lower root groups, including the extra terms at two. |
| argument | [Spectra](#the-other-representations-and-connectedness) | Nonlinear constituents, convolution and the link spectra. |
| argument | [Omissions](#removing-the-marked-triangles) | Matching on each link and weighted variance. |
| argument | [Edge estimate](#the-hilbert-space-estimate) | Identity (6), lower bound and comparison on the removed triangles. |
| argument | [Property and covers](#property-t-and-finite-covers) | The invariant-vector test and zero first real cohomology. |
| argument | [Factors](#free-factors-and-the-matrix-labeling) | Bases and based factors, ranks and matrix labels. |
| argument | [Vanishing](#classes-undetected-by-finite-quotients-of-the-label-group) | Automorphisms of a common fiber and all finite index subgroups containing the free kernel. |
| argument | [Nonvanishing](#independence-in-the-free-kernel) | Leading coefficient and distinct free basis letters before finite base change. |
| argument | [Compression](#one-determinant-level-with-the-compression) | Restricted grid, group properties and integral and modular consequences. |
| argument | [First finite map](#a-finite-quotient-with-a-central-image-of-the-family) | Alternate labels and the common nonidentity central image. |
| argument | [Second finite map](#a-cocycle-separating-the-conjugates) | The additive coordinates, degrees and induced tests at each precision. |
| dependency | [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Labels and their common increments. |
| dependency | [C753 logarithm](Yin_C_A0753_v1.md#the-integral-logarithm) | Schur determinant computation on the selected component. |
| dependency | [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | The forest, free basis and section. |
| dependency | [C754 arrays](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Interpolation on the retained lines. |
| dependency | [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | The truncated system and parameters. |
| dependency | [C755 geometry](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Metric conclusions and diffuse ambient groups. |
| dependency | [C756](Yin_C_A0756_v1.md#statement) | Infinite order, free kernel and passage to the central group. |
| dependency | [C756 matrix](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | The finite cyclic quotient and its direct and stable behavior. |
| dependency | [Hat02 covering](../literature/pdf/Hat02--author-electronic.pdf#page=76) | Theorem 1.38. |
| dependency | [Hat02 edges](../literature/pdf/Hat02--author-electronic.pdf#page=93) | Proposition 1A.2. |
| dependency | [Hat02 faces](../literature/pdf/Hat02--author-electronic.pdf#page=59) | Proposition 1.26(a). |
| support | [C760](Yin_C_A0760_v1.md#linear-maps-for-two-tuples) | Precedent for the Hilbert space estimate. |
| support | [C533](Yin_C_A0533_v1.md#statement) | Finite test for property (T). |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=235) | Prior link criterion, with a direct calculation here for the parallel edges and missing corners. |
| support | [BW23](../literature/pdf/BW23--arxiv-v4.pdf#page=6) | Scalar cohomology comparison for simplicial posets. |
| support | [Rot23](../literature/pdf/Rot23--arxiv-v1.pdf#page=6) | Polynomial zero bound, also proved here. |
| support | [BSVX21](../literature/pdf/BSVX21--arxiv-v1.pdf#page=2) | Sharper degree product comparison for the regular solutions. |

### Decision reviewed-determinant-levels

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:48 |
| status | proved |
| reason | The independent review verifies all five conclusions and the two graded tests. The rational vanishing applies to every specified finite index subgroup, the separated sublists use the coefficient field of the labels, and one selected level suffices for the determinant and ring examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conclusions](#conclusions) | All five parts in arbitrary characteristic, including the distinction between full and component groups. |
| statement | [Rational products](#all-rational-augmentation-truncations-on-the-inverse-images) | All ordered products of the independent classes and the unipotent target restriction. |
| statement | [Positive characteristic](#a-cocycle-separating-the-conjugates) | Every indicated finite sublist at every sufficiently high precision and the bounded powers in the graded algebra. |
| argument | [Generic rank](#a-nonzero-jacobian-minor) | Rational inverse before truncation and the differential at the specified matrix. |
| argument | [Regular inputs](#counting-regular-inputs) | Zero bound and lifting the nonsingular fibers. |
| argument | [Characters](#small-irreducible-representations) | Weights of the upper and lower root groups, including the extra terms at two. |
| argument | [Spectra](#the-other-representations-and-connectedness) | Nonlinear constituents, convolution and the link spectra. |
| argument | [Omissions](#removing-the-marked-triangles) | Matching on each link and weighted variance. |
| argument | [Edge estimate](#the-hilbert-space-estimate) | Identity (6), lower bound and comparison on the removed triangles. |
| argument | [Property and covers](#property-t-and-finite-covers) | The invariant-vector test and zero first real cohomology. |
| argument | [Factors](#free-factors-and-the-matrix-labeling) | Bases and based factors, ranks and matrix labels. |
| argument | [Vanishing](#classes-undetected-by-finite-quotients-of-the-label-group) | Automorphisms of a common fiber and all finite index subgroups containing the free kernel. |
| argument | [Nonvanishing](#independence-in-the-free-kernel) | Leading coefficient and distinct free basis letters before finite base change. |
| argument | [Compression](#one-determinant-level-with-the-compression) | Restricted grid, group properties and integral and modular consequences. |
| argument | [First finite map](#a-finite-quotient-with-a-central-image-of-the-family) | Alternate labels and the common nonidentity central image. |
| argument | [Second finite map](#a-cocycle-separating-the-conjugates) | The additive coordinates, degrees and induced tests at each precision. |
| dependency | [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Labels and their common increments. |
| dependency | [C753 logarithm](Yin_C_A0753_v1.md#the-integral-logarithm) | Schur determinant computation on the selected component. |
| dependency | [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | The forest, free basis and section. |
| dependency | [C754 arrays](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Interpolation on the retained lines. |
| dependency | [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | The truncated system and parameters. |
| dependency | [C755 geometry](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Metric conclusions and diffuse ambient groups. |
| dependency | [C756](Yin_C_A0756_v1.md#statement) | Infinite order, free kernel and passage to the central group. |
| dependency | [C756 matrix](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | The finite cyclic quotient and its direct and stable behavior. |
| dependency | [Hat02 covering](../literature/pdf/Hat02--author-electronic.pdf#page=76) | Theorem 1.38. |
| dependency | [Hat02 edges](../literature/pdf/Hat02--author-electronic.pdf#page=93) | Proposition 1A.2. |
| dependency | [Hat02 faces](../literature/pdf/Hat02--author-electronic.pdf#page=59) | Proposition 1.26(a). |
| support | [C760](Yin_C_A0760_v1.md#linear-maps-for-two-tuples) | Precedent for the Hilbert space estimate. |
| support | [C533](Yin_C_A0533_v1.md#statement) | Finite test for property (T). |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=235) | Prior link criterion, with a direct calculation here for the parallel edges and missing corners. |
| support | [BW23](../literature/pdf/BW23--arxiv-v4.pdf#page=6) | Scalar cohomology comparison for simplicial posets. |
| support | [Rot23](../literature/pdf/Rot23--arxiv-v1.pdf#page=6) | Polynomial zero bound, also proved here. |
| support | [BSVX21](../literature/pdf/BSVX21--arxiv-v1.pdf#page=2) | Sharper degree product comparison for the regular solutions. |
| review | [R717](../audits/reviews/Yin_R_A0717_v1.md#finding) | Full independent verification, including characteristic two, the geometry of the covers, the restricted compression and the source comparisons. |
| support | [Webb matrix coefficients](../literature/pdf/Web16--author.pdf#page=34) | Averaging on endomorphisms for the squared coefficient sum. |
| support | [Webb augmentation](../literature/pdf/Web16--author.pdf#page=102) | Theorem 6.4.1(2) in the elementary abelian case. |
| support | [Milne](../literature/pdf/Mil96--v4.03.pdf#page=85) | Chapter II, Lemma 2.6 on the augmentation ideal. |
| support | [Clay and Rolfsen](../literature/pdf/CR16--arxiv-v1.pdf#page=34) | Section 3.2 and the truncated Magnus substitution. |
