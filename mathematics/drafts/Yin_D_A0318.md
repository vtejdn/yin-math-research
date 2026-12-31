---
author: Yin
---

# DoS on whether restriction to an index two copy can square the small singular values

For the individual torsion-free question of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), consider one finite identity which would recur on all scales.
The test below forces a strictly negative logarithm on the eliminated block whenever the input has no spectral gap.
In the direct product with a central cyclic group, even that choice of block requires the input at phase one to be an individual counterexample already.
I have no realization of the identity with negative logarithm.

## A single restriction

Let \(G\) be torsion-free and let \(\alpha:G\rightarrow G\) be an injective homomorphism with image \(H\) of index two.
Choose a basis \(g_1,g_2\) of \(\mathbb ZG\) as a right \(\mathbb ZH\)-module by taking representatives of the cosets \(g_iH\).
Write \(\Phi\) for the matrix of left multiplication in this basis followed by \(\alpha^{-1}\) on the entries, also applied in blocks.
Use left convolution, regular probability trace summed over the matrix diagonals, and \(\mathcal P\) on strictly positive singular values.
The unitary \(\delta_i\otimes\delta_x\mapsto\delta_{g_i\alpha(x)}\) identifies the two actions.
Each of the two diagonal trace terms samples the original spectral projection at a translate of the identity, so the entire singular measure, including nullity, doubles under \(\Phi\).

