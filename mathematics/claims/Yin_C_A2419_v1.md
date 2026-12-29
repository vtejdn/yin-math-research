---
author: Yin
---

# Exact rank cost of removing matrix atoms and approaching a factor

A tracial law of unitaries can have matrix atoms of many different sizes.
How much of the tuple has to change to generate a \(\mathrm{II}_1\) factor?
For [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) I asked on 29 December 2026 UTC whether the matrix ranks in [S116](../strategies/Yin_S_A0116.md#route) detect the obstruction under tracial couplings.
They give the exact infimum.
The contributions of distinct atoms combine by taking their maximum.

The comparison here concerns changes of **rank**.
[Ioana, Spaas and Vigdorovich, Corollary D](../literature/pdf/ISV25--arxiv-v2.pdf#page=3) give density of extreme traces in the Wasserstein topology under their free product hypotheses, using tracial \(L^2\) costs.
A phase arbitrarily close to one can change rank on a whole subspace.

## Statement

### Matrix atoms from the rank spectrum

Fix \(2\le d<\infty\).
A law \(X\) is a \(d\)-tuple of unitaries up to equality of all tracial word moments with inverses, equivalently a tracial state on the full \(C^*(F_d)\).
Use its generated von Neumann algebra \(M_X\) with faithful normal tracial state.
We also write \(X\) for any realization of this law.
For a matrix \(L\) over \(\mathbb C F_d\) let \(\rho_X(L)\) be the trace of the range projection at \(X\), using the sum on matrix diagonals.

Use one representative \(\pi=(\pi_1,\ldots,\pi_d)\) of each unitary equivalence class of finite dimensional irreducible unitary tuples.
Let \(n_\pi\) be its size.
Let \(w_\pi(X)\) be the trace of the central summand of \(M_X\) on which the tuple is \(\pi\), zero if absent.
The algebra is diffuse, meaning it has no minimal projections, precisely when all these weights vanish.
It may then still have a diffuse center and finite dimensional fibers.

For the free generators \(u_i\) define the \(dn_\pi\)-by-\(n_\pi\) matrix \(D_\pi\) by stacking the blocks \(u_i\overline{\pi_i}-I_{n_\pi}\), using entrywise complex conjugation.
Then
\[
           b_\pi(X)=\frac{w_\pi(X)}{n_\pi^2}
                   =1-\frac{\rho_X(D_\pi)}{n_\pi},
       \qquad
           a(X)=\sup_\pi b_\pi(X).
 \tag{1}
\]
Here \(a(X)=0\) in the diffuse case.
Otherwise the supremum is attained.

### Exact costs

A coupling means a realization of both laws in a common von Neumann algebra with a faithful normal tracial state \(\tau\).
Use the coordinate errors
\[
       c_i=\operatorname{rk}_\tau(X_i-Y_i)
           =\tau(\operatorname{supp}|X_i-Y_i|).
\]
The following assertions hold.

1. For every coupling,
   \[
                   |b_\pi(X)-b_\pi(Y)|\le\sum_i c_i
                   \quad\text{for all }\pi .
        \tag{2}
   \]
   Given **any** \(0\le v_\pi\le w_\pi(X)\), put
   \[
        t=\sup_\pi \frac{w_\pi(X)-v_\pi}{n_\pi^2}.
   \]
   There is a tuple \(Y\) with weights exactly \(v_\pi\) coupled to \(X\) at total cost \(t\), with any prescribed nonnegative coordinates of that sum.
   The changes can simultaneously be arbitrarily small in operator norm.
   In particular the minimum total cost to reach a diffuse algebra is \(a(X)\).
2. The closure of the coordinate **budgets** \(\delta\in[0,1]^d\) for which \(c_i\le\delta_i\) in some coupling to a tuple generating a \(\mathrm{II}_1\) factor is exactly
   \[
                           \sum_i\delta_i\ge a(X).
        \tag{3}
   \]
   In particular the infima of the sum and maximum of the errors are \(a(X)\) and \(a(X)/d\), respectively.
   The same closure holds if the approximating tuples must also have traces arbitrarily close to that of \(X\) in word moments.
   Attainment at the boundary is not asserted.
3. Among tracial laws the closure of the \(\mathrm{II}_1\) laws for simultaneous convergence of word moments and **all** matrix ranks over \(\mathbb C F_d\) consists precisely of the diffuse laws.
   The same holds for pointwise convergence of just the matrix ranks, with laws identified if they have the same ranks.
   Every approximating \(\mathrm{II}_1\) law gives both an extreme trace and an extreme rank among all normalized Sylvester matrix ranks.

## Argument

### The simultaneous kernel

In a finite tracial von Neumann algebra the central support of a minimal projection is an atom of the center.
Indeed cutting by a central projection either kills or fixes the minimal projection.
The corresponding factor is a full matrix algebra by [comparison and finiteness of the trace](../literature/pdf/AP18.pdf#page=45).
The positive central weights are countable in number.
Two summands with equivalent marked tuples would still be linked diagonally in the generated algebra, so each specified tuple occurs on at most one summand.

The common fixed vectors of \(X_i\otimes\overline{\pi_i}\) on \(L^2(M_X)\otimes\mathbb C^{n_\pi}\) correspond to intertwiners from \(\pi\) to the left representation.
The image of a nonzero intertwiner is a finite dimensional reducing subspace on which the compression gives a normal representation onto \(M_{n_\pi}(\mathbb C)\).
Its kernel is a weakly closed ideal, hence the representation comes from the indicated central summand by [AP18, Proposition 2.4.15](../literature/pdf/AP18.pdf#page=46).
In that summand the projection in \(M_{n_\pi}(\mathbb C)\otimes M_{n_\pi}(\mathbb C)\) has ordinary rank one by Schur's lemma, using the defining representation of the first factor to count rank.
Its trace with both traces normalized is \(n_\pi^{-2}\).
This proves (1), including the scaling in the matrix rank convention.
It also agrees with the finite dimensional diagonal calculation of [C849](Yin_C_A0849_v1.md#a-diagonal-test-of-fiber-size).
Applying rank subadditivity to the stacked difference gives
\[
        |\rho_X(D_\pi)-\rho_Y(D_\pi)|
                    \le n_\pi\sum_i c_i,
\]
which proves (2).

### One line for many inequivalent atoms

Keep the diffuse part and the weights \(v_\pi\) unchanged.
If \(t=0\) this suffices.
Write \(\ell_\pi=(w_\pi(X)-v_\pi)/n_\pi^2\).
Use the interval \(0<s<t\) with Lebesgue measure.
At \(s\) take the space
\[
        H_s=\bigoplus_{\ell_\pi>s}
                     \mathbb C^{n_\pi}\otimes\mathbb C^{n_\pi},
           \qquad
        A_i(s)=\bigoplus_{\ell_\pi>s} \pi_i\otimes I_{n_\pi}.
\]
It is nonzero and finite dimensional since \(\sum_\pi n_\pi^2\ell_\pi\le1\).
Integrate the **unnormalized** traces on these spaces.
Their total mass is the removed weight and the first law on this part is exactly the required sum of atomic traces.
This is a countable assembly of constant finite matrix tuples on intervals, up to null sets.

Take the line spanned by the sum, over the displayed summands, of the vectors \(\sum_{j=1}^{n_\pi}e_j\otimes e_j\), and call its orthogonal projection \(P\).
The line is cyclic for the algebra generated by the \(A_i(s)\).
The inequivalent irreducibles give independently the full matrix actions on the first tensor factors by the [finite dimensional bicommutant theorem](../literature/pdf/AP18.pdf#page=36), and the indicated vector in each summand is cyclic for that action.
In particular there is no nonzero common reducing subspace in \(\ker P\).

Partition the interval into pieces of the prescribed coordinate lengths.
Introduce also an independent phase \(z\) with nonatomic law on a circle arc arbitrarily close to \(1\).
On piece \(i\) change only \(A_i(s)\), to
\[
                         (1-P+zP)A_i(s).
 \tag{4}
\]
The cost is exactly the piece length since the change has ordinary rank one almost surely.
Its norm is at most \(|z-1|\).

Fix the finite tuple at \(s\), the changed coordinate \(i\), and any proposed finite dimensional irreducible output \(\theta\).
For a fixed eigenvalue \(\lambda\) of \(\theta_i\), the eigenspace at \(\lambda\) of (4) contains
\[
                         \ker(A_i(s)-\lambda)\cap\ker P .
\]
It equals this subspace except at finitely many phases.
Indeed at \(z=0\), equality of norms for an eigenvector with \(|\lambda|=1\) forces \(PA_i(s)\xi=0\), giving exactly this subspace.
The assertion follows by taking a nonzero minor of the resulting maximal rank, or immediately if the maximal rank is zero.
Thus, outside a finite exception, a copy of \(\theta\) would lie in \(\ker P\) by diagonalizing its \(i\)-th coordinate.
That copy would reduce the original tuple there, which is impossible.

For each fixed \(\theta\), (1) now gives zero weight on the changed part by integration, since its kernel projection in the direct integral is computed fiberwise.
There is no need to intersect full-measure sets over all \(\theta\).
This gives exactly the desired weights, and proves part 1.

### From a diffuse algebra to a factor

Take a coupling in part 1 with all \(v_\pi=0\) and call the second tuple \(Y\).
Write \(B\) for the joint tracial algebra and \(M=W^*(Y)\) for its diffuse subalgebra.
In a tracial free product adjoin to \(B\) a projection \(p\) of trace \(\eta\), with \(0<\eta<1\), free from \(B\).
Use the scalar free product in [C839](Yin_C_A0839_v1.md#statement).
Put \(N=W^*(M,p)\).

This algebra is a \(\mathrm{II}_1\) factor.
Indeed \(M\) contains a Haar unitary \(u\), obtained for example by successive equal splits in a diffuse maximal abelian subalgebra.
Such a subalgebra is diffuse since any atom in it would have a scalar corner by maximality.
For the equal splits a projection in a diffuse abelian algebra contains nonzero projections of arbitrarily small trace by bisection into nonzero parts and keeping the smaller.
A maximal subprojection of trace at most any specified value between zero and the given trace, obtained by normality and chains, therefore attains that value.
The powers \(u^j\) tend weakly to zero as \(j\to+\infty\), by orthogonality in the trace Hilbert space.
In \(L^2(N)\ominus L^2(M)\) the reduced words with a fixed positive number of centered projection letters have the two outside \(L^2(M)\) factors, with centered internal letters.
Conjugation by \(u^j\) multiplies the first factor on the left and the last on the right, so it tends weakly to zero on each such space and then on their sum.
A central element must therefore be in \(M\), using the [trace conditional expectation](../literature/pdf/AP18.pdf#page=146).
A centered element of \(M\) commuting with \(p\) is zero since its products in both orders with \(p-\eta\) are orthogonal with equal norm \(\|p-\eta\|_2\) times its own.
This proves factoriality, and \(M\) is diffuse.

Use the corner with unit \(\operatorname{diag}(1,p)\) in two-by-two matrices over the enlarged algebra.
Use the summed trace divided by \(1+\eta\).
Tensor with a second copy of \(B\) with its tracial state to put a copy of the original tuple on the added corner.
The first tuple of our final coupling is
\[
                        \widetilde X_i
                       =\operatorname{diag}(X_i\otimes1,p\otimes X_i).
\]
Its law is unchanged.
The new tuple \(Z\) lives in the corner over \(N\) tensored with \(1\), which we suppress.
Choose a circle scalar \(\lambda\) with zero spectral mass for \(Y_1\).
Set, for \(0<c<1\) and \(s=(1-c^2)^{1/2}\),
\[
 \begin{split}
   Z_1&=\operatorname{diag}(Y_1,\lambda p),\\
   Z_2&=\begin{pmatrix}1-p+cp&-sp\\ sp&cp\end{pmatrix}
               \operatorname{diag}(Y_2,p),\\
   Z_i&=\operatorname{diag}(Y_i,p)\qquad(3\le i\le d).
 \end{split}
 \tag{5}
\]
These are unitaries.
The spectral projection of \(Z_1\) at \(\lambda\) gives the added corner.
The large compression of \(Z_2\) has unitary polar part \(Y_2\), and its left modulus gives \(p\).
Thus the large corner of the generated algebra contains \(N\).
The upper right entry of \(Z_2\) gives the partial isometry connecting all of the added corner to \(p\) in the large corner.
Multiplication gives the full corner over \(N\), so \(Z\) generates a \(\mathrm{II}_1\) factor.

For every coordinate the error from \(\widetilde X\) to \(Z\) is at most \((c_i+3\eta)/(1+\eta)\), by changing the large block, the added block and then using a rotation supported on trace \(2\eta\) before normalization.
Here \(c_i\) is the cost in part 1.
For any budgets satisfying (3) distribute total cost \(a(X)\) underneath them, let \(\eta\) tend to zero and cap the bounds at one.
This proves sufficiency in the closure and (2) gives necessity.
The rotations at the last step change each word moment by a quantity tending to zero, since an operator of norm at most two and rank \(\epsilon\) has trace norm at most \(2\epsilon\).
The added diagonal block has vanishing weight and the changes in part 1 can be taken arbitrarily small in norm.
Thus one can impose convergence of word moments as well.

### The two closure assertions

For \(a(X)=0\), (5) with \(Y=X\) gives couplings of arbitrarily small total rank cost.
For a fixed matrix of words, telescoping each word, including its inverse letters, bounds its rank change by the sum of its word lengths times the total cost.
Thus all such matrices converge in rank value, also for arbitrary finite complex linear combinations.
Conversely each expression \(b_\pi\) is continuous in those rank values and vanishes on \(\mathrm{II}_1\) laws.
Use [C849](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law) for trace extremality and [C991](Yin_C_A0991_v1.md#consequences) for extremality of the pullback matrix rank.
This proves part 3.

## Current assessment

[Selected decision](#decision-reviewed-rank-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:05 |
| status | open |
| reason | The rank cost formula, construction and closure assertions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Formula for the scaled matrix weights, exact costs with coordinate control and closure among tracial laws. |
| argument | [Argument](#argument) | Intertwiner kernel, common interval, the phase perturbation and a rotation on a free projection. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Tracial free product and reduced words over the scalars. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factoriality and trace extremality, with the finite dimensional diagonal calculation for comparison. |
| dependency | [C991](Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Factoriality implies extremality among all Sylvester ranks for the indicated image of the group algebra. |
| support | [AP18](../literature/pdf/AP18.pdf#page=45) | Matrix summands, weakly closed ideals, the bicommutant and conditional expectation as localized in the proof. |
| support | [ISV25](../literature/pdf/ISV25--arxiv-v2.pdf#page=3) | Corollary D on Wasserstein density for comparison only. |

### Decision reviewed-rank-cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:11 |
| status | proved |
| reason | I accept the exact rank costs for removing prescribed atoms and the closure with the stated coordinate budgets. The rotation argument yields infima without a claim of attainment on the boundary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Formula for the scaled matrix weights, exact costs with coordinate control and closure among tracial laws. |
| argument | [Argument](#argument) | Intertwiner kernel, common interval, the phase perturbation and a rotation on a free projection. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Tracial free product and reduced words over the scalars. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factoriality and trace extremality, with the finite dimensional diagonal calculation for comparison. |
| dependency | [C991](Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Factoriality implies extremality among all Sylvester ranks for the indicated image of the group algebra. |
| support | [AP18](../literature/pdf/AP18.pdf#page=45) | Matrix summands, weakly closed ideals, the bicommutant and conditional expectation as localized in the proof. |
| support | [ISV25](../literature/pdf/ISV25--arxiv-v2.pdf#page=3) | Corollary D on Wasserstein density for comparison only. |
| support | [AP18](../literature/pdf/AP18.pdf#page=80) | Lemma 5.3.6 and Corollary 5.3.8 for the classical factoriality argument given directly in the proof. |
| review | [R2389](../audits/reviews/Yin_R_A2389_v1.md#finding) | Independent verification of all formulas and both topologies, including simultaneous control of moments and descent of convex components to the algebraic image. |
