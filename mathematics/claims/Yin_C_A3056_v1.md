---
author: Yin
---

# A scalar kernel test for arbitrary site permutations and commuting automorphisms

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC the obstruction in C3026 with a single central image at each height.
One can divide the translated positions into blocks.
Separate the sites with few conjugate stabilizers across all the rows and the remaining sites only within each block.
This gives a comparison of ordinary logarithmic integrals under a scalar hypothesis on the lamp groups.

## Statement

### A uniform test on sums of at most \(m\) elements

Let \(\Gamma=\langle a,b\rangle\) permute \(\Omega\), with shifts on the restricted direct sum \(D=\bigoplus_\Omega B_0\).
Assume the center of the group \(B_0\) is torsion-free.
Take any action of a group \(J\) on \(D\) by automorphisms commuting with \(\Gamma\), and use \(G=D\rtimes J\) with \(\Gamma\) fixing \(J\) pointwise.
Put \(K=\{x\in G:|\Gamma x|<\infty\}\).
Use regular left convolution, with normalized trace \(\tau\) on \(k\)-square matrices.

Fix positive integers \(s,m,k,w,b_0\) and a nonempty family of lamp groups \(B_0\) as above.
Use the quantity
\[
  \rho_*=\lim_{u\downarrow0}\sup
    \tau_{B_0^s}\mathbf1_{[0,u]}\left(
             r^{-1}\left|\sum_{i=1}^r v_i y_i\right|^2\right),
       \qquad
       \begin{cases}
           1\le r\le m,\quad \|v\|_{\mathbb C^r}=1,\\
           y_i\in B_0^s\ \text{distinct}.
       \end{cases}                                                    \tag{1}
\]
The supremum includes all \(B_0\) in the family, and the trace inside is scalar.
Set
\[
              H=(2s^3)!,\qquad \lambda=2s^3 H(4b_0s^2+1).
\]
No condition is imposed on the growth of the group or on any of the site stabilizers.

Take \(1\le r\le m\) distinct positions \(g_i\) supported on a common set \(F\) of at most \(s\) sites, all of infinite \(\Gamma\)-orbit.
For \(d\ge0\), \(\kappa>0\), suppose
\[
      P=B B^*\le I,\qquad B=\sum_i B_i g_i,\qquad
      B_i\in M_{k,w}(\mathcal N(K)),\qquad E_K P\ge\kappa I ,
\]
where \(E_K\) is subgroup expectation and the coefficient tuple has orbit of size at most \(b_0\).
Assume on all vectors
\[
        \langle P\xi,\xi\rangle
             \le e^d\sqrt{\langle(aP)\xi,\xi\rangle
                                \langle(bP)\xi,\xi\rangle}.           \tag{2}
\]
Then \(P\) is injective, and for every \(q>0\) such that
\[
                             2^{\lambda q}\rho_*<1                    \tag{3}
\]
we have \(\tau((-\log P)^q)\le C_q\) uniformly at the given parameters, allowing dependence on the approach to the limit in (1).
One always has \(\rho_*\le1-1/m\).
Thus the comparison gives a positive range of orders uniformly even without a scalar injectivity assumption.

### The original matrices

Write \(X=A A^*\) with \(A=\sum_i A_i g_i\) of the same form, the same orbit bound on the new tuple and (2) for \(X\).
There is no need to assume contraction, injectivity or an expectation bound.
Then \(X,E_K X\) have the same kernel and their negative logarithms off zero have finite moments of order \(q\) together at every order satisfying (3).
When (3) holds at \(q=1\), the loss \(D_0\) of C2987 (2) is finite and uniformly bounded in terms of \(s,m,k,w,b_0,d\) and the data in (1).
In particular for integral \(A\)
\[
       2\mathcal P_G(A)=\mathcal P_K(E_K X)-kD_0,\qquad
                \|E_K X\|_{\ell^1}\le\|A\|_{\ell^1}^2 ,              \tag{4}
\]
with summed traces, allowing both individual omitted logarithms to be \(-\infty\).
For injective \(X\) satisfying the exact scaled identity of C2980 v2 with \(d>0\), the same hypothesis at \(q=1\) forces \(\eta=d\).
In particular equal initial projections of the polar factors, including square factors, are impossible.

For a **single** tuple of positions it suffices to use in (3) the largest kernel trace over the following finite list of supports for the scalar sums, with arbitrary unit coefficient vectors on each support.
Take nonempty subsets of at most \(m\) distinct elements among
\[
                         \{g_i g_j^{-1}:1\le i,j\le r\}             \tag{5}
\]
viewed on the \(s\) sites by padding with identities.
In particular injectivity for every nonzero scalar combination on those supports gives all positive orders and the ordinary logarithmic comparison.
This last assertion concerns a fixed tuple, without claiming uniformity just from injectivity on each of a varying family.

