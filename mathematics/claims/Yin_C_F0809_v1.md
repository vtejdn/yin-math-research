---
author: Yin
---

# Sparse equations on small connected sets for centered Bernoulli letters

<a id="statement"></a>
## Local equations on a small exceptional set

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use fixed affine pencils
\[
  M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
  R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
  R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(D\) and \(Q\) have orders \(m\) and \(q\), respectively.
Use a free standard semicircular family \(s\) in a finite von Neumann algebra with a faithful normal tracial state, and assume \(Q(s)\) injective, using its affiliated inverse.
Take finitely many real symmetric letters with zero diagonal and independent strict upper entries, also independent between letters, with
\[
  W_j=a_j M_j+c_j I-c_j\mathbf 1\mathbf 1^{\mathsf T},\qquad
  a_j=(n p_j(1-p_j))^{-1/2},\qquad c_j=p_j a_j.                       \tag{1}
\]
The \(M_j\) are the symmetric indicator matrices with zero diagonals, of probabilities \(p_j=p_{j,n}\) constant over the pairs of each letter.
Suppose \(p_j\le1/2\) and
\[
        d=d_n\le n p_j\le C_0 d,\qquad d\longrightarrow\infty .
\]
The original normalized variances are \(1/n\), and (L-off) follows from the uniform entry bound \(d^{-1/2}\).
No rate of divergence is required and the sizes may be coupled arbitrarily.

We give a sufficient [local test](#test) for almost sure weak convergence of the empirical eigenvalue probabilities of \(R_n\) to the Brown probability of \(R_\infty\), using algebraic multiplicities, weights \(1/(mn)\) and normalized free output trace.
It also gives weak convergence of the means and almost sure convergence in every finite local \(L^v\), \(1\le v<\infty\), of potentials centered by their respective unit disk averages.
Every positive finite moment of the corresponding disk norm error goes to zero.
The test allows arbitrary fixed flags, including repetitions, arbitrary extensions and noiseless factors.
It uses only the sizes with \(d<8\log n\).
At the other sizes [the signed comparison](Yin_C_F0659_v1.md#statement) applies with \(v_n=4\log n,\ \alpha_n=4\log n/n\), since the smaller mass is \(p_j\) and the two atoms are separated by at least \(1/\sqrt n\).

The point of the test is that it deals with the **kernel** of a sparse equation on at most
\[
                    L_n=\lceil 400\log n/d\rceil                      \tag{2}
\]
sites, even when the dense part of (1) transports a contribution from one site to every other site.
The test does not settle all the homogeneous centered laws.
A development agent for Yin obtained the local kernel equations and their joint cancellation test on 2026-12-27.

<a id="graph"></a>
## Separating the sites which have no usable exterior equation

Assume henceforth \(d<8\log n\).
Write
\[
  g=n/(\log n)^6,\qquad
  \lambda_n=\min(\log n,d/2),\qquad
  t_n=\sqrt{\lambda_n},\qquad a_n'=\lceil n e^{-t_n}\rceil .
\]
Use the graph \(G\) of all the successes, counting separate colors where indicated.
Let \(G^2\) join distinct vertices at \(G\)-distance one or two.
Write \(N_r(S)\) for the vertices at \(G\)-distance at most \(r\) from \(S\), including \(S\).
Fix any constant \(K\).
Almost surely eventually, the following properties hold for **all** \(S\) of size at most \(K a_n'\).

* The number of internal edges, counting colors, is at most \(10|S|\).
  At most \(30|S|\) incidences from \(S\) to exterior vertices have exterior endpoint of degree at least two into \(S\), again counting colors.
* If \(S\) is connected in \(G^2\) and \(|S|\ge L_n\), fewer than \(|S|/4\) of its vertices have degree at most \(400\) in at least one of the letters.
  This degree counts neighbors anywhere in that letter.
* At every fixed radius \(r\) the maximum of \(|N_r(S)|\) is \(o(n)\).
  The maximum degree in the whole graph is \(O(\log n)\).

For the first assertion set \(s=|S|\ge1\).
The probability cost of finding \(10s\) internal edges in a prescribed \(S\) is at most \((Csd/n)^{10s}\), by the binomial coefficient bound and independence.
If the second count exceeds \(30s\), pair the edges at each exterior endpoint into disjoint pairs, omitting at most one edge there.
Since \(\lfloor h/2\rfloor\ge h/3\) for \(h\ge2\), this supplies \(10s\) pairs using distinct edges with color.
There are at most \(C n s^2\) possible pairs, so the union bound restricted to such disjoint choices costs at most
\[
                   \binom{\lfloor C n s^2\rfloor}{10s}
                                (C_0 d/n)^{20s}\le (C' s d^2/n)^{10s}.
\]
Multiply both bounds by \((en/s)^s\).
For \(s\le\sqrt n\) each resulting bound is at most \(n^{-3s}\) eventually.
For larger sizes the bounds are summable as well, since \(s/n\le 2K e^{-t_n}\) and \(\log(2+d)=o(t_n)\).

For connectivity in \(G^2\), use a spanning tree on \(S\) in that graph and add at most \(s-1\) intermediate vertices to realize its edges.
The enlarged set of size \(r\in[s,2s]\) is connected in \(G\).
Its choices, the choices of \(S\) within it, a spanning tree with colors and the probability of its edges cost together at most
\[
                       \binom nr 2^r r^{r-1}(C d/n)^{r-1}
                           \le n\exp(C' r\log(2+d)).
\]
For \(r=1\) use the empty tree.
For larger sets the least vertex may serve as root, and each other vertex specifies its parent among at most \(r\) choices.
Specify at least a quarter of \(S\) as low degree and one witnessing color at each of these sites, at cost \(\exp(O(s))\).
For each such vertex use only edges to the complement of the enlarged set.
They are independent across the specified vertices and independent of all tree edges.
The probability that the specified color gives at most \(400\) such neighbors is at most \(e^{-d/2}\) eventually, by summing the first \(401\) binomial probabilities, using \(r=o(n)\).
Thus the total probability over \(s\ge L_n\) in the stated range is at most
\[
                           \sum_{s\ge L_n} n e^{-ds/16}
\]
eventually, a summable bound.
The neighborhood assertion follows by the [degree estimate on the support graph](Yin_C_F0800_v1.md#graph) applied to the success graph, whose mean degrees are \(O(d)\).
Equivalently, on sets of size \(s\ge a_n'\) the exponential moment at one and a union bound over the sets give simultaneous one-step growth at most \(C(1+t_n+d)\) eventually.
Pad smaller sets and iterate a fixed number of times.
The same exponential moment bound on a single row gives the maximum degree assertion by taking a sufficiently large multiple of \(\log n\).

Call an exterior edge from \(h\in S\) private if its exterior endpoint has just that edge into \(S\), counting colors.
In each round delete every \(h\) having a private edge in **each** color.
For any component \(S_0\) of \(S\) in \(G^2\), privacy at a vertex of \(S_0\) is the same when tested on \(S_0\) or \(S\).
Indeed an edge to another component would join the components, and a shared exterior neighbor would do so as well.
If \(|S_0|\ge L_n\), the two incidence bounds on \(S_0\) show that at most \(50|S_0|\) directed incidences from it are internal or nonprivate.
Apart from the fewer than \(|S_0|/4\) low degree vertices, a vertex surviving the deletion needs at least \(400\) such incidences.
Thus fewer than half of a large component survive.
No components merge when deleting vertices in the fixed \(G^2\).
Consequently after \(1+\lceil\log_2 n\rceil\) rounds all remaining components have size less than \(L_n\).
This assertion holds for sets selected from all the data.

<a id="test"></a>
## A sufficient local test for arbitrary fixed flags

Use the [signed three-group system](Yin_C_F0659_v1.md#slots), the [channel spaces and substitutions of the graph test](Yin_C_F0800_v1.md#paths) and the [joint flag and level conventions](Yin_C_F0628_v1.md#statement).
This includes the usual regular compact charts of a fixed finite extension and the finite further exclusions in each use.
One can also take the changed three-group pencil of the [kernel border identity (1)](Yin_C_F0660_v1.md#statement) under its hypotheses on the two outer pencils, the changes and their images, replacing its marked rank or action hypothesis here.
Use its [common middle flag](Yin_C_F0660_v1.md#bases) for the changed and original systems.
Work in the doubled orientation with signs positive.
For each nonconstant orbit use a common mark active on it, with \(N_*\) the doubled marked coefficient and \(N_j\) all the doubled coefficients, including the drift \(N_0\).
An empty nonconstant list already gives the conclusion by the [empty comparison](Yin_C_F0627_v1.md#assembly).

Let \(\mathscr R\) be the channel algebra of the input actions and \(\mathcal V\) its stable noise ideal.
Use \(\mathcal T\) for the stable maps from output to input and \(P\) for the sum of the nonconstant output selectors.
Use the [ideal identities (S4)–(S5)](Yin_C_F0653_v1.md#flip).
Fix bases \(A_\nu'\) of \(N_*\mathcal V\) and \(C_\mu'\) of \(N_*\mathcal T\).
In the actual solution stacks \(S_i\) repeat channel maps on the copies and let \(\rho\) be an arbitrary complex row on the stack.
Use column notation for the evaluations
\[
  Y_i=(\rho A_\nu' S_i)_\nu,\qquad
  C_\mu' N_j=\sum_\nu (D_j)_{\mu\nu} A_\nu',\qquad
  f_i=(\rho C_\mu' b_i')_\mu ,
\]
where \(b_i'\) are the masked middle forces in [equation (5) of the graph test](Yin_C_F0800_v1.md#paths).
Thus \(P b_i'=b_i'\) and on **all** sites
\[
                     D_0Y_i+\sum_{j,h} W_{j,ih}D_jY_h=f_i.             \tag{3}
\]
Here and below sums over letters without the drift run over \(j>0\).
The stack of \(D_j,\ j>0\), is bounded below on regular compact sets, since \(\mathcal V=\sum_j\mathcal T N_j\) by [the stable factorization (2)](Yin_C_F0657_v1.md#forcing).
No square condition on the individual \(D_j\)'s is needed.

Choose a fixed row polynomial \(\mathcal D\) in the letters, acting on site arrays of this width, such that
\[
                      \rho N_* S_i=(\mathcal D(W)Y)_i.                \tag{4}
\]
Such a polynomial exists by [the finite expansion (4)–(5) in the graph test](Yin_C_F0800_v1.md#paths), using every letter.
Indeed expand \(N_*\) starting at \(\mathcal L_0=N_*\mathcal V\), allowing \(H N_0\) whenever \(H P=0\) and the terms \(H N_j\) have already been obtained.
The downward induction on the powers of the noise ideal gives membership after a bounded number \(R\) of steps.
In this construction each \(H N_0 S_i\) is the negative sum of the \(H N_j S_h\) with weights \(W_{j,ih}\).
Take \(R\) at least the degree of the resulting polynomial.
We give a second way to make this expansion [below](#shorter).

For \(T\subseteq[n]\) let \(I_T\) insert its site coordinates, with the appropriate channel multiplicity.
Put \(\widetilde W_j=a_j M_j+c_j I\) and \(D_c=\sum_j c_j D_j\).
On columns supported on \(T\) use the rectangular matrix
\[
    \mathcal B_T=(D_0\otimes I+\sum_j D_j\otimes\widetilde W_j)I_T .   \tag{5}
\]
The output rows used in (5) lie in \(N_1(T)\), including the exterior rows.
For the following sufficient test, work almost surely eventually, on each regular compact set up to area going to zero.
Require a fixed deterministic \(w_n=o(g),\ w_n\ge0\), such that for every nonempty \(G^2\)-connected set \(T\) of size at most \(L_n\) we have
\[
 \begin{split}
  &\|\mathcal B_T^\dagger\|\le e^{w_n},\\
  &(\mathcal D(W) I_T \varphi)_i=0
                  \qquad(\varphi\in\ker\mathcal B_T,\ i\notin N_R(T)).
 \end{split}                                                         \tag{6}
\]
The second line is a test of the **original** centered evaluation of \(\mathcal D\).
For example it suffices to check this with \(\mathcal D(W)-\mathcal D(\widetilde W)\) vanishing on the whole indicated kernel, since \(\mathcal D(\widetilde W)\) propagates by at most \(R\) steps.
More explicitly, expand a word on \(I_T\varphi\) and examine the first occurrence of \(-c_j\mathbf 1\mathbf 1^{\mathsf T}\), reading from the right.
The terms without such an occurrence vanish off \(N_R(T)\).
For the other terms one needs only sums over sites of the applications of shorter sparse words to \(I_T\varphi\), followed by an application to the constant site vector.
This can use cancellations between the words.
A full column rank test on (5) with the same least stretch bound dispenses with the second line of (6).

**Proposition.**
With (6) on each required tuple, the [spectral conclusions](#statement) follow.
No further rank assumption on the mean directions is made.

<a id="peel"></a>
### Controlling the actual solutions

In (1) the smaller atom has mass \(p_j\), so condition (1) of [the order statistic argument](Yin_C_F0800_v1.md#conditions) holds with \(v_n=4\log n,\ \lambda_n,t_n\) as above, \(c=1/2\) and no exceptions.
We do not apply its support condition to the actual letters.
Use the [two quantiles (7)](Yin_C_F0800_v1.md#quantile), [the selection by minors (10)](Yin_C_F0800_v1.md#selection) and [the uniform projected force estimate (D)](Yin_C_F0801_v1.md#projected).
Their proofs through these estimates use no support condition away from the diagonal.
At a good level on the selected disk, write
\[
                      M(\rho)=\max_{k\le r}
                                 |\rho A_{\nu_k}' S_{h_k}|,
\]
with zero for the empty list.
On a stack of fixed height \(d_0\), the common exceptional set \(E\) of the selection has size at most \((2d_0+1)a_n'\).
It is fixed on the retained part of that disk.
The estimates give, for every \(\rho\),
\[
             \|Y_i\|\le C e^{g/10^4}M(\rho)\quad(i\notin E),
       \qquad \|f_i\|\le C e^{g/7000}M(\rho)\quad(i\in[n]).             \tag{7}
\]
The force estimate here uses the common middle probes on all ordinary nonreserved rows.
For the changed pencil the [same raw forces and original slots](Yin_C_F0660_v1.md#options) are available.
In particular its outer Gaussian border still vanishes on the pure middle solutions.
The projection in the force estimate discards the ranges of the actual rectangles from \(E\), of total dimension at most the number of letters times \(|E|\), regardless of the constant entries in those rectangles.

Rewrite (3) as
\[
     (D_0+D_c)Y_i+\sum_{j,h}a_j M_{j,ih}D_jY_h=f_i+v,\qquad
                         v=D_c\sum_h Y_h.                            \tag{8}
\]
Use any site outside \(N_1(E)\), which exists eventually by the graph bounds.
All terms on the left satisfy (7) there, and consequently \(\|v\|\le n^{C} e^{g/7000}M(\rho)\).
This step controls the single common vector appearing in the stable equations.
There may be other contributions of the means in (4).

Apply the preceding deletion process to \(E\).
If all \(Y\) outside the current set are bounded by \(B\ge n^{C}e^{g/7000}M(\rho)\) with \(C\) sufficiently large, a private edge of color \(j\) into \(h\) gives \(\|D_jY_h\|\le n^{C'} B\) by (8) on its exterior row.
Indeed all other terms there are already bounded and \(a_j^{-1}\le\sqrt n\).
At a deleted \(h\) the lower bound on the stacked \(D_j\)'s therefore bounds \(\|Y_h\|\) with a polynomial loss.
After \(O(\log n)\) rounds the total loss is \(\exp(O((\log n)^2))\).
Call the remaining set \(E_0\), with components \(T\) in \(G^2\) of sizes below \(L_n\).
Their neighborhoods \(N_1(T)\) are pairwise disjoint.
On \(N_1(T)\) the other components thus contribute nothing to the left side of (8).
It follows that
\[
                \|\mathcal B_T (Y|_T)\|
                       \le e^{g/7000+O((\log n)^2)}M(\rho).
\]
In this expression \(Y|_T\) denotes the restriction before applying \(\mathcal B_T\).
By (6) we may write
\[
            Y=Y^{\rm bd}+\sum_T I_T\varphi_T,\qquad
             \varphi_T\in\ker\mathcal B_T,\qquad
             \|Y^{\rm bd}\|\le e^{g/7000+o(g)}M(\rho).                 \tag{9}
\]
Indeed use the orthogonal projection onto each kernel and the pseudoinverse bound on its orthogonal complement.
All estimates include \(M(\rho)=0\), in which case every asserted bound by a multiple of \(M(\rho)\) is an exact vanishing.

The fixed polynomial \(\mathcal D(W)\) has at most polynomial norm on the compact set.
By (6) and (9),
\[
             |\rho N_* S_i|\le e^{g/3000} M(\rho)
                              \qquad(i\notin N_R(E)).                \tag{10}
\]
There are only \(o(n)\) excluded centers by the graph bound.
Duality exactly as [after (D) for the projected forces](Yin_C_F0801_v1.md#projected) gives common coefficients expressing \(N_* S_i\) by the selected vectors \(A_{\nu_k}' S_{h_k}\), with sum of absolute coefficients at most \(e^{g/3000}\).
Factoring the latter maps through \(\mathcal V=\sum_j\mathcal T N_j\) gives the [reproduction (11) of the sparse comparison](Yin_C_F0800_v1.md#matching) with its original cost.

<a id="transfer"></a>
### Use on the disks and the original evaluation

Use (6) as a simultaneous test on the original sample, prior to choosing any sections of the sampling experiment.
For a chart, discard disks with more than a prescribed small relative area of failure of that test.
The total area of discarded disks goes to zero by the bounded overlap and the area hypothesis of (6).
Take the prescribed fraction below the allowances for the two alternatives and the original disk tests, decreasing it for each fixed target error.
Impose this disk condition, the graph tests and the probe estimates for the actual member in the joint event of disk failure and goodness at the designated point.
The additional tests involve no conditions on the returned samples beyond membership in that joint event.
In particular the exceptional vertices need not be enumerated or shared over the Boolean cube.

The [matching and transfer of the sparse comparison](Yin_C_F0800_v1.md#matching) now apply.
The independent marks still use their original laws on the full product.
For each normalized row the extra \(o(n)\) centers are absorbed in the tolerance of [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) after the packet parameters are fixed.
The common equations in [the mixed derivative calculation](Yin_C_F0636_v1.md#statement) and the second prescriptions have no new rows.
For the changed pencil use [the two systems in the same middle flag](Yin_C_F0660_v1.md#bases) and the [common signed transfers there](Yin_C_F0660_v1.md#options), which require precisely this reproduction of the actual solutions when using the concentration variant.
Thus the determinant and final compression are those for the stated Moore–Penrose convention.
The almost sure integration of the joint failure probabilities uses only the original summable bounds and eventual tests, as in [the disk argument](Yin_C_F0637_v1.md#heights).
This proves the proposition.

<a id="joint"></a>
### Cancellation between different components

There is a weaker test involving only boundedly many of the small components at a time.
Let \(b\) be the number of rows of \(D_c\).
Use the same connected sets \(T\) as in (6) and put
\[
               C_T\varphi=D_c\sum_{h\in T}\varphi_h .
\]
For \(1\le k\le b+1\) take sets \(T_1,\ldots,T_k\) at pairwise \(G\)-distance greater than two and \(S=\bigcup_jT_j\).
On their direct sum impose
\[
 \left\|\pi_{N_R(S)^c}\mathcal D(W)
                      \sum_{j=1}^k I_{T_j}\varphi_j\right\|
             \le e^{w_n}\left\|\sum_{j=1}^k C_{T_j}\varphi_j\right\|,
                  \qquad \varphi_j\in\ker\mathcal B_{T_j}.             \tag{J}
\]
Here \(\pi_{N_R(S)^c}\) retains the indicated site coordinates.
Then (J) can replace the second line of (6), without changing the first line.

Indeed (J) with the same bound holds for every finite number of such sets.
To see this retain a list of at most \(b\) sets whose \(C_T(\ker\mathcal B_T)\) together span the sum of all these images.
Choose them by adjoining a set only when the dimension increases.
On the retained sets the observations projected off \(N_R(S)\) for the **whole** union factor through the sum of the \(C_T\)'s by (J), with induced operator norm at most \(e^{w_n}\).
An empty retained list uses the zero map on the zero space.
For each remaining component use (J) on it together with the retained list, projecting again off the larger neighborhood.
Each of its observations equals the image under that same induced map, by subtracting any representation of its \(C_T\) value on the retained list.
This proves the assertion, including when every \(C_T\) image is zero.
In (9) the sum of the \(C_T\varphi_T\) equals \(v-D_c\sum_h Y^{\rm bd}_h\), bounded by \(e^{g/7000+o(g)}M(\rho)\) by (8)–(9).
Thus (10) still follows.

For these estimates the kernel implication underlying (J) is sharp for the reduced equations (3) considered by themselves.
If some indicated \(\varphi_j\) have vanishing total \(C_{T_j}\) value and a nonvanishing left side, then \(Y=\sum_j I_{T_j}\varphi_j\) solves (3) with zero force on **all** sites by (5) and (8).
It vanishes outside \(S\) while its observation (4) is nonzero outside \(N_R(S)\).
This need not be the observation of a lift to the full physical solution stack.

Under the [algebraic bounds below](#algebraic), testing the exact implication for zero right side over the level field suffices for (J).
For each list stack the individual equations (5) in separate output slots, and add the rows of the sum of the \(C_T\)'s.
The full observation in (J) kills the kernel of this stack by the implication.
Its operator norm before restricting to the kernels is at most polynomial, and the same minor bound as below applies to the augmented matrix, of input width \(O(\log n)\).
It gives (J) by applying the pseudoinverse to the stack on \((\varphi_1,\ldots,\varphi_k)\), increasing \(w_n\) by \(O(\log n)\) as needed.
There are still only \(n^{O(\log n)}\) such lists.

<a id="algebraic"></a>
### A size bound for nonzero singular values with algebraic data

The first line of (6) has a simple verification in the following case.
Suppose the entries of the fixed \(D_j\)'s are algebraic functions of \(z\) defined over the algebraic numbers.
Suppose also that the \(a_j,c_j\) lie at each size in a number field of bounded degree with a common positive integer denominator at most \(\exp((\log n)^C)\) making them algebraic integers, and that all their conjugates are at most \(\exp((\log n)^C)\) in modulus.
These bounds hold for probabilities rational of polynomial height, by clearing the denominators inside and outside the square roots in (1).
The field and the denominator may vary with size.

As in [the primitive element and field norm calculation](Yin_C_F0423_v1.md#curve), fix a primitive element \(t\) for the function field over a fixed number field extended by \(z\), enlarging the number field by a fixed amount if necessary.
Use a minimal polynomial of \(t\) over \(\overline{\mathbb Q}(z)\), with all its coefficients included after clearing denominators.
One can first take the extension over \(\overline{\mathbb Q}(z)\) generated by the entries and then include the finitely many algebraic constants in their representations and this polynomial.
Use polynomial representatives in \(z,t\) for the entries after clearing fixed scalar denominators in \(z\).
Remove the fixed zeros of these denominators and of the leading coefficient and discriminant from the compact chart.

For a fixed \(T\), take a nonzero minor of maximal generic order in (5), using the empty one at rank zero.
Its order is \(O(\log n)\).
After the clearings above and the corresponding power of the changing integer denominator, its numerator is a polynomial \(B(z,t)\) of degree \(O(\log n)\), with algebraic integer coefficients after also clearing a fixed denominator per entry.
All conjugate coefficients have modulus at most \(\exp((\log n)^{C'})\) for a fixed \(C'\).
This follows by expanding the determinant, even charging a factorial for the permutations.
Write \(M_t\) for the fixed multiplication matrix of \(t\) on the power basis, and \(d_{\rm cl}(z)\) for a polynomial clearing its denominators so that both \(d_{\rm cl}\) and \(d_{\rm cl} M_t\) have algebraic integer coefficients.
Use the determinant of \(B(z,M_t)\), multiplied by \(d_{\rm cl}(z)\) to the power \((\deg_t B)\dim M_t\).
Here \(\dim M_t\) denotes its order.
This is a nonzero polynomial in \(z\).
Indeed the selected minor is nonzero in the field, so multiplication by its cleared numerator has an inverse given by the reciprocal element.
Expansion of this determinant after multiplying out the fixed multiplication matrices gives the same kind of conjugate coefficient bound, with possibly larger \(C'\), and degree at most \((\log n)^{C'}\).
Its leading coefficient has modulus at least \(\exp(-(\log n)^{C''})\), by the nonzero integer field norm and the bounded field degree after adjoining the fixed constants.

Off disks of radius \(e^{-n^{1/4}}\) around the roots, the resulting lower bound on the modulus of that polynomial is \(e^{-o(n^{1/3})}\).
On the compact set all roots in \(t\) of the fixed defining polynomial are bounded.
The evaluation matrix on the distinct roots is Vandermonde and diagonalizes \(M_t\).
The resulting product formula for that determinant bounds the other factors and the clearing powers by \(\exp((\log n)^{C'''})\).
This gives a lower bound \(e^{-o(n^{1/3})}\) for the chosen minor on each branch after undoing the clearings.
There are at most \(n^{O(\log n)}\) sets to consider on the given sample.
Their excluded disks have total area tending to zero.
The upper bound on the matrix norm is polynomial in \(n\), so bounding the other singular values in the minor gives the first line of (6) with \(w_n=n^{1/3}\).
Indeed the product of the largest singular values up to the order of the minor dominates its modulus by the exterior power norm.
This argument also works for a fixed number of other finite channel systems of the same form.

<a id="shorter"></a>
## Using only part of the local equation

It is often unnecessary to solve the whole system (5).
We record a variant of the argument so that the local condition can be checked on the actual kernel equations alone.

Work with the same marked tuple, stacks and \(\rho\).
Use scalar evaluations
\[
          v_{i,\ell}=\rho B_\ell S_i,\qquad B_\ell\in N_*\mathcal V ,
\]
where the list of maps is fixed over the field.
Suppose on the actual columns that \(v_i=(v_{i,\ell})_\ell\) solves a fixed system
\[
                  H_0 v_i+\sum_{j,h} W_{j,ih}H_j v_h=0,\qquad
                   \max_{j>0}\|H_j x\|\ge c\|x\|                     \tag{11}
\]
with \(c>0\) on the compact set.
Take a fixed map \(D'\) on these columns.
A sufficient condition for a bound on \(D'v_i\) even at the exceptional sites is the following local inequality.
For \(T\) as in (6) use the **principal** square of each sparse letter \(\widetilde W_{j,T,T}\) and put
\[
                   H(T)=H_0\otimes I_{|T|}
                       +\sum_j H_j\otimes\widetilde W_{j,T,T},
\]
where \(I_{|T|}\) is the identity on the sites in \(T\).
Require for all columns \(x\) on \(T\) that
\[
                 \|(D'\otimes I_{|T|})x\|
                              \le e^{w_n}\|H(T)x\|,\qquad w_n=o(g).    \tag{12}
\]
No injectivity on \(\ker D'\) is required.
For example under the algebraic bounds just given it suffices to have the corresponding kernel inclusion over the level field, by the nonzero minor argument on these principal systems.

In fact the good-site bound in (7) holds also for \(v\), by the bounded expansions of \(B_\ell\) on the compact set.
Apply (8) and the deletion proof to (11), with \(H_j\) in place of \(D_j\) and zero forcing.
On each final component the right side for the principal system \(H(T)\) is bounded by \(e^{g/7000+o(g)}M(\rho)\), since it uses just the common vector as in (8) and the controlled sites outside the components.
Consequently
\[
                \|D'v_i\|\le e^{g/7000+o(g)}M(\rho)
                                                \qquad(i\in[n]).      \tag{13}
\]
The same proof uses a full restricted equation at a component, as in (5), if (12) is verified with the exterior rows retained.
In particular one can use (13) for several different lists and with different \(D'\)'s.
Only terms of the finite expansion requiring all-site bounds need these estimates.
In each use the remaining terms must still give (10) for the actual stack.

## Current assessment

[Selected decision](#decision-local-equations-reviewed)

## Assessment history

### Decision local-equations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:33 |
| status | open |
| reason | The proposed local test removes exceptional sites with private edges and bounds the residue by kernel equations on small connected sets. The joint cancellation criterion, height estimates and transfer to the true singular system need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local test](#statement) | All-size convergence on centered sparse inputs under the local conditions below. |
| support | [Kernel hypotheses](#test) | Original and changed systems, stable observation, connected components and the two conditions (6). |
| argument | [Deletion](#graph) | Simultaneous bounds on the colored support graph and sizes of residual components. |
| argument | [Local equations](#peel) | Control of actual solutions modulo the kernels and off the exceptional neighborhoods. |
| argument | [Transfer](#transfer) | Before and after the selection on the disk, including the alternative border. |
| support | [Joint test](#joint) | Cancellation through the sums on boundedly many components and scope of the kernel obstruction. |
| argument | [Heights](#algebraic) | Algebraic sufficient bounds off small area by multiplication on the field. |
| support | [Reduced observations](#shorter) | Testing only the components requiring an estimate on every site. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence convergence on singular samples. |
| dependency | [the signed comparison](Yin_C_F0659_v1.md#statement) | Large expected degrees with the stated thresholds. |
| dependency | [degree estimate on the support graph](Yin_C_F0800_v1.md#graph) | Neighborhood growth on the graph of successes. |
| dependency | [signed three-group system](Yin_C_F0659_v1.md#slots) | Border, physical systems and unprojected slots used to define the forces. |
| dependency | [the finite expansion (4)–(5) in the graph test](Yin_C_F0800_v1.md#paths) | Channel actions, finite expansion and the masked forced equations. |
| dependency | [joint flag and level conventions](Yin_C_F0628_v1.md#statement) | Strict flags, signed conventions and regular compact sets. |
| dependency | [kernel border identity (1)](Yin_C_F0660_v1.md#statement) | Hypotheses and equations for the changed outer pencils. |
| dependency | [the two systems in the same middle flag](Yin_C_F0660_v1.md#bases) | Common middle flag and analysis of the corresponding determinant. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Conclusions for an empty list of active orbits. |
| dependency | [ideal identities (S4)–(S5)](Yin_C_F0653_v1.md#flip) | Combined orientations and their stable ideals. |
| dependency | [the stable factorization (2)](Yin_C_F0657_v1.md#forcing) | Lower bound on the positive-letter stack on the reduced equations. |
| dependency | [the order statistic argument](Yin_C_F0800_v1.md#conditions) | Capped concentration without the support condition on the centered entries. |
| dependency | [two quantiles (7)](Yin_C_F0800_v1.md#quantile) | Two nonextreme order statistics at the stated parameters. |
| dependency | [the selection by minors (10)](Yin_C_F0800_v1.md#selection) | Common selection of sites on the disk before the support calculation. |
| dependency | [after (D) for the projected forces](Yin_C_F0801_v1.md#projected) | Bound (D) for the actual forced columns at every site and dual representation. |
| dependency | [common signed transfers there](Yin_C_F0660_v1.md#options) | Concentration variant for changed pencils using the same middle sources. |
| dependency | [matching and transfer of the sparse comparison](Yin_C_F0800_v1.md#matching) | Reproduction (11), allowance on center failures and transfer on the original samples. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Kernel test permitting a small loss of centers depending on the row. |
| dependency | [the mixed derivative calculation](Yin_C_F0636_v1.md#statement) | Mixed cancellation with unchanged equations and deletions. |
| dependency | [the disk argument](Yin_C_F0637_v1.md#heights) | Integration of summable joint failure estimates with eventual auxiliary conditions. |
| dependency | [the primitive element and field norm calculation](Yin_C_F0423_v1.md#curve) | Primitive element representation and product of evaluations, here with bounds on the changing algebraic constants. |

### Decision local-equations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:39 |
| status | proved |
| reason | The independent review verifies the simultaneous graph bounds, the actual forced equations modulo the local kernels, cancellation across components and the restricted observation variant. A violation on the reduced equations alone need not lift to a physical solution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local test](#statement) | All-size convergence on centered sparse inputs under the local conditions below. |
| support | [Kernel hypotheses](#test) | Original and changed systems, stable observation, connected components and the two conditions (6). |
| argument | [Deletion](#graph) | Simultaneous bounds on the colored support graph and sizes of residual components. |
| argument | [Local equations](#peel) | Control of actual solutions modulo the kernels and off the exceptional neighborhoods. |
| argument | [Transfer](#transfer) | Before and after the selection on the disk, including the alternative border. |
| support | [Joint test](#joint) | Cancellation through the sums on boundedly many components and scope of the kernel obstruction. |
| argument | [Heights](#algebraic) | Algebraic sufficient bounds off small area by multiplication on the field. |
| support | [Reduced observations](#shorter) | Testing only the components requiring an estimate on every site. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence convergence on singular samples. |
| dependency | [the signed comparison](Yin_C_F0659_v1.md#statement) | Large expected degrees with the stated thresholds. |
| dependency | [degree estimate on the support graph](Yin_C_F0800_v1.md#graph) | Neighborhood growth on the graph of successes. |
| dependency | [signed three-group system](Yin_C_F0659_v1.md#slots) | Border, physical systems and unprojected slots used to define the forces. |
| dependency | [the finite expansion (4)–(5) in the graph test](Yin_C_F0800_v1.md#paths) | Channel actions, finite expansion and the masked forced equations. |
| dependency | [joint flag and level conventions](Yin_C_F0628_v1.md#statement) | Strict flags, signed conventions and regular compact sets. |
| dependency | [kernel border identity (1)](Yin_C_F0660_v1.md#statement) | Hypotheses and equations for the changed outer pencils. |
| dependency | [the two systems in the same middle flag](Yin_C_F0660_v1.md#bases) | Common middle flag and analysis of the corresponding determinant. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Conclusions for an empty list of active orbits. |
| dependency | [ideal identities (S4)–(S5)](Yin_C_F0653_v1.md#flip) | Combined orientations and their stable ideals. |
| dependency | [the stable factorization (2)](Yin_C_F0657_v1.md#forcing) | Lower bound on the positive-letter stack on the reduced equations. |
| dependency | [the order statistic argument](Yin_C_F0800_v1.md#conditions) | Capped concentration without the support condition on the centered entries. |
| dependency | [two quantiles (7)](Yin_C_F0800_v1.md#quantile) | Two nonextreme order statistics at the stated parameters. |
| dependency | [the selection by minors (10)](Yin_C_F0800_v1.md#selection) | Common selection of sites on the disk before the support calculation. |
| dependency | [after (D) for the projected forces](Yin_C_F0801_v1.md#projected) | Bound (D) for the actual forced columns at every site and dual representation. |
| dependency | [common signed transfers there](Yin_C_F0660_v1.md#options) | Concentration variant for changed pencils using the same middle sources. |
| dependency | [matching and transfer of the sparse comparison](Yin_C_F0800_v1.md#matching) | Reproduction (11), allowance on center failures and transfer on the original samples. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Kernel test permitting a small loss of centers depending on the row. |
| dependency | [the mixed derivative calculation](Yin_C_F0636_v1.md#statement) | Mixed cancellation with unchanged equations and deletions. |
| dependency | [the disk argument](Yin_C_F0637_v1.md#heights) | Integration of summable joint failure estimates with eventual auxiliary conditions. |
| dependency | [the primitive element and field norm calculation](Yin_C_F0423_v1.md#curve) | Primitive element representation and product of evaluations, here with bounds on the changing algebraic constants. |
| review | [Independent review](../audits/reviews/Yin_R_F0813_v1.md#finding) | Independent review of local sparse kernels, component estimates and the spectral transfer. |
