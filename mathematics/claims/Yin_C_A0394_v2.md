---
author: Yin
---

# Finite annihilators of a spectral band in a free product with an infinite cyclic group

## Statement

### A general finite support result

Let \(H\) be any discrete group and \(\Gamma:=H*\langle u\rangle\) with \(\langle u\rangle\cong\mathbb Z\).
Choose a finite index set \(I\) with at least two elements and distinct \(a_i\in H\) for \(i\in I\).
Assume that both maps
\[
             (i,j)\longmapsto a_i^{-1}a_j,\qquad
             (i,j)\longmapsto a_i a_j^{-1}
\]
are injective on the ordered pairs of unequal indices.
Let \(N\ge1\) and let each \(c_i\in M_N(\mathbb C)\) be a nonzero scalar multiple of a unitary.
Act by left convolution on \(\mathcal H:=\ell^2(\Gamma)\otimes\mathbb C^N\) and put
\[
             A:=\sum_{i\in I}c_i a_i,\qquad X:=Au,\qquad T:=X+X^* .
             \tag{1}
\]
Let \(\Sigma\) be a nonempty compact subset of \(\sigma(T)\) separated by a positive distance from the remaining spectrum, allowing also the whole spectrum.
Set \(p:=\mathbf 1_\Sigma(T)\).

Fix a common orthogonal decomposition of \(\mathbb C^N\) into irreducible reducing subspaces of the \(c_i\).
Such a decomposition exists since invariant subspaces of a finite-dimensional unitary reduce it.
For each summand \(V\) write \(T_V,p_V\) for the corresponding restrictions to \(\ell^2(\Gamma)\otimes V\).
Suppose that \(\Sigma\cap\sigma(T_V)\) is infinite for every \(V\) with \(p_V\ne0\).
Let \(W\) be the sum of those summands with \(p_V\ne0\).

