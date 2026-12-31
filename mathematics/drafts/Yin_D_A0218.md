---
author: Yin
---

# DoS — Can finite column relations among all powers detect a divergent logarithm?

I tested this question for Yin on 30 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#central-obstruction-and-key-open-points).
This is an exploratory obstruction, without independent review.

## The proposed test and its outcome

Use the four phases of [C2207](../claims/Yin_C_A2207_v1.md#four-conjugations) on an injective sparse integral matrix \(A\) of size \(k\) on a group \(J\).
Write \(n=128k\), \(K=J\times\mathbb Z^3\), \(\Lambda=K\times\langle z_4\rangle\) and \(U=R_4R_4'\).
The trace is the group trace summed on matrix diagonals.
The question was whether divergence of \(\sum_{j\ge0}\mathrm t(U^{2^j})\) forces a relation among the columns of the powers after reduction at some prime.
Allow arbitrary finite support and all right translates by \(K\), so the coefficients can use every original group letter.

I used two versions of this test on the same input.
Let \(R\) be a field of characteristic \(p>0\) or \(\mathbb Z/p^a\mathbb Z\) with \(p\) prime and \(a\ge1\).
In each test the columns \(x_j\) are arbitrary, with finitely many nonzero.

* At every odd prime, test injectivity of
  \[
       \bigoplus_{j\in\mathbb Z}(RK)^n\longrightarrow (R\Lambda)^n,
       \qquad (x_j)\longmapsto\sum_j U^j x_j .                       \tag{1}
  \]
* At every prime including two, test the integral columns of \(Z^j V\) with \(Z=1024(2I-U-U^*)\) and \(V\) the unnormalized slot inclusion below.
  On these columns the test is
  \[
       \bigoplus_{j\ge0}(RK)^k\longrightarrow (R\Lambda)^n,
       \qquad (x_j)\longmapsto\sum_j (Z^j V)x_j .                     \tag{2}
  \]
  The entries of \(Z^j V\) are computed before reduction.
  There is no reduction of \(U\) itself at two.

Both maps can be injective simultaneously with divergence, even with the trace congruences of [C2209](../claims/Yin_C_A2209_v1.md#four-phases-and-the-usual-sum-trace).
On torsion-free groups the two original determinant questions remain equivalent to their tests on the inputs constructed below, all of which pass (1) and (2).
The construction uses no determinant sign assumption.
The previous independent checks cover the [tree estimate](../audits/reviews/Yin_R_A1371_v1.md#finding), [sparsification](../audits/reviews/Yin_R_A2171_v1.md#finding), [unitary identities](../audits/reviews/Yin_R_A2172_v1.md#finding) and [original congruence example](../audits/reviews/Yin_R_A2174_v1.md#finding).
Their review scope ends before the module arguments in this draft.

## A tree boundary on the original integral matrix

Let \(T\in M_m(\mathbb ZG)\) be injective, let \(r=\|T\|_{\ell^1}\) and take \(F\) free on \(a,b\).
Use the deterministic part of [C1417](../claims/Yin_C_A1417_v1.md#traces-and-the-part-on-the-tree), before erasures.
On the two types of oriented edges \(f\rightarrow af,bf\) of the tree, take
\[
  \partial=(a-1,b-1),\qquad
  H=I_2\otimes T^*T+(\partial^*\partial)\otimes I_m
       \in M_{2m}(\mathbb Z[G\times F]).
\]
The two group factors commute.
The kernel of the tree boundary has trace one, and on its orthogonal complement \(\partial^*\partial\) lies between \(4-2\sqrt3\) and \(8\).
Thus \(H\) is injective, \(\|H\|_{\ell^1}\le 2r^2+16m\), and with the omitted-zero convention
\[
  \mathcal P(H)=2\mathcal P(T)+E,\qquad
  m\log(4-2\sqrt3)\le E\le m\log(r^2+8).                              \tag{3}
\]
Indeed the kernel summand has exactly the law of \(T^*T\), and the other summand has trace \(m\).

Now take any commutative coefficient ring \(R\).
Root the tree at any vertex and number edges by the distance of the farther endpoint from the root.
If the last occupied level of a nonzero finite column \(x\) is \(l\), the component of \(Hx\) on level \(l+1\) repeats each level \(l\) coefficient on its three children with signs.
At the farther endpoint only the parent contributes to \(\partial x\), and the value of \(\partial x\) at the next endpoint is zero.
The \(T^*T\) term does not change the tree edge.
Consequently \(H\) is injective on finite columns over every \(R\), independently of any injectivity of \(T\).
The same is true of every monic polynomial in \(H\), by looking at the last level.

In fact the finite columns are free over the right polynomial ring \(R[G][t]\) with central variable acting by \(xt=Hx\).
At level one retain every coordinate vector.
At each subsequent level omit one designated child of each parent for each matrix coordinate and retain the other two children.
On the next level the map from the previous level induced by \(H\), followed by projection onto the omitted children, is a signed coordinate bijection.
Hence the images of a basis on the previous level, together with the retained singletons, form a basis on the new level.
Induction on levels gives an \(R[G]\)-basis of all \(H^j e\) with \(j\ge0\) and \(e\) retained, since each step only adds terms in earlier levels.
The choice of root and children is auxiliary and gives no basis equivariant under all of \(F\).

## Keeping the original translations

For finitely generated \(G\) one may take \(J=G\times F\) or embed it in \(J=P(G\times F)\) from [C1359 v2](../claims/Yin_C_A1359_v2.md#one-presentation-and-its-quotients).
The latter choice preserves torsion-freeness in the torsion-free case and every homomorphism from \(J\) to the class \(\mathcal X\) there is trivial.
Right cosets preserve the regular spectral law and the finite column injections.
Use the [sparse construction of C2206](../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) on \(H\).
In the six-generator case one may append six separate one-by-one blocks consisting of the six generators to make the support generate \(J\).
Pad by identities to the next strictly larger power of two, isolating the last eight slots as in [C2209](../claims/Yin_C_A2209_v1.md#choice-of-the-input-and-spectral-variables).
Call the result \(A\).
All row and column counts are at most three signed terms.
The extra defining equations have unit pivots and give invertible integral row and column changes from \(H\) with identity summands.
The single group elements are units as well.
Hence both \(A\) and \(A^*\) act injectively on finite columns over every \(R\), using \(H=H^*\).
The changes preserve divergence and have bounded logarithmic cost at bounded \(m,r\) by C2206.
The four phases are adjoined afterwards, so the assertion about images in \(\mathcal X\) concerns \(J\).

## The columns of the powers

Use the [slot partitions](../claims/Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates) with integral columns \(v,w\), so \(v^*v=w^*w=8I\) and \(w^*v=2A\).
Put \(P=vv^*/8,\ Q=ww^*/8,\ X=P+Q-I\).
For \(2\) invertible in \(R\), a finite column satisfying \(Xx=0\) has \(x=Px+Qx\), \(QPx=PQx=0\).
Applying \(w^*\) to the first zero product and \(v^*\) to the second gives \(Av^*x=A^*w^*x=0\).
Thus \(Px=Qx=0\) and \(x=0\).

Write \(F_i=2-z_i-z_i^{-1}\).
By [the block recursion of C2207](../claims/Yin_C_A2207_v1.md#four-conjugations) the off-diagonal block \(Y_4\) of \(R_4\) satisfies \(Y_4^2=4^{-3}F_1F_2F_3(I_8\otimes X^2)\).
Each \(F_i\) acts injectively by its unit leading coefficient in \(z_i\).
This gives finite column injectivity of \(Y_4\) over \(RK\).
With \(y=z_4-1\) one has
\[
 U-I=R_4(R_4'-R_4)
     =y R_4\begin{pmatrix}0&-z_4^{-1}Y_4\\Y_4&0\end{pmatrix}.
\]
The coefficient \(D\) of \(y\) at \(y=0\) is injective on finite columns since \(R_4^2=I\).
Expansion at \(z_4=1\) is injective on Laurent polynomials even over \(R\), by first clearing negative powers.

For (1), shift the exponents by multiplying the output by a power of \(U\), then change from \(U^j\) to \((U-I)^j\) by the unitriangular binomial transformation.
If the first nonzero new input is \(x'_d\), the coefficient at \(y^d\) is \(D^d x'_d\ne0\).
This proves (1).
The same argument allows a finite column \(x\) over the **whole** \(R\Lambda\) in a scalar relation \(f(U)x=0\).
Over a field, after clearing negative exponents take the first nonzero coefficient of \(f(1+y)\) and the first nonzero coefficient of \(x\).
Their orders add, and the leading coefficient is the scalar times the corresponding power of \(D\) applied to the leading column.
Hence every nonzero scalar Laurent polynomial acts injectively.
Over \(\mathbb Z/p^a\mathbb Z\) this holds for polynomials nonzero modulo the odd prime \(p\), by removing the common power of \(p\) from a hypothetical nonzero kernel column and reducing modulo \(p\).

For (2), put \(V=v\) in one of the sixteen copies of \(X^2\), with zero entries in the others.
By [C2209 (5)](../claims/Yin_C_A2209_v1.md#choice-of-the-input-and-spectral-variables) and \(16X^2v=v A^*A\),
\[
        Z^j V=V(F_1F_2F_3F_4)^j(A^*A)^j .
\]
This is integral and \(V\) is injective over every \(R\) because each of its columns has unit entries in its own disjoint slots.
At the largest occupied index \(j\), the coefficient at \(z_4^j\) is \((-1)^j V(F_1F_2F_3)^j(A^*A)^j x_j\ne0\).
This proves (2) at all primes.
For any finite subset of the indexed family of individual translated columns in (2), the integral column matrix has full column rank modulo every prime.
Its maximal minors therefore have greatest common divisor one, so all Smith factors are one.
In (1) the analogous conclusion is away from two after clearing powers of two.

## What this excludes

Take \(T=x^*x\) from [C1114](../claims/Yin_C_A1114_v1.md#statement) on the finitely generated support subgroup and use \(J=G\times F\).
All nonidentity torsion elements have order two.
Equation (3) and the sparse reduction give a fixed injective \(A\) with \(\mathcal P(A)=-\infty\).
Hence [C2207 (1)–(2)](../claims/Yin_C_A2207_v1.md#a-single-sequence) gives strictly decreasing positive dyadic traces tending to zero with infinite sum.
The [congruence argument of C2209](../claims/Yin_C_A2209_v1.md#paying-for-the-powers-of-two) still applies.
Its moment count uses only the torsion restriction on \(J\), the power-of-two size and the same slot normalization, and the isolated scalar block gives the Laurent coefficient divisibility for all integral functions.
This combines those congruences with (1) and (2) on one group at one size.

Conversely, for either torsion-free question start with the injective test of [C1397, part 1 at trivial finite subgroup](../claims/Yin_C_A1397_v1.md#statement).
On the resulting family with \(J=P(G\times F)\), convergence of the dyadic sum for every input, or a uniform bound in \(k\), would give the respective lower bound by C2207 (2) at exponent one, the sparse cost and (3).
The reverse implications follow from the same estimates.
This retains the difficulty even with all original right translates and arbitrarily high precision.
In particular, conditional on failure of complex strong Atiyah, [C1114](../claims/Yin_C_A1114_v1.md#statement) would already give a torsion-free divergent example passing both tests.

The regular action missing in the abstract model of [C1894](../claims/Yin_C_A1894_v1.md#statement) is present here.
The extra information survives at unbounded word length, beyond the finite inversion tests of [E0003](../strategies/Yin_S_E0003.md#central-obstruction-and-key-open-points) and the lifting tests of [S113](../strategies/Yin_S_A0113.md#central-obstruction-and-key-open-points).
The obstruction is that the tree boundary has a whole unit of Hilbert kernel dimension invisible to finite columns.
This rules out forcing a modular relation of the indicated kinds from logarithmic loss alone on the unrestricted class.
It leaves open estimates using torsion-freeness to control the real sizes of inverse maps on these column spans or their interaction with the remaining translates in \(z_4\).
The Smith factors of the columns give no such estimate on their Gram matrices.
