---
author: Yin
---

# Simplicity and ranks on direct powers and iterated wreath products of free products

A difficulty with the [free letter test of C1341](Yin_C_A1341_v1.md#rings-with-free-letters) is that a finite list can already generate the entire group.
In a direct product the letters available at distinct sites also commute.
We give a test inside the original group that works with finitely generated examples, arbitrary initial groups and all finite direct powers.
In particular, every nonzero projection in the division closure generates the unit ideal there, without assuming that this closure is regular.

A delegated researcher and I developed this result for Yin on 26 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S13](../strategies/Yin_S_A0013.md#route).
The starting question was whether a nonfull symbol could prevent the recovery of the [two-run projections](Yin_C_A0379_v3.md#statement) after several extensions.

## Statement

For a discrete group \(G\) write \(M_G=\mathcal N(G)\) with left convolution and group trace \(\tau\), and \(U_G=L^0(M_G)\) with affiliated operations.
Let \(D_G,R_G\) be the actual division closure and the actual \(*\)-regular closure of \(\mathbb CG\) in \(U_G\).
The former uses inverses of actual affiliated units, and the latter also allows the relative inverse \(x^\dagger\) between the supports, extended by zero.
Put \(R_b=R_G\cap M_G\).
Write \(\mathrm t\) for the sum of the traces on a matrix diagonal, \(\operatorname{rk}\) for the trace of the range projection and \(\nu\) for the trace of the kernel projection.
All ring assertions refer to algebraic rings before taking any metric closure.

Take any nontrivial discrete group \(J\) and an infinite countable amenable group \(\Lambda\), for example \(\mathbb Z\).
Start with \(K_0=J*\Lambda\) and repeatedly form
\[
           K_{i+1}=K_i\wr\Gamma_i
               =K_i^{(\Gamma_i)}\rtimes\Gamma_i,
\]
where each \(\Gamma_i\) is a countable amenable group acting on the restricted direct sum by left translation.
For every \(G=K_i^m\) with \(i\ge0,\ m\ge1\) the following conclusions hold.
The constructions preserve torsion-freeness and finite generation when the inputs have the respective property.

1. For a bounded rectangular matrix \(X\) over \(R_G\) with \(b\) rows and \(0<\alpha<\operatorname{rk} X\), put \(r=\lfloor j\alpha\rfloor\).
   For every sufficiently large \(j\) there is a \(jb\)-by-\(r\) matrix \(V\) of group elements such that
   \[
                   V^*(XX^*)^{\oplus j}V\ge c_j I_r,\qquad c_j>0.           \tag{1}
   \]
   In particular, for a nonzero scalar \(x\in R_b\) a finite sum of group conjugates of \(xx^*\) is boundedly invertible.
2. Both \(D_G\) and \(R_G\) are simple.
   More generally, simplicity holds for every division-closed \(*\)-subring of \(U_G\) between \(\mathbb CG\) and \(R_G\), and for every intermediate ring \(R_b\subseteq L\subseteq R_G\), with no adjoint requirement on \(L\).
3. On any unital \(*\)-subring between \(\mathbb CG\) and \(R_b\), each normalized Sylvester matrix rank giving full rank to the square matrices with bounded inverses in \(M_G\) dominates the tracial rank.
   Every normalized Sylvester matrix rank on \(D_G\) dominates the tracial rank and agrees with it on projections over \(D_G\).
   On each \(R_b\subseteq L\subseteq R_G\) the tracial rank is the unique normalized Sylvester matrix rank.

We use the [Sylvester axioms of C1341](Yin_C_A1341_v1.md#rings-with-free-letters), including additivity on block diagonals and the upper bound by either factor of a product.
We do not assume any continuity or compatibility with adjoints for a competing rank.
These conclusions require no condition on rank denominators and give neither integrality of the trace nor equality \(D_G=R_G\).

One part applies to more general extensions.
If \(G=B\rtimes Q\) with \(Q\) countable amenable, \(R_B\) simple and each nonidentity element of \(Q\) acting by an automorphism outer on \(R_B\), then every ring between \(R_B\rtimes Q\) and \(R_G\) is simple.
Here outer means that the automorphism is not conjugation by any unit of \(R_B\).
In particular, simplicity of all \(R_{K^m}\) for an infinite group \(K\) passes to all \(R_{(K\wr\Gamma)^m}\) for countable amenable \(\Gamma\).

## Argument

### Finite systems over an amenable quotient

First take any \(G=B\rtimes Q\) with \(Q\) countable amenable.
Write \(u_q\) for a quotient letter in the splitting and \(\sigma_q\) for conjugation by \(u_q\) on the base.
Subgroup inclusions preserve supports and relative inverses by decomposing over right cosets, and conjugation preserves the regular operations.
We identify
\[
      A=R_B\rtimes Q=\bigoplus_{q\in Q}R_B u_q\subseteq R_G,\qquad
      A_b=\bigoplus_{q\in Q}(R_B\cap M_B)u_q\subseteq R_b .
\]
Indeed, if a finite sum \(\sum b_q u_q\) vanishes, multiply on the left by the affiliated unit
\(d=(1+\sum b_q b_q^*)^{-1/2}\in M_B\).
Each \(d b_q\) is bounded since \(d b_q b_q^*d\le1\).
On applying the sum to \(\delta_1\) the terms have pairwise orthogonal supports in \(\ell^2(Bu_q)\).
Separation of the trace vector and cancellation of \(d\) give \(b_q=0\).
The auxiliary \(d\) is used only in the ambient algebra.

For every matrix \(X\) over \(R_G\), and every \(\epsilon>0\), there are rectangular matrices \(Y,Z\) over \(A_b\) with
\[
               XY=Z,\qquad
               \operatorname{rk} Z>\operatorname{rk} X-\epsilon .          \tag{2}
\]
In particular every nonzero scalar \(x\in R_G\) has \(xv=w\ne0\) for some \(v,w\in A_b\).

Use the [finite systems of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) on affiliated right modules.
There is a finite matrix \(T\) over \(\mathbb CG\) whose kernel, projected to the input and output coordinates, is precisely the graph \((v,Xv)\).
Sums use a common input and products compose the graphs.
For a relative inverse of \(a\), impose \(y=a^*z\) and \(a^*(ay-v)=0\), using the graphs of \(a,a^*\) and an auxiliary \(z\).
The first equation puts \(y\) on the initial support of \(a\), and the second fixes \(ay\) as the final support applied to \(v\).
These characterize \(y=a^\dagger v\), since the initial support module is \(a^*U_G\) for a scalar \(a\).
Adjoints are included by \((a^\dagger)^*=(a^*)^\dagger\).
Use the scalar constructions for all entries and equations for the row sums.

Append the equations setting the output coordinates to zero to obtain \(T_0\).
The output map on \(\ker T\) has kernel \(\ker T_0\) and image the module of the left support of \(X\).
Indeed the coordinate map times the kernel projection of \(T\) has initial projection \(\pi_{\ker T}-\pi_{\ker T_0}\) and final projection the left support of \(X\).
Here affiliated images equal support modules by relative inversion, and [matrix regularity](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) gives the actual relative inverses over the regular closure.
We have
\[
                        \nu_G(T)-\nu_G(T_0)=\operatorname{rk}_G X .
\]

Take a finite \(S\subseteq Q\) containing the identity and the images of every label of \(T\).
For a nonempty finite \(F\subseteq Q\), restrict inputs to the cosets \(u_f B\), \(f\in F\), and take all outputs over \(SF\).
Denote the resulting matrices by \(T_F,(T_0)_F\).
A group label \(g\) with image \(s\) gives the block \(u_{sf}^{-1}g u_f\in B\) from \(f\) to \(sf\).
The [coset estimates of C134](Yin_C_A0134_v1.md#finite-coset-matrices) give
\[
 \nu_B(T_F)\ge |F|\nu_G(T)-|SF\setminus F|\operatorname{rk}_G T,\qquad
 \nu_B((T_0)_F)\le |F|\nu_G(T_0).
\]
For clarity, the compression of a right-\(G\)-invariant projection to any finite coset set \(E\) has summed \(B\)-trace \(|E|\) times its \(G\)-trace, by right translation of the trace vector.
The closed range of \(T_F\), inserted into the full space, is contained in the global closed range and supported over \(SF\).
Its projection is dominated on those cosets by the compression of the global range projection, giving the first inequality after subtraction from the input dimension.
For the second, extend the restricted kernel vectors by zero and apply the compression bound to the global kernel over \(F\).
This works without any finite generation assumption on \(G\).

Take every column \((c_{\ell,f})\) of the kernel projection of \(T_F\), with \(\ell\) indexing the coordinates of the original system.
Its entries lie in \(R_B\cap M_B\).
Form \(z_\ell=\sum_{f\in F}u_f c_{\ell,f}\in A_b\).
The block formula gives \(Tz=0\), and taking the distinguished inputs and outputs of all these columns gives \(Y,Z\) with \(XY=Z\).
On \(\ell^2(B)\) in each source coordinate of \(Z\), the map \(Z\) is exactly the output part of the window kernel projection, inserted over \(F\).
Its closed image there has \(B\)-dimension \(\nu_B(T_F)-\nu_B((T_0)_F)\) by the same coordinate map argument.
It is contained in the global closed range of \(Z\).
Compression over \(F\) now gives
\[
         |F|\operatorname{rk}_G Z
           \ge \nu_B(T_F)-\nu_B((T_0)_F)
           \ge |F|\operatorname{rk}_G X-|SF\setminus F|\operatorname{rk}_G T.
\]
The left Følner property proves (2).

If \(X\) is bounded of positive rank, for every \(\alpha<\operatorname{rk} X\) there is a matrix \(W\) over \(A_b\) with
\[
                   0\le W\le I_b,\qquad
           \mathrm t(W)>\alpha,\qquad W\le C XX^*                          \tag{3}
\]
for a finite \(C>0\).
Choose \(Z\) of rank greater than \(\alpha\) and positive rank in (2).
Put \(T'=ZZ^*/\|Z\|^2\).
Then \(W=I_b-(I_b-T')^l\) is a positive contraction of trace tending to \(\operatorname{rk}Z\) by spectral calculus.
The bounds \(W\le lT'\) and \(ZZ^*\le\|Y\|^2XX^*\) give (3) for sufficiently large \(l\).

### The groups and the choice of free factors

We prove (1) when
\[
           B=\bigoplus_{s\in I}H_s,\qquad
           H_s=*_{\lambda\in\Lambda}J_{s,\lambda},\qquad
           J_{s,\lambda}\simeq J,
\]
where the nonempty set \(I\) indexes the sites.
The group \(Q\) acts by permutations \(s\mapsto q s\) and sends each factor at \((s,\lambda)\) to the factor at \((q s,\theta_{q,s}\lambda)\) by the given identification, with \(\theta_{q,s}\in\Lambda\).
Assume this action on all pairs is faithful.
The set \(\Lambda\) is infinite and \(Q\) is countable amenable.

These assumptions hold for the groups of the statement.
Indeed \(J*\Lambda=H\rtimes\Lambda\), with \(H=*_{\lambda\in\Lambda}J_\lambda\) sent to the conjugates \(\lambda J\lambda^{-1}\) and the quotient acting by left translation.
The inverse sends \(J\) to \(J_1\) and \(\Lambda\) to the acting copy, and both composites fix the generating subgroups.
Taking a finite direct power takes the disjoint union of the site sets, with independent actions in the copies.
For a wreath product with \(\Gamma\), the new site set is \(\Gamma\times I\) and the new quotient is \(Q^{(\Gamma)}\rtimes\Gamma\).
This follows by splitting each copy of \(B\rtimes Q\) in the restricted direct sum.
An element acting trivially on the pairs must have trivial shift, and then each old action must be trivial, so faithfulness persists.

For completeness, finite products are amenable by product Følner sets, and a restricted direct sum is amenable because each finite test is contained in a finite subproduct.
For a semidirect product with amenable base and quotient, first choose a finite left Følner set \(F\) in the quotient for the test images.
Use the union of \(u_f E\) for \(f\in F\), where \(E\) is a left Følner set in the base for all \(u_{sf}^{-1}g u_f\) with test letters \(g\) of image \(s\).
The fraction of exits is bounded by the sum of the two relative errors, proving the assertion.
Free product normal forms give torsion-freeness at the start for torsion-free inputs.
In a semidirect product any torsion element has torsion image in the quotient, so it is trivial for torsion-free base and quotient.
For finite generation in a wreath product take generators at the identity site and generators of the acting group.

Fix \(W\) in (3).
All its entries are finite sums of \(y_q u_q\), and every coefficient \(y_q\) belongs to the von Neumann algebra of a common finite collection of factors \(J_{s,\lambda}\).
Indeed each regular expression for a coefficient uses finitely many group elements and the subgroup inclusion preserves every operation.
Call those factors old.
Choose a finite nonempty set \(F_0\subseteq I\) containing their sites.
For every nonidentity \(q\) occurring, include in \(F_0\) a site \(s\) and its image \(q s\) such that \(q s\ne s\) or \(\theta_{q,s}\ne1\).
Faithfulness supplies the choice.
Write \(h=|F_0|\).

For any requested number of indices \(a\), choose at each \(s\in F_0\) a distinct new factor indexed by \(\lambda_{s,a}\) for each index.
Choose a nonidentity \(g_{s,a}\) in it.
For every indicated pair \(s,q s\) for \(q\ne1\), require in addition that each
\[
                            \theta_{q,s}\lambda_{s,a}
\]
index at \(q s\) be outside the old collection and different from **all** the new indices at \(q s\).
To make the choices successively, exclude the old indices, the used indices at the same site, the forbidden images of earlier indices and the forbidden inverse images of earlier indices.
There are only finitely many exclusions.
A comparison of one new index with itself occurs only for a fixed site with \(\theta_{q,s}\ne1\), and left translation then has no fixed point.

### Compression with many sites at once

Use basis vectors indexed by \(b' u_t\in G\), with \(b'\in B,\ t\in Q\).
For a site \(s\in F_0\) let \(P_{s,a}\) project onto the basis vectors whose reduced word in \(b'_s\) begins in the factor indexed by \(\lambda_{s,a}\).
For each site these projections for distinct indices are pairwise orthogonal.
Projections from different sites commute.
Set \(P_a=\prod_{s\in F_0}P_{s,a}\).
For any entry \(z\) of \(W\), as operators on this Hilbert space,
\[
                 P_a z P_d=\mathbf1_{a=d}\tau(z)P_a .                    \tag{4}
\]
Indeed, for \(q\ne1\), the action of \(u_q\) puts the first letter from the selected site \(s\) into the specified new image factor at \(q s\).
This factor is disjoint from the old collection and all the target factors there.
Left multiplication by an old word cannot remove this letter.
The resulting first letter at \(q s\) is either in an old factor or in that image factor.
For \(q=1\), every nonidentity old word has a nonempty coordinate at a site of \(F_0\), so the first letter there is old after multiplication.
The identity word contributes exactly the term in (4).
For a bounded coefficient \(y_q\), apply this word argument to the Fourier expansion on each input basis vector, which converges in Hilbert norm by right translation of the trace vector.
Boundedness gives (4) on the whole space.

Write \(W_j=W^{\oplus j}\).
For \(1\le l\le jb,\ 1\le i\le r\), take a separate index \(a=(l,i)\) and put
\[
                   V_{li}=w_a=\prod_{s\in F_0}g_{s,a}.
\]
In each entry decompose \(w_a\) as the sum over subsets \(T\subseteq F_0\) of
\[
               w_a \prod_{s\in T}P_{s,a}\prod_{s\notin T}(I-P_{s,a}).
\]
Call the resulting matrix for \(T=\varnothing\) the matrix \(C_0\).
Its entries have final spaces contained in \(P_a\), since a new initial letter is inserted at every site.
By (4), \(C_0^* W_j C_0\) is diagonal and its \(i\)-th diagonal entry equals
\[
         \sum_{l=1}^{jb}\tau((W_j)_{ll})\prod_{s\in F_0}(I-P_{s,(l,i)})
                          \ \ge\ (j\,\mathrm t(W)-h)I .
\]
Indeed each weight is in \([0,1]\), and the sum of the projections lost at one site is at most \(I\) by orthogonality.

For \(T=F_0\) the matrix norm is at most \(\sqrt r\).
For each row, Cauchy–Schwarz bounds the squared output norm by \(r\) times the sum of the squared norms of the individual outputs.
On summing over the rows each input column is counted at most once in this latter sum, by orthogonality of its initial projections.
For every other nonempty \(T\) the norm is at most one.
A site in \(T\) gives the same orthogonality on the input side, and a site outside \(T\) gives orthogonality of the output terms in every row, removing the factor \(r\).
This is the step needed for commuting sites in place of the single [free family of C1341](Yin_C_A1341_v1.md#testing-a-strict-bound-by-a-positive-matrix).

Since \(W_j\) is a positive contraction, we get for \(j\,\mathrm t(W)>h\)
\[
      \|W_j^{1/2} V\xi\|
         \ge \left(\sqrt{j\,\mathrm t(W)-h}-\sqrt r-(2^h-2)\right)\|\xi\|.
\]
The finite set of sites was fixed before amplification.
As \(r\le j\alpha\) and \(\mathrm t(W)>\alpha\), the difference is positive for all sufficiently large \(j\).
Now (3) proves (1).

### Consequences in the two closures

For nonzero scalar \(x\in R_b\) take just one column of \(V\) in (1).
The resulting sum of conjugates of \(xx^*\) has a bounded inverse.
In a division-closed \(*\)-subring as in the statement, any ideal containing a nonzero \(x\) contains the nonzero bounded \(y=(1+xx^*)^{-1}x\) by scalar spectral calculus and polar decomposition.
The sum for \(y\) lies in the ideal, and its inverse belongs to the subring.
For \(R_b\subseteq L\subseteq R_G\) the same reasoning works since the multiplier, \(y,y^*\) and the bounded inverse of the sum all belong to \(R_b\).
This proves simplicity.

For any rank \(\rho\) as in part 3, (1) gives
\[
                         \lfloor j\alpha\rfloor\le j\rho(X)
\]
by factoring through \(X^{\oplus j}\).
Let \(j\) tend to infinity and then let \(\alpha\) tend to \(\operatorname{rk}X\) from below.
Rank zero needs no argument.

Matrices over a division-closed \(*\)-subring have their actual inverses there when invertible over \(U_G\).
Indeed pass from a square unit \(A'\) to the positive unit \((A')^*A'\), whose first diagonal entry has zero kernel since its quadratic compression is the Gram matrix of an injective column.
Equivalently a projection killed by that diagonal entry is killed by the whole column by the proper involution.
The diagonal pivot is an affiliated unit by finiteness.
Schur elimination now reduces the size by one, and multiplying the Gram inverse by \((A')^*\) gives the desired inverse.
For \(R_b\) bounded inverses belong to \(R_b\) by regularity.
Hence the lower bound holds on the bounded part of \(D_G\) and on \(R_b\) for any rank on \(D_G\) and \(L\), respectively.
For an unbounded matrix \(X\) multiply on the left by \((I+XX^*)^{-1}\), which gives a bounded matrix of the same analytic rank by polar decomposition.
Both the multiplier and the resulting matrix lie in the relevant bounded part.
The product inequality gives the lower bound on \(X\).

For a projection \(P\) of size \(n\), the ranks of \(P\) and \(I-P\) add to \(n\) since the involution with diagonal blocks \(P\) and off-diagonal blocks \(I-P\) conjugates \(\operatorname{diag}(I,0)\) to \(\operatorname{diag}(P,I-P)\).
Both lower bounds are therefore equalities.
For \(X\) over \(L\), its initial projection \(P\) belongs to the matrix ring over \(R_b\).
Since \(X=XP\), the upper bound \(\rho(X)\le\rho(P)=\operatorname{rk}X\) follows as in [C1341](Yin_C_A1341_v1.md#intermediate-rings).
We make no analogous assumption that the initial projection belongs to the matrix ring over \(D_G\).

### Simplicity under a general outer action

Return to an arbitrary split extension \(G=B\rtimes Q\) under the outer action hypotheses of the statement.
By (2), any nonzero ideal \(I\) of any ring \(A\subseteq L\subseteq R_G\) meets \(A\) nontrivially.
We adapt the [minimal support argument in C834](Yin_C_A0834_v1.md#extremality-after-the-finite-extension) to this intersection.
For the simplicity of \(A\) itself compare [Crow, Theorem 2.3](../literature/pdf/Cro05--arxiv-v1.pdf#page=4), with the [hypothesis comparison in R1860](../audits/reviews/Yin_R_A1860_v1.md#sources-and-coverage).

Choose \(a\in I\cap A\) with the least positive number of nonzero group coefficients in the \(Q\)-expansion.
Right multiplication by a group unit makes the identity coefficient \(a_1\) nonzero.
By simplicity of \(R_B\) choose a finite sum \(\sum_j r_j a_1 s_j=1\) over \(R_B\).
Replace \(a\) by \(\sum_j r_j a s_j\), which has identity coefficient one and no new support, so it remains minimal.
For \(b\in R_B\) the commutator \(ab-ba\in I\cap A\) has support contained in that of \(a\) with the identity removed.
It vanishes by minimality.
Each nonzero coefficient \(c\) at \(q\) therefore satisfies
\[
                        c\sigma_q(b)=b c\qquad (b\in R_B).
\]
Since \(\sigma_q\) is onto, \(cR_B=R_B c\) is a nonzero two-sided ideal, hence is the whole ring.
Thus \(c\) has a left and a right inverse and \(\sigma_q(b)=c^{-1}b c\).
Outerness forces \(q=1\).
We obtain \(a=1\), and hence \(I=L\).

To test outerness below, suppose a group automorphism on \(B\) acts by conjugation by a unit \(x\in R_B\).
It then acts on the group elements by the unitary polar part \(u\) of \(x\) in \(M_B\).
Indeed \(x b=\sigma(b)x\) for group unitaries \(b\) implies \(b^*x^*x b=x^*x\), so \(|x|\) commutes with each \(b\).
The unit \(x\) has both supports one and cancellation of \(|x|\) yields \(u b=\sigma(b)u\).
If \(x\) is affiliated to a subgroup algebra, its polar part lies in that same subgroup von Neumann algebra.

For the last application let \(K\) be infinite with \(R_{K^n}\) simple for every \(n\ge1\) and put \(W=K\wr\Gamma\), with \(\Gamma\) countable amenable.
For \(m\ge1\) we have
\[
          W^m=B\rtimes\Gamma^m,\qquad
          B=\bigoplus_{(r,f)\in\{1,\ldots,m\}\times\Gamma} K_{r,f}.
\]
Every regular expression over \(\mathbb CB\) uses only finitely many sites, and the inclusion of that finite direct power preserves all regular operations.
Thus each nonzero ideal of \(R_B\) meets one of the finite direct power subrings nontrivially.
It contains the common identity by simplicity there.
Every nonidentity \(\gamma\in\Gamma^m\) moves some site \(s\) to a different site \(t\).
If the action were inner on \(R_B\), a unitary \(u\in M_B\) as above would satisfy
\[
                         u k_s=k_t u\qquad(k\in K).
\]
Thus the Fourier vector \(u\delta_1\) would be invariant under all permutations \(b\mapsto k_t b k_s^{-1}\) of \(B\).
These form an action of \(K\) with trivial stabilizers, since the \(t\)-coordinate changes by left multiplication by \(k\).
Every orbit is infinite, so an invariant square-summable vector vanishes, contradicting unitarity.
This works also for finite \(\Gamma\).
This proves simplicity of \(R_{W^m}\) by the result just shown.

## Current assessment

[Selected decision](#decision-reviewed-compressions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:17 |
| status | open |
| reason | Independent review of the finite approximation, norm bounds and ring conclusions is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compression to any strictly smaller trace per copy, simplicity for both closures, the rank assertions, the amenable extensions and the iterated groups. |
| argument | [Argument](#argument) | Finite systems, approximation from below, simultaneous choices of free factors, norm estimates, ring inferences and the two extension arguments. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Realization of regular expressions by coordinate projections of finite systems. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset compression estimates, derived here for each individual finite system without finite generation. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Actual rectangular relative inverses and support projections over the regular closure. |
| dependency | [C1341](Yin_C_A1341_v1.md#decision-reviewed-bounded-rank) | The free letter estimate as a starting point and the passage to intermediate rings. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The minimal support and orthogonal range arguments, supplied for the present hypotheses below. |

### Decision reviewed-compressions

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:21 |
| status | proved |
| reason | I accept the proof after checking the coset image estimate, the simultaneous choices of factors, all cancellation patterns and the two uses of invertibility, with R1860. The comparison on division-closure ranks is one-sided except on projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compression to any strictly smaller trace per copy, simplicity for both closures, the rank assertions, the amenable extensions and the iterated groups. |
| argument | [Argument](#argument) | Finite systems, approximation from below, simultaneous choices of free factors, norm estimates, ring inferences and the two extension arguments. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Realization of regular expressions by coordinate projections of finite systems. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset compression estimates, derived here for each individual finite system without finite generation. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Actual rectangular relative inverses and support projections over the regular closure. |
| dependency | [C1341](Yin_C_A1341_v1.md#decision-reviewed-bounded-rank) | The free letter estimate as a starting point and the passage to intermediate rings. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The minimal support and orthogonal range arguments, supplied for the present hypotheses below. |
| review | [R1860](../audits/reviews/Yin_R_A1860_v1.md#finding) | Independent verification of the full statement and argument, all direct inputs and the scope of the classical skew group ring result. |