For every row \(b=\sum_g b_g g\in M_{1,N}(\mathbb C\Gamma)\) one has
\[
               bp=0\quad\Longleftrightarrow\quad
               b_g|_W=0\quad\text{for all }g\in\Gamma .
\]
Equivalently, for any finite \(F\subset\Gamma\), the kernel of the compression of \(p\) to \(F\) is \(\ell^2(F)\otimes W^\perp\).
For \(F\) containing the identity, the [quantity \(d_F\) of v1](Yin_C_A0394_v1.md#a-test-on-the-matrix-before-scalar-compression) therefore equals \(\dim_{\mathbb C}W\ge1\).
The result uses no torsion or geometric assumption on \(H\).

### The matrix band in Ope26e

Assume the construction and estimates of [Ope26e, §§4–10](../literature/pdf/Ope26e.pdf#page=8), preprint dated 23 September 2026, with sufficiently large final parameter as specified in the argument.
For \(\Gamma:=\Gamma_{\mathrm{proj}}\) and the original matrix \(T\) of [(10.17)](../literature/pdf/Ope26e.pdf#page=68), the spectral band defining \(p_0\) in (10.21) has no eigenvalues.
The general result applies to this band after a change of generators in \(\Gamma\).
Thus no stack of finite rows killing \(p_0\) has analytic rank greater than \(N-1\).
This rules out a counterexample from the [finite test in v1](Yin_C_A0394_v1.md#decision-reviewed-band-comparison) on this band under the indicated assumptions.
The question for arbitrary group-ring matrices in [A0001](../tasks/Yin_T_A0001_v1.md#contract) remains separate.

## Argument

### The projection onto words ending in the free generator

In the general setting of (1), let \(J:\mathbb C^N\rightarrow\mathcal H\) insert the identity fiber.
In a reduced word expand each power of \(u\) into individual letters \(u^{\pm1}\).
Let \(P\) be the diagonal projection onto words ending in the positive letter \(u\), tensored with the identity on the matrix coordinates.
The choice of this set of words is motivated by the [terminal-deletion computation for a free basis](../audits/literature/MSY23/Yin_U005.md#msy23-u005).
For the projection used here the direct computation gives
\[
 [P,h]=0\quad(h\in H),\qquad [P,u]=uJJ^*,\qquad
 [P,T]=XJJ^*-JJ^*X^* .
 \tag{2}
\]
Indeed left multiplication by \(h\) never changes membership in the terminal set.
Multiplication by \(u\) changes it only on the identity, since cancellation of the entire word \(u^{-1}\) leaves both words outside the set.
Hence \([P,X]=A[P,u]=XJJ^*\), and taking adjoints gives \([P,X^*]=-JJ^*X^*\).
Use the same notation for the projection on any multiplicity, including the scalar output of a row.
For each finite row \(b\), the commutator \(Pb-bP\) has output supported on a fixed finite set by the product rule and (2).

### Rank loss for the complementary resolvent

Restrict throughout this section and the next to a summand \(V\) of dimension \(r\) on which \(p_V\ne0\).
Identify \(V\) with \(\mathbb C^r\) by an orthonormal basis and keep the same notation for the restricted operators.
In particular \(J\) now inserts \(\mathbb C^r\) at the identity, and \(\mathcal H\) denotes the restricted space.
Write \(\Sigma_V:=\Sigma\cap\sigma(T_V)\).

Suppose \(b\ne0\) is a row in \(M_{1,r}(\mathbb C\Gamma)\) with \(bp=0\).
Choose a finite set \(K\subset\Gamma\) containing the output support of \(Pb-bP\), and let \(Q_K\) project off \(K\) in the scalar output space.
Write
\[
 R(s):=(s-T|_{(1-p)\mathcal H})^{-1}(1-p)
\]
for the resolvent on the complementary subspace, extended by zero.
For every \(s\) in \(\Sigma_V\) the map
\[
 \mathbb C^r\oplus\mathbb C^r\longrightarrow\ell^2(\Gamma),\qquad
 (v,w)\longmapsto Q_K b R(s)(XJv-Jw)
 \tag{3}
\]
has a nonzero kernel.

Indeed, injectivity at one point would give a uniform strictly positive lower bound on a small real interval about it, disjoint from the complementary spectrum.
For \(s\) in a smaller closed interval about the same point and \(\varepsilon>0\) sufficiently small let \(E:=\mathbf 1_{[s-\varepsilon,s+\varepsilon]}(T)\le p\).
We have \(Q_K bP E=0\) since \(bE=0\).
Apply \(Q_K b R(s)\) to the identity
\[
 (s-T)P E=P(s-T)E+[P,T]E.
\]
The left side vanishes after this application because \(b(1-p)=b\).
The term \(Q_K b R(s)P(s-T)E\) has norm at most \(\|b\|\|R(s)\|\varepsilon\), which is \(O(\varepsilon)\) uniformly on that closed interval.
The same bound therefore holds for \(Q_K b R(s)[P,T]E\).
By (2) this last operator is (3) applied to the column of maps \((J^*E,J^*X^*E)\).
The lower bound implies \(\|J^*E\|=O(\varepsilon)\).
Hence the unnormalized group trace of \(E\) is \(\operatorname{Tr}_r(J^*EJ)=O(r\varepsilon^2)\).
Covering the interval by \(O(1/\varepsilon)\) such windows gives spectral projection zero by faithfulness, contrary to the chosen point being interior to the interval and in the spectrum.
This proves the assertion about (3).

Every \(2r\)-by-\(2r\) minor of (3) formed by selecting scalar output coordinates is holomorphic on the complement in \(\mathbb C\) of the spectrum of \(T|_{(1-p)\mathcal H}\).
This open set is connected since the excluded set is compact and real.
It contains the infinite compact set \(\Sigma_V\), on which all those minors vanish.
By the identity theorem they vanish on the whole open set.

For small \(z\ne0\) put \(s:=1/z\) and \(G(z):=sR(s)\), extending \(G\) holomorphically to zero by the power series on the complementary subspace.
The minors of the map
\[
           (v,w)\longmapsto Q_K b G(z)(zXJv-Jw)
           \tag{4}
\]
of full column size vanish near zero, since for \(z\ne0\) we have merely rescaled the two sets of columns in (3).
If every entry vanishes identically, take any nonzero constant pair \(v,w\).
Otherwise take a largest nonzero minor as a germ at zero, of size \(j<2r\).
Solve on the selected rows with an additional column by Cramer's rule, multiplying by the selected determinant.
The resulting holomorphic vector is nonzero as a germ and is killed by every output row by the vanishing of the \((j+1)\)-minors.
In either case, after removing any common power of \(z\), there is a pair of holomorphic germs \(v(z),w(z)\) in the kernel of (4) with \((v_0,w_0):=(v(0),w(0))\ne(0,0)\).

Since \(bp=0\), near zero \(bG(z)=b(1-zT)^{-1}\).
Thus for each \(k\ge1\) the coefficient of \(z^k\) in
\[
            b(1-zT)^{-1}\big(zXJv(z)-Jw(z)\big)
\]
is supported on \(K\).
Write \(v_j,w_j\) for the Taylor coefficients of the two vector functions and omit \(J\) on constant columns when identifying the output with a group-ring element.
The coefficient equals
\[
    bT^{k-1}Xv_0-bT^k w_0
    +\sum_{j=1}^{k-1} bT^{k-1-j}Xv_j
    -\sum_{j=1}^{k} bT^{k-j}w_j .
    \tag{5}
\]
Each summand in the two sums has at most \(k-1\) factors \(X,X^*\) after \(b\).

### The longest words in the coefficients

Write \(\ell(g)\) for the number of individual \(u^{\pm1}\) letters in the reduced word of \(g\), and \(m:=\max_{g\in\operatorname{supp} b}\ell(g)\).
Write \(i,j\) and \(i_1,i_2,\ldots\) for indices of nonzero matrix weights.
Each factor \(X\) appends a word \(a_i u\) with coefficient \(c_i\), and \(X^*\) appends \(u^{-1}a_i^{-1}\) with coefficient \(c_i^*\).
An increase by the full number of factors precludes any cancellation of \(u\)-letters.
In particular in such a product a positive factor cannot be followed by a negative one.
For all sufficiently large \(k\), words of length \(m+k\) or \(m+k-1\) are outside \(K\).

Fix a nonzero constant row \(d\) and a positive integer \(l_0\).
The rows \(d c_{i_1}\cdots c_{i_l}\), taken together over all \(l\ge l_0\) and choices of indices, span the whole row space.
Their span is nonzero by invertibility and stable under right multiplication by each \(c_i\).
The space of adjoints of rows in this span reduces the unitaries underlying \(c_i^*\), so irreducibility proves the assertion.
The same holds for products of \(c_i^*\).

First suppose some \(g\) with \(b_g\ne0\) and \(\ell(g)=m\) does not end in a positive \(u\).
If \(g\) ends in a negative \(u^{-1}\), the next negative letter extends that power.
If \(g\) has a nontrivial final \(H\)-term or is the identity, the next letter starts a fresh power.
Thus the words
\[
        g u^{-1}a_{i_1}^{-1}\cdots u^{-1}a_{i_k}^{-1}
 \tag{6}
\]
have length \(m+k\).
In the expanded reduced form cut immediately before the \((m+1)\)-st individual \(u^{\pm1}\).
This recovers \(g\), including any final \(H\)-term, even when the cut falls inside a power.
The remaining intervening and final \(H\)-values determine the appended indices, with identity values allowed.
No other term of (5) can produce these words, since the appended signs must all be negative and every \(u^{\pm1}\) must survive.
Consequently \(b_g c_{i_1}^*\cdots c_{i_k}^* w_0=0\) for every choice and all large \(k\), giving \(w_0=0\).
Now fix \(i\ne j\).
The words
\[
        g u^{-1}(a_i^{-1}a_j)u\,a_{i_1}u\cdots a_{i_{k-2}}u
 \tag{7}
\]
also have length \(m+k\), since \(a_i^{-1}a_j\ne1\).
The same cut recovers \(g\) and the difference identifies the pair uniquely by injectivity of the first ordered difference map.
All later indices are determined as before.
Only the first term of (5) remains at this length and it gives \(b_g c_i^* c_j c_{i_1}\cdots c_{i_{k-2}}v_0=0\).
The row preceding the variable product is nonzero, forcing \(v_0=0\), a contradiction.

Next suppose every maximal word ends in a positive \(u\), so \(m\ge1\).
Appending \(k\) positive factors to any such \(g\) gives length \(m+k\).
The word determines the prefix through its \(m\)-th \(u^{\pm1}\) and all subsequent \(H\)-values, since every maximal prefix ends exactly at that letter.
Equation (5) therefore gives
\[
           b_g c_{i_1}\cdots c_{i_k}(v_0-w_0)=0
\]
for all choices and large \(k\), so \(v_0=w_0\).
If some word \(h\) with \(b_h\ne0\) and \(\ell(h)=m-1\) does not end in a positive \(u\), append \(k\) negative factors to it as in (6).
The resulting length \(m+k-1\) cannot come from a maximal prefix and \(k\) factors, because cancellations lower the count by an even number.
Nor can it come from a maximal prefix and \(k-1\) factors for \(k\ge2\).
All these factors would have to survive.
The first would have to be positive since a maximal prefix ends in \(u\), and any first subsequent negative factor would cancel a positive letter.
Such an extension ends in \(u\), whereas the chosen all-negative extension ends either in \(u^{-1}\) or in a nontrivial \(H\)-term.
Thus the appended all-negative terms from the length \(m-1\) prefixes are isolated and give \(w_0=0\), the same contradiction.

In the remaining case every supported word of length \(m\) or \(m-1\) ends in a positive \(u\).
Conjugate \(T,p\) by \(u\) and replace \(b\) by \(b':=bu^{-1}\).
The transformed row kills the transformed spectral projection by \(b'(u p u^{-1})=b p u^{-1}=0\), and
\[
              u T u^{-1}=A^* u^{-1}+u A .
\]
Use \(u^{-1}\) as the new positive generator and \(A^*\) as the new coefficient.
The hypotheses on the matrices and ordered differences hold with \(c_i^*,a_i^{-1}\).
The maximum length of \(b'\) is \(m-1\), attained by stripping the last letter from every formerly maximal word.
Words of length \(m-1\), if present, lose one letter as well, and shorter words can gain at most one.
Such a stripped word cannot end in \(u^{-1}\) by reducedness.
Thus the first case applies after the transformation, with (2)–(5) formed anew.
This exhausts the possibilities and rules out any nonzero finite annihilating row on this summand.

### Finite compressions

Returning to the full matrix space, a finite row killing \(p\) still kills its restriction to each summand with nonzero \(p_V\).
Hence all its coefficients vanish on \(W\).
Conversely, any finite row whose coefficients vanish there kills \(p\).
For a finite set \(F\), let \(R_F\) restrict vectors to \(F\) and put \(C_F:=R_F p R_F^*\).
The kernel calculation in the [v1 finite test](Yin_C_A0394_v1.md#a-test-on-the-matrix-before-scalar-compression) uses only that \(p\) is a projection commuting with right translations.
Indeed \(C_F\) kills a vector exactly when \(p\) kills its zero extension, by the quadratic form.
Such an extension is \(b^*\delta_1\) for a unique row supported in \(F^{-1}\).
Since the column \(p b^*\) commutes with right translations, it vanishes precisely when it vanishes on \(\delta_1\).
Thus the kernel is \(\ell^2(F)\otimes W^\perp\).
For \(1\in F\), \(d_F\) is the sum of the identity-fiber diagonal entries of the support projection of \(C_F\), hence \(\dim_{\mathbb C}W\).
This is positive since the nonempty separated set \(\Sigma\) has nonzero spectral projection.

### A free factor in the preprint group

Use the left regular convention obtained by inversion in [Ope26e, (10.17)](../literature/pdf/Ope26e.pdf#page=68).
Write \(\Gamma:=\Gamma_{\mathrm{proj}}\).
Every positive edge goes from an \(A\)-vertex to a \(B\)-vertex by [§4.3, p. 12](../literature/pdf/Ope26e.pdf#page=12).
Deletion, taking the cover and refining the labels preserve these orientations.
Hence every nonempty defining walk in [(7.3)](../literature/pdf/Ope26e.pdf#page=26) can be started so that signs alternate, starting positive and ending negative.
Fix a positive label \(u\) and put \(a_\sigma:=\sigma u^{-1}\), so \(a_u=1\).
Cyclically rotating a relator does not change its normal closure.
Each pair \(\sigma\tau^{-1}\) in the rotated relator becomes \(a_\sigma a_\tau^{-1}\).
The substitution has inverse \(\sigma=a_\sigma u\), so the presentation gives
\[
 \Gamma=H*\langle u\rangle,\qquad \langle u\rangle\cong\mathbb Z,
\]
where \(H\) is presented on the \(a_\sigma\) other than \(a_u\) with the rewritten relations.
The operator of (10.17) takes the form (1) with \(I:=\{\sigma:w_\sigma\ne0\}\) and \(c_\sigma:=w_\sigma\).

We use two properties of these coefficients and labels.

1. Every nonzero \(c_\sigma\) is a scalar multiple of a unitary, by the weights in [§9.6, p. 58](../literature/pdf/Ope26e.pdf#page=58) and [(8.18)](../literature/pdf/Ope26e.pdf#page=47).
   There are at least two nonzero labels for sufficiently large final parameters.
   Indeed \(\max_\sigma\|c_\sigma\|\le\sqrt{2}C_\eta/\sqrt{dD}\) tends to zero while \(T\) has spectrum near one by [Proposition 10.7](../literature/pdf/Ope26e.pdf#page=69).
2. The \(a_\sigma\) are distinct, and for unequal indices the ordered differences \(a_i^{-1}a_j\) are all distinct, as are \(a_i a_j^{-1}\).
   To see this, a nonempty generator loop of length \(m\le4\) has a minimum diagram with \(m\) fixed sides as in [§7.2, pp. 28–30](../literature/pdf/Ope26e.pdf#page=28).
   By Ope26e (7.5), the number \(J_0\) of bounded faces satisfies \(20J_0\le6J_0+6m-6\), hence \(J_0\le1\).
   In the one-face case at most \(3J_0+3m-3\le12\) arcs are available.
   No arc has this face on both sides by Lemma 7.2, contradicting the twenty incidences required by Lemma 7.3.
   With no bounded faces the word is freely trivial.
   Equality of two differences of the first type gives, after conjugation by \(u^{-1}\), equality of \(\sigma_i^{-1}\sigma_j\) and \(\sigma_k^{-1}\sigma_l\).
   For the second type one compares \(\sigma_i\sigma_j^{-1}\) and \(\sigma_k\sigma_l^{-1}\) directly.
   Free reduction gives the assertions, including distinctness by the length-two case.

### Exclusion of atoms by the two sides of the model

Use \(\alpha:=\chi/1000\), \(0<\chi\le1/4\), \(\eta\le\alpha/2\) and the large-parameter bounds of [(10.6)–(10.7)](../literature/pdf/Ope26e.pdf#page=65) and [(10.20)–(10.23)](../literature/pdf/Ope26e.pdf#page=69).
Write \(p:=p_0\), and let \(T_D\) be the sum of the adjacencies compressed to the disjoint assigned domains in Proposition 10.7.
Let \(P_A,P_B\) project onto the two respective sides of these domains, acting as the identity on the matrix indices there and as zero elsewhere.
Both are understood after the same group inversion as the operator \(T\).
Let \(X_D\) retain the positive terms in \(T_D\).
Then
\[
 X_D=P_A T_D P_B,\qquad X_D^*=P_B T_D,\qquad
 \|X-X_D\|\le\|T-T_D\|\le\alpha .
 \tag{8}
\]
Indeed the term with positive label in (10.17) reads the value on the \(B\) side at an \(A\) vertex.
For the norm estimate use the homomorphism \(\deg:\Gamma\rightarrow\mathbb Z\) with \(\deg u=1\) and \(\deg H=0\).
The diagonal unitaries multiplying \(\delta_g\) by \(z^{\deg g}\), \(|z|=1\), conjugate the positive terms by the factor \(z\) and the negative terms by \(\bar z\).
They commute with the domain cuts.
Extracting the first Fourier coefficient of the conjugates of \(T-T_D\) proves (8).

For every unit vector \(\xi\in p\mathcal H\), where \(\mathcal H:=\ell^2(\Gamma)\otimes\mathbb C^N\), (10.20) gives \(\|(T_D-1)\xi\|\le4\alpha\).
Thus
\[
 \|X^*\xi-P_B\xi\|\le5\alpha,\qquad
 \|(1-P_A-P_B)\xi\|\le4\alpha .
 \tag{9}
\]
There is a second bound which retains the equality of the matrix coordinates on the two model sides.
For every constant matrix \(M\) of norm at most one,
\[
  \big|\langle \xi,M(P_B-P_A)\xi\rangle\big|
                 \le 2\sqrt{(4\alpha+\eta)/\chi}.
 \tag{10}
\]
To prove it, restrict to each assigned domain and extend by zero in the full model space of the corresponding copy, including all deleted vertices.
Denote the direct sum of these maps by \(L\), a contraction by disjointness.
Use separate copies of the entire model for separate domains, writing \(\widehat O,\widehat E_*\) for the corresponding sums of the model and its upper projection.
The copies identify matrix coordinates exactly, and \(L\xi\) is supported on survivors.
By [(9.6)–(9.7)](../literature/pdf/Ope26e.pdf#page=52) the form of \(\widehat O\) on \(L\xi\) differs from that of \(T_D\) on \(\xi\) by at most \(\eta\|L\xi\|^2\).
Consequently [Lemma 9.1](../literature/pdf/Ope26e.pdf#page=51) gives
\[
 1-4\alpha-\eta
 \le\langle L\xi,\widehat O L\xi\rangle
 \le 1-\chi\|(1-\widehat E_*)L\xi\|^2.
\]
On each model copy let the sign operator be positive on \(B\) and negative on \(A\), and write \(\widehat S\) for the sum of these signs.
The form of \(M\widehat S\) vanishes on the range of \(\widehat E_*\) by (9.3), since the very same transverse vector occurs on both sides with equal sums of squared scalar weights.
Here \(M\) need not preserve the transverse projection.
Replacing \(L\xi\) by \(\widehat E_*L\xi\) in both slots costs at most \(2\|(1-\widehat E_*)L\xi\|\), proving (10).

Suppose \(e\ne0\) is the spectral projection of an eigenvalue in the upper band.
Let \(R\) be the orthogonal projection in \(\mathbb C^N\) onto \(V:=\operatorname{ran}(J^* e)\).
All coordinates of every vector in \(e\mathcal H\) belong to \(V\), by right translations.
Since \(T\) acts by a scalar on \(e\mathcal H\), we have \(e[P,T]e=0\).
By (2), \(U:=J^*|_{e\mathcal H}\) and \(Y:=R J^*X^*|_{e\mathcal H}\), regarded as maps to \(V\), satisfy \(Y^* U=U^*Y\).
Since \(U\) is onto, \(U^*\) is injective, so \(Y\) vanishes on \(\ker U\).
It follows that \(Y=C U\) with \(C=C^*\) on \(V\), using surjectivity once more to deduce selfadjointness.
Extend \(C\) by zero and translate this identity to all coordinates to obtain \(R X^*e=C e\).

Choose a unit \(\xi\in e\mathcal H\).
Since \(R\) commutes with \(P_B\), (9) gives \(\|(C-P_B)\xi\|\le5\alpha\).
Set \(D_0:=\mathbf 1_{[1/2,\infty)}(C)\).
For \(x\in\mathbb R\) and \(j\in\{0,1\}\), one has \(|\mathbf 1_{[1/2,\infty)}(x)-j|\le 2|x-j|\).
Apply this on the two eigenspaces of \(P_B\), which reduce \(C\), and add the squared estimates to get \(\|(D_0-P_B)\xi\|\le2\|(C-P_B)\xi\|\).
Thus the selfadjoint unitary \(M:=2D_0-I_N\) satisfies
\[
 \|(M-(P_B-P_A))\xi\|\le 20\alpha+4\alpha .
\]
This forces the left side of (10) to be at least \(1-24\alpha\), contradicting \(2\sqrt{(4\alpha+\eta)/\chi}\le2\sqrt{4.5/1000}\).
This excludes upper eigenvalues.
The argument uses no condition on how zero matrix weights are labelled.

By (10.20)–(10.21) the upper spectral set is nonempty, compact and separated.
On any common reducing block with nonzero upper projection its spectrum in that set must be infinite, since a finite nonempty separated set on the block would supply an eigenvalue of the full operator.
The [general result](#a-general-finite-support-result) now gives \(d_F=\dim_{\mathbb C}W\ge1\) for the matrix projection \(p_0\).
Every stack of annihilating rows vanishes on \(\ell^2(\Gamma)\otimes W\), so its regular rank with the unnormalized matrix trace is at most \(N-\dim_{\mathbb C}W\).

### Provenance and limits

This project deduction for Yin treats the uncompressed band left open by the [earlier test](Yin_C_A0394_v1.md#decision-reviewed-band-comparison).
The trace calculation and scalar obstruction in v1 keep their own hypotheses and [review](../audits/reviews/Yin_R_A0336_v1.md#whole-proof-finding).
Neither is needed for the present argument.
Here the finite compression identity is proved directly and the geometric application assumes the cited preprint construction and estimates.
Inspection of the original included the orientation in §4.3, the presentations and diagram estimates in §7.2, the weights in §§8.6 and 9.6, the model and its realization in §§9.1–9.2 and the comparison in §10 through Proposition 10.7.
No full audit of the geometric and sampling arguments is claimed.
A bounded web search on 2026-12-12 UTC for finite annihilators of spectral projections in free products, finite-support relations on adjacency bands and the strong Atiyah connection supplied no external step used above.

## Assessment history

### Decision finite-band-rows

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:58 |
| status | open |
| reason | The free product argument, the atom exclusion and their application to the uncompressed band await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite rows and compressions under the free product hypotheses, and the conditional application to the Ope26e matrix band. |
| argument | [Argument](#argument) | Terminal projection, complementary resolvent, coefficient comparison, original presentation and exclusion of eigenvalues by the two model sides. |
| dependency | [Ope26e geometry](../literature/pdf/Ope26e.pdf#page=26) | For the application only, assume the orientation on p. 12, the presentation (7.3), the diagram estimates of Lemmas 7.2 and 7.3 and the embedded domains of Theorem 7.1. |
| dependency | [Ope26e operators](../literature/pdf/Ope26e.pdf#page=50) | For the application only, assume the unitaries of (8.18), the weight formula of §9.6, Lemma 9.1, Theorem 9.2 and the bounds (10.6)–(10.7), (10.17) and (10.20)–(10.23) with nonzero upper projection. |

### Decision reviewed-finite-band-rows

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:13 |
| status | proved |
| reason | I accept the proof of the free product criterion and the conditional application, including the exclusion of upper eigenvalues and the inactive matrix summands. The specified preprint estimates remain assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite rows and compressions under the free product hypotheses, and the conditional application to the Ope26e matrix band. |
| argument | [Argument](#argument) | Terminal projection, complementary resolvent, coefficient comparison, original presentation and exclusion of eigenvalues by the two model sides. |
| dependency | [Ope26e geometry](../literature/pdf/Ope26e.pdf#page=26) | For the application only, assume the orientation on p. 12, the presentation (7.3), the diagram estimates of Lemmas 7.2 and 7.3 and the embedded domains of Theorem 7.1. |
| dependency | [Ope26e operators](../literature/pdf/Ope26e.pdf#page=50) | For the application only, assume the unitaries of (8.18), the weight formula of §9.6, Lemma 9.1, Theorem 9.2 and the bounds (10.6)–(10.7), (10.17) and (10.20)–(10.23) with nonzero upper projection. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0336_v2.md#whole-proof-finding) | The whole statement, proof, source applications and finite test under the displayed hypotheses. |

## Current assessment

[Selected decision](#decision-reviewed-finite-band-rows)
