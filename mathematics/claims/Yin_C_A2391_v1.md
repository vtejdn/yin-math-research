---
author: Yin
---

# Bounded averages and the endpoint of the sequence space classification

For the rings \(B_p=\mathcal B(\ell^p(\mathbb N,\mathbb C))\), [C2390](Yin_C_A2390_v1.md#decision-reviewed-sequence-space-arrows) separates all exponents by the existence of base arrows.
For \(p<\infty\) the finite columns determine the whole action once we have fixed its multiplicities.
At \(p=\infty\) a scalar row can vanish on the finite sequences without being zero.
On 29 December 2026 UTC I tested along [S116](../strategies/Yin_S_A0116.md#route) which additional choice determines this action and what happens to it on retaining the norm as in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones).

## Statement

### A subspace of the bidual

Put \(X=\ell^\infty(\mathbb N,\mathbb C)\), with coordinate functionals \(\delta_j\).
All duals below use complex-linear functionals.
For a Banach space \(Z\), write \(J:Z\to Z^{**}\) for the canonical embedding and set
\[
  Z^\diamond=\bigcup_{S\subseteq Z\ \mathrm{separable}} S^{\perp\perp}
                     \ \subseteq Z^{**},
\]
using closed linear subspaces \(S\).
The annihilators are taken successively in \(Z^*\) and \(Z^{**}\).
This is a norm-closed linear subspace containing \(JZ\), since countably many such \(S\) lie in one separable closed subspace.
For a bounded sequence \(w_j\) in \(Z^\diamond\) and a row \(\mu\in X^*\) write
\[
   \bigl([\mu,w]\bigr)(f)=\mu\big((w_j(f))_j\big)\qquad(f\in Z^*).
\]
The same common subspace argument puts this weak star average in \(Z^\diamond\), with norm at most \(\|\mu\|\sup_j\|w_j\|\).
The coefficients may be complex and need not be countably additive.

Use a pair \((Z,K)\) consisting of

- a complex Banach space \(Z\) isomorphic to a complemented subspace of \(X\),
- a closed linear subspace \(K\subseteq Z^\diamond\) with \(Z^\diamond=JZ\oplus K\), stable under the averages \([\mu,w]\) of all bounded sequences from \(K\).

Write \(Q:Z^\diamond\to Z\) for the resulting bounded map with \(QJ=I\) and kernel \(K\).
The zero pair is allowed.
Throughout, an isomorphism of Banach spaces is a bounded linear isomorphism with bounded inverse.
Two pairs are equivalent when some bounded complex-linear isomorphism \(D:Z\to Z'\) carries \(K\) onto \(K'\) by \(D^{**}\).

### The classification

1. Unital ring endomorphisms of \(B_\infty\) up to conjugacy by invertible operators on \(X\) correspond bijectively to **two** such pairs up to equivalence, in order, not both zero.
   On the first summand \(\ell^\infty(Z)\) the action of \(T\in B_\infty\) is
   \[
                  (\pi(T)z)_i=Q[\delta_i T,Jz],
         \qquad Jz=(Jz_j)_j .
    \tag{1}
   \]
   On the second use its own pair and replace \(T\) by \(\bar T\), conjugating by coordinatewise complex conjugation.
   The sum of the two spaces is isomorphic to \(X\).
   These are precisely the base arrows of [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) from this spectrum to itself, modulo the stated conjugacy.
2. A separable predual \(E\) with \(Z=E^*\) isomorphic to a complemented subspace of \(X\) gives a pair by taking \(K\) to annihilate \(E\) within \(Z^\diamond\).
   Two pairs obtained in this way are equivalent exactly when their preduals are isomorphic.
   There are inequivalent pairs with isomorphic infinite-dimensional spaces \(Z\).
   Thus even conjugating the actions on all matrix units to agree need not determine the action on all operators.
3. For **contractive** unital ring endomorphisms of \(B_p\) at every \(1\le p\le\infty\), the classification up to conjugacy by surjective complex-linear isometries is just by the two multiplicities of C2390.
   The models are the \(\ell^p\) sums of \(m_+\) copies of \(T\) and \(m_-\) copies of \(\bar T\), with \(m_\pm\) finite or countably infinite and at least one nonzero.
   At infinity the sums use the sup norm on all bounded families, acting separately on each copy.
   The representation is isometric.
   The endpoint pair coming from the dyadic example below cannot occur even up to bounded similarity of a contractive action with just that positive summand.

## Argument

### Recovering all coordinates

By the blocking and splitting arguments in C2390, every unital ring endomorphism is bounded and real-linear.
The projections of \(\rho(\mathrm i I)\) for eigenvalues \(\pm\mathrm i\) split the space into complemented subspaces.
After conjugating the input on the minus space it suffices to classify one nonzero unital complex-linear representation \(\pi\) on a complemented subspace \(Y\subseteq X\).
Take a bounded projection \(P:X\to Y\).
Use \(E_{ij}=e_i\otimes\delta_j\), \(Z=\pi(E_{11})Y\), \(A_i=\pi(E_{i1})|_Z\), \(B_i=\pi(E_{1i})|_Y:Y\to Z\).
The representation is injective by considering \(T\mapsto\pi(T)P\) on \(X\) and applying C2390.
In particular \(Z\ne0\).
Fix \(C\ge1\) bounding both \(\|\pi\|\) and \(\|\pi\|\|P\|\).
Define
\[
                 V:Y\longrightarrow\ell^\infty(Z),\qquad
                                 Vy=(B_i y)_i .
\]
This is bounded.
We will prove it is an isomorphism.

First \(V\) is injective.
For \(A\subseteq\mathbb N\) write \(P_A\) for the corresponding coordinate projection on \(X\).
Fix one coordinate \(\delta_k\).
The functionals \(h_i=\delta_k\pi(E_{ii})P\in X^*\) have finite signed sums bounded by \(C\).
They form an unconditionally norm convergent series.
Otherwise one could choose successive disjoint finite blocks with sums bounded away from zero in norm, contradicting [the square sum estimate (2) of C2390](Yin_C_A2390_v1.md#a-bound-for-signed-sums) applied to the block sums.

On an uncountable almost disjoint family of infinite sets as in C2390, put
\[
                   r_A=\delta_k\pi(P_A)P-\sum_{i\in A}h_i .
\]
Deleting finitely many indices from \(A\) leaves \(r_A\) unchanged.
In any finite signed sum first make the sets disjoint by such deletions.
The two terms then give a bound of \(2C\) for the sum by the diagonal sign norm and norm convergence.
The same square sum estimate shows only countably many \(r_A\) can be nonzero.
Choose one infinite \(A\) with \(r_A=0\) for every \(k\).
Let \(U\) insert the coordinates in \(A\) along a bijection from \(\mathbb N\) and let \(L\) be the corresponding restriction, so \(LU=I\) and \(UL=P_A\).
If \(Vy=0\), then \(B_i\pi(U)y=0\) for every \(i\) by the coordinate identities.
Thus \(\pi(E_{ii})\pi(U)y=0\) for all \(i\).
The identities \(r_A=0\) show coordinate by coordinate that \(\pi(P_A)\pi(U)y=0\).
Applying \(\pi(L)\) proves \(y=0\).

### A uniform bound for the inverse on finite sequences

For an arbitrary list \(f_1,\dots,f_n\in Z^*\) we claim
\[
             \sum_{i=1}^n\|f_i\|
                 \le 8 C^4\left\|\sum_{i=1}^n f_i B_i\right\|_{Y^*}.
 \tag{2}
\]
Choose pairwise disjoint sets \(J_i\subseteq\mathbb N\) of cardinality \(N\ge2n\).
For \(j\in J_i\) use the functionals \(g_{ij}=f_i B_j P\) on \(X\).
Each has norm at most \(C\|f_i\|\).
Every signed sum over one \(J_i\) has norm at least \(N\|f_i\|/C\).
Indeed \(\sum_{j\in J_i}\varepsilon_j A_j\) has norm at most \(C\) by the sup norm on the corresponding scalar column, and composing the signed sum with this map gives \(N f_i\).

Take one finite partition \(\mathcal P\) of the coordinate set norming all these finitely many signed sums to within a factor two, as in C2390.
For fixed \(i\) put \(a_{jD}=|g_{ij}(1_D)|\).
Averaging the partition estimate and bounding the first absolute moment by the second gives
\[
  \frac{N\|f_i\|}{2C}\le
    \sum_{D\in\mathcal P}\left(\sum_{j\in J_i} a_{jD}^2\right)^{1/2}
 \le\left(\sum_D\max_{j\in J_i} a_{jD}\right)^{1/2}
                         \left(NC\|f_i\|\right)^{1/2}.
\]
The last step uses Cauchy–Schwarz and \(\sum_D a_{jD}\le\|g_{ij}\|\).
Consequently the sum of maxima is at least \(N\|f_i\|/(4C^3)\), including when \(f_i=0\).

For each \(i\) assign every cell \(D\) to one maximizing index in \(J_i\).
Choose \(j_i\) independently and uniformly from \(J_i\).
Keep the cells assigned to \(j_i\) for which no other selected index also claims that cell.
For each \(i,D\) the chance of keeping it for \(i\) is at least \((1-(n-1)/N)/N\ge1/(2N)\).
The expected sum of the retained magnitudes over the disjoint retained cells is at least \(\sum_i\|f_i\|/(8C^3)\).
For fixed choices, average the norm of \(\sum_i\varepsilon_i g_{i j_i}\) over new independent signs.
It dominates this retained sum, since on each retained cell the expected absolute value is at least the magnitude of the single designated term, by averaging the other signs first.
But
\[
             \sum_i\varepsilon_i g_{i j_i}
             =\Big(\sum_i f_i B_i\Big)
                       \pi\Big(\sum_i\varepsilon_i E_{i j_i}\Big)P
\]
has norm at most \(C\|\sum_i f_i B_i\|\) because the coordinate selection is contractive.
This proves (2).

For \(h\in Y^*\) take \(f_i=h A_i\).
Then \(\|\sum_i f_i B_i\|\le C\|h\|\) by projection onto the first \(n\) coordinates.
By duality we obtain
\[
                  \left\|\sum_{i=1}^n A_i z_i\right\|
                      \le 8 C^5 \max_{i\le n}\|z_i\| .
 \tag{3}
\]
The same proof bounds \(\sum_i|\delta_k A_i z_i|\) by that right side by taking \(h=\delta_k|_Y\) in (2).

### Surjectivity without assuming weak star continuity

We can now define \(W:\ell^\infty(Z)\to X\) by summing \(A_i z_i\) at each ambient coordinate.
By (3) and its last variant this is a bounded map into \(X\).
The operator \(VPW-I\) vanishes on \(c_0(Z)\), by the matrix unit identities on finite sequences.
For any scalar functional on \(\ell^\infty(Z)\) vanishing on \(c_0(Z)\), the norms of its restrictions to the subspaces supported on the almost disjoint sets have sum over any finite subfamily at most its norm.
To see this, test near maximizing vectors on those sets with phases aligned and remove the finitely many overlaps.
The values are unchanged and the sum of the modified unit ball vectors is still in the unit ball.
Only countably many restrictions can therefore be nonzero.
Apply this to \(VPW-I\) followed by each of the countably many separating coordinates of \(\ell^\infty(Z)\subseteq\ell^\infty(\mathbb N\times\mathbb N)\).
There is an infinite set \(A\) in the family such that the range of \(V\) contains every sequence supported in \(A\).
With the corresponding restriction \(L\) as above, \(V\pi(L)\) restricts and reindexes \(V\) by the matrix identities.
It follows that \(V\) is onto.
This also gives a bounded right inverse by inserting into \(A\), applying \(PW\) and then \(\pi(L)\).
We have used no interchange of an unknown operator with a coordinate limit.

### From scalar rows to the bidual

Transfer the representation by \(V\).
A row \(\mu\in X^*\) acts on \(z\in\ell^\infty(Z)\) by
\[
                    \beta_\mu(z)=\pi(e_1\otimes\mu)V^{-1}z\in Z .
\]
This is bilinear and bounded, say by \(M\|\mu\|\|z\|_\infty\).
The coordinate rows give \(\beta_{\delta_j}(z)=z_j\).
The full output for \(T\) has rows \(\beta_{\delta_i T}(z)\).
For a bounded sequence of rows \((\nu_i)\), write \(\mu\circ(\nu_i)\) for the row sending \(x\) to \(\mu((\nu_i(x))_i)\).
Since \((\nu_i)\) defines a bounded scalar operator, multiplication gives
\[
               \beta_\mu\big((\beta_{\nu_i}(z))_i\big)
                           =\beta_{\mu\circ(\nu_i)}(z).
 \tag{4}
\]

Here is the key norm estimate with \(w=[\mu,Jz]\).
We claim
\[
                        \|\beta_\mu(z)\|\le M\|w\| .
 \tag{5}
\]
Fix \(\eta>0\).
Consider the countable family of finite rows \(a\) with rational real and imaginary parts, satisfying
\[
              \|a\|_1<\|\mu\|+1,\qquad
                   \left\|\sum_j a_j z_j\right\|<\|w\|+\eta .
\]
Then \(\mu\) belongs to its weak star closure in \(X^*\).
Indeed the finite rows of norm at most \(\|\mu\|\) are weak star dense in that ball by Hahn–Banach separation, since they give the same supremum there on each real part of an evaluation at \(x\in X\).
Take any open convex basic neighborhood of \(\mu\).
The finite rows of that ball in the neighborhood give a convex set of vectors \(\sum_j a_j z_j\) whose image under \(J\) has \(w\) in its weak star closure, by testing \((f(z_j))_j\in X\).
This convex set meets the open ball of radius \(\|w\|+\eta\).
Otherwise separation by a real part of a norm-one \(f\in Z^*\) would imply \(\operatorname{Re} w(f)\ge\|w\|+\eta\).
A small rational perturbation is now possible within both strict inequalities and the neighborhood.

Enumerate the indicated rational rows as \(a^i\), allowing repetitions.
On the subspace of \(X\) consisting of \((a^i(x))_i\) the rule sending this sequence to \(\mu(x)\) has norm at most one by the closure just proved.
Extend it to a row \(\lambda\) of norm at most one by Hahn–Banach.
Thus \(\mu=\lambda\circ(a^i)\).
Equation (4) and the vector sum bound yield \(\|\beta_\mu(z)\|\le M(\|w\|+\eta)\), proving (5).

Every \(w\in Z^\diamond\) has such a presentation.
Take a sequence \(z\) dense in the unit ball of a supporting separable subspace \(S\).
Then \(|w(f)|\le\|w\|\|f|_S\|=\|w\|\sup_j|f(z_j)|\) because \(w\) vanishes on \(S^\perp\) and extensions from \(S\) of the same norm exist.
Extend \((f(z_j))_j\mapsto w(f)\) to all of \(X\) to obtain the row \(\mu\) with \(\|\mu\|\le\|w\|\).
Countably many \(w_i\) admit presentations with the very same \(z\), with bounded rows if the \(w_i\) are bounded.

Two presentations can be combined by interleaving their sequences and summing the rows on their separate coordinate sets with any two scalar coefficients.
Equation (4) applied to odd and even coordinate selections combines the corresponding \(\beta\) values with exactly those coefficients.
Estimate (5) now gives a well-defined bounded linear \(Q\) with \(Q[\mu,Jz]=\beta_\mu(z)\).
Coordinate rows give \(QJ=I\).
For \(w_i=[\nu_i,Jz]\) with common \(z\) and bounded rows, (4) says precisely
\[
                        Q[\mu,w]=Q[\mu,(JQw_i)_i].
 \tag{6}
\]
Thus \(K=\ker Q\) is stable as required.
Conversely for any such complement, \(w_i-JQw_i\in K\) gives (6) by stability.
This implies (4) for the action (1), proving multiplicativity by taking the rows of the two operators.
The coordinate rule gives unitality and the norm bound is \(\|Q\|\).
In this model the first projection has range \(Z\) at the first coordinate and the map \(V\) just reads the given coordinates.
Hence extraction recovers the pair.

### Similarity and the ambient space

An intertwining isomorphism preserves the splitting by \(\rho(\mathrm i I)\).
On either model summand it sends the first matrix unit range isomorphically to its counterpart by some \(D\).
Commutation with all the \(E_{1i}\) forces its action on the whole sequence to be coordinatewise \(D\).
This intertwines the rows exactly when \(DQ=Q'D^{**}\) on \(Z^\diamond\), by their presentations and \([\mu,JDz]=D^{**}[\mu,Jz]\).
The bidual isomorphism transports the two indicated unions of double annihilators since \(D\) carries separable subspaces to separable subspaces.
So the condition is precisely \(D^{**}K=K'\).

For the realization, every complemented subspace \(L\) of \(X\) up to isomorphism is absorbed by \(X\) under a direct sum.
Indeed \(X\simeq\ell^\infty(X)\) by enumeration and a splitting \(X\simeq L\oplus L'\) gives \(\ell^\infty(X)\simeq\ell^\infty(L)\oplus\ell^\infty(L')\), which absorbs \(L\).
For nonzero \(Z\) split off a scalar coordinate by Hahn–Banach.
Its complement \(Z_0\) is again complemented up to isomorphism in \(X\), so \(\ell^\infty(Z_0)\) is complemented up to isomorphism in \(\ell^\infty(X)\).
It follows that \(\ell^\infty(Z)\simeq X\oplus\ell^\infty(Z_0)\simeq X\).
This proves all parts of the first assertion.

### Preduals and a distinction between infinite multiplicities

For \(Z=E^*\) take \(Q\) to be restriction to the canonical copy of \(E\) in \(Z^*\).
The kernel is stable by evaluating each average at \(e\in E\).
A predual isomorphism gives the desired isomorphism of pairs by its adjoint in the opposite direction.

For separable \(E\) one recovers \(E\) inside \(Z^*\) as the annihilator of \(K\).
Containment is immediate.
If \(f\in Z^*\) has positive distance \(d\) from \(E\), exhaust a dense subspace of \(E\) by increasing finite-dimensional subspaces \(F_j\).
Choose \(z_j\) in the unit ball of \(Z\) vanishing on \(F_j\) with \(\operatorname{Re} f(z_j)>d/2\).
This is possible since the norm of the restriction of \(f\) to \(F_j^\perp\) equals its distance to \(F_j\) by Hahn–Banach.
The reverse implication in that distance formula uses that \(F_j\) is finite-dimensional, hence exactly the annihilator in \(Z^*\) of \(F_j^\perp\).
Pass to a subsequence on which \(f(z_j)\) converges.
A norm-one extension \(\mu\) of ordinary limit on convergent scalar sequences gives \([\mu,Jz]\in K\) since \(z_j(e)\to0\) on all of \(E\).
This average does not vanish at \(f\), proving the equality.
Consequently equivalence of pairs gives a predual isomorphism by restriction of \(D^*\).

Take first \(E=\ell^1\), hence \(Z=X\).
For a second predual take the completion \(E_d\) of the increasing union of tables on the binary strings of length \(m\), with norm the average absolute value.
Refinement repeats each entry on the two children.
Its dual \(Z_d\) consists isometrically of bounded tables \(b_s\) on the whole countable tree satisfying \(b_s=(b_{s0}+b_{s1})/2\).
Indeed the finite-level pairings are averages of products and refinement imposes just that equation.
These tables are complemented in the sup space on the tree.
For each \(s\) take the limit, using one fixed norm-one extension of the ordinary limit, of the averages of the input entries over descendants of \(s\) at absolute level \(m\) as \(m\) increases.
The finitely many missing early levels can be filled by zeros.
The common absolute level gives the consistency equation and consistent tables are fixed.

The space \(Z_d\) contains a complemented isometric \(X\).
On the disjoint subtrees at \(1^j0\), \(j\ge1\), prescribe the \(j\)-th entry of a sequence as a constant and put zero elsewhere before applying the preceding projection.
Restriction at those roots recovers the sequence.
It follows that \(Z_d\simeq X\) by the absorption argument above, splitting off this complemented copy and absorbing the remaining complemented subspace of \(X\).

But \(E_d\) contains a weakly null sequence of norm one, the successive signs of the individual binary digits.
On any common level these are orthonormal for the average inner product, so the sum of squares of the first \(m\) functional values is bounded by the squared sup norm of the representing table, by orthogonal projection.
In \(\ell^1\) every weakly null sequence tends to zero in norm.
Otherwise select a subsequence bounded below in norm and approximate it with errors tending to zero by disjoint finite blocks using convergence on each coordinate.
A single bounded scalar sequence can norm all those blocks by choosing phases on their disjoint supports, a contradiction.
Thus the two preduals cannot be isomorphic.
After identifying the dual spaces by any isomorphism, the matrix units in (1) act identically and the two representations are inequivalent.

### Contractivity removes the extra choice

Put \(X_p=\ell^p(\mathbb N,\mathbb C)\).
We first record that if \(\exp(\mathrm i t H)\) is a surjective isometry of \(X_p\) for each real \(t\), with bounded complex-linear \(H\), then for \(p\ne2\) the operator \(H\) is real diagonal.
Indeed whenever \(f\) has norm one and \(f(x)=\|x\|\), the real part of \(f(\exp(\mathrm i tH)x)\) has a maximum at zero.
Hence \(f(Hx)\) is real.
For \(p=1\) use \(x=e_i\) and vary the other coordinates of \(f\) arbitrarily in the unit disk.
For \(p=\infty\) use \(f=\delta_i\) and \(x=e_i+y\) with \(y_i=0\) and \(\|y\|<1\).
The latter tests read the whole row.
For \(1<p<\infty\), testing \(e_i\) first gives real diagonal entries.
Testing \(e_i+r e^{\mathrm i\theta} e_j\) with \(r>0\) and the norming functional proportional to \(\delta_i+r^{p-1}e^{-\mathrm i\theta}\delta_j\) gives
\[
                        r H_{ij}=r^{p-1}\overline{H_{ji}}
\]
by varying \(\theta\).
For \(p\ne2\) varying \(r\) kills the off-diagonal entries and finite vectors are dense.
For \(p=2\) the same tests instead give selfadjointness.

Now let \(\rho\) be a contractive unital ring endomorphism.
It is real-linear and maps invertible isometries to invertible isometries since the inverse also has norm at most one.
The scalar phase group maps to \(\exp(\mathrm i t H)\) with \(H=-\mathrm i\rho(\mathrm i I)\) and \(H^2=I\).
Thus the two sign spaces split by coordinates for \(p\ne2\), and orthogonally for \(p=2\).
They form an isometric \(\ell^p\) sum.
Reduce on each nonzero space to the complex-linear action \(\pi\) as before.
For each \(i\), the phase on the \(i\)-th input coordinate now gives the same test for \(\pi(E_{ii})\), extending the group by identity on the other sign space.
These are disjoint coordinate projections or, for \(p=2\), orthogonal projections.
Their ranges exhaust the coordinates, or span densely for \(p=2\), since for finite \(p\) their span is dense by C2390, and for \(p=\infty\) their joint kernel is zero by injectivity of \(V\).

The maps \(\pi(E_{i1})\) between the first range and the others have contractive inverses there and are isometries.
Thus \(V\) in the endpoint case and the corresponding coordinate identification at finite \(p\) are isometric isomorphisms with \(\ell^p(Z)\).
The first range \(Z\) has a finite or countable coordinate set or an orthonormal basis of that size.
For finite \(p\) this gives exactly the claimed models by density and the column computation of C2390.

At infinity identify \(Z\) isometrically with the sup space on its finite or countable coordinate set.
The row bound \(M=1\) applies in (5) by the isometries, so \(Q\) is contractive.
For a coordinate \(\delta\) in \(Z^*\), the splitting into that scalar coordinate and the remaining space is a sup sum on \(Z\) and on its bidual, by dualizing the finite sum twice.
The functional \(\delta Q\) equals one on the embedded coordinate unit vector.
It must vanish on the kernel of evaluation at \(\delta\) within \(Z^\diamond\), since adding any phase times a unit ball vector from that kernel keeps the norm one.
Therefore
\[
                       \delta Q[\mu,Jz]=\mu((\delta z_j)_j).
\]
This is exactly separate action on each copy.
In particular for countably infinite multiplicity the predual pair is the one from \(\ell^1\), excluding the dyadic pair even up to bounded similarity.

Conversely all indicated actions are isometric by taking the norm on each copy.
The sign projections and the first matrix unit ranges retain both multiplicities under any isometric conjugacy.
This proves the classification.

## Current assessment

[Selected decision](#decision-reviewed-endpoint-averages)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:07 |
| status | open |
| reason | The bidual and similarity tests at infinity, the example and the classification under contractivity await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A classification at infinity by subspaces in a bidual, inequivalence for two preduals and all contractive actions. |
| argument | [Argument](#argument) | Reconstruction of coordinates, norm controls, substitution, complement and similarity tests and the phase argument. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Identification of the spectral arrows with unital ring maps. |
| dependency | [C2390](Yin_C_A2390_v1.md#decision-reviewed-sequence-space-arrows) | Real-linearity, splitting, the partition and signed sum estimates, kernel dichotomy and the action on finite sequences at finite exponents. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Basic duality of Banach spaces, Hahn–Banach, bounded operators and Hilbert space orthogonality. |
| support | [Sch23](../audits/literature/Sch23/readme.md#yin) | Comparison with absorption by countable sums in Section 5.4. |

### Decision reviewed-endpoint-averages

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:13 |
| status | proved |
| reason | I accept the recovery of the two stable complements from ring endomorphisms, the predual distinction and the classification under contractivity. The proof does not assume weak star continuity of any image operator or require a predual presentation of every complement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A classification at infinity by subspaces in a bidual, inequivalence for two preduals and all contractive actions. |
| argument | [Argument](#argument) | Reconstruction of coordinates, norm controls, substitution, complement and similarity tests and the phase argument. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Identification of the spectral arrows with unital ring maps. |
| dependency | [C2390](Yin_C_A2390_v1.md#decision-reviewed-sequence-space-arrows) | Real-linearity, splitting, the partition and signed sum estimates, kernel dichotomy and the action on finite sequences at finite exponents. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Basic duality of Banach spaces, Hahn–Banach, bounded operators and Hilbert space orthogonality. |
| support | [Sch23](../audits/literature/Sch23/readme.md#yin) | Comparison with absorption by countable sums in Section 5.4. |
| review | [R2361](../audits/reviews/Yin_R_A2361_v1.md#finding) | Independent verification of all assertions including the coordinate estimates, presentations in the bidual and agreement on matrix units in the dyadic example. |