Seek \(A\in M_k(\mathbb ZG)\), \(k\ge1\), \(r\ge0\), and a boundedly invertible \(D\in M_{k+r}(\mathbb ZG)\) such that
\[
             \Phi(A)\oplus I_r=L\big(D\oplus A^*A\big)R.             \tag{1}
\]
Here \(L,R\) are products of elementary shears, permutations and diagonal group units over \(\mathbb ZG\).
All entries have finite support.
Compare the [signed squares of C2074](../claims/Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step).
Restriction supplies two copies in trace without requiring a sign character on the support, a factorization of \(I-T^2\), or compatible choices of matrices in longer strings.
The price is an actual embedding and an equality with the same \(A\) on the right.
There is no lamp comparison as in [C2622](../claims/Yin_C_A2622_v1.md#statement), extra coefficient of infinite support, change of cut on [the integral graph](../claims/Yin_C_A2729_v1.md#arbitrarily-spaced-positions), or limiting rank change.

Nullity in (1) gives \(2\nu(A)=\nu(A)\), hence \(A\) is injective.
Put \(F(t)=\mathrm t\mathbf1_{(0,e^{-t}]}(|A|)\).
I obtain
\[
          2\int_{T/2}^T F(t)\,dt=-\mathcal P(D)+o(1)
                                \qquad(T\rightarrow\infty).          \tag{2}
\]
In particular a positive logarithm is impossible.
A zero logarithm forces a spectral gap.
A negative logarithm \(-b\) gives
\[
       b/2\le\liminf_{T\to\infty}T F(T)
             \le\limsup_{T\to\infty}T F(T)\le b
\]
by monotonicity on the intervals ending at \(2T\) and \(T\).
Thus the **same** \(A\) would satisfy \(\mathcal P_G(A)=-\infty\), also on its finitely generated support subgroup by right coset decomposition.
A possible block in isolation is one fixed negative pencil from [C1222 (2)–(4)](../claims/Yin_C_A1222_v1.md#statement), taking \(f=\mathbf1_{(0,1)}\) at one sufficiently large scale as in C2074.
[The review](../audits/reviews/Yin_R_A1173_v1.md#finding) covers the pencil, including bounded invertibility.
Embedding its group in \(G\) preserves the logarithm but supplies no equality (1).

## Why a neutral block fails

For an injective bounded square \(X\) write \(p_T(X)=\mathrm t\max\{\log|X|,-T\}\).
For boundedly invertible \(V\),
\[
                p_T(XV)=p_T(X)+\mathcal P(V)+o(1),
\]
and likewise on the left.
Indeed first take contractions and multiply [C1327 (2)](../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) by the matrix size to use the summed trace.
If \(|V|\ge e^{-h}\) with \(h\ge0\), the overlap integral is at most \(h\,\mathrm t\mathbf1_{[0,e^{-(T-h)}]}(|X|)\) for \(T>h\).
This tends to zero by injectivity.
Scaling a size \(n\) matrix by \(e^a\) adds \(na\) and replaces \(T\) by \(T+a\), which changes the cutoff term by \(o(1)\) for each fixed \(a\) by the same vanishing of the tail.
This removes the contraction condition.
The multipliers in (1) have logarithm zero by [multiplicativity and the shear calculation](../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Since \(p_T(A^*A)=2p_{T/2}(A)\), (1) gives \(2p_T(A)=\mathcal P(D)+2p_{T/2}(A)+o(1)\).
Integrating the difference of the two floors gives (2).

If \(\mathcal P(D)=0\), (2) gives \(T F(T)\rightarrow0\).
Take \(c=\log\max(1,\|L\|\|R\|)\).
For \(2t>c\) the inverse image under \(R\) of the small space of \(|A|\) at \(e^{-t}\) in the last summand has unchanged dimension and output norm at most \(e^{c-2t}\) times input norm in (1).
By [the spectral dimension comparison](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), \(2F(2t-c)\ge F(t)\).
If \(F(t_0)>0\) for some \(t_0>c\), iteration at \(t_j=c+2^j(t_0-c)\) gives \(t_j F(t_j)\ge(t_0-c)F(t_0)>0\).
This contradiction excludes the construction with \(D=I\) even if an independent argument could put zero in the spectrum.

## Testing the central cyclic extension

Take \(G=K\times\langle z\rangle\) with \(z\) infinite cyclic and \(\alpha(x,z^j)=(x,z^{2j})\), using representatives \(1,z\).
Assume complex strong Atiyah for torsion-free groups, since [C1114](../claims/Yin_C_A1114_v1.md#statement) treats failure.
Write \(E\) for the actual division closure of \(\mathbb CK\) in its affiliated algebra.
It is a division ring by [the division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
Use \(S=E[z,z^{-1}]\) inside the division closure for \(G\) by [the cyclic coordinate argument](../claims/Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant).

For \(X=A,A^*,D\), the map on columns over \(S\) is injective since its regular operator is injective.
For the adjoint we use equality of the two nullities of a square matrix in a finite tracial algebra by polar decomposition.
The cokernel of \(X\) has finite right \(E\)-dimension \(m(X)\).
Indeed after multiplying by a power of \(z\) we may take the entries of a size \(n\) matrix to have degrees from zero to \(a\).
Inside any interval of \(N>a\) consecutive powers the input on its first \(N-a\) powers has image of dimension \(n(N-a)\) in the interval.
Hence the image of the interval in the cokernel has dimension at most \(na\), and increasing intervals exhaust it.

Restriction from \(S\) to \(E[z^2,z^{-2}]\) leaves this dimension unchanged.
After renaming \(z^2\) as \(z\) the restricted matrix is \(\Phi(A)\).
The multipliers are units over \(S\).
For injective square maps \(X,Y\), the map induced by \(X\) identifies the cokernel of \(Y\) with the kernel of the quotient from the cokernel of \(XY\) onto that of \(X\).
Thus (1) gives
\[
                m(A)=m(D)+m(A^*)+m(A).
\]
In particular \(A^*\) is bijective over \(S\), so \(A^{-1}\) is a Laurent matrix over \(E\) by taking adjoints.
Every specialization \(A(u)\), \(|u|=1\), is therefore injective with affiliated inverse obtained by specializing this Laurent matrix.

If just one phase \(w\) has \(\mathcal P_K(A(w))>-\infty\), both square roots of \(w\) have that property.
Indeed on specializing the restricted matrix at \(w\), the action of the original \(z\) is the numerical matrix with rows \((0,w),(1,0)\), unitarily diagonalizable with eigenvalues \(u,-u\) where \(u^2=w\).
Consequently the left side of (1) has blocks \(A(u),A(-u),I_r\) up to unitary conjugation.
The right side has finite logarithm by multiplicativity since the shears and units remain invertible and \(D(w)\) has a bounded inverse.
The latter follows by Fourier transformation in \(z\), since a common positive lower bound for \(D^*D\) holds almost everywhere and extends to every phase by norm continuity.
This proves the assertion about the two roots.

Iteration gives arbitrarily many distinct phases at which \(A(u)^{-1}\) belongs to [the logarithmic ring of C513](../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
After shifting exponents into \([0,a']\), interpolation at \(a'+1\) such phases puts every Laurent coefficient of \(A^{-1}\) in that ring.
The logarithmic ring on \(G\) contains these coefficients and the powers of \(z\) and is closed under sums and products, so \(A^{-1}\) has integrable positive logarithm on \(G\).
This contradicts (2) for a negative block.

In particular \(A(1)\in M_k(\mathbb ZK)\) must itself have logarithm minus infinity for any negative-block realization in this extension.
The obstruction concerns this specific doubling map, and the neutral-block exclusion holds for every index two copy.
The remaining construction would need a way to realize (1) with a negative block beyond the phase argument, or an independent construction of the divergent specialization.
The individual torsion-free question remains open.
