---
author: Yin
---

# Relative property (T) obstructs a graded lift of the augmentation cocycle

This project deduction was developed for Yin by the delegated researcher on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
In [C532](Yin_C_A0532_v1.md#statement) the action can mix finitely many sites at each group element.
The augmentation ideal suggests extending that argument to linear maps differing from permutations by finite rank, even with infinitely many changed columns.
Its cocycle detects every element of a prescribed prime order.
We show that for groups with an infinite subgroup with relative property (T), the factorization through a permutation module used to ensure torsion-freeness precludes the required unitaries.
This obstruction holds in the entire von Neumann algebra, independently of any Atiyah or determinant hypothesis.

## Statement

Let \(G,J\) be countable discrete groups and \(\rho:J\to G\) a surjection.
Let \(H\le G\) have [relative property (T) in \(G\)](../literature/pdf/Pop07--arxiv-v8.pdf#page=32).
In the convention of Popa, Definition 4.1, (4.1.1), there are a finite set \(S\subset G\) and \(\kappa>0\) such that any unitary representation with a unit vector moved by at most \(\kappa\) on \(S\) has a nonzero \(H\)-fixed vector.
Let \(B\) be a countable vector space over \(\mathbb F_p\) for a prime \(p\), with a linear action of \(G\).
Take a cocycle \(c:G\to B\), so \(c(gh)=c(g)+g c(h)\).

Take a countable direct sum \(\Lambda=\bigoplus_{i\in I}\Lambda_i\) of countable abelian groups, an action of \(G\) permuting the summands by isomorphisms, an equivariant homomorphism \(f:\Lambda\to B\) and a map \(\theta:J\to\Lambda\) with
\[
           \theta(jk)=\theta(j)+\rho(j)\theta(k),\qquad
           f\theta(j)=c(\rho(j)).                                   \tag{1}
\]
Assume that the \(H\)-orbit of \(i\) is infinite whenever \(f(\Lambda_i)\ne0\).

Use left convolution and the group trace.
Suppose \(e\in\mathcal N(J)\) is a nonzero projection and \(g\mapsto U_g\) is a representation by unitaries of \(e\mathcal N(J)e\) with
\[
       U_1=e,\qquad
       \operatorname{supp}\widehat U_g\subseteq\rho^{-1}(g),          \tag{2}
\]
where the coefficients are those of \(U_g\delta_1\).
Then the affine action \(b\mapsto c(h)+hb\) of \(H\) on \(B\) has a finite orbit.

### Consequences

1. Let \(G\) have an infinite subgroup \(H\) with relative property (T).
   In the regular permutation module \(\mathbb F_p^{(G)}\) with basis \(\delta_g\) put
   \[
        B_p=\ker\!\left(\epsilon:\mathbb F_p^{(G)}\to\mathbb F_p\right),
        \qquad \epsilon(x)=\sum_{g\in G}x_g,\qquad
        c_p(g)=\delta_g-\delta_1 .                                  \tag{3}
   \]
   No cover satisfying (1) for \(c_p\) with finite-dimensional \(f(\Lambda_i)\) admits (2).
   In particular this rules out a free abelian permutation module on any countable set as the intermediate module in (1).
   The conclusion also holds on adding a trivial one-dimensional summand to \(B_p\) with zero added cocycle coordinate.
   In a suitable basis of this enlarged module the action differs from a permutation action by rank at most two at each element.
2. For any countable \(G\) whose elements of prime order have their orders in a fixed nonempty finite set \(\mathcal P\) of primes, the cocycle \(\bigoplus_{p\in\mathcal P} c_p\) gives a torsion-free cover by the [graph construction below](#the-augmentation-cocycle-and-its-graph).
   If a representation with the rational kernel coefficients of [C529, (2a)](Yin_C_A0529_v1.md#statement) could be realized on this cover, then under failure of complex strong Atiyah for torsion-free groups the determinant and coefficient transfers would apply to \(G\).
   Part 1 forbids even (2) on every such graph with the indicated permutation module when \(G\) has an infinite subgroup with relative property (T).
3. There exists a finitely generated group \(G=B\rtimes\Gamma\) with property (T), torsion-free \(\Gamma\), and \(B\) an infinite elementary abelian \(2\)-group on which every nonzero vector has infinite \(\Gamma\)-orbit.
   For this group both (3) at \(p=2\) and the cocycle \(c(b,\gamma)=b\) for the action through \(\Gamma\) preclude (2) whenever (1) holds with finite-dimensional images of the summands.
   If a countable group acts on a countably infinite elementary abelian lamp group and each acting element differs by finite rank from a permutation of a common basis, the pair consisting of the semidirect product and that lamp group cannot have relative property (T).

The obstruction concerns the factorization (1).
It leaves open the existence of other covers or representations realizing the regular trace.

## Argument

### Characters and the homogeneous components

Replace \(\Lambda_i\) by its image \(f(\Lambda_i)\), keeping separate copies in the direct sum, and apply the corresponding coordinate maps to \(\theta\).
Then \(f\) is addition and (1) still holds.
Discard the zero summands, a \(G\)-invariant family.
Each remaining \(\Lambda_i\) is an \(\mathbb F_p\)-space and all \(H\)-orbits of sites are infinite.
For each \(i\) let \(X_i\) consist of all characters on \(\Lambda_i\), with the probability \(m_i\) obtained by assigning independent uniform \(p\)-th roots of unity on a basis.
This is the uniform law on restrictions to each finite-dimensional subspace, so isomorphisms preserve it.
Put \(X=\prod_i X_i\), the character group of \(\Lambda\), with action \((g x)(l)=x(g^{-1}l)\).
Write \(m=\prod_i m_i\).
The functions \(x\mapsto x(l)\), \(l\in\Lambda\), are an orthonormal basis for \(L^2(X,m)\) by finite character orthogonality and density of cylinder functions.

Put \(N=\mathcal N(\ker\rho)\) and write \(\mathcal M_g\) for the operators of \(\mathcal N(J)\) supported over \(g\).
For \(j\) over \(g\), \(\mathcal M_g=N\lambda_j\).
Indeed after multiplying on the right by \(\lambda_j^{-1}\), compression to \(\ell^2(\ker\rho)\) gives the operator in \(N\) with those coefficients, whose copies on right cosets give back the product.
In particular \(e\in N\).
For \(x\in X\) use the map \(\Psi_x\) on each component multiplying the coefficient at \(j\) by \(x(\theta(j))\).
On \(N\) it is a trace-preserving automorphism, implemented by the corresponding diagonal unitary since \(\theta\) restricts to a homomorphism.
On \(a\lambda_j\in\mathcal M_g\) it gives \(\Psi_x(a)x(\theta(j))\lambda_j\).
We have
\[
 \begin{split}
      \Psi_x(TW)&=\Psi_x(T)\Psi_{g^{-1}x}(W),\\
      \Psi_x(T)^*&=\Psi_{g^{-1}x}(T^*),\qquad
      \Psi_x\Psi_y(T)=\Psi_{xy}(T)
 \end{split}                                                       \tag{4}
\]
for \(T\in\mathcal M_g\) and \(W\) in any one component.
For the product, conjugation of \(k\in\ker\rho\) by \(j\) transforms \(\theta(k)\) into \(g\theta(k)\) by (1).
Thus moving the coefficient of \(W\) past \(\lambda_j\) gives the first identity by the formula on \(N\lambda_j\) and (1).
The adjoint uses \(\theta(j^{-1})=-g^{-1}\theta(j)\).
These formulas also show norm preservation, and the coefficient description gives measurability in the trace Hilbert space.

Write \(E(x)=\Psi_x(e)\), \(V_g(x)=\Psi_x(U_g)\).
By (4),
\[
   V_g(x)V_k(g^{-1}x)=V_{gk}(x),\qquad
   V_g(x)^*V_g(x)=E(g^{-1}x),\qquad V_g(x)V_g(x)^*=E(x).             \tag{5}
\]

### An intertwiner for sparse characters

Use the \(G\)-invariant probability
\[
              \nu_n=\prod_i\big((1-1/n)\delta_1+m_i/n\big)
\]
on \(X\) for \(n\ge2\).
On the Hilbert space of sections \(\xi\in L^2(X,\nu_n;L^2(N))\) satisfying \(\xi(x)=E(x)\xi(x)e\), put
\[
                   (S_g\xi)(x)=V_g(x)\xi(g^{-1}x)U_g^*.             \tag{6}
\]
Products lie in the identity component by their supports.
Equations (5) and the initial and final projections of \(U_g\) give the action law, identity and preservation of the norm, hence a unitary representation.
Consider \(\xi_n(x)=E(x)e\).
For each fixed homogeneous \(T\),
\[
                 \int\|\Psi_x(T)-T\|_2^2\,d\nu_n(x)\to0 .
\]
Indeed each coefficient uses finitely many sites, with probability tending to one of seeing only trivial characters there, and the squared errors are dominated by four times the squared Fourier coefficients.
Hence \(\|\xi_n\|\to\tau(e)^{1/2}>0\), and \((S_g\xi_n)(x)=V_g(x)U_g^*\) approaches the constant \(e\) in the same norm for each fixed \(g\).
Relative property (T) applied to the normalized vectors and the given finite set gives a nonzero \(H\)-fixed vector for some \(n\).

The conjugate-linear isometric involution
\[
                      (R\xi)(x)=\Psi_x\big(\xi(x^{-1})^*\big)
\]
preserves the section space by the supports and inversion invariance of \(\nu_n\).
It commutes with (6).
In fact applying (4) to the adjoint product inside \(R S_g\) gives first \(V_g(x)\), then \(\Psi_{g^{-1}x}(\xi((g^{-1}x)^{-1})^*)\), and finally \(U_g^*\).
Taking the real or imaginary part with respect to \(R\) gives a nonzero \(H\)-fixed vector fixed by \(R\).

We can take such a vector bounded.
Indeed bounded sections are dense by compressing bounded simple functions, and averaging a bounded approximant with its \(R\)-image preserves boundedness.
Choose the approximation close enough that its orthogonal projection onto the \(H\)-fixed vectors is nonzero.
This projection is in the norm-closed convex hull of its \(H\)-orbit, since the unique vector of least norm there is invariant and the invariant projection is constant throughout that hull.
The same uniform operator norm bound holds throughout the hull, since the corresponding ball of \(L^\infty(X,\nu_n)\bar\otimes N\) is closed in \(\|\cdot\|_2\) by weak operator compactness.
The projection is also \(R\)-fixed.

Taking the partial isometry \(v(x)\) of the polar decomposition of this bounded section preserves both invariances, by uniqueness of the polar part with its support projections.
In (6) the multipliers are isometries on the relevant supports and for \(R\) the polar part of the adjoint is the adjoint polar part.
The right support \(v(x)^*v(x)\) is invariant under the diagonal action of \(H\) on the variables and on \(L^2(eNe)\), where the latter action is conjugation by \(U_h\).
This is a unitary action because \(U_h\) normalizes \(eNe\) by (2).

The right support is therefore a constant projection \(a\ne0\).
Indeed decompose \(L^2(X,\nu_n)\) into the orthogonal subspaces indexed by finite subsets of \(I\), using mean-zero functions on precisely those coordinates and constants elsewhere.
This spans by the finite product decomposition and density of cylinder functions.
After tensoring with \(L^2(eNe)\) the subspaces are permuted by \(H\), so an invariant vector has equal component norms along each orbit.
Every nonempty finite subset has infinite orbit, since otherwise the union of its translates would give a nonempty finite invariant set of sites.
Square summability leaves only the constant subspace.
Using \(R v=v\) at the inverse character gives
\[
                        v(x)^*v(x)=a,\qquad v(x)v(x)^*=\Psi_x(a).
                                                                         \tag{7}
\]

### Combining the characters and recovering an orbit

Give the sites independent uniform colors \(C_i\in\{1,\ldots,n\}\), independently of \(z\) with law \(m\).
Let \(x_j\in X\) equal \(z\) on the sites of color \(j\) and the trivial character elsewhere.
Each \(x_j\) has law \(\nu_n\), and \(x_1\cdots x_n=z\).
The extraction of each \(x_j\) commutes with the \(G\)-action on the colors and characters, with \(G\) permuting the color coordinates.
Set
\[
      w(C,z)=\Psi_{x_1\cdots x_{n-1}}(v(x_n))\cdots
                           \Psi_{x_1}(v(x_2))v(x_1).
\]
Only the individual laws are needed to apply (7) and the \(H\)-invariance of \(v\) almost everywhere, since the number of factors is finite and \(H\) is countable.
The adjacent supports match by (7), giving \(w^*w=a\) and \(ww^*=\Psi_z(a)\).
Moreover
\[
                V_h(z)w(h^{-1}C,h^{-1}z)=w(C,z)U_h
                                 \quad(h\in H).                     \tag{8}
\]
To see this, apply \(\Psi_y\) to \(V_h(x)v(h^{-1}x)=v(x)U_h\), with \(x=x_j\), \(y=x_1\cdots x_{j-1}\).
By (4) the result is
\[
           V_h(yx)\Psi_{h^{-1}y}(v(h^{-1}x))
                                =\Psi_y(v(x)) V_h(y).
\]
Successive application from \(j=n\) down to \(1\) proves (8).

Expand in the Haar variable \(z\), retaining the color variable and the \(L^2(N)\) coefficients.
For \(b\in B\) let \(P_b\) project to the closed span of the Fourier labels \(l\in\Lambda\) with \(f(l)=b\).
The contraction
\[
                 T_h\eta(C,z)=V_h(z)\eta(h^{-1}C,h^{-1}z)U_h^*
\]
sends this subspace into that for \(c(h)+h b\).
Indeed the substitution changes \(l\) to \(hl\).
Each Fourier coefficient of \(U_h\) at \(j\) contributes a factor \(z(\theta(j))\) in \(V_h(z)\), and \(f\theta(j)=c(h)\) by (1) and (2).
For bounded simple coefficients times a single character this follows by \(L^2\) Fourier approximation of \(U_h\), since right multiplication by a bounded operator is bounded in that norm.
Density and contractivity give the assertion on each subspace.

By (8), \(T_h w=w\).
The labels \(b\) are permuted bijectively, so \(\|P_{c(h)+h b}w\|\le\|P_b w\|\), with equality by using \(h^{-1}\).
The numbers \(\|P_b w\|^2/\tau(a)\) thus form an invariant probability on the countable set \(B\).
Any point of positive mass has a finite orbit, as claimed.

### The augmentation cocycle and its graph

The definition (3) gives \(c_p(gh)=c_p(g)+g c_p(h)\).
Translation \(b\mapsto b+\delta_1\) identifies its affine action with the regular coordinate action on configurations of augmentation one.
No such configuration has a finite orbit under an infinite \(H\).
Indeed the union of the supports of a finite orbit would be nonempty, finite and invariant under the free left action of \(H\) on \(G\).
Also the only vector of \(B_p\) with finite \(H\)-orbit is zero by this same support argument.
When each \(f(\Lambda_i)\) is finite-dimensional, a site of finite \(H\)-orbit would give a finite invariant union of these finite images.
Thus all nonzero images are at sites of infinite \(H\)-orbit, and the obstruction applies.

In \(B_p\oplus\mathbb F_p\) with trivial action on the last coordinate use the basis
\[
            u_1=(0,1),\qquad u_x=(\delta_x-\delta_1,0)\quad(x\ne1).
\]
For \(g\ne1\) and \(x\notin\{1,g^{-1}\}\) one has \(g u_x=u_{gx}-u_g\).
Also \(g u_1=u_1\) and \(g u_{g^{-1}}=-u_g\).
The difference from the permutation \(u_x\mapsto u_{gx}\) has image in the span of \(u_1,u_g\).
Projection to \(B_p\) in (1) retains the obstruction for this enlarged module.

If \(g\) has order \(p\), every \(g\)-invariant finitely supported configuration in \(\mathbb F_p^{(G)}\) has augmentation zero, by summing on cycles of length \(p\).
Thus \(c_p(g)\ne b-gb\) for any \(b\in B_p\).
For a finite set \(\mathcal P\) as in part 2 put \(B_*=\bigoplus_{p\in\mathcal P}B_p\), \(c_*=\bigoplus_{p\in\mathcal P} c_p\).
Let \(K\) be torsion-free with a \(G\)-action and let \(\sigma:K\to B_*\) be an equivariant surjection factoring equivariantly as
\[
                  K\xrightarrow{\eta}\mathbb Z^{(I)}
                                 \xrightarrow{f_*}B_*
\]
for a permutation action on \(I\).
Such groups always exist, for example the free abelian group on the underlying set of \(B_*\) mapping each basis element to its label.
Take
\[
       J=\{(k,g)\in K\rtimes G:\sigma(k)=c_*(g)\},\qquad
                  \rho(k,g)=g,\qquad \theta(k,g)=\eta(k).
\]
This is a subgroup mapping onto \(G\) by the cocycle law and surjectivity.
Any prime-order element would have image \(g\) of the same order \(p\) by torsion-freeness of \(K\).
Its first coordinate would satisfy \(\sum_{j=0}^{p-1}g^j\eta(k)=0\).
On each permutation cycle the integer entries then sum to zero.
Successive partial sums around the cycle give \(\eta(k)=w-gw\) for \(w\in\mathbb Z^{(I)}\), choosing zero outside cycles meeting its finite support.
Projecting via \(f_*\) to the \(p\)-coordinate contradicts the preceding test.
Hence \(J\) is torsion-free.

Use the [rational division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) inside the affiliated operators.
For a representation as in (2) with \(U_g\lambda_j^{-1}\in D_{\mathbb Q}(\ker\rho)\) whenever \(\rho(j)=g\), the regular decomposition and all corresponding conditional implications follow by [C529](Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers).
In particular under failure of complex strong Atiyah for torsion-free groups, an integral matrix with omitted-zero logarithmic determinant equal to \(-\infty\) on \(G\) would transfer to an injective positive integral Gram matrix of determinant zero on a finitely generated torsion-free group.
The same would follow from a transcendental eigenvalue of any square rational expression over \(\overline{\mathbb Q}G\), by the [corner inverse and eigenvalue argument of C532](Yin_C_A0532_v1.md#transfers-and-uniformity).
But \(\theta\) satisfies (1) for the composite of \(f_*\) with each projection \(B_*\to B_p\).
Each basis summand has image of dimension at most one.
Hence when an infinite \(H\) with relative property (T) exists, (2) is impossible on this graph.

### A Kazhdan semidirect product with only involutions as nontrivial torsion

Write \(R=\mathbb F_2[t]\) and take
\[
     \Gamma=\ker\!\left(\operatorname{EL}_3(\mathbb Z[t])
                   \xrightarrow{\,t\mapsto0,\ \bmod\,3\,}
                              \operatorname{SL}_3(\mathbb F_3)\right),
       \qquad B=\mathfrak{sl}_3(R)
\]
with \(B\) the additive group of trace-zero matrices.
The group \(\operatorname{EL}_3\) is generated by elementary matrices \(I+rE_{ij}\), \(i\ne j\).
Let \(\Gamma\) act on \(B\) by conjugation after reduction modulo two.
The reduction maps \(\Gamma\) onto \(\operatorname{EL}_3(R)\), since any parameter in \(R\) lifts to one in \(3\mathbb Z[t]\).

The group \(\Gamma\) is torsion-free.
Indeed a finite-order element of \(\Gamma\) specializes at \(t=0\) to a finite-order element of the level-three subgroup of \(\operatorname{SL}_3(\mathbb Z)\), hence to the identity by [C121, the binomial calculation](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action).
Any nonidentity element specializing to the identity has the form \(I+t^d X\) modulo \(t^{d+1}\) with \(d>0\) and a nonzero integer matrix \(X\).
Its \(n\)-th power has coefficient \(nX\) at \(t^d\), nonzero for every \(n>0\).
Consequently all nontrivial finite-order elements of \(G=B\rtimes\Gamma\) lie in \(B\) and have order two.

We use [Ershov and Jaikin-Zapirain, EJZ10, Theorem 1.1, p. 1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1).
It gives property (T) of \(\operatorname{EL}_3\) over each of \(\mathbb Z[t]\) and \(R[\varepsilon]/(\varepsilon^2)\), both finitely generated associative rings with unit.
The [finite-index induction in C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) gives property (T) for \(\Gamma\) since the specialization has finite image.

Reduction at \(\varepsilon=0\) identifies
\[
       \operatorname{EL}_3(R[\varepsilon]/(\varepsilon^2))
                       = B\rtimes\operatorname{EL}_3(R)
\]
by writing elements as \((I+\varepsilon X)T\) with \(T\in\operatorname{EL}_3(R)\) independent of \(\varepsilon\).
In the kernel the determinant condition is \(\operatorname{tr}X=0\), and multiplication adds the matrices \(X\).
All \(rE_{ij}\) for \(i\ne j\) occur.
Conjugating \(rE_{ij}\) by \(I+E_{ji}\) adds \(r(E_{jj}-E_{ii}-E_{ji})\), so all trace-zero diagonal matrices occur too.
The section on elementary matrices supplies the second factor.

Let a unitary representation of \(G\) have almost invariant unit vectors.
Projection to the \(\Gamma\)-fixed space changes these vectors by a norm tending to zero, since on its orthogonal complement property (T) bounds the norm by a constant times the maximum displacement on a finite set.
Normalize these projections.
The closed span of their \(B\)-translates is invariant under \(G\).
On this span the kernel of \(\Gamma\to\operatorname{EL}_3(R)\) acts trivially, since it fixes the projected vectors and commutes with \(B\).
Thus we have almost invariant vectors for a representation of \(B\rtimes\operatorname{EL}_3(R)\), which yields a nonzero invariant vector by the preceding identification.
This proves property (T) for \(G\).
Indeed if no finite testing set and constant worked, the direct sum of counterexamples for an exhaustion by finite sets and tolerances tending to zero would have almost invariant unit vectors and no invariant vector.
For a countable group this implies finite generation directly from the finite testing set in Definition 4.1.
The permutation representation on the left cosets of the subgroup generated by that set has a unit vector fixed by the set, hence has a nonzero invariant vector.
Transitivity forces the index to be finite.

A vector \(X\in B\) with finite orbit would have only finitely many conjugates by \(I+rE_{ij}\) for \(r\in R\) and fixed \(i\ne j\).
Two distinct parameters giving the same conjugate force \(X\) to commute with \(E_{ij}\) because \(R\) is a domain.
This holds for every \(i\ne j\), hence \(X\) is scalar by comparison of the matrix entries.
Trace zero in characteristic two and size three give \(X=0\).
For \(c(b,\gamma)=b\) the affine action contains all translations by \(B\), so has no finite orbit.
The same argument about finite images of the summands as for (3) now applies with \(H=G\).
In particular this rules out every cover
\[
             K\rtimes\Gamma\longrightarrow B\rtimes\Gamma,\qquad
                  (k,\gamma)\longmapsto(\sigma(k),\gamma)
\]
with \(\Gamma\)-equivariant surjection \(\sigma=f\eta:K\to B\) factoring equivariantly through such a sum with finite-dimensional images.
Indeed \(\theta(k,\gamma)=\eta(k)\) satisfies (1) with action through \(\Gamma\).
This example also has elements of prime order in \(\mathcal P=\{2\}\), so the augmentation obstruction applies separately.

### Why finite-rank changes do not give relative property (T) for the lamps

Let \(W=\mathbb F_p^{(I)}\) with \(I\) countably infinite and let a countable group \(\Delta\) act by linear maps \(A_g\).
For each \(g\) suppose \(A_g-P_g\) has finite rank for some basis permutation \(P_g\).
Use the character law \(\mu_n\) on \(\widehat W\) with independent coordinates, each having law \((1-1/n)\delta_1+m_p/n\) for \(m_p\) uniform on the \(p\)-th roots of unity.
It converges weakly to the point mass at the trivial character by the finite-coordinate restrictions, and has no atom there since the basis is infinite.
For fixed \(g\), the image of \(A_g^{-1}-P_g^{-1}\) lies in a fixed finite set of coordinates by finite rank and finite support of each vector.
With probability tending to one the character is trivial on all those coordinates.
Then its transforms by \(A_g\) and \(P_g\) on the dual agree.
The latter preserves \(\mu_n\), so the total variation norm of \(g\mu_n-\mu_n\) tends to zero, uniformly on each finite set of group elements.

These are precisely (P1)–(P3) of [Cornulier and Tessera, CT11, Theorem 1, p. 2](../literature/pdf/CT11--arxiv-v3.pdf#page=2).
Apply (P) implying \((\neg T)\) to the countable discrete group \(W\rtimes\Delta\), which is locally compact and \(\sigma\)-compact with abelian normal subgroup \(W\).
This proves the claimed contrast.
The obstruction for (3) uses a rigid subgroup in the group being covered, independently of relative property (T) for the lamp subgroup of an auxiliary semidirect product.

### Sources and scope

The search on 14 December 2026 UTC covered measurable splitting, cocycle superrigidity for Bernoulli actions, property (T) for semidirect products, and extensions from augmentation ideals.
The proof of [Popa, Pop07, Lemma 4.2, pp. 32–33](../literature/pdf/Pop07--arxiv-v8.pdf#page=32) uses the representation comparing two unitary cocycles, followed by a convex hull and polar decomposition.
The [weak mixing argument on p. 21](../literature/pdf/Pop07--arxiv-v8.pdf#page=21) explains the corresponding constancy of invariants in a tensor product.
I checked these passages of arXiv:math/0512646v8 for the method and Definition 4.1 for the convention.
Here the initial and final projections may vary under the deformation.
The proof supplies its own symmetry, combination using the random colors, and passage to the affine Fourier labels, without invoking a cocycle superrigidity theorem.

I checked and accept EJZ10, arXiv:0809.4095v2, Theorem 1.1 and CT11, arXiv:0911.3371v3, Theorem 1 at the stated scopes.
I did not independently verify their proofs.
For the passage through the acting quotient compare also [CT11, Corollary 5, p. 3](../literature/pdf/CT11--arxiv-v3.pdf#page=3), which preserves relative property (T) for an abelian normal subgroup on dividing the acting group by a normal subgroup acting trivially.
The argument for the whole Kazhdan group above uses the fixed vectors of the acting group directly.

## Current assessment

[Selected decision](#decision-reviewed-relative-rigidity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:15 |
| status | open |
| reason | The obstruction for graded unitaries, the augmentation graph, the Kazhdan example and the finite-rank contrast await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite orbit implication and all three consequences with the stated action and factorization assumptions. |
| argument | [Argument](#argument) | Whole proof including both character laws, the common support, products of intertwiners, the Fourier argument, graph application and examples. |
| support | [Pop07](../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | ArXiv v8, Definition 4.1 and the method of Lemma 4.2, pp. 32–33, with the comparison on p. 21. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | ArXiv v2, Theorem 1.1 for both elementary groups in the Kazhdan example. |
| dependency | [CT11](../literature/pdf/CT11--arxiv-v3.pdf#page=2) | ArXiv v3, Theorem 1, (P) implying failure of relative property (T) in the finite-rank contrast. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-freeness in the level-three subgroup of the integral group and the finite-index induction argument. |
| dependency | [C529](Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers) | Regular trace and conditional transfers if rational coefficients were obtained on the graph. |
| dependency | [C532](Yin_C_A0532_v1.md#transfers-and-uniformity) | Rational corner inverse and conditional eigenvalue consequence on a cover with the specified rational coefficients. |

### Decision reviewed-relative-rigidity

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:23 |
| status | proved |
| reason | Sparse character changes yield a nonzero invariant section. Its two supports permit multiplication along the color classes, so the Fourier weights give an invariant probability for the affine action. The specified augmentation and semidirect product examples have no finite orbit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite orbit implication and all three consequences with the stated action and factorization assumptions. |
| argument | [Argument](#argument) | Whole proof including both character laws, the common support, products of intertwiners, the Fourier argument, graph application and examples. |
| support | [Pop07](../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | ArXiv v8, Definition 4.1 and the method of Lemma 4.2, pp. 32–33, with the comparison on p. 21. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | ArXiv v2, Theorem 1.1 for both elementary groups in the Kazhdan example. |
| dependency | [CT11](../literature/pdf/CT11--arxiv-v3.pdf#page=2) | ArXiv v3, Theorem 1, (P) implying failure of relative property (T) in the finite-rank contrast. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-freeness in the level-three subgroup of the integral group and the finite-index induction argument. |
| dependency | [C529](Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers) | Regular trace and conditional transfers if rational coefficients were obtained on the graph. |
| dependency | [C532](Yin_C_A0532_v1.md#transfers-and-uniformity) | Rational corner inverse and conditional eigenvalue consequence on a cover with the specified rational coefficients. |
| review | [Independent finding R476](../audits/reviews/Yin_R_A0476_v1.md#finding) | Finite orbit implication, graph obstruction, Kazhdan example, finite-rank contrast and the stated external inputs. |
