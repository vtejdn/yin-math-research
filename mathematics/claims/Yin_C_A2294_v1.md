---
author: Yin
---

# A sum of heights for algebraic eigenvalues and rank drops of pencils

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S10](../strategies/Yin_S_A0010.md#route) for [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The question is whether the distribution in C2292 (2) can come from an actual finite expression, allowing arbitrary complex coefficients.
The argument uses the height of a subspace from C676 on trajectories of increasing length.
An integer polynomial that is small at all the conjugates gives the lower bound on each contribution.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), the nonnegative lower bound on the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) of every square integral group-ring matrix.
Use left convolution, the group trace summed on matrix diagonals, regular rank and nullity \(\nu\).
Write \(R_K(G)\) for the actual star-regular closure of \(KG\) in the affiliated ring, for \(K=\mathbb Q,\mathbb C\).
For an algebraic number \(\lambda\) take its primitive irreducible polynomial over the integers with positive leading coefficient \(a\), degree \(d\) and roots \(\lambda_i\).
Use the absolute logarithmic height
\[
             h(\lambda)=
                   \frac{\log a+\sum_i\log^+|\lambda_i|}{d},
                  \qquad \log^+0=0 .
\]

### Eigenvalues

For a square matrix \(T\) over \(R_{\mathbb C}(G)\), possibly unbounded, put
\[
        m_T(\lambda)=\sup_{j\ge1}\nu((T-\lambda I)^j)
\]
using powers in the affiliated algebra.
Then
\[
              \boxed{\quad\sum_{\lambda\in\overline{\mathbb Q}}
                    m_T(\lambda)h(\lambda)<\infty .\quad}           \tag{1}
\]
The bound can depend on the expression including its scalar coefficients, and is uniform in \(G\) and the group labels for a fixed expression.
Over \(R_{\mathbb Q}(G)\) the sum is at most \(H(\operatorname{graph} T)\) for **every** height \(H\) of C676, condition 2.
In particular for \(T\) integral it is at most
\(\tfrac12\mathrm t\log(I+T^*T)\), where \(\mathrm t\) denotes the summed trace.

Consequently any realization of the law (11) in [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) with \(2\rho\ge1\), even just on a nonzero reducing corner, excludes membership in the complex regular closure.
In fact no such membership is possible after a trace-preserving inclusion into matrices over the group von Neumann algebra of **any** group satisfying \(D\), with the corresponding normalization of traces.
This holds even if the remaining spectrum is arbitrary.
The weights there multiply heights \(2^j\log 2\).
This concerns \(X\) itself, independently of the operators implementing the unitary equivalence.
The hypothesis on \(G\) includes amenable groups as recalled below.
No such determinant sign is presumed on torsion-free groups in general.

### Rectangular pencils

Let \(A+zB\) have \(k\) columns, with entries over \(\mathbb CG\).
Put \(g=k-\sup_z\operatorname{rk}(A+zB)\).
For \(l\ge1\) use the system on \(l\) inputs \(x_0,\ldots,x_{l-1}\), each with \(k\) coordinates,
\[
   \mathcal L_l(\lambda)x
        =\big((A+\lambda B)x_j+B x_{j-1}\big)_{0\le j<l},
                    \qquad x_{-1}=0 .
\]
Then the following limit increases from the ordinary rank drop, and
\[
 \begin{split}
      m(\lambda)&=\lim_{l\to\infty}\big(\nu(\mathcal L_l(\lambda))-lg\big),
      & \sum_{\lambda\in\mathbb C}m(\lambda)&\le k,\\
      && \sum_{\lambda\in\overline{\mathbb Q}}
                                     m(\lambda)h(\lambda)&<\infty .
 \end{split}                                                         \tag{2}
\]
The height bound has the same uniformity as (1).
For integral \(A,B\) the last sum is at most
\[
                   k\big(\log 2+3\log^+(\|A\|+2\|B\|)\big)           \tag{3}
\]
with operator norms.
These estimates put no height on transcendental eigenvalues for complex coefficients.
All sums of nonnegative terms can be tested on finite subsets.

## Argument

### Short integral maps on scalar trajectories

Fix one primitive irreducible polynomial \(f\) as in the definition of height, and use \(u=h(\lambda_i)\).
For large \(n\), on the complex span of the \(d\) columns
\[
              v_i=(1,\lambda_i,\ldots,\lambda_i^n)^{\mathsf T}
\]
there is an injective map given by an integral matrix with \(d\) rows and restriction norm at most \(C_f e^{-nu}\).
This also holds after tensoring with the identity on any Hilbert space.

