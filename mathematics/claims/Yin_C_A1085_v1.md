---
author: Yin
---
# Unitary models obtained from products of unitary groups of bounded degree

An approximate solution can be tested after applying a representation of very large dimension.
A small change of the original matrices might then become large.
We construct each change as a bounded product of conjugates of the errors and their inverses.
The bound survives every group homomorphism, including tensor products of representations with arbitrarily large highest weights.

This project deduction was developed for Yin by a delegated researcher on 21 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) along [S33](../strategies/Yin_S_A0033.md#route).
It uses [C760](Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test) to estimate the distance to the projective solutions and [C1074](Yin_C_A1074_v1.md#representation-and-topology) to measure the spread of a relator at that distance.
The comparison covers infinite images and permits nonscalar relator errors in each block, beyond the [projective count in C645](Yin_C_A0645_v1.md#statement) and the [finite groups in C658](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group).

## Statement

Fix one of the following systems of generators \(S\), relator words \(R\) and test words \(T\).

* For either connected example of [C653](Yin_C_A0653_v1.md#statement) take the [line presentation of C644](Yin_C_A0644_v1.md#an-exact-condition-on-unrestricted-unitary-approximations), including the power relations \(s^\ell\) for the cyclic generators.
  Take \(T=S\).
* For the [triangles of C759](Yin_C_A0759_v1.md#triangle-relations-and-restriction-of-the-indices) take the edge labels as generators, the unmarked triangle words as \(R\) and the marked ones as \(T\).
  Use any nonempty subset of a translation matching at one point over a field with at least \(4096\) elements, or either of the [two specified grids](Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) with all their indicated marks.
  These are the three choices of [C760](Yin_C_A0760_v1.md#statement), before any tree normalization.

Take a finite nonempty family of integers \(n_i\ge1\), a group \(K\) and an arbitrary homomorphism \(\Phi\) as follows.
\[
 \prod_i SU(n_i)\ \le K\le\prod_i U(n_i),
 \qquad \Phi:K\longrightarrow U(d),\qquad d\ge1.
\]
For \(x\in K^S\) put \(X_s=\Phi(x_s)\).
With the normalized Hilbert--Schmidt norm \(\|a\|_2^2=\operatorname{tr}_d(a^*a)\), put
\[
 e(X)=\max_{r\in R}\|r(X)-I\|_2,\qquad
 b(X)=\max_{w\in T}\|w(X)-I\|_2.
\]
For every fixed \(B\ge1\),
\[
 \boxed{\quad \max_i n_i\le B\quad\Longrightarrow\quad
                       b(X)\le C_B e(X).\quad}                       \tag{1}
\]
The constant depends only on the chosen finite system and \(B\).
There is no bound on the number of factors, \(d\) or the representation, and no continuity assumption.
For the incidence systems (1) also holds when the generators permute orthogonal blocks, provided that on every block fixed by all generators the restricted tuple has the indicated form with the same bound \(B\).
No regular trace assumption is made.

### A bound allowing unbounded degrees

Let \(\delta(a)=\min_{|z|=1}\|a-zI\|_{\mathrm{op}}\).
Write \(x_i=(x_{s,i})_{s\in S}\) for the tuple in factor \(i\) and set
\[
 Z_n=\{y\in U(n)^S:\delta(r(y))=0\text{ for all }r\in R\},\qquad
 D_i=\min_{y\in Z_{n_i}}\max_{s\in S}\|x_{s,i}-y_s\|_{\mathrm{op}} .
\]
This is also the projective distance to the solution set, since arbitrary edge or generator phases preserve \(Z_n\).
In the incidence case \(D_i=\max_s\delta(x_{s,i})\).

For \(h\in U(n)\) let \(A_h=\operatorname{Ad}(h)-I\) on the Hilbert space of \(n\)-by-\(n\) matrices, where \(\operatorname{Ad}(h)(a)=hah^*\).
For \(D>0\) use the [quadratic observation of C1074, (2)](Yin_C_A1074_v1.md#representation-and-topology) with the normalized trace on \(M_{n^2}(\mathbb C)\),
\[
 \begin{split}
 W_D(h)&=W(I,D^{-2}A_h^*A_h)
       =\operatorname{tr}_{n^2}\big(A_h^*A_h(D^2I+A_h^*A_h)^{-1}\big)\\
       &=\frac{1}{n^2}\sum_{a,b=1}^n
           \frac{|\lambda_a-\lambda_b|^2}{D^2+|\lambda_a-\lambda_b|^2},
 \end{split}                                                         \tag{2}
\]
where the eigenvalues \(\lambda_a\) of \(h\) are counted with multiplicity.
Set
\[
 \alpha=\min\left(\{1\}\cup
     \left\{\max_{r\in R} W_{D_i}(r(x_i)):D_i>0\right\}\right)>0 .
\]
The positivity follows since a tuple at positive distance has a nonscalar relator.

There is a tuple \(y\in K^S\) with all \(y_i\in Z_{n_i}\) such that each \(y_s x_s^{-1}\) is a product of at most
\[
                 2|R|\left\lceil 12(\pi+1)/\alpha\right\rceil        \tag{3}
\]
conjugates in \(K\) of \(r(x)\) or \(r(x)^{-1}\), \(r\in R\).
The factors can be taken in pairs using the same relator once with each sign.
For \(\Lambda=\operatorname{lcm}_i n_i\) one has
\[
                b(X)\le C\,\frac{\Lambda}{\alpha}\,e(X),             \tag{4}
\]
where \(C\) depends only on the finite system.
One can replace \(\Lambda\) by \(1\) for both incidence systems and for the one-point matching and degree-four hyperplane grid in the [cubic-field test of C759, parts 1–2](Yin_C_A0759_v1.md#a-restriction-on-projective-approximations).
In the latter two cases the field at the one-point test or the base field of the degree-four extension must be \(\mathbb F_{p^3}\) for a prime \(p\ge4096\).

Thus for these systems with no \(\Lambda\) loss, if \(b(X)\ge c>0\) and \(C e(X)<c\), some factor has \(D_i>0\) and **all** its relator observations (2) at that scale are at most \(C e(X)/c\).
The degrees of such factors must tend to infinity along any such sequence with \(e(X)\rightarrow0\).
The test does not exclude arbitrary hyperlinear images in [C644](Yin_C_A0644_v1.md#an-exact-condition-on-unrestricted-unitary-approximations) or [C759](Yin_C_A0759_v1.md#remaining-unitary-question).

## Argument

### What the exact solutions force

For all the systems, a tuple in a sofic group with \(r=1\) for every \(r\in R\) satisfies \(w=1\) for every \(w\in T\).
In the incidence case every nontrivial image violates the integral determinant bound by [C653](Yin_C_A0653_v1.md#decision-reviewed-affine-images) and [C644](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients), whereas [sofic groups satisfy the bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
One can apply C644 directly in the target.
For the triangles the assertion is the [matching and grid comparison of C759](Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity).

In particular it holds for finite groups and for finite-dimensional unitary and projective unitary groups.
Use the defining representation of \(U(n)\) and the faithful conjugation representation of \(PU(n)\) on the matrix space.
The subgroup generated by the tuple in either linear group is residually finite by [Malcev's theorem](../audits/literature/Nic13/Yin_U001.md#nic13-u001).
Any failure would already occur in a finite image.
Thus \(w(y)\) is scalar for every \(y\in Z_n\).
In the incidence case \(Z_n\) consists of all scalar tuples, giving the asserted formula for \(D_i\).

### Distance to the projective solutions in fixed degree

We show that there is a constant \(L_B\ge1\) such that
\[
       D_i\le L_B\max_{r\in R}\delta(r(x_i))\qquad(n_i\le B).         \tag{5}
\]
It suffices to treat one fixed \(n\).
Suppose (5) fails and take tuples \(x^{(j)}\) in \(U(n)^S\) at positive distances \(D^{(j)}\) for which the maximum on the right is \(o(D^{(j)})\).
By compactness a subsequence tends to a member of \(Z_n\), so \(D^{(j)}\rightarrow0\).

For incidence choose a generator attaining \(D^{(j)}\).
Its eigenvalues lie in a shrinking arc, and their maximum chord is at least \(D^{(j)}\), since one may use any eigenvalue in the definition of \(\delta\).
On this arc the power \(\ell\) enlarges every chord by a factor at least \(\ell/2\) for large \(j\), by the sine formula.
The distance from a scalar after taking that power is at least half the new maximum chord, a contradiction.

For triangles let \(y^{(j)}\) minimize the sum of the squared normalized Hilbert--Schmidt distances to \(x^{(j)}\) over \(Z_n\), and let \(h_j\) be the square root of that sum.
Then \(D^{(j)}\le\sqrt n\,h_j\) and \(h_j\rightarrow0\).
Pass to limits \(y^{(j)}\rightarrow y\) and
\[
       b_s^{(j)}=(x_s^{(j)}-y_s^{(j)})(y_s^{(j)})^*/h_j
                     \longrightarrow b_s .
\]
The array \(b\) has norm one in the Hilbert sum and its entries are skew-adjoint by unitarity.
Use the real part of the trace inner product.
Nearest-point minimality along separate scalar phase changes makes \(b\) orthogonal to the scalar skew-adjoint arrays, so each \(b_s\) is traceless.
Minimality along the vertex changes
\[
       \lambda\mapsto A_z\lambda B_u^{-1},\qquad
       \rho\mapsto A_z\rho C_v^{-1},\qquad
       \xi\mapsto B_u\xi C_v^{-1}
\]
also makes \(b\) orthogonal to all their right-translated derivatives at \(y\).
These changes preserve \(Z_n\), and one differentiates the squared distance at \(y^{(j)}\), divides by \(2h_j\) and passes to the limit for each fixed choice of skew-adjoint vertex velocities.

At an unmarked triangle \(\lambda\xi\rho^{-1}\), multiply the word at \(x^{(j)}\) by the inverse of the word at \(y^{(j)}\), subtract \(I\) and divide by \(h_j\).
The limit is
\[
                      b_\lambda+\operatorname{Ad}(y_\lambda)b_\xi
                                  -b_\rho .                         \tag{6}
\]
Here the word at \(y^{(j)}\) is scalar, which gives the last term as written.
The limit is scalar because the projective error is \(o(h_j)\).
It is traceless and hence zero.
The adjoint actions at \(y\) satisfy every unmarked relation exactly.
Every edge occurs in at most one mark, as required in [C760, (10)–(15)](Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test).
Consequently the kernel of (6) on the unmarked triangles consists of the vertex derivatives above, with skew-adjoint velocities allowed by taking skew-adjoint parts.
This contradicts both orthogonality and norm one.
It proves (5).

For a relator attaining the maximum in (5), some eigenvalue chord is at least \(D_i/L_B\) whenever \(D_i>0\).
Thus
\[
                     \alpha\ \ge\ \frac{1}{B^2(1+L_B^2)} .           \tag{7}
\]
This part alone does not bound the cost of applying \(\Phi\) to a change in the original tuple.

### Producing the corrections from the observed relators

Fix a coordinate with \(D=D_i>0\), \(n=n_i\) and choose \(h=r(x_i)\) with \(W_D(h)\ge\alpha\).
Let \(f(t)\) be the fraction of ordered pairs of eigenvalue indices with \(|\lambda_a-\lambda_b|\ge tD\).
Formula (2) gives
\[
  \alpha\le \frac{1}{n^2}\sum_{a,b}\min(1,|\lambda_a-\lambda_b|^2/D^2)
      =2\int_0^1 t f(t)\,dt .
\]
Choose \(0<t\le1\) with \(t f(t)\ge\alpha/2\).
A maximal matching of disjoint pairs with this separation has size \(m\ge n f(t)/4\).
Indeed each counted ordered pair meets one of the \(2m\) endpoints, giving at most \(4mn\) such pairs.

We give the matrix construction, retaining the actual scalar and the order of the signs.
The simultaneous use of disjoint pairs and the ordering of angles are related to [Dowerk and Thom, Lemmas 5.1–5.3](../literature/pdf/DT19--arxiv-v2.pdf#page=17) and [Lemma 5.7](../literature/pdf/DT19--arxiv-v2.pdf#page=20).
On any selected pair the shorter angular separation \(\theta\in[0,\pi]\) is at least \(tD\).
For a real plane rotation \(u\) by \(\beta\), the commutator \(huh^{-1}u^{-1}\) on this pair has determinant one and trace
\[
                   2(\cos^2\beta+\cos\theta\,\sin^2\beta).
\]
Its eigenangles can therefore be any pair \(\pm a\) with \(0\le a\le\theta\).
Use independent rotations on the selected disjoint planes and the identity elsewhere.
By a single further conjugation, on any list of at most \(m\) disjoint target planes we can simultaneously produce diagonal pairs \((e^{\mathrm i a},e^{-\mathrm i a})\), \(|a|\le tD\), with identity on the complement.
This costs one conjugate of \(h\) followed by one of \(h^{-1}\).
All conjugating matrices can be chosen in \(SU(n)\) by adjusting their scalar phases.

Choose a minimizing tuple \(z\) in the definition of \(D\).
For each \(s\) write the eigenvalues of \(z_s x_{s,i}^{-1}\) with angles in \([-\pi,\pi]\).
The absolute values of these angles are at most \(\pi D/2\), by the chord bound.
Subtract the mean of these angles, multiplying \(z_s\) by a phase to obtain \(y_{s,i}\).
Then \(y_i\in Z_n\) and the correction \(y_{s,i}x_{s,i}^{-1}\) has an eigenangle list with sum zero and absolute values at most \(\pi D\).
In particular it belongs to \(SU(n)\).
Order the angles by taking the next one of opposite sign to the current partial sum whenever that sum is nonzero.
The zero total permits this choice and keeps every partial sum \(a_j\) in \([-\pi D,\pi D]\).

In this ordered eigenbasis the correction is the product of adjacent diagonal pairs with angles \((a_j,-a_j)\) at positions \(j,j+1\), for \(1\le j<n\).
Indeed each position receives the difference of consecutive partial sums, with \(a_0=a_n=0\).
Split these commuting pairs by parity of \(j\) and split each parity into batches of at most \(m\) pairs.
Divide each angle by \(\lceil\pi/t\rceil\) and repeat the resulting batch that many times.
The number of conjugate pairs used is at most
\[
  2\left\lceil\frac{n}{2m}\right\rceil\left\lceil\frac{\pi}{t}\right\rceil
       \le \frac{6(\pi+1)}{tf(t)}
       \le \frac{12(\pi+1)}{\alpha}.                                 \tag{8}
\]
This construction applies to each generator separately.

For \(D_i=0\) take \(y_i=x_i\).
In the product group use a fixed list of \(\lceil 12(\pi+1)/\alpha\rceil\) conjugate pairs **for each** \(r\in R\).
At a given coordinate fill only the pairs needed there for its chosen \(r\).
Every unused pair cancels by using equal conjugators.
The conjugating tuples lie in \(\prod_i SU(n_i)\le K\), and each corrected generator belongs to \(K\).
This proves (3) without summing the costs over the factors.
Writing \(Y_s=\Phi(y_s)\), conjugation invariance of the norm and telescoping give
\[
             \max_s\|Y_s-X_s\|_2\le C_0 \alpha^{-1} e(X)              \tag{9}
\]
with \(C_0=2|R|(12(\pi+1)+1)\).

### From central errors to the test words

For a word \(u\) let \(a_u\in\mathbb Z^S\) be its vector of exponent sums.
For each \(w\in T\) choose integers \(c_{wr}\) with
\[
                         a_w=\sum_{r\in R} c_{wr} a_r .              \tag{10}
\]
Indeed a circle-valued character of \(\mathbb Z^S\) taking value one on the \(a_r\) gives an exact scalar solution, so takes value one on \(a_w\).
If \(a_w\) lay outside the subgroup generated by the \(a_r\), one could assign a nontrivial phase on its coset in the cyclic subgroup it generates in the quotient and extend to a character.
For the extension step, when adding a generator to a subgroup take a root of the prescribed value at the first positive multiple lying in the subgroup, or choose any phase if no such multiple exists.
This defines a character on the enlarged subgroup since two expressions for the same element differ by such a relation.
There are only finitely many generators to add.

For the incidence presentations all the corrected generators are central in \(K\), so the \(Y_s\) commute.
Equation (10) gives \(w(Y)=\prod_r r(Y)^{c_{wr}}\) directly.
Hence \(b(Y)\le C_1 e(Y)\), with \(C_1\) depending only on the words.

For triangles all \(r(y)\) and \(w(y)\) are central in \(K\).
Write \(y_s=\zeta_s v_s\), where \(v_s\in\prod_i SU(n_i)\) and \(\zeta_s\) is coordinatewise scalar.
This is possible by choosing determinant roots in each coordinate, and \(\zeta_s=y_s v_s^{-1}\in K\).
Then \(u(v)\) for \(u\in R\cup T\) is central in \(K\) and has order dividing \(\Lambda\).
Split \(\mathbb C^d\) into simultaneous eigenspaces of \(\Phi(\zeta_s)\) and \(\Phi(u(v))\).
These spaces reduce the whole image of \(K\).
On one such space write \(z_s\) and \(\beta_u\) for the corresponding eigenvalues, with \(\beta_u^\Lambda=1\).
Here each \(u(Y)\) acts by a scalar
\[
                   \gamma_u=z^{a_u}\beta_u,\qquad
                   z^a=\prod_s z_s^{a_s} .                           \tag{11}
\]

Choose a finite generating set \(J\) for the subgroup of \(\mathbb Z^R\) given by \(\sum_r j_r a_r=0\).
Such a set exists by induction on the number of coordinates, projecting to the first coordinate and adjoining one lift of a generator of its image to generators for the kernel.
Put \(M=\max(\{1\}\cup\{\sum_r|j_r|:j\in J\})\), and let \(e_0=\max_r|\gamma_r-1|\).
If \(Me_0<4/\Lambda\), each \(\prod_r\gamma_r^{j_r}\) with \(j\in J\) equals one.
Indeed it is a \(\Lambda\)-th root of unity by (11) and is within \(Me_0\) of one.
For \(\Lambda\ge2\) a different root has distance at least \(2\sin(\pi/\Lambda)\ge4/\Lambda\), and for \(\Lambda=1\) the assertion is automatic.

Consequently \(a_r\mapsto\gamma_r^{-1}\) defines a character on the subgroup generated by the \(a_r\).
Extend it to \(\mathbb Z^S\) as above.
Multiplying the restricted tuple by the resulting generator phases gives an exact finite-dimensional unitary solution, so every test word becomes the identity.
By (10), \(\gamma_w=\prod_r \gamma_r^{c_{wr}}\).
If \(Me_0\ge4/\Lambda\) use \(|\gamma_w-1|\le2\le M\Lambda e_0/2\).
Together these bounds give \(\max_w|\gamma_w-1|\le C_2\Lambda e_0\).

For the two specified cubic-field cases the factor \(\Lambda\) can be removed entirely.
Here the [projective test of C759, part 2](Yin_C_A0759_v1.md#a-restriction-on-projective-approximations) says that on tuples with all unmarked words scalar, \(e_0\rightarrow0\) forces the marked scalars to tend to one.
This implies a linear estimate with a constant depending only on the system.
Otherwise choose a fixed \(w\) and tuples with \(0<|\gamma_w-1|\) and \(e_0/|\gamma_w-1|\rightarrow0\).
Then \(e_0\rightarrow0\) and the absolute principal angle \(\theta\) of \(\gamma_w\) tends to zero.
Taking tensor powers of order \(\lceil1/\theta\rceil\) keeps the unmarked errors vanishing by telescoping, while the absolute marked angle tends to one radian.
This contradicts the same test.

On every simultaneous eigenspace \(e_0^2\le\sum_r|\gamma_r-1|^2\).
Weighting the squared estimates by relative dimensions and summing therefore bounds \(b(Y)\) by \(C_3\Lambda e(Y)\), with the indicated improvements.
By (9) every fixed word \(u\) changes in normalized Hilbert--Schmidt norm by at most \(|u| C_0 \alpha^{-1} e(X)\), where \(|u|\) is the word length.
This proves (4).
Since \(\Lambda\) divides \(\operatorname{lcm}(1,\ldots,\lfloor B\rfloor)\) in bounded degree, (7) proves (1) for the product models.
Applied to a single factor, (7) also shows why the small observations required by separation must occur in growing degree.

### Permuted blocks in the incidence case

For tuples of permutations let \(p(u)\) be the fraction moved by a word.
There is a constant \(C_4\) depending only on the incidence presentation such that
\[
                    \max_s p(s)\le C_4\max_r p(r).                    \tag{12}
\]
Otherwise take a sequence with \(a=\max_s p(s)>0\) and \(\max_r p(r)=o(a)\).
Pass to the Cartesian powers of order \(\lceil 1/a\rceil\).
The relator errors tend to zero by the union bound, and a fixed generator after a subsequence moves at least \(1-\exp(-1)\) of the points.
The [permutation ultraproduct argument of C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) now gives a nontrivial sofic image, which was excluded above.

For permuted blocks use dimension weights, realized by repeating each block label according to its dimension since permutations preserve dimensions.
A moved block contributes twice its weight to the squared normalized Hilbert--Schmidt error.
Thus \(\max_r p(r)\le e(X)^2/2\).
By (12) the blocks outside the common fixed set have total weight at most \(|S|C_4 e(X)^2/2\).
Their contribution to each squared generator error is at most four times this weight.
On the common fixed blocks apply (1) individually, bound the squared maximum of relator errors by their sum of squares, and sum with the dimension weights.
This proves (1) for the asserted extension as well.

### Scope and comparison

On 21 December 2026 UTC a search for bounded normal generation, invariant lengths and ultraproducts of compact simple groups of bounded rank led to [Stolz and Thom, arXiv v3, Lemma 4.10 and Theorem 4.11](../literature/pdf/ST14--arxiv-v3.pdf#page=24) and [Dowerk and Thom, arXiv v2, Section 5](../literature/pdf/DT19--arxiv-v2.pdf#page=17).
The former compares normal closures in bounded rank, and the latter gives projective generation results using simultaneous rotations and partial sums of angles.
The cited passages were checked for those methods and statements, without a full review of either paper.
Equations (2)–(9) give the needed construction directly, keeping the phases of the corrections and padding with inverse pairs across coordinates.

A positive uniform lower bound as in (7) can fail in growing degree.
In an incidence system send one generator to \(\operatorname{diag}(-1,1,\ldots,1)\in U(n)\) and all others to the identity.
Its power relation has the same value since \(\ell\) is odd.
Here \(D_i=\sqrt2\) in the single factor for \(n\ge2\), and every relator is either this reflection or the identity.
Only \(2(n-1)\) ordered pairs contribute in (2), so the maximum observation tends to zero.
The generator itself also tends to the identity in normalized Hilbert--Schmidt norm.
This example tests the uniform observation bound and furnishes no separated line.

## Current assessment

[Selected decision](#decision-reviewed-bounded-degrees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:32 |
| status | open |
| reason | The uniform conjugate products, the correction of the central phases and the two estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both systems, all product representations, the extension to permuted blocks in the incidence case and the bounds (1)–(4) with their improvements. |
| argument | [Argument](#argument) | Exact solutions, the projective distance estimate, finite-scale matching, simultaneous conjugates, phases, block weights and the example in growing degree. |
| dependency | [C653](Yin_C_A0653_v1.md#decision-reviewed-affine-images) | Every nontrivial image of either connected example has a strict projection deficit. |
| dependency | [C644](Yin_C_A0644_v1.md#decision-reviewed-common-lines) | Incidence presentation and the negative integral logarithm from that deficit. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | The integral determinant bound in a sofic target. |
| dependency | [C759](Yin_C_A0759_v1.md#decision-reviewed-single-triangle) | Triviality of the marked words in sofic targets and the scalar approximation obstruction for the specified cubic-field systems. |
| dependency | [C760](Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test) | The kernel equality (15) applied to conjugation by an exact projective tuple. |
| dependency | [C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Soficity of the image in the permutation ultraproduct for (12). |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of the finitely generated linear images. |
| support | [C1074](Yin_C_A1074_v1.md#representation-and-topology) | Form coordinate in (2), here evaluated directly in a matrix algebra. |
| support | [Comparison](#scope-and-comparison) | Attribution and limits of the bounded normal generation comparison. |

### Decision reviewed-bounded-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:44 |
| status | proved |
| reason | The bounds hold for the specified incidence and triangle systems. The degree bound is on the input factors. The image dimension, representation and number of factors are unrestricted. The extra spread test is needed for the stated extension to growing degrees. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both systems, all product representations, the extension to permuted blocks in the incidence case and the bounds (1)–(4) with their improvements. |
| argument | [Argument](#argument) | Exact solutions, the projective distance estimate, finite-scale matching, simultaneous conjugates, phases, block weights and the example in growing degree. |
| dependency | [C653](Yin_C_A0653_v1.md#decision-reviewed-affine-images) | Every nontrivial image of either connected example has a strict projection deficit. |
| dependency | [C644](Yin_C_A0644_v1.md#decision-reviewed-common-lines) | Incidence presentation and the negative integral logarithm from that deficit. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | The integral determinant bound in a sofic target. |
| dependency | [C759](Yin_C_A0759_v1.md#decision-reviewed-single-triangle) | Triviality of the marked words in sofic targets and the scalar approximation obstruction for the specified cubic-field systems. |
| dependency | [C760](Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test) | The kernel equality (15) applied to conjugation by an exact projective tuple. |
| dependency | [C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Soficity of the image in the permutation ultraproduct for (12). |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of the finitely generated linear images. |
| support | [C1074](Yin_C_A1074_v1.md#representation-and-topology) | Form coordinate in (2), here evaluated directly in a matrix algebra. |
| support | [Comparison](#scope-and-comparison) | Attribution and limits of the bounded normal generation comparison. |
| review | [R1042](../audits/reviews/Yin_R_A1042_v1.md#finding) | Full statement and argument, exact tests, comparison by conjugates, amplification, block actions and source attributions. |
