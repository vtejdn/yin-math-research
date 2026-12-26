---
author: Yin
---

# Exact division and bounded integral representatives on distant shells for a full kernel

A delegated strategy researcher investigated projected integral columns on 26 December 2026 UTC for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract), comparing [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S72](../strategies/Yin_S_A0072.md#next-discriminating-step-and-decision-conditions).
The researcher obtained the divisibility on a generating array, the subgroup tests, the lower bounds and prescriptions at finitely many sites or modulo an integer.
I checked the construction and modified the leading coefficient in a central variable.
The new coefficient gives bounded **integer** solutions on the entire group and exact prescriptions throughout growing balls.

If the conjecture fails, a failure of the **least rational matrix size** can simultaneously have the following properties.

* The full kernel has no nonzero vector supported on any proper subgroup, as in [C2001 (7)](Yin_C_A2001_v1.md#the-least-rational-failure).
  The diagonal products in [C1895 (1)](Yin_C_A1895_v1.md#the-full-kernel) for this projection have a common positive lower bound, including at size one.
* Its projection sends the integral columns onto a dense additive subgroup of the real kernel.
  On a fixed list of columns whose projections generate the kernel, division of the projected columns by every power of a prescribed integer is exact.
  Integral representatives can have uniformly bounded coefficients and support radius growing at most linearly in the exponent.
  One can prescribe all their coefficients in a linearly growing ball within any fixed integer bound.
  One can also put the entire representative in a shell of bounded thickness at any sufficiently large radius.
  The logarithmic determinants of positive invertible compressions of selfadjoint integral matrices to this kernel are unbounded below.
* The complementary projection sends every nonzero integral column to a vector of length bounded below by a positive constant.
  The matrix can even be bounded below in any one prescribed \(\ell^\rho\) norm, \(1\le\rho<2\).

The construction changes the group and can increase the number of terms in the matrix.
It retains the subgroup conclusion of the second minimum in C2001.
It does not retain the minimum number of terms itself.
The proof uses the actual projection and both a modular identity and the regular operator norm.
A trace on a formal inverse as in [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) or [C1997](Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) is unnecessary.

## Statement

### The assertion for a given input

Use left convolution, regular trace summed on matrix diagonals and the corresponding dimension and rank.
For a matrix \(A\) of width \(n\) over a group \(G\), consider the condition
\[
  \ker A\ \cap\ \ell^2(H)^n=0 \qquad (H<G)                            \tag{1}
\]
on every proper subgroup.
This is equivalent to injectivity of \(E_H(A^*A)\) over \(H\), by restricting the quadratic form, where \(E_H\) keeps the coefficients in \(H\).
Writing \(A=\sum_{vH} v A_v\) with \(A_v\) over \(H\) gives \(E_H(A^*A)=\sum_v A_v^*A_v\).
Equivalently the stack of the separate left coset pieces \(v A_v\) is injective on the whole group.
Indeed multiplication by \(v^{-1}\) on each output leaves the stack of the \(A_v\), which acts separately on right cosets of \(H\).
We use this criterion also for matrices over subgroups, since embeddings preserve faithfulness, all these ranks and the operator norms by the same right coset decomposition.

Let \(G\) be finitely generated and torsion-free, and \(A\in M_n(\mathbb ZG)\) positive, nonzero and with gcd of its coefficients one.
Suppose (1) holds and \(a=\dim_G\ker A>0\).
For \(n=1\) require \(a\le 1/2\).
For \(n\ge2\) require that \(A e_1\) is injective and that the first coordinate is injective on \(\ker A\), using the first coordinate column \(e_1\).
Write \(P=\pi_{\ker A}\).

For any integer \(b\ge2\), \(1\le\rho<2\) and \(\epsilon>0\) the construction gives a finitely generated torsion-free overgroup \(J\), an integral matrix \(V\) of size \(n\) boundedly invertible in the regular representation, and
\[
               B=V A V^*,\qquad \pi=\pi_{\ker B},\qquad
               \dim_J\ker B=a,\qquad \|\pi-P\|<\epsilon .          \tag{2}
\]
The projection \(P\) here acts on \(J\) by subgroup inclusion.
The matrix \(B\) satisfies (1) on \(J\) and is bounded below on \(\ell^\rho(J)^n\), with no asserted uniform lower bound as the parameters change.
These properties apply to the full input and output kernels since \(B=B^*\).

There is an integral matrix \(R\) of height \(n\), with columns of the form \(e_i(1-g)\) for group elements \(g\), such that \(RR^*\) is boundedly invertible and
\[
       \pi X_m=b^{-m}\pi R \qquad (m=1,2,\ldots)                    \tag{3}
\]
for integral group-ring matrices \(X_m\) of its shape.
The coefficients of \(X_m\) are bounded in absolute value independently of \(m\), and their labels have length \(O(m+1)\) in a fixed finite marking.
They allow arbitrary uniformly bounded integer prescriptions throughout the ball of any specified radius \(O(m+1)\), with the coefficient bound and the constant in the radius estimate allowed to depend on the data and the two bounds.
Alternatively there are constants \(C_1,C_2\) such that at **every** integer \(l_0\ge C_1(m+1)\) the matrix \(X_m\) in (3) can be taken supported at word lengths in
\[
                            (l_0,l_0+C_2]
\]
with a coefficient bound independent of \(m,l_0\).
The letter \(l_0\) in this assertion is a radius, unrelated to the number of generators below.

More generally, for this same \(B\) put \(M=VA\).
Left convolution by \(M\) maps the bounded integer-valued columns on \(J\) onto all bounded integer-valued columns, with preimage bound \(C(1+\|y\|_\infty)\) for target \(y\).
The adjoint is injective on finite columns over every prime field.
For any finite integral column \(Y\) supported in the ball of radius \(l_0\), some finite integral column supported in the displayed shell has exactly the same projection \(\pi Y\).
Its coefficient bound depends only on the construction and the coefficient bound of \(Y\).

The images of the columns in (3) span the entire kernel as a closed right module, since \(RR^*\) is invertible.
Write \(\mathrm t\) for the summed regular trace and \(\log_\pi\) for the logarithm on the corner with identity \(\pi\).
Take \(D_\pi=\pi RR^*\pi\), which is boundedly invertible there, and \(Z_m=X_mR^*+RX_m^*\).
Then
\[
 \begin{aligned}
   (\pi X_m)(\pi X_m)^*&=b^{-2m}D_\pi,\qquad
               \pi Z_m\pi=2b^{-m}D_\pi,\\
   \mathrm t(\log_\pi(\pi Z_m\pi))
            &=\mathrm t(\log_\pi D_\pi)+a\log 2-ma\log b .
 \end{aligned}
\]
The matrices \(Z_m\) are selfadjoint integral matrices of size \(n\), with the same type of coefficient and radius bounds because \(R\) is fixed.
Positivity is asserted on the kernel.
There is no uniform bound here on the sum of absolute coefficients of the matrices being compressed.

The same division also gives approximation in operator norm.
For any finite width \(k\), integral \(Y_0\) of shape \(n\) by \(k\), integer \(d\ge1\) and matrix \(Y\) of this shape in the real reduced group \(C^*\)-algebra,
\[
  \inf_{X\in M_{n,k}(\mathbb ZJ),\ X\equiv Y_0\bmod d}
                     \|\pi(X-Y)\|=0 .                              \tag{4}
\]
Indeed \(R^*(RR^*)^{-1}\) is a right inverse in the real reduced algebra, by continuous functional calculus.
Multiply \((Y-Y_0)/d\) on the left by this right inverse and approximate the result in operator norm by matrices \(b^{-m}Z\) with \(Z\) integral.
This uses the definition by completion of the real group ring and ordinary coefficient approximation on finite supports.
Use \(X=Y_0+d X_m Z\) in (3).
One can again prescribe finitely many coefficients exactly, subject only to the same congruence, by the correction below.
In particular evaluation on the identity basis vector and density of the finite real columns give the claimed Hilbert space density even in any fixed congruence class.
For the complement, finite support injectivity gives
\[
      \|(I-\pi)x\|_2\ \ge\ \|Bx\|_2/\|B\|\ \ge\ 1/\|B\|
                     \qquad(0\ne x\in(\mathbb ZJ)^n),              \tag{5}
\]
since \(Bx\) has at least one nonzero integer coefficient.

The [diagonal bound](#the-diagonal-products), the [equivalence for A0001](#scope-for-the-original-question), the example with integral nullity, the radial comparison there and the dependence on growing support are also included.

## Argument

### The group and the modular identity

We first construct a finitely generated torsion-free group \(D\) containing \(G\times\langle s\rangle\) with \(s\) of infinite order.
We will need \(D\) perfect and a finite symmetric generating list \(g_1,\ldots,g_l\) of nonidentity elements, \(l\ge2\), for which \(G\) and \(g_j^{-1}Gg_j\) generate their free product for every \(j\).
The list can include repetitions.
Put
\[
               R=[(1-g_1)I_n\ \cdots\ (1-g_l)I_n].
\]
Write \(\varepsilon\) for augmentation.
We require integral matrices \(V_0,U\) over \(D\) of sizes \(n\) by \(n\) and \(n\) by \(nl\), respectively, with
\[
                     \varepsilon(V_0)=0,\qquad
                    V_0 A U\equiv R\pmod b .                      \tag{6}
\]

#### Getting the augmentation ideal at each prime

For each prime power \(q=p^e\) exactly dividing \(b\), use a separate finitely presented torsion-free group \(H_p\) with \(X,Y\) over \(\mathbb F_p H_p\) satisfying \(XY=1\ne YX\).
I use [Mghirbi and Douglas, arXiv v1, Main Theorem, p. 2](../literature/pdf/MD26.pdf#page=2) at the statement scope checked in [R376](../audits/reviews/Yin_R_A0376_v1.md#input-over-each-prime-field), without a new audit of the existence proof.
Lift both elements to \((\mathbb Z/q)H_p\) and multiply the lift of \(Y\) on the right by \(\sum_{i=0}^{e-1}(1-XY)^i\), using the initial lifts in the sum.
Now
\[
            XY=1,\quad C=1-YX,\quad C^2=C,\quad XC=CY=0,
                      \qquad C\not\equiv0\pmod p .
\]
The correction works because \((1-XY)^e=0\) before correction.

Start with \(G\times\langle s\rangle\times\prod_{p\mid b} H_p\).
For this \(q\) choose an entry \(A_{ij}\) nonzero modulo \(p\).
Then \(C A_{ij} C=C A_{ij}\) is nonzero modulo \(p\), by the separate coordinates.
In a finitely generated torsion-free extension the two-sided ideal it generates over \(\mathbb Z/q\) contains \(1-u_q\) for some infinite-order group element \(u_q\).

To see this, translate a unit coefficient to the identity and scale it to one, giving \(1+\sum_{h\in S}\lambda_h h\) with \(S\) finite and omitting the identity.
Use the [stable letters of C463](Yin_C_A0463_v1.md#the-stable-letters) for this list and a fresh central infinite cyclic generator \(t\).
At step \(h\) the new letter \(r_h\) sends \(h\) to \(th\) by conjugation and fixes \(t\) and the preceding stable letters.
Indeed the subgroup generated by these elements before adding \(r_h\) maps to \(\langle h\rangle\) by killing \(t\) and the preceding letters.
Multiplying each element by \(t\) to the exponent of its image gives the required automorphism, with inverse using the negative exponent.
The HNN normal form thus retains the base and torsion-freeness.
The commuting additive maps \(x\mapsto r_h x r_h^{-1}-t x\) preserve the ideal, kill all listed nonidentity terms together and give \((1-t)^{|S|}\) on the identity.
Expand \(1-t^N\) in \(1-t\) for \(N=p^r>|S|\).
Since \(j\binom Nj=N\binom{N-1}{j-1}\), we have \(v_p\binom Nj\ge r-v_p(j)\) for \(0<j<|S|\).
Consequently \((1-t)^{|S|}\) divides \(1-t^N\) modulo \(q\) for large \(r\).
Take \(u_q=t^N\).
This adapts [C434](Yin_C_A0434_v1.md#a-central-coordinate-and-an-absolutely-summable-inverse) to the given nonzero entry.

Perform the extensions successively and use more stable letters to conjugate one chosen \(u=u_q\) to each of the others by isomorphisms of the infinite cyclic groups.
All preceding embeddings survive.
For each \(q\) the respective ideal now contains \(1-u\).

#### An overgroup normally generated by one element

Use the Higman group
\[
  L=\langle a_0,a_1,a_2,a_3\mid
      a_i^{-1}a_{i+1}a_i=a_{i+1}^2\ (i\bmod 4)\rangle .
\]
By [C1601](Yin_C_A1601_v1.md#group-calculations) it is torsion-free and perfect, and \(a_0,a_2\) freely generate a free group.
Each generator normally generates \(L\), since killing one kills the next.
We use the [amalgam and HNN normal forms](Yin_C_A0377_v3.md#normal-form-source) also for base groups without finite presentations.
The groups embed at each step and torsion-freeness persists since an element of finite order is conjugate into a vertex group.

First take the free product of the current extension with a free group on \(u_0,v_0\), for later use.
Call the result \(D_0\) and take its free product with a new infinite cyclic group generated by \(w\).
Amalgamate \(L\) by identifying the free pair \((a_0,a_2)\) with \((u,w)\).
For every member \(h\) of a finite generating list of nonidentity elements of \(D_0\) amalgamate a fresh \(L\) along the free pair \((w,h)\).
These pairs are free already in \(D_0*\langle w\rangle\).
Finally amalgamate one more \(L\) just along \(a_0=w\), obtaining \(D\).
The normal closure of \(u\) contains \(w\) by the first amalgam, then every \(h\) and every attached copy of \(L\).
The group \(D\) is generated by the attached perfect groups, hence is perfect.
Consequently in \((\mathbb Z/q)D\) the ideal generated by \(C A_{ij} C\) contains the augmentation ideal, since its quotient sends \(u\) and thus every group element to the identity.

To choose the list \(g_j\), write \(D=D_1*_{\langle w\rangle} L\) for the final amalgam and \(c=a_2\) in its last factor.
Use the four generators of this factor and \(c h c\) for each nonidentity member \(h\) of a finite generating list of \(D_1\), including inverses of all chosen elements in the final list.
We have \(G\cap\langle w\rangle=\{1\}\) and \(G,\langle w\rangle\) generate their free product.
In the last copy of \(L\) the generators \(a_1,a_2,a_3\) are outside \(\langle w\rangle\) by [the two vertex presentations of C1601](Yin_C_A1601_v1.md#group-calculations).
Each selected element in the second factor outside \(\langle w\rangle\) separates two nonidentity letters of \(G\) in the amalgam normal form.
For \(h\notin\langle w\rangle\), the word \(c h c\) is reduced with both end syllables outside the amalgamated group in the second factor.
For \(h\in\langle w\rangle\), it lies in that second factor outside \(\langle w\rangle\) by freeness of \(c,w\).
Thus an alternating product of nonidentity elements in \(G\) and \(g_j^{-1}Gg_j\) is nontrivial, by expanding the conjugations and using the stated free pair of groups for \(g_j=w^{\pm1}\).
This gives the required list.

#### Compression into the original matrix size

Work modulo \(q\) and call the augmentation ideal \(I\).
Then \(I=I^2\).
Indeed \(g\mapsto1-g\) modulo \(I^2\) is a homomorphism to an additive group and \(D\) is perfect.
Write each entry of \(R\) as a sum of products of two members of \(I\) and expand the second member using the two-sided ideal generated by \(C A_{ij} C\).
This gives a finite sum of \(\alpha C A_{ij} C\beta\) with \(\alpha\in I\).
Index all summands together by distinct integers \(h\ge0\), with output positions \((r_h,d_h)\).
For the corresponding matrix units put
\[
           V_q=\sum_h \alpha_h C X^h E_{r_h i},\qquad
           U_q=\sum_h Y^h C\beta_h E_{j d_h}.
\]
Then \(\varepsilon(V_q)=0\) and \(V_q A U_q=R\).
In fact \(A_{ij}\) commutes with \(X,Y,C\) since the original direct product embeds.
For unequal indices the middle product \(C X^hY^k C\) vanishes by \(XC=CY=0\), and for equal indices it gives \(C^2=C\), as in [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity).
The outer factors stay in their displayed order.
Taking simultaneous lifts by the Chinese remainder theorem on the finite union of the supports gives (6) after subtracting the augmentation of the lift of \(V_0\) at the identity.
That correction is divisible by \(b\).

We also need a scalar \(L_*\) in the integral group ring of \(\prod_{p\mid b}H_p\) with coefficient gcd one, boundedly invertible and satisfying
\[
                              L_* A U\equiv0\pmod b.
\]
At each \(q\) use the residue \(X^M\) where \(M\) exceeds every index \(h\) used at that prime.
Here \(M\) is just an exponent.
The congruence follows by commutation with \(A\) and \(X^M Y^h C=0\).
These residues are nonzero modulo every corresponding \(p\) by the right inverse identity.
Lift simultaneously, add a coefficient \(b\) on a fresh nonidentity group label, then add a sufficiently large multiple of \(b\) at the identity.
Fresh labels exist since the factors have a nontrivial torsion-free group by the displayed modular identity.
The coefficients now have gcd one and invertibility follows by a geometric series.
Since the labels of \(A\) are in a separate coordinate, \(L_* A\) has coefficient gcd one as well.
Write \(H_*=G\times\prod_{p\mid b} H_p\), using its embedded copy in \(D\).

### A bounded inverse and independent central parameters

Write \(\Delta=\sum_j(1-g_j)(1-g_j)^*\), so \(RR^*=\Delta I_n\).
This element is bounded below by a positive constant.
Indeed \(w,c\) occur in the list and generate a free group.
On its Cayley tree orient the edges away from a root.
The sum over edges of \(2|f(\text{parent})f(\text{child})|\) is at most \(2\sqrt3\|f\|_2^2\).
Use \(2|xy|\le |x|^2/\sqrt3+\sqrt3|y|^2\) on each edge, counting three children and one parent at nonroot vertices and four children at the root.
The two squared differences in the directions \(w,c\) thus sum to at least \((4-2\sqrt3)\|f\|_2^2\), first for finite support and then by density, also on each right coset.
In particular, for any \(\delta>0\) there is an integral \(F\) of augmentation zero and a positive integer \(d\) with \(\|F/d-1\|<\delta\).
Take \(F/d=1-(1-\Delta/L)^r\) for integer \(L>\|\Delta\|\) and large \(r\), clearing denominators.

Set \(J=D\times\mathbb Z^l\) with central generators \(z_1,\ldots,z_l\).
Let \(E=e_1e_1^*\), also at \(n=1\).
For a large even integer \(k\) choose \(n^2 k\) free letters \(u_{ijr}\) free from \(H_*\) in \(D\).
Use \(u_0^a v_0 u_0^{-a}\) for distinct positive integers \(a\).
A reduced product after grouping equal successive indices has nonzero powers of \(v_0\) separated by nonzero powers of \(u_0\), giving the assertion by the embedding of \(D_0\).
Put \((W_k)_{ij}=\sum_{r=1}^k(-1)^r u_{ijr}\), so every entry has augmentation zero.
Fix \(1/2<\alpha<1/\rho\) and \(N=\lceil k^\alpha\rceil\).
Use
\[
 \begin{split}
 V^*={}&b(1-s)I_n + b\sum_{j=1}^l z_j(1-g_j)E\\
       &+z_1z_2 V_0^* + b N z_1^2 z_2 F I_n
                          + z_1^3 z_2 L_*^* W_k .                     \tag{7}
 \end{split}
\]
This uses the distinction between \(\ell^\rho\) and \(\ell^2\) in [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity), with one extra power of the central variable to retain the finite column test.

Work on right cosets of the subgroup \(H_* *\mathbb F(\{u_{ijr}\})\), identifying each with the subgroup by right translation.
Use \(A_*=A L_*^*\), a nonzero integral matrix over \(H_*\).
Split \(W_k\) into the terms prepending a free letter without cancellation and the terms cancelling the first letter.
For the first part, after multiplication on the left by \(A_*\), the output row and the word \(h u_{ijr}x\) determine the group label \(h\) of the entry of \(A_*\), the three indices and the input label \(x\).
Here \(h\in H_*\) may be the identity.
Thus distinct contributions have disjoint output coordinates.
Fix a nonzero coefficient of \(A_*\), thereby fixing the intermediate index \(i\) and one output row.
For each input at \((j,x)\) at least \(k-1\) choices of \(r\) avoid cancellation.
The first part after multiplication by \(A_*\) therefore has lower norm at least \((k-1)^{1/\rho}\) on \(\ell^\rho\).
For the cancellation part before multiplication by \(A_*\), each input contributes at most once and each output receives at most \(nk\) terms.
Hölder's inequality bounds its norm by \((nk)^{1-1/\rho}\).
Hence
\[
  \|A_* W_k x\|_\rho\ge
    \big((k-1)^{1/\rho}-\|A_*\|_{\ell^1}(nk)^{1-1/\rho}\big)\|x\|_\rho .
\]
Here coefficient norms with subscript \(\ell^1\) sum absolute values over all entries and labels.
The same calculation with \(A_*=I_n\) and all free letters inverted and reindexed applies to \(W_k^*\).
At \(\rho=2\) the noncancelling part of \(W_k\) itself has norm at most \(\sqrt{nk}\) by the same disjointness with at most \(nk\) outputs per input.
Thus \(\|W_k\|_{\ell^2\to\ell^2}\le2\sqrt{nk}\).

In the prescribed \(\ell^\rho\) norm the last term of (7) after multiplication by \(A\) on the left has lower norm of order at least \(k^{1/\rho}\).
All other terms together have norm \(O(k^\alpha)\).
The same estimates apply to \(V\) itself by using \(W_k^* L_*\), since the choice of the identity coefficient gives a bounded inverse for \(L_*\) also on \(\ell^\rho\).
Consequently both \(A V^*\) and \(V\), and hence \(B\), are bounded below on that space for sufficiently large \(k\).
In the regular operator norm, taking \(k\) large puts \(L_0=(bNd)^{-1}z_1^{-2}z_2^{-1}V^*\) within \(2\delta\) of the identity because \(\sqrt k/N\rightarrow0\).
For \(2\delta<1\) this gives bounded invertibility.
The kernel of \(A V^*\) equals that of \(B=V A V^*\).
It is \(L_0^{-1}\operatorname{ran}P\) since the central monomial commutes with \(A\).
Polar decomposition gives its dimension \(a\).
A unit vector in this kernel has distance at most \(2\delta\) to \(\operatorname{ran}P\) by applying \(L_0\), and in the opposite direction applying \(L_0^{-1}\) gives distance at most \(2\delta/(1-2\delta)\).
Since \(\pi-P=(I-P)\pi-P(I-\pi)\), choosing \(\delta\) small gives (2).

### Exact division and bounded coefficients

Put \(U'=z_1z_2 U\) and \(M=V A\).
Equations (6) and (7) give \(M U'\equiv R\bmod b\), since the extra term vanishes by \(L_* A U\equiv0\bmod b\).
The entries of \(M\) belong to the kernel of the quotient map \(\mathbb ZJ\rightarrow\mathbb Z[\mathbb Z^l]\) killing \(D\), by their zero augmentation in the \(D\) variable.
This kernel is the right ideal generated by the \(1-g_j\), by telescoping a word in the chosen symmetric list.
The target ring is torsion-free additively, so the entries of \((R-MU')/b\) still belong to that right ideal.
Thus for an integral square matrix \(T\) of size \(nl\),
\[
                       R-bRT=MU',\qquad \pi M=0 .                  \tag{8}
\]
The second equality follows from \(M=(AV^*)^*\) and \(\operatorname{ran}\pi=\ker(AV^*)\).

The particular factor \(M^*=AV^*\) is injective on finite columns over every prime field.
At \(p\mid b\), the congruence \(U'^* AV^*\equiv R^*\bmod p\) gives this, since \(1-g_1^{-1}\) is injective on finite columns over \(\mathbb F_p\) by infinite order.
At any other prime use the highest \(z_1\) degree in (7).
It suffices that \(A_* W_k\) be injective on finite columns over that field.
Since the coefficient gcd of \(A_*=(L_* A)^*\) is one, a nonzero coefficient remains.
For a finite nonzero input on one of the free product cosets, take a label of maximal number of free letters.
At least \(k-1\) terms associated with the chosen coefficient increase this number by one and the disjointness argument shows they cannot cancel.
This proves the assertion, including on the extra central coordinates by coset decomposition.

By (8), \(\pi RT^m=b^{-m}\pi R\).
To bound the integer coefficients, telescope the identity before projecting to obtain
\[
    RT^m=b^{-m}R-M D_m,\qquad
    D_m=\sum_{j=0}^{m-1}b^{j-m}U'T^j .
\]
Round each coefficient of \(D_m\) to a nearest integer to get \(D_m'\).
Then \(X_m=RT^m+M D_m'=b^{-m}R+M(D_m'-D_m)\) is integral and has the projection in (3).
Every coefficient is bounded by \(1+\|M\|_{\ell^1}/2\) with the absolute sum over all labels and entries.
The products involve at most \(m+2\) fixed factors, giving the radius bound.

### Integer solutions from the free letters

We prove the stronger correction assertion using the highest power of \(z_1\) in (7).
Let \(C=L_* A\), independent of \(k\), and set \(D_k=W_k^* C\).
For all sufficiently large even \(k\), the equation \(D_k x=y\) on bounded integer columns has a bounded integer solution with
\[
                        \|x\|_\infty\le C_3(1+\|y\|_\infty/k),       \tag{8a}
\]
where \(C_3\) does not depend on \(k\) or \(y\).
Here one can work on \(D\) or on \(D\) times the central coordinates other than \(z_1\), always using the same right cosets of the free product subgroup as above.

It suffices to solve on one such coset, identified by right translation with the free product.
Let \(c_{ilh}\) be the coefficient of \(h\in H_*\) in \(C_{il}\), and use just its nonzero positions.
Choose integers \(s_{ilh}\) with \(\sum c_{ilh}s_{ilh}=1\), possible by the gcd property.
Measure the length of a group element for this calculation by the total number of individual free letters in its reduced word, counting inverses.
For each target position \((j,g)\) discard any index \(r\) for which \(u_{ijr}g\) cancels at the first step for any \(i\).
At most one of the \(k\) indices is discarded.
Use \(k-1\) of those remaining.
To add a prescribed integer \(b_r\) at this position set
\[
                 x_l(h^{-1}u_{ijr}g)=(-1)^r s_{ilh} b_r
                         \qquad(c_{ilh}\ne0).
\]
These assigned positions are distinct across targets and choices.
Indeed the initial \(H_*\)-syllable, possibly the identity, followed by the free letter determines \(h,i,j,r\) and the tail determines \(g\), with \(l\) the input coordinate.
Unassigned positions receive zero.

The contribution with the same \(i,h,j,r\) adds up to \(b_r\) as required.
Every other contribution from these positions is at
\[
                 (j',u_{i'j'r'}^{-1} h' h^{-1} u_{ijr} g)
                              \qquad(c_{i'l h'}\ne0).
\]
Unless \(h'=h\) and the letters match, this is reduced across both displayed free letters, so the target has length exactly two greater than that of \(g\).
For a given receiving label, its first two individual free letters determine the two triples of indices and the intervening \(H_*\)-element, and the rest determines \(g\).
Thus the number of these other contributions at one target is bounded independently of \(k\), since \(l,h,h'\) range over fixed finite sets.
If every assignment already made is bounded by \(B\), these contributions have total absolute value at most \(C_4 B\) for a fixed \(C_4\).

Proceed by increasing length of the target.
At each target partition the required residual into \(k-1\) integers \(b_r\) of absolute values at most
\[
                     1+(\|y\|_\infty+C_4 B)/(k-1)
\]
by distributing the quotient and remainder with the same sign.
Previous targets cannot be changed and targets at the same length need no mutual adjustment.
For \(S=\max|s_{ilh}|\), take \(B=4S(1+\|y\|_\infty/k)\).
For sufficiently large \(k\) the displayed bound times \(S\) is at most \(B\).
Induction gives (8a).

Now \(M=z_1^{-3}z_2^{-1}D_k+\sum_{j=0}^2 z_1^{-j}E_j\) with \(\sum\|E_j\|_{\ell^1}\le C_5 k^\alpha\) for a fixed \(C_5\).
For a target bounded in absolute value by \(Y\) on the whole group, prescribe the equations from \(z_1\)-level \(-m\) upward and start the unknown at zero on all levels through \(-m+2\).
At output level \(p\) only the input at level \(p+3\) is new.
Its operator is \(z_2^{-1}D_k\), and the permutation by \(z_2\) costs nothing in (8a).
If earlier levels are bounded by \(B'=2C_3(1+Y/k)\), the new required output is bounded by \(Y+C_5 k^\alpha B'\).
Using (8a) and \(C_3 C_5 k^{\alpha-1}\le1/2\) gives the same bound on the new level.
All lower bounds on \(k\) are independent of \(Y\).
Let \(m\to\infty\) along a subsequence converging at every coordinate, possible by countability and the finite integer alphabet at fixed \(Y,k\).
Each equation is eventually imposed and uses finitely many positions, so the limit solves every equation.
This proves the assertion about bounded integer columns.
It gives again injectivity of \(M^*\) on finite columns over every prime field by testing against reductions of these solutions with arbitrary finite targets.

### Corrections on balls and shells

Let \(\mathcal F\subset J\) be finite and \(S_M\) the support of \(M\), the union across its entries.
For a bounded integer pattern on \(\mathcal F\), solve with this pattern extended by zero and then restrict the solution to \(S_M^{-1}\mathcal F\).
Its image under \(M\) has exactly the required coefficients on \(\mathcal F\), is supported on \(S_M S_M^{-1}\mathcal F\), and has coefficient bound depending on the bound for the pattern but independent of \(\mathcal F\).
It is killed by \(\pi\) by (8).
Apply this to the difference between the requested and current coefficients in (3) on the ball, one column at a time.
The added radius is bounded by the maximum length \(C_2\) of a member of \(S_M S_M^{-1}\).
For (4) correct with \(dM\) after dividing the required differences by \(d\).
In particular, for a column supported in the ball of radius \(l_0\), subtracting its correction there realizes the same projection in the indicated shell.
Applying this last step to the initially rounded \(X_m\), with \(C_1\) bounding its radius divided by \(m+1\), proves the shell assertion.
The same reasoning permits one prescribed modulus throughout growing balls by choosing bounded representatives of the required residues.

### Retaining every proper subgroup test

We prove (1) for \(B\) by using \(AV^*\), with the same full kernel.
The following specialization rule will be useful.
For a matrix polynomial in independent central infinite cyclic generators over a group von Neumann algebra, full column rank at one complex specialization implies injectivity in the product group.
Indeed [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) gives full column rank except at countably many values on each one-variable line that has one such value.
Pass from the chosen specialization to circle variables one by one and apply Fubini.
Nullity is measurable by the limit of traces of \((I+k T^*T)^{-1}\) as \(k\rightarrow\infty\) for the specialized matrix \(T\).
Fourier transformation in the central variables gives the result.
Evaluations at zero here are polynomial evaluations of fixed lists of coefficients.

Fix \(H<J\) proper.
Split \(A V^*\) by its actual left \(H\)-cosets and stack the pieces.
Each piece is polynomial in the \(z_j\) with coefficients over \(D\).
We keep this partition fixed throughout the specializations.

If \(G\not\subseteq H\), set all \(z_j\) to zero.
The remaining terms come from \(b A(1-s)\) and lie in \(G\times\langle s\rangle\).
Set \(s=0\) in these polynomials.
The resulting stack is that of \(b A\) for the proper subgroup \(G\cap H\) of \(G\), possibly with zero rows.
It is injective by (1).
The specialization rule first for \(s\) in this subgroup product and then for the \(z_j\) proves injectivity of the original stack.

Suppose now that \(G\subseteq H\).
All terms of \(A\) belong to \(H\), and all terms of \(As\) belong to \(sH\) since \(s\) commutes with \(G\).
Both cosets are fixed under the left action of \(G\).
For a chosen \(j\) set \(z_j=1\) and every other central variable to zero.
After dividing by \(b\) only the terms of
\[
                   A(1-s)+ A(1-g_j)E                              \tag{9}
\]
remain, with the last two pieces still placed according to \(z_j H\), \(g_j z_j H\) and their left translates by labels of \(A\).
In particular, a piece assigned to a coset outside \(\{H,sH\}\) cannot contribute inside that set.

We use two observations for a column \(\xi\).
If \(n\ge2\), each of \(AE\xi=0\), \(Ag_jE\xi=0\), \(A(1-g_j)E\xi=0\) forces \(\xi_1=0\) by injectivity of \(Ae_1\) and infinite order of \(g_j\).
Together with \(A\xi=0\) this gives \(\xi=0\).
If \(n=1\), the equations \(A\xi=A g_j\xi=0\) give \(\xi=0\) because \(P\) and \(g_j^{-1}P g_j\) are in free vertex algebras and each has trace at most \(1/2\).
Indeed if their meet were nonzero, its scalar expectation would have full support and [C7 v13 (3)](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) would give its trace as \(2a-1\le0\).

If \(s\in H\), choose \(j\) for which at least one of \(z_j,g_j z_j\) lies outside \(H\).
Such a \(j\) exists since otherwise all generators of \(J\) belong to \(H\).
For a vector in the stack kernel sum all pieces outside \(H\).
In the matrix case their sum gives one of the three coordinate tests above, hence the total equation in (9) gives \(A(1-s)\xi=0\).
Since \(1-s\) is injective and commutes with \(A\), this finishes the matrix case.
In the scalar case, if both positions are outside, the inside equation gives \(A\xi=0\) and the outside sum then gives \(Ag_j\xi=0\).
If only the first is outside, the outside equation gives \(A\xi=0\) and (9) gives \(Ag_j\xi=0\).
If only the second is outside, the outside sum gives \(Ag_j\xi=0\) and the inside equation gives \((2-s)A\xi=0\), again sufficient.

If \(s\notin H\), some \(j\) satisfies
\[
                   \{z_jH,g_j z_jH\}\ne\{H,sH\}.                  \tag{10}
\]
Otherwise, if some \(z_i H=sH\), each \(g_j H\) would belong to the orbit of \(H\) under the central factor.
Indeed \(g_j H=z_j^{-1}(g_j z_j H)\).
It follows by multiplication that all \(gH\), \(g\in D\), belong to that orbit.
Sending \(g\) to the coset of the central representative in \(\mathbb Z^l/(\mathbb Z^l\cap H)\) is a homomorphism by centrality.
It must be trivial by perfectness, contradicting \(s\notin H\).
If instead every \(z_i H=H\), then every \(g_j\) takes \(H\) to \(sH\).
So does its inverse, by symmetry of the list.
The two cosets then give a nontrivial homomorphism of \(D\) to the group of order two, again impossible.
This proves (10).

With this \(j\) at least one of the two baseline cosets receives no term from \(A(1-g_j)E\).
Its equation gives \(A\xi=0\).
The total equation gives \(A(1-g_j)E\xi=0\), which suffices by the two observations.
In every case the stack is injective at the indicated specialization and therefore on \(J\).
This proves (1).

### The diagonal products

For every positive contraction \(Q\) over the group von Neumann algebra of \(J\) in size \(n\), with summed trace at least \(n-a\), the diagonal product \(K(\pi,Q)\) of [C1893](Yin_C_A1893_v1.md#statement) satisfies
\[
                              K(\pi,Q)\ \ge\ c_\pi I
\]
for some \(c_\pi>0\) independent of \(Q\).
This includes the complementary product treated at a smallest complex matrix of size at least two by [C1899](Yin_C_A1899_v1.md#weak-trace-class-at-a-smallest-matrix-of-size-at-least-two).
Here the group extension makes the argument work for all the indicated \(Q\), with no size restriction.

The Fourier support of \(\pi\) generates \(J\).
Otherwise a nonzero column at the identity of this projection would be a kernel vector supported on a proper subgroup.
For a nonzero projection \(f\) in the scalar group von Neumann algebra take the unit vector \(\xi=f\delta_e/\sqrt{\tau(f)}\), where \(\tau\) denotes the group trace.
Write \(\pi_g\) for the matrix Fourier coefficients and \(d(g)^2=1-|\langle g\xi,\xi\rangle|^2\).
By [C1893 (5)–(6)](Yin_C_A1893_v1.md#a-displacement-measured-by-one-projection), \(d\) is subadditive under multiplication and
\[
   2\tau(K(\pi,Q) f)/\tau(f)
                      \ \ge\ \sum_g\|\pi_g\|_{\rm HS}^2 d(g)^2 .
\]
The tree estimate for \(w,c\) also holds when either translation is multiplied by any phase, since the edge bound uses absolute values.
Minimizing over these phases gives \(2d(w)^2+2d(c)^2\ge 4-2\sqrt3\), since \(1-|z|\le1-|z|^2\) for \(|z|\le1\).
Express \(w,c\) as fixed words in the Fourier support, which is symmetric.
Subadditivity and Cauchy–Schwarz bound the last two squared displacements by a fixed multiple of the displayed weighted sum since every weight used is positive.
Taking \(f\) to be spectral projections at the bottom of \(K(\pi,Q)\) gives the assertion.
No lower bound independent of \(\pi\) is claimed.

### Scope for the original question

If [A0001](../tasks/Yin_T_A0001_v1.md#contract) fails, [C1986](Yin_C_A1986_v1.md#decision-reviewed-several-parameters) supplies a rational failure on a finite direct power.
Choose the two minima in [C2001](Yin_C_A2001_v1.md#the-least-rational-failure) over torsion-free groups and normalize rows there.
This gives a square matrix of size \(n\), with nullity in \((0,1)\) and (1).
For \(n\ge2\) the matrix restricted to the last \(n-1\) columns has full column rank, since its rank is integral and greater than \(n-2\).
The first column also has full column rank by the same deletion argument.
Replace the matrix by its Gram matrix, clear denominators and divide by the common gcd.
This preserves the kernel, both coordinate tests and the nullity.

At \(n=1\) start likewise with a positive integral scalar of rank \(r\in(0,1)\).
If \(r<1/2\), take the sum of \(h=\lceil 1/(2r)\rceil\) copies on the free product of \(h\) copies of the group.
Its rank is \(hr\in[1/2,1)\).
Indeed the kernel is the intersection of the individual kernels by positivity.
At each step the meet has trace at least \(1-jr>0\) after \(j\le h\) copies by the projection dimension inequality.
Apply C7 v13 (3) over the scalars to the first \(j-1\) factors and the last one to get equality.
A proper subgroup of this free product omits part of some factor.
An input supported on that subgroup and killed by the sum must be killed by the corresponding copy.
Splitting this copy by the subgroup is the same as splitting it by its intersection with the factor, giving injectivity of the stack by (1).
Divide by the common gcd again.
This step can change the scalar nullity, but keeps it strictly between zero and one and retains the least size.

The restriction \(a\le 1/2\) for the scalar construction matters.
Suppose a scalar has nullity greater than \(1/2\) on a group with an index-two subgroup.
Its two coset pieces are half the sum and half the difference of the original operator and its twist by the quotient sign.
This twist is conjugation by the diagonal sign on the two cosets, preserving the kernel dimension since the conjugating unitary fixes \(\delta_e\).
The stack therefore has rank at most twice the original rank, below one, contradicting (1).

The resulting \(A\) satisfies the stated hypotheses, so (2)–(5) and (1) hold for a failure at the least rational size.
In particular A0001 is equivalent to the following separation assertion for any fixed \(1\le\rho<2\).
Take any positive integral square matrix \(B\) on a finitely generated torsion-free group, of nullity less than one, satisfying (1) and bounded below on \(\ell^\rho\).
For each \(C<\infty\) the assertion asks for a constant \(c(B,C)>0\) such that every finite integral column \(x\) with all coefficients of modulus at most \(C\) satisfies
\[
               \pi_{\ker B}x\ne0 \quad\Longrightarrow\quad
               \|\pi_{\ker B}x\|_2\ge c(B,C).
\]
Indeed A0001 makes this assertion vacuous at nullity less than one.
Conversely (3) violates the assertion in case of failure, since \(\pi R\) has a nonzero column and the coefficient bound for the corresponding columns of \(X_m\) is independent of \(m\).

For comparison an unconditional torsion-free example with integral nullity uses \(G=\langle t\rangle\cong\mathbb Z\) and \(A=(1,t)^*(1,t)\).
Its kernel consists of \((-t x,x)\), hence has dimension one, satisfies both coordinate tests and satisfies (1) since \(H\) and \(tH\) are disjoint for any proper subgroup.
This gives an actual example of the asymmetry in (3)–(5) with no finite support kernel.

In the conditional fractional case take \(L>\|B\|^2\) integral and \(R_0=(I-B^*B/L)^d\) with \(d\) so large that the summed trace of \(R_0^2\) is less than one.
Such \(d\) exist since these traces decrease to \(a<1\).
The radial limit in [C2001 (11)](Yin_C_A2001_v1.md#the-same-jump-on-finite-input-matrices) for this \(R_0\) jumps from zero to \(a\) already for \(H=D\times\langle z_2,\ldots,z_l\rangle\) on imposing commutation of the added shift with the central letter \(z_1\).
The limiting normalized negative derivative after [C2001 (15)](Yin_C_A2001_v1.md#a-question-about-signed-cancellation) satisfies
\[
         0<a-\|E_H\pi\|_2^2=\|\pi-E_H\pi\|_2^2
              \le\|\pi-P\|_2^2<n\epsilon^2 ,
\]
since \(P\) lies over \(G\subset H\) and (1) excludes \(\pi=E_H\pi\).
The jump can thus stay fixed as this coefficient tends to zero through positive values.

The number of occupied positions in any sequence of bounded-coefficient integral columns with nonzero projected lengths tending to zero must tend to infinity for a fixed projection.
Otherwise take a subsequence with the same finite coefficient list and coordinate indices and with each quotient \(g_i g_j^{-1}\) of its labels either constant or escaping finite sets.
The constant quotients partition the list into classes.
Each class is a fixed column up to right translation, and cross inner products after projection tend to zero by square summability of the Fourier coefficients.
The limiting squared length is the sum of the fixed squared lengths.
If this vanishes, each class has zero projection already, a contradiction.

Thus separation for bounded numbers of positions is compatible with (3), which is exact on unrestricted supports.
A proof using the second minimum in C2001 would have to use more than the absence of subgroup-supported vectors.
For instance it could test whether the shortest rational row relations themselves rule out the divisibility in (8) on the original group.
Even such an exclusion would still require an independent argument forcing divisibility for a witness with those same shortest rows.
The construction here establishes neither such implication nor a nonintegral rank.

## Current assessment

[Selected decision](#decision-reviewed-integral-shells)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T22:03 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Under the specified hypotheses, (1)–(5), bounded integer preimages and shell representatives, prescriptions, diagonal comparison, the equivalence at a least rational failure, examples and the radial limit. |
| argument | [Argument](#argument) | The entire proof including the modular construction (6), the extra scalar, the two norms in (7), finite-field injectivity, (8)–(8a), the integral recursion and shell corrections, (9)–(10), the diagonal and final comparisons. |
| dependency | [MD26](../audits/reviews/Yin_R_A0376_v1.md#input-over-each-prime-field) | Mghirbi and Douglas, arXiv v1 Main Theorem, existence of scalar one-sided inverses over each prime field for finitely presented torsion-free groups. |
| dependency | [C463](Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | Stable letters, central homomorphism, and killing the nonidentity terms over the given finite list. |
| dependency | [C1601](Yin_C_A1601_v1.md#decision-reviewed-optimal-displacement) | The Higman group, torsion-freeness, perfectness, the free pair and the vertex decompositions. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam and HNN normal forms, embeddings and preservation of torsion-freeness. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Polynomial rank bounds and generic injectivity after central specialization. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Formula (3) for meets in the scalar free product with a nonzero common kernel. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Diagonal product, displacement inequality (5)–(6) and subadditivity. |
| dependency | [C1986](Yin_C_A1986_v1.md#decision-reviewed-several-parameters) | Existence of a rational failure if complex strong Atiyah fails on a torsion-free group. |
| dependency | [C2001](Yin_C_A2001_v1.md#decision-reviewed-commuting-shift) | Least rational failure with the subgroup condition, and the radial limits and signed derivative applied under the indicated hypotheses. |
| support | [C1895](Yin_C_A1895_v1.md#the-full-kernel) | Full kernel product for comparison. |
| support | [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Single formal inverse test. |
| support | [C1997](Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) | Cyclic extension of the trace. |
| support | [C434](Yin_C_A0434_v1.md#a-central-coordinate-and-an-absolutely-summable-inverse) | Earlier central-coordinate construction. |
| support | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) | Earlier compression by one-sided inverses. |
| support | [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Tree estimates for distinct sequence norms. |
| support | [C1899](Yin_C_A1899_v1.md#weak-trace-class-at-a-smallest-matrix-of-size-at-least-two) | Comparison with the complementary product at a smallest complex matrix. |

### Decision reviewed-integral-shells

| Field | Value |
| --- | --- |
| date | 2026-12-26T22:08 |
| status | proved |
| reason | I accept the proof. The unchanged matrix size, bounded integer correction on the whole group, powers of b and uniform shell thickness hold together. The modular existence theorem is used at the statement scope verified in R376 and R1979. The conditional witness can lose the second minimum and the scalar preliminary step can change the fractional nullity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Under the specified hypotheses, (1)–(5), bounded integer preimages and shell representatives, prescriptions, diagonal comparison, the equivalence at a least rational failure, examples and the radial limit. |
| argument | [Argument](#argument) | The entire proof including the modular construction (6), the extra scalar, the two norms in (7), finite-field injectivity, (8)–(8a), the integral recursion and shell corrections, (9)–(10), the diagonal and final comparisons. |
| dependency | [MD26](../audits/reviews/Yin_R_A0376_v1.md#input-over-each-prime-field) | Mghirbi and Douglas, arXiv v1 Main Theorem, existence of scalar one-sided inverses over each prime field for finitely presented torsion-free groups. |
| dependency | [C463](Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | Stable letters, central homomorphism, and killing the nonidentity terms over the given finite list. |
| dependency | [C1601](Yin_C_A1601_v1.md#decision-reviewed-optimal-displacement) | The Higman group, torsion-freeness, perfectness, the free pair and the vertex decompositions. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam and HNN normal forms, embeddings and preservation of torsion-freeness. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Polynomial rank bounds and generic injectivity after central specialization. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Formula (3) for meets in the scalar free product with a nonzero common kernel. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Diagonal product, displacement inequality (5)–(6) and subadditivity. |
| dependency | [C1986](Yin_C_A1986_v1.md#decision-reviewed-several-parameters) | Existence of a rational failure if complex strong Atiyah fails on a torsion-free group. |
| dependency | [C2001](Yin_C_A2001_v1.md#decision-reviewed-commuting-shift) | Least rational failure with the subgroup condition, and the radial limits and signed derivative applied under the indicated hypotheses. |
| support | [C1895](Yin_C_A1895_v1.md#the-full-kernel) | Full kernel product for comparison. |
| support | [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Single formal inverse test. |
| support | [C1997](Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) | Cyclic extension of the trace. |
| support | [C434](Yin_C_A0434_v1.md#a-central-coordinate-and-an-absolutely-summable-inverse) | Earlier central-coordinate construction. |
| support | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) | Earlier compression by one-sided inverses. |
| support | [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Tree estimates for distinct sequence norms. |
| support | [C1899](Yin_C_A1899_v1.md#weak-trace-class-at-a-smallest-matrix-of-size-at-least-two) | Comparison with the complementary product at a smallest complex matrix. |
| review | [R1979](../audits/reviews/Yin_R_A1979_v1.md#finding) | Isolated verification of the full statement and proof, including the prime-field inputs, (6)–(8a), the shell construction, all subgroup and diagonal tests and the application to a least rational failure. |
