---
author: Yin
---

# Every positive rational determinant on integral two by two matrices over one torsion-free group

This exploration for Yin on 13 December 2026 UTC concerns the second alternative of [the conjugacy-orbit test](Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) for [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The delegated strategy agent developed the nonidempotent substitution, the two-by-two reduction and the rational range argument.
The main research agent supplied the central coordinate construction and the choice of a lift invertible in \(\ell^1\).

## Statement

Take the fixed finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
For **each** \(r\in\mathbb Q_{>0}\) the construction gives a matrix
\[
 B\in M_2(\mathbb Z[U]),\qquad B^{-1}\in M_2(\ell^1(U)),\qquad
 \det_{\mathcal N(U)}B=r.                                             \tag{1}
\]
The only group existence input beyond the universality of \(U\) is the stated Main Theorem of [Mghirbi and Douglas, arXiv:2611.04599v1, p. 2](../literature/pdf/MD26.pdf#page=2).
For each prime \(p\) it gives a finitely presented torsion-free group \(H\) and \(X_0,Y_0\in\mathbb F_p[H]\) with \(X_0Y_0=1\ne Y_0X_0\).
The group may vary with \(p\).
We use the theorem as an external input at statement level, without a new check of its geometric proof or formalization.
The [existing source inspection](../audits/literature/MD26/Yin_U001.md#md26-u001) concerns different steps, in particular the restrictions on bounded supports in a transfer to characteristic zero.

One can use a second fixed finitely presented torsion-free group \(W\) to obtain the same result with the [stable obstruction (8)](#an-obstruction-to-reduction-to-a-scalar) to reducing the matrix by integral row and column operations to a scalar and identity blocks.
One can also realize every \(r\) on the [conjugacy orbit of C413](Yin_C_A0413_v1.md#the-spectral-test) with the integer coefficient restrictions (9) in [C415](Yin_C_A0415_v1.md#statement), allowing the coefficient triple to depend on \(r\).
All these examples have trivial kernel.

All operators act by left convolution.
We use the sum of the diagonal copies of the group trace, so the determinant of \(cI_d\) for \(c\ne0\) is \(|c|^d\).
Every determinant computation below concerns injective square operators.
The [kernel-removed convention](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) then agrees with the ordinary Fuglede–Kadison determinant.
We use [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) after raising the determinant for the normalized matrix trace to the matrix size.
A block shear has determinant one since conjugation by a diagonal sign matrix gives its inverse, as in the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

## Argument

### Why a projection does not suffice

[OpenAI, 23 September 2026, Theorem 1.1 and Proposition 2.2, pp. 2–4](../literature/pdf/Ope26b.pdf#page=2) uses a projection built from cyclic groups of order three.
The resulting group contains torsion even if one supplies a torsion-free base group.
The integral matrix in [Lemma 3.2, p. 6](../literature/pdf/Ope26b.pdf#page=6) has a rational group-ring inverse, so its kernel is zero.
In that construction the modular factorization through too few columns concerns a projection whose unnormalized trace exceeds the intermediate width.

On a torsion-free group the same trace inequality is impossible for any idempotent over \(\mathbb Z_{(p)}[G]\), where \(\mathbb Z_{(p)}\) consists of the rationals with denominator prime to \(p\).
Indeed the [Bass trace conclusion for the group algebra](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) identifies its trace with the rational rank of its augmentation.
See the [independent check of the support theorem](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) and the [check of the resulting trace formula](../audits/reviews/Yin_R_A0308_v1.md#torsion-free-consequences).
If the augmentation has size \(d\) and rank \(k\), its characteristic polynomial is \(t^{d-k}(t-1)^k\).
Reduction preserves this polynomial and the idempotent identity, hence also the rank \(k\).
Any modular factorization through \(s\) columns induces such a factorization of the augmented matrix, so \(k\le s\).
Instead we use a **nonidempotent** scalar of full analytic rank whose augmentation vanishes modulo \(p\).

### From a one-sided inverse to a single intermediate column

Let \(q\) be a prime \(p\) or its square.
Write \(R_q(G)=(\mathbb Z/q\mathbb Z)[G]\).
In \(R_q(H)\) choose \(X,Y\) lifting \(X_0,Y_0\) with \(XY=1\).
For \(q=p^2\) take arbitrary lifts \(X,Y'\) and set \(Y=Y'(2-XY')\).
Then \(XY=1-(1-XY')^2=1\), since every coefficient of \(1-XY'\) is divisible by \(p\).
The element
\[
                  C=1-YX,\qquad C^2=C,\quad XC=CY=0
\]
has nonzero reduction modulo \(p\).
Choose a coefficient which is a unit modulo \(q\).
By left translation and multiplication by a unit scalar we get
\[
                  c=1+\sum_{s\in S}\lambda_s s
                      \in R_q(H)C R_q(H),                         \tag{2}
\]
where \(S\) is finite and \(1\notin S\).
It is nonempty since the augmentation of \(C\) is zero by commutativity of the coefficient ring.

For any overgroup \(G\) let \(h\in\mathbb Z[G]\) have reduction in the two-sided ideal generated by \(C\).
Write this reduction as \(\sum_{i=0}^{N-1}f_i C w_i\), with \(N\ge1\) and \(f_i,w_i\in R_q(G)\).
Define in \(R_q(G)\)
\[
 a=X^N,\qquad b=Y^N,\qquad f=\sum_{i=0}^{N-1} f_i C X^i,\qquad
 w=\sum_{i=0}^{N-1}Y^i C w_i .
\]
Then \(ab=1\), \(aw=fb=0\) and \(fw=\bar h\).
Indeed \(CX^iY^j C\) is \(C\) for \(i=j\) and zero otherwise by \(XY=1\), \(XC=0\) and \(CY=0\).
Consequently \(\operatorname{diag}(1,\bar h)\) factors through **one** column even if obtaining \(\bar h\) needed many summands.

### Integral elimination to two rows

Now write \(a,b,f,w\) for arbitrary integral lifts and put
\[
 P=\begin{pmatrix}1&0\\fb-q&h\end{pmatrix},\qquad
 L=\binom{a}{f},\qquad R=\begin{pmatrix}b&w\end{pmatrix}.
\]
Thus \(LR\equiv P\bmod q\).
The ordered block product
\[
 \begin{aligned}
 A
 &=\begin{pmatrix}q&R\\L&(LR-P)/q\end{pmatrix} \\
 &=\begin{pmatrix}1&0\\L/q&I_2\end{pmatrix}
   \begin{pmatrix}q&0\\0&-P/q\end{pmatrix}
   \begin{pmatrix}1&R/q\\0&I_2\end{pmatrix}                          \tag{3}
 \end{aligned}
\]
is integral.
If \(h\) is injective, so are \(P\) and \(A\), and their determinants satisfy
\[
                    \det_{\mathcal N(G)}A
               =q\cdot q^{-2}\det_{\mathcal N(G)}P
               =q^{-1}\det_{\mathcal N(G)}h.                         \tag{4}
\]
Here \(P\) is a lower shear times \(\operatorname{diag}(1,h)\).
If \(h\) is invertible in \(\ell^1(G)\), (3) also gives an inverse there.

The choice \(P_{21}=fb-q\) makes the entry in row three and column two of \(A\) equal to one.
Set
\[
                   d=(ab-1)/q,\qquad e=aw/q,\qquad j=(fw-h)/q.
\]
Ordering the rows as \(3,1,2\) and columns as \(2,1,3\) gives
\[
 \begin{pmatrix}1&f&j\\b&q&w\\d&a&e\end{pmatrix}.
\]
Subtract the first row multiplied on the left by \(b,d\) from the respective remaining rows.
Then subtract the first column multiplied on the right by \(f,j\) from the respective remaining columns.
This gives \(\operatorname{diag}(1,B)\) with
\[
                  B=\begin{pmatrix}
                         q-bf&w-bj\\
                         a-df&e-dj
                      \end{pmatrix}\in M_2(\mathbb Z[G]).           \tag{5}
\]
All these transformations and their inverses are integral.
The permutations are unitary and both elimination matrices are shears.
Thus \(B\) retains the determinant, injectivity and any \(\ell^1\)-invertibility of \(A\).

### Infinite cyclic coordinates and a weak isomorphism

First take the restricted wreath product
\[
            G=\Big(\bigoplus_{g\in H}\mathbb Z\Big)\rtimes H
\]
with left translation on the coordinates and generator \(z_g\) of coordinate \(g\).
The group is torsion-free by projection to \(H\) and torsion-freeness of the base.
It is generated by generators of \(H\) together with \(z_1\).
For each \(s\in S\) apply \(x\mapsto xz_1-z_s x\) to (2), in any fixed order.
The ideal is preserved.
For a coefficient \(v\) in the commutative base group ring and \(g\in H\), the effect on \(vg\) is multiplication on the left by \(z_g-z_s\).
Hence all nonidentity terms disappear and the result is the reduction of
\[
                             h=\prod_{s\in S}(z_1-z_s).
\]
Each factor is a group unit times \(1-z_1^{-1}z_s\).
The group element \(z_1^{-1}z_s\) has infinite order, so its spectral law is Haar measure on the circle by its group-trace moments.
The zero set of \(1-t\) on the circle has Haar measure zero and \(\int\log|1-t|\,dm(t)=0\) by the [one-variable Mahler measure formula](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel).
Thus \(h\) is injective of determinant one.
Equations (4)–(5) give determinant \(1/p\) for \(q=p\).
This example is a weak isomorphism whose inverse is unbounded, since the base Fourier multiplier for \(h\) has essential infimum zero and (3) uses bounded invertible shears.
No nonzero kernel occurs.

### A central coordinate and an absolutely summable inverse

For an absolutely summable inverse use a different torsion-free abelian group \(M\), written additively.
Give it generators \(u\) and \(v_{s,g}\) for \(s\in S,\ g\in H\), with relations
\[
                         v_{s,g}-v_{s,gs}=u.                          \tag{6}
\]
Let \(H\) act by left translation on \(g\) and fix \(u\).
These formulas preserve (6).
For each \(s\), choose representatives \(g_0\) of the orbits \(g_0\langle s\rangle\) of right multiplication by \(s\).
Since \(s\) has infinite order there is a unique \(k\in\mathbb Z\) with \(g=g_0s^k\) on each orbit.
The relations give \(v_{s,g}=v_{s,g_0}-ku\), and these substitutions define an inverse map to the free abelian group on \(u\) and the chosen representatives.
Thus \(M\) is torsion-free and \(u\) has infinite order.

In \(G=M\rtimes H\) denote the multiplicative group element of \(m\in M\) by \(z_m\) and put \(t=z_u\).
Then \(t\) is central of infinite order.
The group \(G\) is torsion-free as above and generated by generators of \(H\), \(t\) and the finitely many \(z_{v_{s,1}}\).
It is recursively presented.
In fact take the finite presentation of \(H\), impose centrality of \(t\), and require all conjugates by words of \(H\) of the \(z_{v_{s,1}}\) to commute pairwise.
For each \(s\) impose \(z_{v_{s,1}}(s z_{v_{s,1}}s^{-1})^{-1}=t\).
Conjugation supplies all of (6), so the correspondence of these conjugates with \(z_{v_{s,g}}\) gives inverse homomorphisms between this presentation and the semidirect product.
Enumeration needs no choice of effective orbit representatives.

Now apply
\[
                    x\longmapsto xz_{v_{s,1}}-z_{v_{s,s}}x
\]
successively for all \(s\in S\).
On \(vg\) with \(v\in R_q(M)\) the multiplier on the left is \(z_{v_{s,g}}-z_{v_{s,s}}\).
It kills the term indexed by \(s\), and at the identity it equals \(z_{v_{s,s}}(t-1)\) by (6).
After removing a group unit and a sign we have
\[
                           (1-t)^{|S|}\in R_q(G) C R_q(G).             \tag{7}
\]
Choose \(n=p^l\ge |S|\) so large that \(q\) divides \(\binom{n}{j}\) for \(1\le j<|S|\).
Indeed \(v_p\binom{p^l}{j}\ge l-v_p(j)\) by \(j\binom{p^l}{j}=p^l\binom{p^l-1}{j-1}\).
Expansion about \(t=1\) shows that \(1-t^n\) belongs to the ideal in (7).
This includes the case \(q=4\).
Take the integral lift
\[
                       h=1+(q-1)t^n.
\]
For \(q>2\), the inverse belongs to \(\ell^1(G)\) by factoring out \((q-1)t^n\) and summing a norm-convergent geometric series.
Since \(t^n\) has infinite order, the circle formula gives \(\det_{\mathcal N(G)}h=q-1\).
Consequently for \(q>2\) the matrix \(B\) in (5) has an absolutely summable inverse and determinant \((q-1)/q\).

### All positive rational values on one group

Each of these recursively presented torsion-free groups embeds in the same \(U\) by [C413 and its universality input](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), with [independent review](../audits/reviews/Yin_R_A0355_v1.md#conjugacy-orbit).
Subgroup extension preserves the \(\ell^1\) inverse by extension by zero.
On every right coset the operator acts by the same convolution, and the identity coset gives the trace.
This preserves the singular-value law and determinant.

In \(M_2(\mathbb Z[U])\) multiply the matrices for \(q=4\) and \(q=3\) to get determinant \((3/4)(2/3)=1/2\).
Induct on primes.
For an odd prime \(p\), multiplying the matrices already obtained for the prime factors of \(p-1\), with multiplicity, gives \(1/(p-1)\).
Multiply this matrix by the one for \(q=p\) to get \(1/p\).
Products then realize every \(1/b\) for positive integers \(b\).
Left multiplication by \(\operatorname{diag}(a,1)\) for any positive integer \(a\) gives \(a/b\) and preserves \(\ell^1\)-invertibility.
This proves (1) with the stated source input.
It also gives density in \([0,\infty)\), with zero approached but never attained among the invertible examples.

### An obstruction to reduction to a scalar

The following variant tests whether ordinary integral elimination can continue past (5).
For a single fixed finitely presented torsion-free group \(W\) and each \(r\in\mathbb Q_{>0}\) there is a matrix \(D\) satisfying (1) with \(W\) in place of \(U\) and the additional property
\[
        A_1\operatorname{diag}(D,I_k)A_2\ne I_{k+1}
                       \qquad(k\ge0).                               \tag{8}
\]
Here \(A_1,A_2\) are arbitrary matrices over \(\mathbb Z[W]\) of sizes \((k+1)\times(k+2)\) and \((k+2)\times(k+1)\).
In particular no integral row and column equivalence after adding identity blocks can leave just a single scalar in addition to the identity.
Indeed selecting the identity block after such an equivalence would give the forbidden equality in (8).
This does not decide which determinants a scalar over \(\mathbb Z[W]\) can have by other means.

Use the central construction at \(p=3,\ q=9\).
Denote its group by \(G_0=M\rtimes H\) and take \(G=G_0\times\langle v\rangle\) with \(v\) a new infinite cyclic generator.
Choose \(n=3^l\) with the divisibility used in (7) for every \(1\le j<|S|+2\) and \(n\ge |S|+2\).
Set
\[
                             h=(1+2t^n)^2(2+v).
\]
Then \(h\) is invertible in \(\ell^1(G)\) and has determinant \(2^2\cdot2=8\) by the same circle calculation.
In \(R_9(G)\), \(1-t^n\) is divisible by \((1-t)^{|S|+2}\).
The identity
\[
                  (1+2t^n)^2=9-12(1-t^n)+4(1-t^n)^2
\]
therefore makes \(\bar h\) divisible by \((1-t)^{|S|+2}\).
In view of (7) we can write \(\bar h=(1-t)h_0(1-t)\) with \(h_0\in R_9(G) C R_9(G)\).
Apply the single-column construction first to \(h_0\).
Multiply its \(f\) on the left by \(1-t\) and its \(w\) on the right by \(1-t\).
This keeps \(fb=aw=0\) and gives \(fw=\bar h\).
Preserve the two factors \(1-t\) in the integral lifts of \(f,w\), and choose the lifts of \(a,b\) inside \(\mathbb Z[H]\).
The resulting \(B\) from (5) has determinant \(8/9\).

Write \(\rho:G_0\rightarrow H\) for the natural projection and choose an embedding \(\iota:G_0\rightarrow U\) by the recursive presentation above.
The map
\[
                (g,v^l)\longmapsto(\iota(g),\rho(g),v^l)
                     \in W:=U\times H\times\langle v\rangle
\]
embeds \(G\) in a finitely presented torsion-free group.
Extend the matrix to \(W\) by this embedding.
There is a ring homomorphism
\[
 \pi:\mathbb Z[W]\longrightarrow \mathbb Z_{(3)}[H]
\]
which sends every element of \(U\) to one, is the identity on \(H\), and sends \(v\) to the unit \(-2\).
It sends \(t\) to one and \(f,w,h\) to zero.
Consequently \(\pi(e)=\pi(j)=0\) since their numerators vanish and the target has no additive \(9\)-torsion.
Thus
\[
                         \pi(B)=\begin{pmatrix}9&0\\a&0\end{pmatrix}.   \tag{9}
\]
No bounded specialization of the \(\ell^1\) inverse is asserted.

For any \(k\ge0\), factor \(\operatorname{diag}(\pi(B),I_k)=L_kR_k\) with
\[
        L_k=\operatorname{diag}\!\left(\binom{9}{a},I_k\right),
        \qquad R_k=\operatorname{diag}\!\left(\begin{pmatrix}1&0\end{pmatrix},I_k\right).
\]
If (8) failed for \(B\), the square matrix \(\pi(A_1)L_k\) would have a right inverse.
It would then have a two-sided inverse over \(\mathbb Z_{(3)}[H]\) since left convolution embeds this matrix ring in a finite von Neumann algebra.
Indeed a bounded right inverse gives surjectivity, and equality of the traces of the initial and final projections in the polar decomposition gives injectivity.
Hence \(L_k\) would have a left inverse.
Reducing its first column modulo three forces \(a\bmod 3=X_0^N\) to have a left inverse.
It already has right inverse \(Y_0^N\).
Yet \(X_0^N(1-Y_0X_0)=0\) with \(1-Y_0X_0\ne0\).
This proves (8) for \(B\).

For general \(r\) choose a matrix \(B'\) from (1) of determinant \(9r/8\) over the first factor \(U\) of \(W\).
Then \(D=BB'\) has the required inverse and determinant.
The main agent observed that right multiplication preserves the obstruction.
Any forbidden compression for \(D\) would give one for \(B\) by replacing \(A_2\) by \(\operatorname{diag}(B',I_k)A_2\).

### Integer pencils on the prescribed orbit

Take \(Q_0=\langle b,s\rangle\) of C413 with its two indicated generators.
It is recursively presented and contains an isomorphic copy of \(U\) by [the same universality result](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Embed this marked \(Q_0\) in \(V(V(Q_0))\) by applying the fixed substitution of C413 twice.
The pair \(b,b_i\), \(b_i=s^{-i} b s^i\), has this marking for infinitely many positive odd \(i\), including on the subsequence of [C415](Yin_C_A0415_v1.md#statement).
This follows by taking occurrences of \(Q_0\) in the repeated enumeration and the corresponding occurrences of \(V(Q_0)\) used there.
The sequence of these indices can be chosen independently of \(r\).

For a given \(r\), express the entries of the matrix in (1) as integral word sums in the two generators of \(Q_0\), then use the two substitutions.
Apply the [linearization of C413](Yin_C_A0413_v1.md#a-fixed-linear-pencil).
The resulting square pencil is equivalent to the original matrix plus a triangular auxiliary block by block shears, permutations and changes of sign.
The auxiliary block has signed identities or group elements on its diagonal, so its inverse has finite support and its determinant is one by triangular elimination.
The substitutions use the subgroup embedding and preserve the original determinant and the existence of the absolutely summable inverse.
Thus at all the indicated indices the pencil has determinant \(r\) and an inverse over \(\ell^1(U)\).

Use a direct sum with five copies of each of the scalar pencils \(1,x,y\).
These summands preserve all the preceding determinant and invertibility assertions.
In the resulting \(A_0+xA_1+yA_2\), the variable coefficients are diagonal projections with disjoint supports by the fresh coordinates in the linearization.
The matrix size is at least fifteen, each coefficient has rank at least five, and each two-term edge has defect at least five because the five summands for the omitted term vanish.
If a subspace \(V'\) were shrunk, restriction to its input columns would give a kernel of dimension at least
\(\dim V'-\dim\sum_j A_j V'>0\)
in every evaluation by group elements, contrary to the established invertibility.
This proves all the coefficient restrictions in (9) there, which require no strict expansion.

### Effect on the original question

An integral determinant bound by one from below cannot be used for all injective integral matrices on \(U\), even in size two.
This removes a possible shortcut in [S3](../strategies/Yin_S_A0003.md#current-allocation).
The [second alternative of C413](Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) requires one fixed pencil with a uniform norm bound and a positive amount of spectral mass accumulating at zero.
Taking powers of a fixed \(B\) with determinant below one supplies no such control.
In particular the matrices in (1) have zero kernel projection, which lies in the division closure, and do not yield an [A0003](../tasks/Yin_T_A0003_v3.md#contract) obstruction or any [complex zero product](../tasks/Yin_T_A0002_v1.md#contract).

There is an additional obstruction at any fixed instance of (3) with \(q>2\) and the central lift \(h=1+(q-1)t^n\).
For any homomorphic image of that instance, the group element \(t^n\) still acts unitarily.
The inverse norm of the image of \(h\) is bounded by \(1/(q-2)\).
For the variant \(h=(1+2t^n)^2(2+v)\) the corresponding bound is one.
The shear norms and inverse shear norms are bounded in terms of the fixed finite coefficient sums, independently of the image.
Consequently these specializations have a common gap at zero.
A proposed transfer to the second alternative must allow a genuinely varying construction and still encode it by a single bounded pencil.
The [finite-quotient example of Kammeyer](../audits/literature/Kam26/readme.md) also concerns a different question about convergence of logarithmic integrals.
Neither the absence of sofic models nor failure of such convergence supplies the required zero atom.

### Search and sources

A bounded search on 13 December 2026 UTC used the terms strong Atiyah, nonsofic torsion-free groups, group-ring determinant conjecture, direct finiteness, wreath products and determinant approximation.
The local [modular kernel criterion](Yin_C_A0039_v3.md#statement) tests finite annihilators and the possible eigenvalue of a residual element.
The [characteristic-zero shear argument](../audits/literature/MD26b/Yin_U001.md#shear-rank) is a full-rank obstruction over characteristic zero.
Its prime-field analogues do not identify characteristic-zero regular rank.
The determinant preprint above supplies the modular compression idea and motivates (3).
The inspected passages were Theorems 1.1–1.2, Proposition 2.2 and Lemmas 3.1–3.2 on pp. 2–6 of the [nine-page original](../literature/pdf/Ope26b.pdf), also read in a [public PDF copy](https://mathcommunity.github.io/oai-math-revised/papers/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf).
No theorem of that preprint is needed for (1) once the Mghirbi–Douglas input is given.
The inspected results did not supply a nonintegral characteristic-zero kernel over a torsion-free group.
This was a search for the specific implication and its obstruction, with no assertion of priority or exhaustive coverage.

## Assessment history

### Decision rational-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-13T04:30 |
| status | open |
| reason | The two-by-two construction, the stable obstruction and the relation to the fixed orbit await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All positive rational values on one fixed finitely presented torsion-free group, the absolutely summable inverse, the stable obstruction on another such group, and the varying pencils. |
| argument | [Proof](#argument) | Whole argument including (1)–(9), the weak isomorphism, the nonidempotent construction, word substitutions, inverse bounds and limits of the determinant obstruction. |
| dependency | [Mghirbi and Douglas](../literature/pdf/MD26.pdf#page=2) | Main Theorem of arXiv v1 for each prime, finitely presented torsion-free group and scalar one-sided inverse. See also Proposition 7.11 and the proof of Theorem C, p. 30, for the odd primes. |
| dependency | [Universal group and pencil](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed U, embedded recursively presented groups, repeated markings, two-word embeddings and triangular linearization. |
| dependency | [Additional restrictions](Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) | Choice of the fixed subsequence and the coefficient tests of (9) there. |
| dependency | [Determinant convention and circle calculation](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Injective square matrices and the one-variable Mahler measure formula. |
| dependency | [Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded operators with the unnormalized matrix trace, including injective weak isomorphisms. |
| dependency | [Triangular shears](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant one for both triangular transformations. |
| dependency | [Trace on idempotents](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Equality with augmentation on torsion-free groups only for the comparison with the projection construction. |
| support | [The determinant counterexample](../literature/pdf/Ope26b.pdf#page=2) | OpenAI, 23 September 2026, Theorems 1.1–1.2, Proposition 2.2, Lemmas 3.1–3.2, pp. 2–6. Modular compression and block elimination in the example with torsion. |
| support | [Finite quotients](../audits/literature/Kam26/readme.md) | Distinction from failure of determinant approximation. |
| support | [Modular kernels](Yin_C_A0039_v3.md#statement) | Comparison with the earlier lifting test. |
| support | [Characteristic-zero shear](../audits/literature/MD26b/Yin_U001.md#shear-rank) | Scope of the existing characteristic-zero rank calculation. |

### Decision reviewed-rational-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-13T04:37 |
| status | proved |
| reason | The independent review verifies the modular and integral identities, both fixed groups, all determinants and inverse claims, the stable obstruction and the need to vary the pencil in this construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All positive rational values on one fixed finitely presented torsion-free group, the absolutely summable inverse, the stable obstruction on another such group, and the varying pencils. |
| argument | [Proof](#argument) | Whole argument including (1)–(9), the weak isomorphism, the nonidempotent construction, word substitutions, inverse bounds and limits of the determinant obstruction. |
| dependency | [Mghirbi and Douglas](../literature/pdf/MD26.pdf#page=2) | Main Theorem of arXiv v1 for each prime, finitely presented torsion-free group and scalar one-sided inverse. See also Proposition 7.11 and the proof of Theorem C, p. 30, for the odd primes. |
| dependency | [Universal group and pencil](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed U, embedded recursively presented groups, repeated markings, two-word embeddings and triangular linearization. |
| dependency | [Additional restrictions](Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) | Choice of the fixed subsequence and the coefficient tests of (9) there. |
| dependency | [Determinant convention and circle calculation](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Injective square matrices and the one-variable Mahler measure formula. |
| dependency | [Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded operators with the unnormalized matrix trace, including injective weak isomorphisms. |
| dependency | [Triangular shears](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant one for both triangular transformations. |
| dependency | [Trace on idempotents](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Equality with augmentation on torsion-free groups only for the comparison with the projection construction. |
| support | [The determinant counterexample](../literature/pdf/Ope26b.pdf#page=2) | OpenAI, 23 September 2026, Theorems 1.1–1.2, Proposition 2.2, Lemmas 3.1–3.2, pp. 2–6. Modular compression and block elimination in the example with torsion. |
| support | [Finite quotients](../audits/literature/Kam26/readme.md) | Distinction from failure of determinant approximation. |
| support | [Modular kernels](Yin_C_A0039_v3.md#statement) | Comparison with the earlier lifting test. |
| support | [Characteristic-zero shear](../audits/literature/MD26b/Yin_U001.md#shear-rank) | Scope of the existing characteristic-zero rank calculation. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0376_v1.md#rational-determinants) | The entire proof, all assertions and all recorded inputs, using the external existence result at statement scope. |

## Current assessment

[Selected decision](#decision-reviewed-rational-determinants)