### Consequence for torsion-free groups

If \(\rho_*>0\) for any such family of torsion-free lamp groups, there exists a finitely generated torsion-free group with a single injective positive integral Gram matrix of omitted logarithm \(-\infty\).
Thus unless this negative outcome of A0006 already occurs, **all** the comparisons above, for all positive orders and the ordinary logarithmic loss, hold uniformly across torsion-free lamp groups with the stated numerical parameters fixed.
The uniformity here is existence of a common bound.
No effective modulus for (1) is inferred.
The hypothesis on the original Gram and the problem over \(K\) remain in (4).

## Argument

### First restriction

Use the first restriction of C2997, through the paragraph preceding its treatment of the central entries.
For clarity, divide the infinite-orbit sites into \(\Omega_0\), where the stabilizer has at most \(2s^2\) conjugates, and \(\Omega_1\), the rest.
Both sets are invariant.
Record the stabilizers of the sites of infinite orbit where a lamp function takes noncentral values.
By C2995, the coordinate argument before the use of C2985's extra hypothesis on the action shows that the record is preserved by \(J\).
Consequently the equivariance and support properties in C2983 (7) hold, including for inverses and products in \(G\).
The subgroup allowing only central values on \(\Omega_1\) contains \(K\).
In the support of \(P\), all the excluded stabilizers in the record come from \(F\), since the coefficient subgroup has empty record.

