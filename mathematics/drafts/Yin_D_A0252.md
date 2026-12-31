---
author: Yin
---

# DoS on transporting spectral subspaces by a cycle and a transposition

On 31 December 2026 UTC a delegated researcher for Yin tested the last compression in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and the [reopening question in S25](../strategies/Yin_S_A0025.md#next-discriminating-step-and-decision-conditions).
[C1114](../claims/Yin_C_A1114_v1.md#an-injective-template) and [C1396](../claims/Yin_C_A1396_v1.md#address-blocks) use rational instructions on exact address spaces.
[C2622](../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) recovers the comparison from conjugates of an infinite series.
Here the instructions are just group elements.
Only the analysis uses spectral subspaces.

## The test

On \(d\ge5\) addresses a cycle and a transposition of neighbors generate every permutation, since conjugation gives all adjacent transpositions.
Can such moves, with the same additional unitary on every address for each move, transfer the small singular values of a large system to a fixed integral word matrix?
A common unitary could absorb the infinite order of a lift of a finite permutation.
This would avoid asking for rational matrix units, whose errors already face the [test of C1190](../claims/Yin_C_A1190_v1.md#statement).

Let \(G\) be torsion-free and discrete, with left convolution in \(\mathcal M=\mathcal N(G)\) and group trace \(\tau\).
Take finitely many labels \(s_i\in G\) and permutations \(\sigma_i\) generating \(S_d\).
Write \(P_i\) for the corresponding permutation matrices.
Suppose \(v_a\in\mathcal M\) satisfy \(v_a^*v_b=\delta_{ab}p\) for a nonzero projection \(p\) and \(1\le a,b\le d\).
Put \(e_{ab}=v_a v_b^*\), \(q=\sum_a e_{aa}\).
Assume
\[
                    s_i v_a=v_{\sigma_i(a)}U_i,\qquad
                    U_i\in\mathcal U(p\mathcal M p).                 \tag{1}
\]
No algebraic or commutation hypothesis is imposed on the \(U_i\).
The projection \(q\) reduces all labels.
Under the matrix identification given by the \(v_a\), their restrictions are \(P_i\otimes U_i\).

**Finding.**
For every square word matrix \(Y\) the following two operators have identical singular laws, including the zero atom,
\[
                     Y((P_i\otimes U_i)_i),\qquad Y((U_i)_i).         \tag{2}
\]
Use the normalized matrix trace on the addresses, the trace \(\tau/\tau(p)\) on the corner, and sum over the original matrix diagonals.
Thus a cut of trace \(\alpha=\tau(q)\) contributes precisely \(\alpha\) times the small positive mass of the second operator at every threshold.
The permutations give no improvement in the omitted-zero logarithm even when the moves themselves preserve all the mass.

## Why the permutations disappear

Put \(H=\langle s_i\rangle\).
Iterating (1), including inverses, gives \(s_wv_a=v_{\sigma_w(a)}U_w\) for every word.
If \(s_w=e\), orthogonality forces \(\sigma_w=1\) and \(U_w=p\).
Thus the permutations give an epimorphism \(H\rightarrow S_d\).

The subgroup \(\Delta\) of elements of \(H\) with finite conjugacy class is abelian by the [finite-index center argument of C412](../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection), applied to the torsion-free group \(H\).
Its image is an abelian normal subgroup of \(S_d\), hence trivial.
Indeed for any nonidentity member \(\sigma\) sending \(i\) to \(j\ne i\), choose \(k\) distinct from them.
Its commutator with \((i\,k)\) is a product of two distinct transpositions and belongs to that normal subgroup.
Both possible types have noncommuting conjugates, as witnessed by \((123),(124)\) and by \((12)(34),(12)(35)\).

By (1), conjugation by \(H\) permutes the \(e_{ab}\).
Each \(e_{ab}\) commutes with the finite-index kernel of \(H\rightarrow S_d\).
Its square-summable Fourier coefficients on \(H\) therefore vanish outside \(\Delta\), since every infinite \(H\)-conjugacy class remains infinite under the finite-index subgroup at each of its points.
Consequently if \(\sigma_w\ne1\),
\[
          \tau(U_w)=\tau(v_{\sigma_w(a)}^*s_w v_a)
                    =\tau(s_w e_{a,\sigma_w(a)})=0.                  \tag{3}
\]
For \(\sigma_w=1\) the normalized permutation trace is one.
Thus multiplication by that trace leaves every word trace of the \(U_i\) unchanged.
Expanding powers of \(Y^*Y\) and using compact support proves (2).
No bound on word length is needed.

## Realization at every size

The hypothesis permits simultaneous transport at unbounded sizes by the same two labels.
Let \(F=F(s,t)\) act on each \(S_d\) by left multiplication through the cycle and the transposition above.
Take
\[
 G=\left(\mathbb Z^{(\bigsqcup_{d\ge5} S_d)}\rtimes F\right)
       \times\bigoplus_{d\ge5}\left(\mathbb Z^d\rtimes\mathbb Z\right)
       \times\mathbb Z ,
\]
where the shift \(u_d\) in each middle factor rotates its \(d\) coordinates.
All extensions and direct sums here are torsion-free by projection to the indicated torsion-free quotients and then to their kernels.

For fixed \(d\) let \(r_\rho\) mark the unique smallest real part among the \(S_d\) circle coordinates in the first factor, at \(\rho\in S_d\).
In the corresponding middle factor let \(f\) mark the smallest real part at coordinate one.
The coordinates in each list are independent Haar variables by Fourier transformation, so ties have trace zero.
The shifts of \(f\) through one period are orthogonal and sum to the identity.
Hence \(D_{ab}=u_d^{a-1}f u_d^{1-b}\) are matrix units with full sum of diagonal projections.
So are
\[
                     E_{ab}=\sum_{\rho\in S_d}
                        r_\rho D_{\rho^{-1}(a),\rho^{-1}(b)} .
\]
Conjugation by each label carries \(E_{ab}\) to \(E_{\sigma_i(a),\sigma_i(b)}\) by reindexing the sum.
Choose a spectral projection \(q_d\) of the last cyclic factor.
Then \(v_a=q_d E_{a1}\) give (1) with \(p=q_d E_{11}\), since
\(v_{\sigma_i(a)}^*s_i v_a=q_d E_{1,\sigma_i(1)}s_i\)
is independent of \(a\) and is unitary on \(p\) by the conjugation rule.
One may take \(q_d=1\) for each test, or simultaneously take disjoint arcs of any prescribed positive masses summing to at most one.
In the latter case the normalized law of the two labels on each \(q_d\) is still the regular law of \(F\) by independence.
Thus even arbitrary allocation among lengths leaves the original law unchanged.

## A phase error on the same two moves

For the proposed use of common scalar phases there is also a direct precision bound.
Retain the orthogonality of the \(v_a\) and suppose (1) has operator norm errors at most \(\epsilon<1/4\) for the two moves \(s,t\), with \(s\) the cycle.
Suppose their common unitaries have scalar commutator \(\omega p\).
Inverse moves have the same error bound by multiplying by the inverse unitaries.
Errors along a word add by telescoping.
The commutator \(c=sts^{-1}t^{-1}\) moves three addresses cyclically, so \(c\ne e\) in \(G\), since on a moved address the discrepancy for \(c=e\) would be \(\sqrt2>4\epsilon\).
Its cube gives
\[
                       \|(c^3-\omega^3)v_a\|\le12\epsilon .
\]
Since \(c^3\) has infinite order, its regular law is Haar.
For \(b=\tau(q)\) the arc \(|z-\omega^3|\le b\) has mass \(2\arcsin(b/2)/\pi\le b/2\).
Denote its projection by \(\pi\).
With the tracial \(L^2\)-norm \(\|X\|_2^2=\tau(X^*X)\), summing over the orthogonal ranges of the \(v_a\) gives
\[
    144\epsilon^2 b\ \ge\ \|(c^3-\omega^3)q\|_2^2
       \ \ge\ b^2 \tau(q(1-\pi)q)\ \ge\ b^3/2 .
\]
Thus \(b\le12\sqrt2\,\epsilon\), independently of the number of addresses.
At precision \(e^{-T}\) the product \(Tb\) tends to zero, whereas the [finite input spaces of C1114](../claims/Yin_C_A1114_v1.md#effective-small-spaces) seek an unbounded product after compression.

The exact test leaves open moves with different internal operators at different addresses, and approximate transport with arbitrary noncommuting internal operators.
In (2) the remaining operators \(U_i\) need not be group-ring elements.
This rules out a gain from the common permutation factor in this construction and leaves the torsion-free Task unresolved.

## Main agent continuation for approximate transport

I consider the same cycle and neighboring transposition with arbitrary common unitaries, without a scalar commutator.
Assume the per-address operator norm errors are at most \(\epsilon\), and set \(b=\tau(q)\).
Let \(w\) be any word of length \(l\) with permutation \(\sigma\), group value \(k\) and internal trace \(u=\tau(U_w)/\tau(p)\).
For a conjugating word \(h\) of length at most \(R\), write \(k_h,\sigma_h\) for the conjugates.
The internal trace stays \(u\).
Use \(E(P)=\sum_a e_{a,P(a)}\).
Then
\[
  \left|\tau(k_h E(P))/b
         -u\,d^{-1}\#\{a:\sigma_h(a)=P(a)\}\right|
                         \le(2R+l)\epsilon .
\]
This follows term by term since the trace in \(p\) is normalized.
At distinct group elements Bessel gives an upper bound \(b\) for the sum of the squared numerators at a fixed \(P\).
With varying permutations the sum is at most \(d^2 b\) by Cauchy–Schwarz and Bessel on the individual matrix units.

Put \(n\ge16,\ R=n^3\) and suppose first \(d\le n\).
For \(\sigma\ne1\) and \((l+100n)\epsilon\) sufficiently small we have \(k\notin\operatorname{FC}(\langle s,t\rangle)\).
Indeed otherwise every conjugate of \(k\) commutes with it.
For some transposition \(t'\), \([\sigma,t']\ne1\) has support of size at most four.
Conjugate that support by a product of at most four transpositions to include a point moved by \(\sigma\) and exclude its image.
The resulting commutator conjugate cannot commute with \(\sigma\).
Each transposition costs \(O(d)\) cycle and neighbor moves.
This would contradict the small transport error on the resulting relation.
Thus the conjugacy orbit through radius \(R\) contains at least \(R+1\) elements, by connectedness.
Taking \(P=\sigma_h\) separately in the estimates gives
\[
                    |u|\le (2R+l)\epsilon+1/\sqrt{bn}.
\]

For \(d>n\), any \(\sigma\) from a word of length \(l\) differs from a cycle power on at most \(2l\) positions.
If this power is the identity the trace difference costs at most \(2l/d\) directly.
Otherwise ignore the trivial range \(l>n/32\).
Use the first \(n\) adjacent swaps and discard any pair meeting an exceptional position.
The conjugated permutation differs from \(\sigma\) on at most four positions.
The support of \([\sigma,t']\) for such a swap is the union of the pair and its translate, since they are distinct.
Each support is repeated at most four times.
The resulting distinct permutations come from distinct elements by the error estimate on a single address.
Now use Bessel with \(P=\sigma\) fixed, so at least a constant times \(n\) terms see the same \(u\) up to the factor \(1-4/d\).
This gives the same bound up to constants.
Taking \(n\) of order \(\epsilon^{-2/7}\) gives a bound \(C(1+l)\epsilon^{1/7}\) for the absolute difference of the two word traces multiplied by \(b\), independently of \(d\).
In particular all fixed word matrix singular laws compare weakly with an explicit scale.
Integral losses beyond the resulting cutoff are a separate question.

## Removing the address loss even at the short conjugation radius

A further argument gives, for every integer \(R\ge1\),
\[
 b\left(1-|\operatorname{Fix}\sigma|/d\right)|u|
 \le C\big(b R\epsilon+\sqrt{b/R}+b l/R\big).
\]
The ranges \(R\epsilon\ge10^{-4}\), \(l>R/32\) or bounded \(R\) are trivial.
For \(d>R\) and a nonzero cycle power, use the first \(\lfloor R/2\rfloor\) swaps as above.
For the zero power use \(2l/d\).

For \(d\le R\) the orbit is infinite as above.
If at least half the addresses are fixed, use \(P=I\) on the first \(R+1\) distinct elements.
In the remaining case use a geodesic in the conjugacy orbit from \(k\) out to distance \(R\).
Take centers along it spaced \(22d\) apart, including the starting point.
Their balls of radius \(10d\) are disjoint.
At each center the permutation moves at least \(d/2\) points.
Choose at least \(d/6\) points with their pairs of points and images mutually disjoint, by greedily selecting edges of the permutation cycles.
Conjugating by products of two disjoint transpositions on these chosen points gives distinct permutations, since the images are fixed by these products.
Each product costs at most \(10d\) in cycle and neighbor moves.
These give at least a constant times \(d^4\) distinct group elements there, using the center itself for bounded \(d\).
Indeed the center can be represented by the corresponding prefix along the geodesic and the added conjugation still has length within the accumulated error budget.
Thus the total number is at least \(c R d^3\), more than needed for variable-permutation Bessel.
Taking \(R\) comparable to \(b^{-1/3}\epsilon^{-2/3}\) yields order \(b^{2/3}\epsilon^{1/3}+l b^{4/3}\epsilon^{2/3}\).

## Exact converse for a finite permutation group

For arbitrary prescribed permutation generators of \(P\le S_d\), equality of all the word laws for **every** exact transport over torsion-free groups is equivalent to \(P\) having no nontrivial abelian normal subgroup.
Sufficiency follows by the same Fourier argument.
For necessity let \(A\ne1\) be abelian and normal in \(P\), \(F\to P\) free on the list, \(K=\ker(F\to P/A)\) and \(H=F/[K,K]\).
Then \(H\to P\) is onto, and \(\Lambda=K/[K,K]\) is abelian of finite index in \(H\), projecting onto \(A\).
This group \(H\) is torsion-free.
Indeed if \(w^n\in[K,K]\), pass to the preimage of the cyclic subgroup generated by the image of \(w\) in \(P/A\).
It is free, so its abelianization is torsion-free.
This puts \(w\) in its commutator subgroup, hence in \(K\), and then \(w\in[K,K]\).

Use \((\mathbb Z^{P}\rtimes H)\times(\mathbb Z^d\rtimes\mathbb Z)\) as ambient torsion-free virtually abelian group, with \(H\) permuting the first coordinates through \(P\) and the last shift cycling coordinates.
The minimum-coordinate construction above gives matrix units \(E_{ab}\) permuted in the required way.
Write \(D_h\) for the corresponding permutation matrix in those units.
Then \(W_h=D_h^* h\) is a unitary representation commuting with the units and having regular trace by the \(H\)-coordinate.
For \(k\in\Lambda\) mapping to a nonidentity permutation, restrict further to an \(H\)-invariant projection \(q\) in the abelian algebra generated by \(W_\Lambda\).
This still gives exact transport.

In fact the permutation can strictly decrease the trace logarithm of \(1-k\) on this restriction.
Compare on the dual of \(\Lambda\) the normalized permutation log of \(1-\chi(k)D_k\) with \(\log|1-\chi(k)|\).
The difference has mean zero and tends to positive infinity as \(\chi(k)\to1\), since the eigenvalue one has multiplicity strictly less than \(d\).
Average this difference over the conjugates of \(k\), all of them nontrivial elements with the same permutation spectrum and only finitely many.
The average still has mean zero and is positive near the trivial character off null sets.
Use its negative set for \(q\).
Thus the two finite logarithms differ strictly.
The same proof with its positive set reverses the inequality.

## Unitary matrices and simultaneous realizations

The exact argument extends to any prescribed unitaries \(D_i\in U(d)\) by replacing the permutation operation on the matrix units by conjugation by \(D_i\).
Such transport is possible precisely when the generated group \(P\) has finite image in the projective unitary group.
Indeed the span of the matrix units is a finite-dimensional subrepresentation of the permutation representation of the label group on the ambient group by conjugation.
Its projection onto each infinite orbit is zero by the finite trace of its orthogonal projection, and a finite union of finite orbits detects this finite-dimensional space injectively.
Thus the conjugation image is finite.

For finite projective image the exact criterion above still works.
A scalar in \(P\) is already in an abelian normal subgroup.
If the center is trivial then \(P\) is finite and the matrices depend exactly on the values of the words in the label group.
For a nontrivial abelian normal subgroup take a nontrivial one \(A\) of finite index, using the scalar subgroup if present.
The same group \(F/[K,K]\) works, now with \(K=\ker(F\to P/A)\).
Use lamp coordinates indexed by the finite projective image and conjugate the fixed units by the inverse projective matrix for each coordinate.
The scalar ambiguity disappears on the units.
The logarithmic comparison works for every nonidentity unitary matrix, including a scalar.

With a fixed number of generators one can realize any sequence of such tuples with the same free labels at once using disjoint central cuts if desired.
For the label action include one finite lamp list for every marked finite quotient table of the free group, and include a separate cyclic system of matrix units for every dimension.
They form a countably generated recursively presented torsion-free construction, so C561 and C2590 put even these realizations in \(V_0\).

## Uniform spectral cuts for a single word

Compare the two circular laws multiplied by \(b\) for the value of a length \(l\) word.
If its group value \(k\) is nonidentity, use the reference measure \(\nu(I)=\tau(q\mathbf1_I(k))\) of mass \(b\), dominated by Haar by torsion-freeness.
The Fourier coefficients of the first measure differ from those of \(\nu\) by at most \(b j l\epsilon\) at \(j\ge1\) by (1) with errors.
Those for the second measure differ by at most \(C(\epsilon^{1/3}+jl\epsilon^{2/3})\) by the conjugation bound.
For such positive measures \(\mu\), put \(D=\sup_I|\mu(I)-\nu(I)|\) including all endpoint choices.
For \(M\ge1\) one has
\[
    D\le C\left(M^{-1}+
           \sum_{j=1}^M|\widehat\mu(j)-\widehat\nu(j)|/j\right).
\]
Indeed enlarge \(I\) by \(C_0/M\) and translate the larger arc by an angle distributed as the Fejér kernel of order \(M\).
The probability of moving farther is at most \(1/4\) by the elementary squared sine formula.
At smaller shifts the enlarged arc contains the original and the reference mass cost is at most \(C/M\).
At larger shifts use the lower estimate \(-D\) for the difference and take suprema, using complements to get both signs.
On the other side the mean difference is bounded by the displayed Fourier sum up to constants.
This gives the claim.

Taking \(M\) comparable to \(\epsilon^{-1/3}\) gives discrepancy \(C\epsilon^{1/3}(l+\log(e/\epsilon))\) for both measures and their difference.
If \(k=1\), the two address laws coincide for \(l\epsilon<1\), since a moved address would have orthogonal images.
For a Laurent matrix polynomial in this one word each positive singular count changes only at zeros of a maximal nonzero minor of its Gram polynomial minus the threshold squared.
Include singleton level sets.
Thus comparison extends to uniform singular cuts and truncated omitted logarithms, even at depth \(T=\log(1/\epsilon)\).
For arbitrary fixed word matrices one can first compare polynomial moments but this loses the hard scales.
