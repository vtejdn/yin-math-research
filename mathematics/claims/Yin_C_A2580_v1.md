---
author: Yin
---

# A cost per free block and the two signs of a cyclic modulus

A delegated researcher for Yin on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) tested the coupled matrix in [C2572](Yin_C_A2572_v1.md#a-coupled-example-at-both-signs) against the actual integral part of [C2571 (8)](Yin_C_A2571_v1.md#one-scalar-on-the-diagonal).
I reduced the cost of each replacement to the size of the affected corner.
The two signs give subspaces on which the matrix agrees with the desired modulus on complementary arcs of the circle.
The infimum over unrestricted substitutions in C2572 (3) is minus infinity in this example.
Nevertheless the particular integral substitution from C2571 gives an injective matrix with a finite lower bound on its logarithm, even if the conjugating powers are replaced by independent noncommuting free letters.
The comparison uses the freedom to twist the stable letters separately in each conjugate.
This excludes a transfer of the small spaces by these couplings and leaves both torsion-free questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) open.

## Statement

### Replacing a free block

Use the full logarithm \(\ell(T)=\mathrm t\log |T|\) for bounded squares, counting any nonzero kernel at minus infinity.
The trace is a tracial state summed over matrix indices.
Let \(Y\) have size \(m\), let \(X\) have size \(k\le m\), and add \(X\) in a prescribed \(k\)-by-\(k\) submatrix, writing \(T=Y+\iota X\).
Assume that the entries of the two matrices belong to separate von Neumann algebras free over a common von Neumann subalgebra in a finite tracial algebra with faithful normal trace.
For any other tracial coupling \(T'=Y'+\iota X'\) preserving the two separate joint star laws with the base,
\[
                          \ell(T)\ge\ell(T')-k\log 2.                  \tag{A}
\]
The cost is sharp.
No invertibility hypothesis on a complementary block is needed.

### A sufficient condition for the obstruction

Take the group \(H\) of [C2571](Yin_C_A2571_v1.md#making-all-bit-inputs-conjugates-of-one-letter) just after adjoining the last HNN letter \(w\) for the interval marker.
Use separate list positions for ordinary letters and the different types of bits, retaining the same types at every scale.
Use the separate letter equations of [C2574](Yin_C_A2574_v1.md#statement) for \(M_j=A+a^j D a^{-j}\) in C2571 (5).
In particular both conjugators and the middle bit have separate equations.
Write \(A_r\) for the integral part of C2571 (8), of order \(k\), for positive odd \(r\), and set
\[
  C:=\langle u\rangle,\qquad g:=u+u^{-1},\qquad f:=g^r .
\]
Use the preceding trace conventions with left convolution and the regular group trace.
Thus a finite lower bound gives injectivity and the same bound on the omitted-zero logarithm.
Use the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for affiliated inverses, multiplication and block elimination, extending the full logarithm to its matrices.
By the circle law, \(f\) is a unit there with \(\ell(f)=0\).

Let \(F\) be a free group with a surjective homomorphism to \(\mathbb Z\).
Take
\[
  G:=H*_C(C\times F),\qquad
  V:=\operatorname{diag}(v_1,\ldots,v_n)
\]
for \(n\ge1\) and any distinct elements \(v_i\in F\), possibly including the identity.
Use the indicated homomorphism as height on \(G\), zero on \(H\).
This is a torsion-free amalgam by the [normal form](Yin_C_A0377_v3.md#normal-form-source).
Normal form also embeds this amalgam in the one with \(H\) enlarged to the final two-generator group of C2571.
The laws are unchanged there by right cosets, so the characters below need only exist on \(H\).

Take two \(n\)-square matrices \(q,N\) over \(\mathbb C[C\times F]\) supported at nonnegative heights.
Let the subscript zero denote their height-zero parts.
Assume \(\ell(q_0)>-\infty\) and
\[
 q_0^{-1}N_0=fS,\qquad S=S^*,\qquad S^3=S,\qquad LSL=-S,                  \tag{1}
\]
where \(S\) is an ordinary complex matrix and \(L\) is a diagonal matrix with entries in \(\{1,-1\}\).
By [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), \(\ell(q)\ge\ell(q_0)\).
Take \(R:=V q^{-1}N V^*\), with all products in the affiliated algebra.
In a block matrix on \(n\) copies, use \(R\) on the copy index repeated identically on each of the \(k\) coordinates.
Then
\[
 T:=\operatorname{diag}(A_r,\ldots,A_r)+R\otimes I_k,\qquad
 \ell(T)\ \ge\ -d c_0-(n-1)k\log 2-k\bigl(\ell(q)-\ell(q_0)\bigr),       \tag{2}
\]
where \(d:=\operatorname{rank} S\).
Here \(c_0\ge0\) bounds the loss in the [specialization of C2570](Yin_C_A2570_v1.md#the-different-value-that-bounds-the-actual-determinant), with the first bit type of each free address pair set to \(1/2\) and all other bits zero.
That bound applies uniformly to the initial scale of C2571.

In particular the lower bound per copy in (2) is uniform as \(n\) grows if \((\ell(q)-\ell(q_0))/n\) stays bounded.
The [four-coordinate examples below](#the-four-coupled-coordinates) have conditional expectation \(|g|^r I_4\) for the added matrix, and give injective selfadjoint integral realizations with a uniform lower bound even though the unrestricted infimum of [C2572 (3)](Yin_C_A2572_v1.md#a-test-for-several-coupled-coordinates) is minus infinity for the indicated original case.

## Argument

### Restricting to the unaffected kernel

In (A) permute the affected rows and columns to the front.
Write \(T=\binom{Z}{D}\), where \(Z=Y_1+XJ_0\) has \(k\) rows, \(Y_1\) consists of the first \(k\) rows of \(Y\), \(J_0=[I_k,0]\) and \(D\) consists of the remaining rows of \(Y\).
For a matrix with \(l\) rows write \(\ell_{\rm row}(B)=\frac12\mathrm t_l\log(BB^*)\), using zero for an empty row list.
Then
\[
             \ell(T)=\ell_{\rm row}(D)+\ell_{\rm row}(Z P_D),
                         \qquad P_D=\pi_{\ker D}.                    \tag{B}
\]
Indeed take the Schur complement of \(DD^*+\delta I\) in \(TT^*+\delta I\), \(\delta>0\).
The full logarithm splits by bounded multiplicativity and the triangular factors with identity diagonal.
The second matrix after elimination is
\[
             \delta I+Z\big(I-D^*(DD^*+\delta I)^{-1}D\big)Z^* .
\]
Inside the parentheses is \(\delta(D^*D+\delta I)^{-1}\), decreasing strongly to \(P_D\).
Both positive matrices in the split decrease to the indicated Grams.
Their trace logarithms converge even at minus infinity, by order for a lower bound and truncating the logarithm from below by a continuous function on the common bounded spectral interval for the upper limit.
This proves (B) by polar decomposition.

Now
\[
                  Z P_D=[X,I_k]\binom{J_0}{Y_1} P_D .
\]
The two Gram matrices on the middle space are free over the matrices of size \(2k\) on the base, by expanding centered products entrywise.
Their two separate laws with this base are unchanged for the other coupling, since \(P_D\) also comes from the second algebra by spectral calculus.
For example one can approximate it strongly by the displayed contractions and use joint moments.
By [C2471 (1)](Yin_C_A2471_v1.md#leading-logarithms-and-metrics) with the [rectangular convention](Yin_C_A2471_v1.md#ranks-and-group-coefficients), the leading logarithm through mass \(k\) can improve by at most \(b_{2k}(k)=k\log 2\).
That leading logarithm is \(\ell_{\rm row}(ZP_D)\), including the case of rank below \(k\).
The unchanged first term of (B) proves (A).

For sharpness take \(m=k\) and two free Haar unitaries times the identity, with scalar base.
Their sum has logarithm zero by factoring out the first unitary and using the Haar law of its inverse times the second.
The coupling using the same Haar unitary twice gives \(k\log 2\).

### Comparison with a choice of characters

Conjugating \(T\) by \(V^*\) on the copy index replaces its first term by the block diagonal with entries \(A_i':=v_i^{-1} A_r v_i\).
Their letters have height zero.
After left multiplication by \(q\otimes I_k\) the resulting polynomial has constant term
\[
  (q_0\otimes I_k) B,\qquad
  B:=\operatorname{diag}(A_1',\ldots,A_n')+fS\otimes I_k .
\]
It therefore suffices by C513 (2) to prove \(\ell(B)\ge-d c_0-(n-1)k\log 2\).
Indeed the logarithms of the two left multipliers are \(k\ell(q)\) and \(k\ell(q_0)\).

The group von Neumann algebras of \(v_i^{-1}Hv_i\) are free over \(\mathcal N(C)\).
An alternating product of centered group letters has successive internal separators \(v_i v_j^{-1}\in F\setminus\{e\}\).
These separators and the intervening \(H\)-letters outside \(C\) give a reduced word outside \(C\), including when one end separator disappears.
The assertion extends by separate normality, since centered group sums are weakly dense in the centered subspaces.
In particular each copy is free from the von Neumann algebra of the remaining copies over this base.

For any characters \(\chi_i:H\to\mathbb T\) trivial on \(C\), denote by \(\alpha_i\) the trace preserving automorphism \(h\mapsto\chi_i(h)h\) of the group algebra and its normal extension.
The latter is implemented on \(\ell^2(H)\) by the diagonal character.
Write
\[
      B_\chi:=\operatorname{diag}(\alpha_1(A_r),\ldots,\alpha_n(A_r))
                      + fS\otimes I_k .
\]
Then
\[
                   \ell(B)\ge \ell(B_\chi)-(n-1)k\log 2 .             \tag{3}
\]

To see this, merge one copy at a time into the first.
For a copy still free from the rest take its \(k\)-square diagonal block as \(X\) in (A).
The remaining matrix is over the algebra of the other copies with the base.
Replacing \(X\) by the corresponding block in the first copy twisted by \(\alpha_1^{-1}\alpha_i\) preserves the separate joint law with the base and leaves the rest fixed.
The comparison costs at most \(k\log 2\).
The copies still to be merged are free from the enlarged expression in the remaining factors.
Finally identify the first copy with \(H\) by undoing its conjugation, and apply \(\alpha_1\) throughout.
This proves (3) without assuming that any two merged blocks remain free.

### The choice that closes the intervals

Put \(E:=S^2\), \(E^\perp:=I-E\) and \(W:=\exp(i\pi L/4)\).
For a letter \(h\) use the matrix of characters \(\operatorname{diag}(\chi_i(h))\).
In a generating set for \(H\) omit the redundant stable letters \(t_{ji}=a^j b_i a^{-j}\), and use the following values.

* Assign \(W\) to \(w\), the conjugator for the interval marker.
* Assign \(L\) to each \(b_i\) for the second member of a free address pair or for a marker or time bit of the finite circuit.
* Assign the identity to all other generators, including \(a,u\), the interval shift \(t\), and the \(b_i\) for the first member of each free address pair and for ordinary marks.

Indeed the stable letters \(t_{ji}=a^j b_i a^{-j}\) of [C2571](Yin_C_A2571_v1.md#making-all-bit-inputs-conjugates-of-one-letter) can be given their respective \(b_i\) values.
Their HNN relations hold since the two cyclic groups identified by each relation map trivially.
These choices match on the amalgamating free subgroup.
The same reasoning applies to \(w\), whose two associated groups again map trivially.
Thus each diagonal coordinate defines a character on \(H\).
All the values preserve \(E\) and \(E^\perp\) by (1).

### On the kernel of the sign matrix

Write \(P\) for the coordinate projection of the bit equations in C2571, \(J=\left(\begin{smallmatrix}0&-P\\-P&0\end{smallmatrix}\right)\), and \(K\) for the specific rectangular matrix there with \(K^*K=I-J\).
Before twisting, the integral part of C2571 (8) is
\[
  A_r=\begin{pmatrix} B_r&K^* f\\ fK&0\end{pmatrix},\qquad
  B_r=\begin{pmatrix}0&C_r\\ C_r^*&0\end{pmatrix},\qquad P C_r P=-fP .
\]
The last equality follows from using a fresh input and a separate output in every bit row \(2f y-f x\) of the integral part.
Only nonbit rows need scalar denominators cleared.
After twisting, the same compression holds because every character fixes \(u\).

On \(E^\perp\), \(B_\chi\) has this twisted integral part alone.
The kernel of \(K\) consists of \((x,-x)\) with \(Px=x\), and the compression of the twisted \(B_r\) to this space is \(f\), using \((x,-x)/\sqrt2\) as isometric coordinates.
On its orthogonal complement the map \(K_0\) induced by \(K\) onto the lower space is square in orthonormal coordinates with each singular value in \(\{1,\sqrt2\}\).
This follows directly from the disjoint coordinate rows and two-entry rows of \(K\).
Hence \(fK_0\) is a unit of the logarithmic ring with nonnegative logarithm.
After eliminating the compression to \(\ker K\), the remaining matrix has the form
\[
                \begin{pmatrix} *&K_0^* f\\ fK_0&0\end{pmatrix}.
\]
Exchanging the two block columns gives a triangular matrix with both diagonal factors units.
Its logarithm is \(2\ell(fK_0)\), using the multiplicity on \(E^\perp\).
Thus the entire contribution on \(E^\perp\) is nonnegative.

### On the two sign spaces

Work on \(E\), with identity \(E\), omitting the case \(d=0\).
Here the lower pivot \(fS\) has logarithm zero, with inverse \(f^{-1} S\).
Its Schur complement leaves the twisted \(B_r\) plus \(fS\otimes J\) since \(K^*K=I-J\).
Write \(\widetilde C_r\) for the restriction of \(\operatorname{diag}(\alpha_i(C_r))\) to \(E\).
By the off-diagonal form the contribution is \(2\ell(\widetilde C_r-fS\otimes P)\), since a square and its adjoint have the same singular law.
In its bit rows we now have
\[
             2f(y-p x),\qquad p:=(E+S)/2 .
\]
The factor \(2f\) has logarithm \(\log 2\) per scalar coordinate.
Removing it and all positive integer factors clearing the other rows can only decrease the logarithm.
Undoing the final copy and product equations uses triangular pivots with identity diagonal.
In this step keep the intermediate equations inside \(M_j\) in place.

After the elimination the interval marker becomes \(Q:=W p W^*\).
It commutes with the interval shift.
In fact \(W S W^*=iLS\), which anticommutes with both \(S\) and \(L\).
Thus for \(Q':=E-Q\),
\[
        \operatorname{rank} Q' = d/2,\qquad
        Q'pQ'=\tfrac12Q',\qquad Q'LQ'=0.                               \tag{4}
\]
The rank follows since \(S\) and \(-S\) are conjugate by \(L\) and \(S\) has no kernel on \(E\).

Use [C2571 (6)](Yin_C_A2571_v1.md#one-interval-system), now with the character matrices on its letters and \(p\) in place of each middle bit.
In the splitting \(Q,Q'\) the two \(Q\)-output rows are the two copies of \(t^{-1}-a\) on the \(Q\)-inputs, with zero dependence on the \(Q'\)-inputs.
Their full logarithm is zero because \(ta\) has infinite order in the direct product before the last HNN extension.
The remaining diagonal block has rows
\[
       \bar A\xi+\eta,\qquad t^{-1}(\eta-\bar D\xi),
\]
where \(\bar A,\bar D\) are the compressions to \(Q'\) of the modified \(A,D\) in C2571 (5).
These commute with \(t\) by that direct product.
Multiplying the second row by \(t\), then subtracting it from the first, gives full logarithm \(\ell(\bar A+\bar D)\).
For the triangular elimination one can first use the invertible pivot \(t^{-1}-a\) in the logarithmic ring.

The sum \(\bar A+\bar D\) is precisely the expanded system at \(j=0\) with each individual letter compressed.
Every ordinary mark is unchanged.
Both letters \(b_i^{\pm1}\) of a first address bit remain unchanged, and the intervening \(p\) compresses to \(1/2\) by (4).
For any other bit both outer letters compress to zero by (4).
Because each multiplication has its own equation, eliminating these intermediate outputs now gives \(d/2\) copies of the specialized \(Y_0(0,1/2)\) of C2570.
In particular its two address symmetries are \(0,-1\), so the inverse argument \((b-aba)/2\) in the address calculation is \(-1/2\).
The full logarithm is at least \(-d c_0/2\) by [C2570 (5) and the ensuing estimate](Yin_C_A2570_v1.md#the-different-value-that-bounds-the-actual-determinant).
This argument uses projection onto \(Q'\) before eliminating the intermediate letters of the conjugates.
Compression of an entire conjugated bit would give a different calculation.

Doubling for the selfadjoint matrix and including \(E^\perp\) proves \(\ell(B_\chi)\ge-d c_0\).
Together with (3) and the height calculation this proves (2).

### The four coupled coordinates

Take \(n=4\), the first two columns \(h_0,h_1\) of the real normalized Walsh matrix with \(h_0\) constant, and
\[
  S:=h_0 h_0^*-h_1 h_1^*,\qquad L:=\operatorname{diag}(2h_1).
\]
Then \(L\) exchanges the two columns, so (1) holds for the sign matrix.
For a group letter \(x\) of positive height put
\[
 \rho:=16-g^2,\qquad
 Q_x:=2(16+g^2)-\rho(x+x^{-1}),\qquad
 R:=V\bigl(f S+32g^{r+1}Q_x^{-1}(I-S^2)\bigr)V^* .
\]
Consider either of the following choices.

* Use \(F=\langle v\rangle\), with \(v\) of height one, \(x=v^4\) and \(v_i=v^{i-1}\).
  At \(r=1\) this gives exactly the matrix in [C2572](Yin_C_A2572_v1.md#a-coupled-example-at-both-signs).
* Take \(v_1,\ldots,v_4,x\) as a free basis of \(F\), with \(x\) of height one and all \(v_i\) of height zero.

In either case \(R\) is bounded since \(Q_x\ge4g^2\).
The conditional expectation onto \(\mathcal N(C)\) gives \(|g|^r I_4\).
Indeed the diagonal entries before conjugation are \(16 g^{r+1}/Q_x\), with that mean by [the circle integral of C2572](Yin_C_A2572_v1.md#the-line-and-its-feedback).
Conjugation preserves that mean since each \(v_i\) commutes with \(C\).
Off the diagonal all Fourier labels \(v_i x^m v_j^{-1}\) are nonidentity for \(i\ne j\), by their exponents modulo four or free reduction.
The two exact summands with eigenvalues \(f,-f\) still give one copy of \(|g|^r\) on their respective sign arcs.

Use \(q=xQ_x I_4\), \(N=q V^* R V\).
They have nonnegative heights with \(q_0=-\rho I_4\) and \(N_0=q_0 f S\).
Since \(12\le\rho\le16\) and \(\|Q_x\|\le64\), (2) gives
\[
                 \ell(T)\ge -2c_0-3 k\log 2-4 k\log(64/12).
\]
The corresponding selfadjoint integral matrix also has this lower bound.
Indeed the [integral realization of C2572](Yin_C_A2572_v1.md#a-coupled-example-at-both-signs) uses only the pivots \(2,-2,-Q_x\), all with nonnegative logarithm by the same height argument.
For general odd \(r\) replace \(g\) in the signed part by \(f\).
For each remaining normalized Walsh column \(h\) use twice the row \(2g^{(r+1)/2}(2h)^*V^*\) at separate pivots \(-Q_x\).
The resulting Schur term is \(32g^{r+1}V h Q_x^{-1}h^*V^*\).
No commutation of \(v_i\) with \(x\) is needed.
All sizes and absolute coefficient sums are bounded independently of the initial scale for each fixed \(r\).

This test uses the actual integral system in C2571, including its order of linearization.
The infimum in C2572 over arbitrary substitutions cannot detect the obstruction.
A candidate with other coupled entries would have to survive alternative couplings in (3) whenever the separate conjugates are free over \(C\).
The argument gives no bound for general constant terms failing (1), or when the conjugates do not have this freeness.
The obstruction concerns the proposed counterexample mechanism alone.

## Current assessment

[Selected decision](#decision-reviewed-free-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:25 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp free block comparison and the uniform exclusions for the specified constant terms, including the four-coordinate integral systems. |
| argument | [Argument](#argument) | Compression by the kernel on unaffected rows, coupling comparison, character substitutions, two sign spaces and integral assembly. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Rectangular product estimate (1) with free middle Gram matrices and arbitrary comparison coupling. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithm, units, block operations in the logarithmic ring and constant terms at a height. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form. |
| dependency | [C2570](Yin_C_A2570_v1.md#decision-reviewed-central-average) | Separate address and marker inputs and the uniform full logarithm at the alternative specialization. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | Simultaneous conjugations, interval equations, the bit rows and the integral part of (8). |
| dependency | [C2572](Yin_C_A2572_v1.md#decision-reviewed-free-tree) | Circle average, Walsh conjugation, the integral realization and comparison to unrestricted substitutions. |
| dependency | [C2574](Yin_C_A2574_v1.md#decision-reviewed-interval-fractions) | Choice of separate intermediate equations in the interval implementation. |

### Decision reviewed-free-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:29 |
| status | proved |
| reason | Conditioning on the kernel of the unaffected rows reduces the sharp loss to the size of one free corner. The specified twists and order of compression give the controlled specialization even for the two coupled realizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp free block comparison and the uniform exclusions for the specified constant terms, including the four-coordinate integral systems. |
| argument | [Argument](#argument) | Compression by the kernel on unaffected rows, coupling comparison, character substitutions, two sign spaces and integral assembly. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Rectangular product estimate (1) with free middle Gram matrices and arbitrary comparison coupling. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithm, units, block operations in the logarithmic ring and constant terms at a height. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form. |
| dependency | [C2570](Yin_C_A2570_v1.md#decision-reviewed-central-average) | Separate address and marker inputs and the uniform full logarithm at the alternative specialization. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | Simultaneous conjugations, interval equations, the bit rows and the integral part of (8). |
| dependency | [C2572](Yin_C_A2572_v1.md#decision-reviewed-free-tree) | Circle average, Walsh conjugation, the integral realization and comparison to unrestricted substitutions. |
| dependency | [C2574](Yin_C_A2574_v1.md#decision-reviewed-interval-fractions) | Choice of separate intermediate equations in the interval implementation. |
| review | [R2559](../audits/reviews/Yin_R_A2559_v1.md#finding) | Independent review of the full block estimate, constant terms, character calculation and integral systems. |