C2983 therefore compares \(P\) with its restriction \(P'\) to this subgroup by an inverse word of length at most \(144s^4\).
The kernels agree, the quadratic inequality is preserved and the nonzero cut of \(P\) at \(e^{-t}\) is bounded by that of \(P'\) at \(\exp(2d-2^{-l'}t)\) for such a length \(l'\).
This transfers bounds for each positive logarithmic moment, with uniform changes in the constants by the linear substitution and the trivial bound one on the initial interval.

Group positions by right cosets of the restriction subgroup.
Within each part right multiply by the inverse of the first position and give different parts disjoint column blocks, merging repeated positions after padding.
This is the construction of C2995 used in C2997.
It writes \(P'\) as a Gram on at most \(m\) distinct positions \(g'_i\) drawn from (5), with coefficients of width at most \(mw\) over \(K\) and tuple orbit of size at most \(b_0\).
All \(g'_i\) have central values on \(\Omega_1\).
Distinct positions still have distinct right \(K\)-cosets by the infinite-orbit support, and \(E_K P'=E_K P\ge\kappa I\).
In particular the sum of the coefficient Grams is at least \(\kappa I\).

### Short words separating two different sets of sites

Put \(F_i=F\cap\Omega_i\) for \(i=0,1\).
For any integers \(L,n\ge1\) we construct an array of inverse words \(h_{jl}\), \(1\le j\le n,\ 1\le l\le L\), fixing the tuple for \(P'\), of lengths at most
\[
               \lambda L n+2\lceil18(4b_0s^2 L)^2\rceil+b_0-1 .      \tag{6}
\]
Require the sets \(h_{jl} F_0\) pairwise disjoint across the **whole** array.
For the sets \(h_{jl}F_1\) require disjointness only at each **fixed** \(j\).

We construct each word after its predecessors in the row order of this array.
Let the candidate be \(f w' u\), with \(w',u\) independent and \(f\) a correction on the left.
Take \(u\) to be the lazy inverse walk of C2983 (8), using \(2\lceil18(4b_0s^2 L)^2\rceil\) independent uniform letters in \(e,a^{-1},b^{-1}\).
For every \(v\in F_1\), each image \(uv\) has probability at most \(1/(4b_0s^2 L)\) since \(v\) has infinite orbit.
Conditional on \(w'\) the same bound holds for every possible image \(w'uv\).

For \(w'\) we need a bound at all points in \(\Gamma F_0\).
There are at most \(2s^3\) distinct stabilizers there.
Take one point for each distinct stabilizer, and let \(\Lambda\) be the kernel of the conjugation action on this list of stabilizers.
Then \([\Gamma:\Lambda]\le H\).
For each selected point \(v\) there are at least \(N+1\) images by inverse words of length through \(N=4H b_0s^2 n L\).
Indeed if successive image sets were equal, that finite set would be invariant under both inverse permutations, hence under \(\Gamma\), which is impossible.
At least \((N+1)/H\) of these distinct images can use representatives with a common value in the finite quotient.
Correct those representatives on the left by the same inverse word of length at most \(H-1\) to put them in \(\Lambda\).

As in C2997 after (5), independently choose one of the corrected words uniformly for each selected point, multiplying in a fixed order to give \(w'\).
If there are no selected points use \(w'=e\).
The length is at most \(2s^3(N+H-1)\le\lambda L n\).
For any \(x\in\Gamma F_0\) use the chosen point \(v\) with stabilizer \(\Gamma_x\).
Condition on every word except its own factor \(h\) and write \(w'=y h z\).
Then \(z\in\Lambda\) gives \(\Gamma_{zx}=\Gamma_x=\Gamma_v\), so distinct images of \(v\) under \(h\) give distinct images of \(zx\).
Multiplication by \(y\) preserves the distinction.
Thus each image \(w'x\) has probability at most \(H/(N+1)\le1/(4b_0s^2 n L)\).
Conditional on \(u\) this gives the same bound for \(w'uv\) for all \(v\in F_0\).

For each possible tuple image fix a returning inverse word \(f\) of length at most \(b_0-1\), using the finite permutation action.
For every \(v\in F_0\) and every one of the at most \(b_0\) corrections, the previously occupied \(F_0\) images rule out at most \(s n L\) target points for \(w'uv\).
For \(F_1\) at most \(s L\) points are ruled out for each \(v\) and correction.
The two union bounds are each at most \(1/4\).
Thus there is a choice avoiding both sets of collisions, and using the actual correction now gives the next word of (6).

### The independent blocks and the shared variables

Apply C3055 to the presentation of \(P'\) with the words (6).
For a fixed \(j\) the sets \(h_{jl}F\) are disjoint as \(l\) varies, since the two types of sites are invariant.
Hence we have the required direct product of copies of the group generated by \(x_i=g'_1(g'_i)^{-1}\), by inspecting each support separately.
Take
\[
           Z=\bigoplus_{\Omega_1} Z(B_0),\qquad
           U_j=\bigoplus_{v\in\bigcup_l h_{jl} F_0}B_0 .
\]
They form an internal direct product by the disjointness of the site sets, and \(Z\) is torsion-free abelian.
Each translated group in block \(j\) is contained in \(Z\times U_j\).
This does not require the coefficient operators over \(K\) to commute with any lamp.

Before translation each \(x_i\) is supported on \(F\) and the \(x_i\) are distinct.
For any scalar combination we have
\[
        \sum_i v_i x_i
                =g'_1 \sum_i v_i (g'_i)^{-1} .
\]
Multiplication by this unitary and passage to the adjoint preserve the positive singular law and the kernel mass in the scalar finite trace.
Conjugating the coefficients still gives a unit vector.
Thus the scalar tests of C3055 reduce to supports from (5), using right cosets for the subgroup and then padding \(F\) to \(s\) sites.
Their uniform limiting mass is bounded by (1).
The length in (6) has linear coefficient \(\lambda\) independent of \(L\) in front of \(Ln\).
C3055 (3) therefore gives the stated uniform conclusion for \(P'\) at each order in (3), taking the maximum over the finitely many possible widths and position counts.

For each law in (1) the operator is a positive contraction of trace \(1/r\), by the unit vector condition and distinctness.
The mass through \(0\le u<1\) is at most \((1-1/r)/(1-u)\) by bounding the contributions to the trace from the two parts.
This proves \(\rho_*\le1-1/m\).
In particular some positive order always satisfies (3), giving injectivity of \(P'\) and hence \(P\).
For a fixed tuple, the finitely many supports and the compact coefficient spheres give a weakly compact set of scalar laws.
Its limiting upper mass equals the largest kernel trace by the compactness argument of C2992.
This verifies the fixed tuple assertion.

### Removing the normalization

Use the proof of C2987 through its (6), without its extra hypotheses for the logarithmic estimates.
The invariant kernel belongs to the algebra over \(K\) by square summability, giving the common kernel with \(E_K X\).
Adding this projection in a separate set of columns at an existing position, then factoring through the invariant square root, gives a contraction of the required form with width \(w+k\).
The tuple orbit size stays at most \(b_0\) by invariance and uniqueness of the factors.
The index of the permutation kernel is at most \(b_0!\), so the lower bound in C2987 (6) is uniform in \(m,b_0,d\).
The normalized estimate just proved applies with the original positions.
C2986 (4) gives the comparison of the moments off zero.
When \(q=1\) is allowed, C2986 (1)–(3) give \(0\le D_0\le-\tau\log P\) for this normalized Gram \(P\).
The calculation at the end of C2987 gives (4), using zero padding in the rectangular case.
For the injective scaled identity no additional columns are needed.
The invariant normalization preserves the loss and the hypotheses of C2980 v2 (7a).
Integrability of the normalized negative logarithm gives \(t\tau\mathbf1_{[0,e^{-t}]}(P)\to0\) by integrating on \([t/2,t]\).
Thus the two inequalities there give \(\eta=d\), with the exclusions stated above.

### What a failure of the scalar test supplies

Suppose the family consists of torsion-free groups and (1) is positive.
Choose a sequence with \(u\downarrow0\) and masses at least \(\rho_*/2\).
Pass to a fixed \(r\), a convergent sequence of coefficient vectors and a subsequence on which each word relation on the \(r\) indicated labels is eventually constant in truth value.
The last step uses successive subsequences for the countable set of words and then the diagonal sequence.
The eventually trivial words form a normal subgroup of the free group.
The quotient is torsion-free since each relation \(w^l=e\) for \(l\ge1\) implies \(w=e\) in every approximating group.
The marked elements remain distinct.

All moments of the contractions in (1) converge to those on this quotient with the limiting coefficients, by expanding the fixed powers and testing the finitely many relations.
The laws converge weakly by polynomial approximation on \([0,1]\).
The limiting law has mass at least \(\rho_*/2\) on each closed interval \([0,\epsilon]\), \(\epsilon>0\), hence at zero.
It still has trace mean \(1/r\).
The limiting nonzero complex group ring element thus has rank strictly between zero and one.
C1396 with trivial finite subgroup and the finite generation conclusion gives the claimed torsion-free group and the divergent integral Gram matrix.

For the length bound I checked the earlier inverse walk and the construction using finitely many stabilizers, the local literature on coset covers, the public project directory and the external literature on quantitative coset covering.
I found no direct simultaneous linear bound for the arbitrary inverse words and site sets in this question.
Only the sites in \(\Omega_0\) have to be kept disjoint across the whole array.
The cost quadratic in \(L\) at the remaining sites is paid before \(n\) tends to infinity.

## Current assessment

[Selected decision](#decision-reviewed-scalar-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments under a scalar test for arbitrary site permutations and commuting automorphisms, with torsion-free lamp center. The original comparison, the fixed tuple test, and the alternative for arbitrary torsion-free lamp groups. |
| argument | [Argument](#argument) | First displacement, an array with two levels of support separation, application of the shared abelian coordinates estimate, normalization and a marked limit creating fractional rank in the alternative. |
| dependency | [C3055](Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) | Conditional estimate on blocks and the rate criterion for logarithmic moments. |
| dependency | [C2997](Yin_C_A2997_v1.md#decision-reviewed-site-growth) | First restriction and simultaneous distributions at sites with few conjugate stabilizers. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Support of noncentral values and the block presentation after subgroup restriction. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Coordinate comparison for automorphisms before the extra site hypothesis. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Two-cut comparison, displacement of a bounded set on large orbits and the inverse walk estimate (8). |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Compactness of the scalar laws and limiting masses. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Invariance and filling of the kernel, normalization, loss and restoration of the summed trace. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Moment and loss comparison by an invariant normalization. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact scaled identity, invariant factorization and (7a). |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Finite generation conclusion with trivial finite subgroup from a noninteger rank on a torsion-free marked limit. |
| support | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | Example with only one available image at each height. |

### Decision reviewed-scalar-test

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:46 |
| status | proved |
| reason | The inverse walk separates the central sites within blocks while the stabilizer distributions separate the other sites across the entire array. R3051 verifies the length, the scalar threshold and the marked limit implication. The alternative does not establish a positive limiting mass. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments under a scalar test for arbitrary site permutations and commuting automorphisms, with torsion-free lamp center. The original comparison, the fixed tuple test, and the alternative for arbitrary torsion-free lamp groups. |
| argument | [Argument](#argument) | First displacement, an array with two levels of support separation, application of the shared abelian coordinates estimate, normalization and a marked limit creating fractional rank in the alternative. |
| dependency | [C3055](Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) | Conditional estimate on blocks and the rate criterion for logarithmic moments. |
| dependency | [C2997](Yin_C_A2997_v1.md#decision-reviewed-site-growth) | First restriction and simultaneous distributions at sites with few conjugate stabilizers. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Support of noncentral values and the block presentation after subgroup restriction. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Coordinate comparison for automorphisms before the extra site hypothesis. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Two-cut comparison, displacement of a bounded set on large orbits and the inverse walk estimate (8). |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Compactness of the scalar laws and limiting masses. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Invariance and filling of the kernel, normalization, loss and restoration of the summed trace. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Moment and loss comparison by an invariant normalization. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact scaled identity, invariant factorization and (7a). |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Finite generation conclusion with trivial finite subgroup from a noninteger rank on a torsion-free marked limit. |
| support | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | Example with only one available image at each height. |
| review | [R3051](../audits/reviews/Yin_R_A3051_v1.md#finding) | Independent review of the entire comparison, fixed supports, all orders permitted by the threshold, the normalization and the torsion-free consequence. |
