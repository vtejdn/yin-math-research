---
author: Yin
---
# Hyperbolic groups attaining the full assembly denominator in every dimension

The least denominator for exponential decay can exceed that for finite support by an arbitrarily large factor even when every nontrivial finite subgroup has order two.
The example uses a root of a line bundle over a hyperbolized projective space.
The coefficient of the last power in a binomial expansion detects the exact exponent of each prime dividing the stabilizer order.

I developed this construction for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) along [S48](../strategies/Yin_S_A0048.md#route).
It tests the [universal denominator](Yin_C_A1403_v1.md#statement) against groups on which the [twisted finite-support ranks](Yin_C_A1177_v1.md#statement) are already known.
For an earlier application of hyperbolization to the trace conjecture see [Lafont and Ruffoni, Corollary 1.12 and the discussion of Roy's example](../literature/pdf/LR24.pdf#page=8).
For the comparison in dimension two see [C1173](Yin_C_A1173_v1.md#all-divisors-occur).

## Statement

For every \(d\ge1\) and \(m\ge0\), there is a word-hyperbolic group \(G\) with central cyclic subgroup \(C\) of order \(d\), torsion-free virtually compact special quotient \(\Gamma=G/C\), and a cocompact model \(X\) for proper actions of dimension \(2m\) with constant stabilizer \(C\).
Write
\[
                        D=d^{m+1}\prod_{p\mid d}p^{v_p(m!)} .
\]
Then \(\ell(G)=d\), and with the ordinary group trace summed on matrix diagonals,
\[
           \tau\mu_G(K_0^G(X))=\tau K_0(C^*_rG)=D^{-1}\mathbb Z .      \tag{1}
\]
The least common denominator of complex group-ring ranks is \(d\).
For matrices with exponentially square-summable coefficients in a word length, allowing any positive exponent, the least common denominator is \(D\).
In fact a selfadjoint finite matrix over \(\mathbb Z[i]G\) with a spectral gap at zero has positive spectral projection of trace in \(1/D+\mathbb Z\).

Thus \(D\) is optimal for the assembly bound with model dimension at most \(n\), for both \(n=2m\) and \(n=2m+1\).
Already at \(d=2\), the ratio between the two rank denominators is \(2^{m+v_2(m!)}\).
The finite matrix in the last assertion is invertible in the reduced matrix algebra and has full rank.

## Argument

For \(m=0\) take \(G=C\) and \(X\) a point.
Here use the trivial quotient, the average over \(C\) and the elementary decomposition of the regular representation.
We now construct the groups for \(m\ge1\).

### The manifold

There is a closed connected oriented smooth aspherical manifold \(Y^{2m}\) with a smooth degree-one map
\[
      f:Y\longrightarrow M=\mathbb{CP}^m,\qquad
                   TY\oplus\mathbb R^a\simeq f^*TM\oplus\mathbb R^a,      \tag{2}
\]
such that \(\Gamma=\pi_1 Y\) is word hyperbolic and virtually compact special.
Here and below we use the same symbols for trivial bundles and their fibers.
We spell out the choice of pieces needed for the two properties to hold together.

Take the preliminary Gromov hyperbolization of a smooth triangulation of \(M\), using barycentric subdivision for foldability.
Use [Bustamante, Reyes and Riolo, Theorem A and the construction of Corollary 1.1](../literature/pdf/BRR26.pdf#page=2) for the foldable smooth cubulation and the degree-one stably tangential map to \(M\).
The input to strict hyperbolization is compact, homogeneous without boundary, foldable and nonpositively curved by [Lafont and Ruffoni, Corollary 2.8 and the start of §3](../literature/pdf/LR24.pdf#page=20).
One may use the cubical subdivision indicated there when needed, retaining smoothness on cubes and the folding by subdividing and folding the target cube.
Choose the stably parallelizable Charney–Davis manifold given by [BRR26, §3.5](../literature/pdf/BRR26.pdf#page=19).
That argument passes to a deeper principal congruence subgroup of the original arithmetic group and retains the Charney–Davis construction.
Thus it uses a hyperbolizing lattice as in [LR24, §3.1 and Remark 3.3](../literature/pdf/LR24.pdf#page=22).
Use its piece for strict hyperbolization.
The normal smooth structure and [BRR26, Lemma 2.7](../literature/pdf/BRR26.pdf#page=12) give stable tangentiality, and the degree-one assertion in the construction of Corollary 1.1 applies.
One may smooth the composite in its homotopy class.
Strict hyperbolization gives an aspherical manifold by the locally negatively curved polyhedral metric, and [LR24, Theorem 5.15](../literature/pdf/LR24.pdf#page=68) gives both group properties.
Only this version of strict hyperbolization is needed.
In particular the argument does not require the additional pinching conclusion of Corollary 1.1.
The group \(\Gamma\) is torsion-free since its finite-dimensional contractible free cover rules out a subgroup of prime order by the nonvanishing integral cohomology in every positive even degree for such a subgroup.

### An integral top pairing

Let \(L=f^*\mathcal O(1)\), \(x=L-1\) in \(K^0(Y)\).
We have
\[
             x^{m+1}=0,\qquad
             \langle x^m,w\rangle=1\quad\text{for some }w\in K_0(Y).    \tag{3}
\]
Here the pairing is the ordinary complex K-theory and K-homology index.
To see the normalization, on \(M\) put \(z=\mathcal O(1)-1\).
The ordinary even-cell filtration gives free even K-theory and zero odd groups by the exact sequences of successive pairs.
The [rational Chern character](../audits/literature/LO01b/readme.md#yin) gives \(z^{m+1}=0\) and identifies \(z^m\) with the top relative Bott generator, choosing its sign.
Indeed the character of \(z^m\) is \(c_1(\mathcal O(1))^m\) in top degree with integral one, and that of the Bott generator is the top generator by the two-sphere calculation and external products.
Rational equality suffices by freeness.
The even-cell sequence in K-homology also gives zero odd groups and surjectivity onto the relative top group.
Thus a class \(w_M\) pairs to one with \(z^m\) by the Bott pairing.

For clarity, transfer this pairing along (2) without dividing by any characteristic number.
Embed \(Y\) in \(M\times\mathbb R^{2N}\) by the graph of \(f\) and a Euclidean embedding.
The normal bundle is stably trivial by (2), and after increasing \(2N\) it is trivial.
Indeed cancel \(TY\) stably by adding a complement in a trivial bundle.
Tubular collapse with an oriented framing gives
\[
                      S^{2N}\wedge M_+\longrightarrow S^{2N}\wedge Y_+ .
\]
On top integral cohomology the pullback has degree one by excision in the tubular neighborhood and the orientations.
In particular the pullback of the suspended \(x^m\) is the suspended \(z^m\) by the rational Chern character and freeness on the source, since \(f\) has degree one.
Suspending \(w_M\), applying the collapse in reduced K-homology and desuspending gives \(w\) as required.

### Taking roots

Let \(q:X\to Y\) be the universal cover.
It is contractible, so there is a Hermitian line \(R\) on \(X\) with a unitary identification
\[
                               R^{\otimes d}=q^*L .
\]
Let \(G\) be the group of lifts of deck transformations to unitary maps of \(R\) whose \(d\)-th tensor powers are the canonical deck actions on \(q^*L\).
In a trivialization, existence of a lift for each transformation amounts to taking the \(d\)-th root of a circle-valued function on a simply connected space.
The kernel \(C\) is the constant \(d\)-th roots of unity by connectedness, and it is central.
Thus \(G\) acts through \(\Gamma\) on \(X\) with stabilizer \(C\).
All finite subgroups lie in \(C\), so \(X\) with the lifted cell structure is the asserted model and \(\ell(G)=d\).
The finite kernel preserves word hyperbolicity since the quotient map is a quasi-isometry for word metrics.
Indeed lifted generators together with the finite kernel give word lengths differing from those in the quotient by at most one.

In the rational equivariant bundle ring of \(X\) write \(L,x\) also for their pullbacks.
Fractional powers below mean the finite binomial series in \(x\) truncated at degree \(m\), with the ordinary exponent laws by (3).
The line \(R\) is now equivariant and \(T=RL^{-1/d}\) satisfies \(T^d=1\).
Thus the idempotent of [C1403](Yin_C_A1403_v1.md#statement) is
\[
                       e_X=\frac1d\sum_{j=0}^{d-1}R^j L^{-j/d}.          \tag{4}
\]
Indeed this is the average of the powers of \(T\), whose character at the stabilizer generates the character group.
C1403 gives the upper bound in (1), with assembly surjectivity by [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) on the Cayley graph.
The average over \(C\) gives trace \(1/d\).
This already suffices for \(d=1\), so take \(d>1\) in the next calculation.

### Detecting the full denominator

There is a class \(v\in K_0^G(X)\) for which
\[
                     \tau\mu_G(v)=\frac1d\langle L^{-1/d},w\rangle .      \tag{5}
\]
Here is the calculation including the character convention.
Let \(A=C_0(X)\rtimes_{\max}G\) and \(\mathcal H_D\) be the Hilbert \(C(Y)\)-module of sections of an equivariant bundle \(D\) completed with inner products summed over the fibers of \(q\).
The crossed product acts by compact operators since compactly supported multipliers are sums of local multipliers on individual sheets.
Under dual Green–Julg take \(v\) corresponding to
\[
                      [\mathcal H_{R^{-1}}]\otimes_{C(Y)} w.
\]
For any equivariant bundle \(E\) the trivial-representation index of \(E\cap v\) is
\[
              I_X(E\cap v)=\langle [(E\otimes R^{-1})^C/\Gamma],w\rangle.
\]
Indeed the bundle correspondence after descent tensors the sections with \(E\), by the section formula in [C1173, (6)](Yin_C_A1173_v1.md#test-classes-on-the-fixed-sets).
For a cutoff \(b\) with \(\sum_g b(g^{-1}t)^2=1\), the range of the trivial cutoff projection consists of \(\sqrt d\, b\) times equivariant sections of \(E\otimes R^{-1}\).
This follows by summing \(b(t)b(g^{-1}t)g\) on sections.
The normalization is isometric since each point of the fiber occurs \(d\) times.
Equivariance is precisely invariance under \(C\) followed by descent for the free action of \(\Gamma\).
This proves the formula in any dimension by the cutoff pairing of [C1171, (5)](Yin_C_A1171_v1.md#index-and-bundle-conventions).
In (4) only \(j=1\) survives after tensoring by \(R^{-1}\) and taking invariants.
The identity of indices in C1403 proves (5).

For \(p\mid d\) and \(0\le i\le m\),
\[
            \frac1d\binom{-1/d}{i}
               = \frac{(-1)^i\prod_{a=0}^{i-1}(1+ad)}{d^{i+1}i!}
\]
has valuation \(-(i+1)v_p(d)-v_p(i!)\), strictly decreasing with \(i\).
The other factors \(\langle x^i,w\rangle\) are integers and at \(i=m\) this integer is one by (3).
Hence (5) has valuation \(-v_p(D)\) at every \(p\mid d\).
Together with the upper bound this gives a fraction of exact denominator \(D\).
The image contains the integers, proving (1).

### Comparing the two classes of coefficients

For finite supports decompose \(\ell^2(G)\) by the \(d\) characters of \(C\).
Choosing a section of \(G\to\Gamma\) identifies each summand with the twisted regular space of \(\Gamma\), with multiplier obtained by evaluating the extension cocycle at the character.
The normalized character vector in the kernel fiber and its translates by the section give the basis.
The diagonal trace is the average of the twisted traces since the identity vector has squared component \(1/d\) in each summand.
The matrices still have finite support there.
By [C1177, (1)](Yin_C_A1177_v1.md#decision-reviewed-special-twists) every such twisted rank is integral.
The trace \(1/d\) of the finite average proves sharpness.

For exponential square summability [C1403](Yin_C_A1403_v1.md#statement) gives the upper bound.
Realize the class of trace \(1/D\) in (1) by a difference of projections, then add the complement of the second projection to the first by direct sum.
This gives a projection \(P\) of trace in \(1/D+\mathbb Z\).
Approximate \(2P-1\) in norm within \(1/4\) by a selfadjoint matrix over \(\mathbb Q[i]G\).
Its spectrum avoids zero and the positive spectral projection has the same trace as \(P\) by the gap along the straight path.
Clearing denominators by a positive integer preserves this projection.
This also works for the finite group in dimension zero.

For completeness let \(H\) denote the resulting integral matrix scaled by its norm, so \(c^2\le H^2\le1\) for some \(c>0\).
The series for \((H^2)^{-1/2}\) in \(1-H^2\) has coefficients at most one and truncation errors decreasing geometrically.
Hence the positive spectral projection \((1+H(H^2)^{-1/2})/2\) admits approximations with exponentially small norm error and support radius growing at most linearly in the truncation order.
Applying to the identity columns gives exponential square summability for some positive exponent.
Its rank is its trace, proving the remaining assertion.

## Current assessment

[Selected decision](#decision-reviewed-optimal-denominator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:50 |
| status | open |
| reason | The geometry, index pairing and denominator comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp assembly and exponential rank denominators with a constant cyclic stabilizer and sharp finite-support denominator equal to its order. |
| argument | [Argument](#argument) | Tangential strict hyperbolization, integral K-homology transfer, taking a root over the universal cover, the regular idempotent and a gapped group-ring matrix. |
| dependency | [BRR26](../audits/literature/BRR26/readme.md#yin) | Degree-one stably tangential hyperbolization with the principal congruence choice in §3.5. |
| dependency | [LR24](../audits/literature/LR24/readme.md#yin) | Corollary 2.8, §3 and Theorem 5.15 for the same strict hyperbolization. |
| dependency | [LO01b](../audits/literature/LO01b/readme.md#yin) | Ordinary rational Chern character for the Bott pairing and collapse. |
| dependency | [C1403](Yin_C_A1403_v1.md#statement) | Identity of the two indices after rational twisting and the upper bounds. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity on a hyperbolic Cayley graph. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Formula (5) for the full index. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Tensor product of the descended correspondence with the section module in the proof of (6). |
| dependency | [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Integrality for all twists over the torsion-free virtually compact special quotient. |

### Decision reviewed-optimal-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:54 |
| status | proved |
| reason | I accept R1361 together with the separate adoption of C1403 after R1360. The compatible hyperbolizing lattice yields an integral top pairing. The resulting exact denominator for projection traces coexists with the finite-support denominator given by the central subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp assembly and exponential rank denominators with a constant cyclic stabilizer and sharp finite-support denominator equal to its order. |
| argument | [Argument](#argument) | Tangential strict hyperbolization, integral K-homology transfer, taking a root over the universal cover, the regular idempotent and a gapped group-ring matrix. |
| dependency | [BRR26](../audits/literature/BRR26/readme.md#yin) | Degree-one stably tangential hyperbolization with the principal congruence choice in §3.5. |
| dependency | [LR24](../audits/literature/LR24/readme.md#yin) | Corollary 2.8, §3 and Theorem 5.15 for the same strict hyperbolization. |
| dependency | [LO01b](../audits/literature/LO01b/readme.md#yin) | Ordinary rational Chern character for the Bott pairing and collapse. |
| dependency | [C1403](Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) | Identity of the two indices after rational twisting and the upper bounds. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity on a hyperbolic Cayley graph. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Formula (5) for the full index. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Tensor product of the descended correspondence with the section module in the proof of (6). |
| dependency | [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Integrality for all twists over the torsion-free virtually compact special quotient. |
| review | [R1361](../audits/reviews/Yin_R_A1361_v1.md#finding) | Independent inspection of the construction, top pairing, trace calculation, sharpness and cited interfaces with C1403 treated as an input. |