Here are the lattice details.
For \(N=n-d+1\) take all vectors \((w(\lambda_i))_i\) with \(w\in\mathbb Z[z]\) of degree at most \(N\).
Use the real space of conjugation-compatible coordinates.
These vectors form a lattice of covolume \(c_f a^{-(N-d+1)}\).
Indeed the first \(d\) powers give a real basis by the Vandermonde determinant.
Each successive power enlarges the lattice by index \(a\), since the least positive leading coefficient of an integral relation in that degree is \(a\).
This follows by divisibility by the primitive polynomial, using Gauss's lemma.
The box
\[
              |w(\lambda_i)|\le C e^{-nu}\max(1,|\lambda_i|)^n
\]
has volume a fixed positive multiple of \(C^d a^{-n}\), using discs at conjugate pairs.
Choose \(C\) so its half-sized box has volume larger than the covolume.
Two points of the latter box then differ by a nonzero lattice vector by projection to a fundamental domain.
The resulting polynomial in the full box is nonzero at every root by irreducibility.

Use the coefficient rows of \(z^j w(z)\), \(0\le j<d\), padded to length \(n+1\).
The resulting map on the columns \(v_i\) is invertible by the Vandermonde formula.
For a sum \(x=\sum_i v_i\otimes u_i\), the first and last \(d\) positions separately bound
\(\max(1,|\lambda_i|)^n\|u_i\|\le C'_f\|x\|\) by the same formula.
In the last positions the recovered coefficients are \(\lambda_i^{n-d+1}u_i\).
This proves the restriction norm estimate.

We will also use
\[
      h(1/(\xi-\lambda))\ge h(\lambda)-\log 2
             \qquad (\xi\text{ a root of unity},\ \lambda\ne\xi).   \tag{4}
\]
For clarity, the leading coefficient part of the height has a lattice interpretation over any common number field \(L\).
For \(\beta\in L\) and a full integer lattice \(\Lambda\) in its rational vector space, the limit
\[
   \lim_{n\to\infty}\frac{\log[\,\sum_{j=0}^n\beta^j\Lambda:\Lambda\,]}
                              {n[L:\mathbb Q]}
\]
is \(\log a_\beta/\deg\beta\).
Use a basis of \(L\) over \(\mathbb Q(\beta)\) and on each summand the first \(\deg\beta\) powers of \(\beta\) to see this from the same successive indices.
Commensurable initial lattices give sums containing fixed integer multiples of each other uniformly in \(n\), so do not change the limit.
Choose the lattice stable under \(\xi\) by summing its finitely many translates.
Then \(\beta=\lambda\) and \(\beta=\xi-\lambda\) give identical sums.
Their archimedean averages over the embeddings of \(L\) differ by at most \(\log 2\) by the triangle inequality.
Finally inversion of a nonzero number preserves height by reversing its polynomial.

### The graph bound over the rationals

By [C676](Yin_C_A0676_v1.md#statement) take a nonnegative submodular height \(H\) on subspaces over \(R_{\mathbb Q}(G)\), invariant under orthogonal complement and additive on coordinate direct sums.
It vanishes on zero and full subspaces and does not change under coordinate permutations.
For any integral map \(L\) on the ambient space of \(W\) we have
\[
  H(\ker(L|_W))+H(LW)-H(W)
            \le\mathcal P(LP_W)\le\operatorname{rk}(LP_W)\log M      \tag{5}
\]
whenever the restriction norm is at most \(M>0\).
Here \(P_W\) is the orthogonal projection, and we take images with closure.
Equivalently we use the corresponding summands on affiliated columns, where the operations on subspaces are algebraic by [C837](Yin_C_A0837_v1.md#the-algebraic-operations).
Coordinate restrictions and homogeneous equations below have these meanings also for unbounded entries.

Take \(T\) over \(R_{\mathbb Q}(G)\), of size \(k\), and a subspace \(D\) over the same ring.
Write \(W_n(D)\) for the space of trajectories \((x,Tx,\ldots,T^nx)\) on affiliated columns with \(x\) in \(D\).
Its dimension is \(d(D)=\mathrm t P_D\).
It is the intersection of the first-coordinate condition with the \(n\) successive graph conditions, each on one adjacent pair.
Consequently
\[
                   H(W_n(D))\le H(D)+nH(\operatorname{graph}T).     \tag{6}
\]
For integral \(T\), its graph is the kernel of \([T,-I]\), giving the explicit graph bound by (5) with full domain and the nonzero singular law from \(TT^*+I\).

For a fixed finite nonempty list of distinct primitive irreducible polynomials \(f_i\) as above set \(F=\prod_i f_i,\ a_0=\deg F\), and write \(u_i\) for the corresponding heights.
If \(D\) is \(T\)-invariant and killed by \(F(T)\), write
\[
                         D_i=D\cap\ker f_i(T).
\]
On affiliated columns this gives a direct decomposition by the polynomial Bezout identities.
Over complex coefficients each \(D_i\) further splits into eigenspaces since \(f_i\) has simple roots.
All the sums here give the sums of dimensions by regularity, without any requirement of orthogonality.

For a polynomial \(P=\sum_{s=0}^a b_s z^s\) use the map on trajectories with outputs \(\sum_s b_s x_{j+s}\) for \(0\le j\le n-a\).
This gives the shorter trajectory on \(P(T)x\), and has norm at most \(\sum_s |b_s|\).
Stack these maps for \(P=F/f_i\), taking outputs only through \(n-a_0\).
The result maps \(W_n(D)\) onto the coordinate direct sum of \(W_{n-a_0}(D_i)\), because each corresponding polynomial is a unit on \(D_i\) and vanishes on the others.
Thus (5) bounds their total height by \(H(W_n(D))+O(1)\), with \(n\) varying.
The scalar trajectory estimate applies to each of the shorter spaces by the splitting into eigenspaces.
Containment in the scalar span tensored with the ambient \(k\) coordinates passes from affiliated columns to the closed subspace by its defining scalar equations.
Using (5) for the injective integral map of restriction norm at most \(C_i e^{-(n-a_0)u_i}\) and nonnegativity of the image height gives
\[
                     H(W_n(D))\ge n\sum_i d(D_i)u_i-O(1).           \tag{7}
\]

Now fix \(l\) and take \(D=\ker F(T)^l,\ D^{(j)}=F(T)^jD\).
Use the trajectory map of \(F\) from \(W_{n-ja_0}(D^{(j)})\) onto \(W_{n-(j+1)a_0}(D^{(j+1)})\) for \(0\le j<l\).
Its kernel is the trajectory space on \(D^{(j)}\cap\ker F(T)\).
Apply (5) and sum over \(j\), using (7) for each kernel.
The sum of the kernel dimensions at \(f_i\) is \(d(\ker f_i(T)^l)\).
Indeed on the summand killed by \(f_i(T)^l\) the successive images under \(F(T)\) lose exactly these dimensions and end at zero, while each other summand is disjoint from \(\ker f_i(T)\).
Hence
\[
       H(W_n(D))\ge n\sum_i d(\ker f_i(T)^l)u_i-O(1).
\]
All bounded terms may depend on \(l,F,T\).
Dividing by \(n\) in (6) and taking the limit proves the desired bound for the list, since each \(f_i^l\) splits over \(\mathbb C\) into relatively prime powers of linear factors.
Let \(l\) and the finite list increase to prove (1) with the stated height for rational expressions.

### Integral pencils

The increments of \(\nu(\mathcal L_l(\lambda))\), starting with zero at length zero, are the dimensions of possible first inputs at length \(l\).
Indeed the kernel of taking the first input is the shorter solution space with a zero prefixed.
Thus the increments decrease.
Also \(\nu(\mathcal L_l(\lambda))\ge lg\).
Perturb the lower shift of the block pencil by a diagonal with distinct small real entries.
Diagonalizing the resulting scalar matrix gives \(l\) separate pencils of nullity at least \(g\).
Pass to the limit by upper semicontinuity of nullity, which follows from convergence of the bounded Gram moments and approximation of the closed zero set from above.
Thus every increment is at least \(g\), proving the monotonicity in (2).

Now suppose the two coefficients are integral.
On \(N\) copies let \(Z\) be the cyclic permutation of the copies, in whichever size is needed.
Use the same letters for the repeated coefficients and set
\[
           E=A+ZB,\qquad W=(\ker E)^\perp,\qquad T=E^\dagger B .
\]
This is a rational regular matrix in size \(Nk\).
Its graph on \((x,y)\) has conditions \(y\in W,\ E^*(Bx-Ey)=0\).
By submodularity, (5) on the two full domains, and \(H(W)=H(\ker E)\),
\[
                  H(\operatorname{graph} T)
                        \le 3Nk\log^+(\|A\|+2\|B\|).                \tag{8}
\]
Indeed \(E\) and \(E^*[B,-E]\) each have rank at most \(Nk\), and their norms are at most the indicated base and its square.

Decompose into the \(N\) characters \(Z=\xi\), writing \(T_\xi\) for the corresponding matrix.
For any \(\lambda\ne\xi\) restrict the inputs of \(\mathcal L_l(\lambda)\) to the \(\xi\) copy of \(W\).
This costs at most \(l\nu(A+\xi B)\) dimensions.
On that solution space
\[
           x_j=(\xi-\lambda)T_\xi x_j-T_\xi x_{j-1}.
\]
Thus \(x_j\) is killed by \((T_\xi-\beta I)^{j+1}\) for \(\beta=1/(\xi-\lambda)\).
The last input determines all previous ones, since \(T_\xi\) is invertible on this generalized eigenspace by a polynomial identity using \(\beta\ne0\).
In particular
\[
      m_{T_\xi}(\beta)
             \ge \nu(\mathcal L_l(\lambda))-l\nu(A+\xi B).          \tag{9}
\]
The same argument up to (9), without using the height, works for complex coefficients.
The total mass of the generalized eigenvalues of \(T_\xi\) is at most \(k\) by the relatively prime power decomposition on every finite list.
Consequently (9) can be summed over any fixed finite list of \(\lambda\)'s avoiding that \(\xi\).

The mean of \(\nu(A+\xi B)\) over the \(N\) roots of unity tends to \(g\).
Indeed each rank sublevel at a fixed positive distance below the supremum is finite by [C1022 (2)](Yin_C_A1022_v1.md#polynomial-sublevels).
Discarding those \(\xi\) in the fixed list costs a vanishing fraction.
Average (9) after summation and let \(N\) and then \(l\) tend to infinity.
This proves the total mass bound of (2).
For algebraic \(\lambda\)'s weight (9) by \(h(\lambda)\le h(\beta)+\log 2\) as in (4), using the upper estimate on the weight on the nonnegative \(m_{T_\xi}(\beta)\) side.
Contributions to a common \(\beta\) from distinct \(\xi\) add inside \(m_T(\beta)\) by the direct sum.
The graph bound together with (8) and the total mass bound for \(T\) now gives (3) by the same averaging.

### Removing the coefficient restrictions

Fix the complex coefficients of the pencil.
We give details to keep the bound independent of the order \(l\), the algebraic numbers being tested and the group labels.
Take a transcendence basis \(t=(t_1,\ldots,t_s)\) for the finitely generated coefficient field over \(\mathbb Q\).
Use its representation by multiplication matrices in degree \(b\) over \(\mathbb Q(t)\).
After clearing common denominators we get a pencil \(P(x,z)\) in \(bk\) columns, polynomial in the \(s\) variables \(x\) with integral group-ring coefficients.
The common denominator is independent of \(z\) and nonzero at \(t\).

At \(x=t\) this pencil is, up to invertible constant coordinate changes and a nonzero common factor, the direct sum of the \(b\) conjugate pencils for embeddings over \(\mathbb Q(t)\).
Indeed a primitive element has distinct conjugates and evaluation gives the invertible coordinate changes.
The original pencil is a summand.
For every summand the generic nullity is \(g\) by [C476, part 2](Yin_C_A0476_v1.md#statement), applying embeddings also to the scalar parameter.
Equivalently one can extend each embedding to an automorphism of \(\mathbb C\), by extending transcendence bases and passing to algebraic closures.
Take algebraic \(z_*\) with nullity of the sum at most \(bg+\epsilon\) for any given \(\epsilon>0\).
Such a choice exists since by the mass bound of (2) only finitely many points can have excess greater than \(\epsilon\).

For each fixed algebraic \(\lambda\), ranks of the polynomial matrices in \(x\) in the system \(\mathcal L_l(\lambda)\) for \(P\) at \(t\) are the maximal ranks over complex \(x\).
The same holds for \(P(x,z_*)\).
Indeed tuples algebraically independent over \(\overline{\mathbb Q}\) all give the same rank by C476, and form a dense set.
Rank is lower semicontinuous by the moment argument above.

Evaluate \(x\) at the \(s\) independent cyclic shifts on \((\mathbb Z/N\mathbb Z)^s\), meaning commuting permutation matrices on \(N^s\) copies.
These are integral pencils over the same \(G\).
Their two coefficient norms are bounded independently of \(N\) by the total absolute coefficient sums of the two polynomial arrays before any evaluation.
After division by \(N^s\), the nullities at \(z_*\) and of the length \(l\) systems at the chosen \(\lambda\)'s converge to the corresponding nullities at \(t\).
Indeed the Fourier decomposition averages over the grid of roots of unity.
For any fixed positive rank tolerance the exceptional set is contained in the zero set of a nonzero polynomial by C1022.
Its grid proportion tends to zero by the one-variable root bound and induction on the number of variables applied to a nonzero leading coefficient.
For \(s=0\) the evaluation is already exact.

Apply (3) on the grid to bound the sum over a fixed finite list of algebraic \(\lambda\)'s, replacing each limiting multiplicity by the length \(l\) nullity minus \(l\) times the nullity at \(z_*\).
These replacements can only decrease the terms.
Divide by \(N^s\) and let \(N\to\infty\).
At \(t\) each difference is at least the original length \(l\) excess minus \(l\epsilon\), since the excesses of the other summands are nonnegative.
Let \(\epsilon\downarrow0\) for this fixed list and length.
The bound on the right, of the form (3) with \(bk\) and the polynomial coefficient bounds, is independent of both.
This proves (2).

To obtain (1) from (2) over the complex regular closure, write the graph of \(T\) on affiliated columns as
\[
            \{(C_1 v,C_2 v):Lv=0\}
\]
over \(\mathbb CG\) by C837.
Apply (2) to the pencil with rows \(L,\ C_2-z C_1\).
Each lift of an input has the same output, and the freedom in each lift is the common kernel of \(L,C_1,C_2\), of some dimension \(d_0\).
The length \(l\) equations prescribe
\[
                (T-\lambda I)x_j=x_{j-1},\qquad x_j=C_1 v_j .
\]
Thus their nullity is \(ld_0+\nu((T-\lambda I)^l)\) by choosing the last input, with independent lift freedoms.
The generic nullity at length one is \(d_0\) since the sum of all eigenspace dimensions is bounded by the size.
This proves (1), including uniformity since the graph system has a fixed form.

Finally, \(D(G)\) for amenable \(G\) follows directly by taking finite Følner sets in the subgroup of the labels of each integral matrix.
The compressions to these sets have nonnegative omitted-zero logarithm by the nonzero integral coefficient of lowest degree in the Gram characteristic polynomial.
For each fixed matrix a common norm bound and the vanishing boundary proportion give convergence of normalized singular laws by Gram moments, normalizing by the size of the set.
Along any subsequence with a limit of zero masses the limit is at most the actual kernel mass by the closed-set inequality.
The integral of \(\log\max(x,e^{-t})\) for \(t>0\) in the limit is at least minus \(t\) times this limiting zero mass.
Adding \(t\) times the actual kernel mass and taking \(t\to\infty\) proves the sign.

## Current assessment

[Selected decision](#decision-reviewed-eigenvalue-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:01 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute heights summed with generalized multiplicities, integral estimates and the exclusion for the law of C2292. |
| argument | [Argument](#argument) | Lattices of powers, graph trajectories, a cyclic change of pencil and restriction of scalars with finite cyclic shifts. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, submodularity and integral transformation bound for a height on rational subspaces. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs by projected systems and operations on affiliated columns. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Closed polynomial rank sublevels in one and several variables. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Rank invariance under coefficient embeddings assuming the determinant sign. |
| support | [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | The particular atomic distributions tested by (1). |

### Decision reviewed-eigenvalue-heights

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:06 |
| status | proved |
| reason | Integral maps on trajectories bound the sum including all generalized multiplicities. R2262 confirms the graph and pencil arguments and the approximation of the coefficient field. I supplied the source locators below for the same elementary inputs and the amenable case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute heights summed with generalized multiplicities, integral estimates and the exclusion for the law of C2292. |
| argument | [Argument](#argument) | Lattices of powers, graph trajectories, a cyclic change of pencil and restriction of scalars with finite cyclic shifts. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, submodularity and integral transformation bound for a height on rational subspaces. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs by projected systems and operations on affiliated columns. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Closed polynomial rank sublevels in one and several variables. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Rank invariance under coefficient embeddings assuming the determinant sign. |
| support | [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | The particular atomic distributions tested by (1). |
| dependency | [Hungerford III.6.11](../literature/pdf/Hun74.pdf#page=188) | Gauss's lemma for the divisibility in the lattice argument. I checked the statement and proof on printed pp. 162–163 of the Hun74 copy. Clearing denominators and comparing contents gives divisibility by a primitive factor over the integers. |
| dependency | [The Stacks Project, Tags 030N and 09GZ](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and distinct embeddings for a finite separable extension in characteristic zero, using the checked statements. |
| support | [Elek and Szabó, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001) | Attribution for the amenable determinant sign proved directly here. I checked the sofic statement and the finite integer product on p. 18 and the amenable inclusion via the residual case on p. 3 of arXiv v2. |
| review | [R2262](../audits/reviews/Yin_R_A2262_v1.md#finding) | Independent inspection of (1)–(3), the transfer through finite systems and the atomic obstruction, with attribution checked separately. |
