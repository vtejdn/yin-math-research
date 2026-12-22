---
author: Yin
---
# Eigenvalue growth for cyclic products of rational matrices with overlapping inputs

A fixed matrix rule reads consecutive letters of a sequence of independent Haar variables.
Repeating a word of length \(n\) gives a product around a circle.
Although the last factors now read the beginning of the word, the exponential growth rates of all the eigenvalue moduli agree with those of the singular values on the line.

A delegated researcher for Yin developed this argument on 22 December 2026 UTC for the [determinant question](../tasks/Yin_T_A0006_v2.md#contract) on torsion-free lamplighter groups.
The difficulty is to close a long product without losing its fastest expansion.
We reserve a fixed number of letters for this purpose.
The linear spans of the possible products with prescribed endpoints determine which traces can detect that expansion.

For independent matrix increments [Aoun and Sert, Theorems 1.1 and 1.2 and Remark 1.3](https://doi.org/10.1353/ajm.2021.0025) give the almost sure and mean conclusions under second and first logarithmic moments respectively.
This includes the case of one letter per factor here.
The statements and moment hypothesis on printed pp. 995–997 of the published article were checked in a search on spectral radii of random products.
The comparison uses no part of their proof.
Here the matrix increments can overlap, and we ask about the product formed by periodic repetition of the underlying letters.

## Statement

Let \(a,d\ge1\) and \(r\ge0\) be integers.
Let \(A\) be a \(d\)-by-\(d\) matrix of complex rational functions in the coordinates of \(r+1\) letters from \(\mathbb T^a\), with determinant nonzero as a rational function.
For independent Haar letters \((t_i)_{i\in\mathbb Z}\) write
\[
 A_j:=A(t_j,\ldots,t_{j+r}),\qquad P_n:=A_{n-1}\cdots A_0 .
\]
For \(n>r\) let \(P_n^\circ\) use the same rule with the indices of the letters taken modulo \(n\).
All individual factors are defined and invertible almost surely.
Write \(\rho\) for the spectral radius, and take operator norms on the complex exterior powers with their induced Hermitian structures.

For every \(0\le k\le d\), the three quantities
\[
 \frac1n\log\|\textstyle\bigwedge^k P_n\|,\qquad
 \frac1n\log\|\textstyle\bigwedge^k P_n^\circ\|,\qquad
 \frac1n\log\rho(\textstyle\bigwedge^k P_n^\circ)
 \tag{1}
\]
converge in every \(L^p\), \(1\le p<\infty\), and almost surely to the finite number
\[
       \lambda_k:=\inf_{j\ge1}\frac1j\mathbb E\log\|\textstyle\bigwedge^k P_j\|.
 \tag{2}
\]
In fact for each \(\delta>0\) the probability of any deviation greater than \(\delta\) from these limits is at most \(C_\delta e^{-c_\delta n}\) for constants \(C_\delta,c_\delta>0\) depending also on the rule.
The conclusion holds with any coupling across \(n\).
In particular, for the \(k\)-th eigenvalue modulus of \(P_n^\circ\) in decreasing order with multiplicities, the limiting normalized logarithm is \(\lambda_k-\lambda_{k-1}\).

## Argument

### Concentration of the logarithms

We use the [one-variable estimates of C542, (4) and (5)](Yin_C_A0542_v1.md#one-variable-in-a-determinant).
If \(F\) is a nonzero vector of Laurent polynomials in \(q\) Haar circle coordinates, the estimate (4) there also gives
\[
 \Pr\bigl(\big|\log\|F\|_2-\log H\big|>s\bigr)\le 6K e^{-s/K},\qquad s\ge0,
 \tag{3}
\]
where \(H\) is the largest Euclidean norm of a vector coefficient and \(K\) bounds the total number of exponent vectors.
Indeed choose an integer vector \(v\) whose dot products with these exponents are distinct.
Such a vector exists by avoiding finitely many proper hyperplanes, for instance along \((1,b,\ldots,b^{q-1})\) for large integer \(b\).
Multiply the Haar point coordinatewise by \(z^v\) for an independent Haar scalar \(z\).
Conditional on the original point the coefficients in \(z\) have unchanged norms, and the resulting point still has Haar law after averaging.
This proves (3), including almost sure nonvanishing.
In particular logarithms of norms of fixed nonzero rational vectors have moments of every finite order by clearing one denominator.

We need a uniform estimate when the total number of terms grows.
Suppose now that at most \(K\) exponents occur in each coordinate separately, over all entries of \(F\).
Put \(Y:=\log\|F\|_2\).
Then
\[
 \mathbb E\exp(t(Y-\mathbb EY))\le \exp(48K^3 q t^2)
       \qquad (|t|\le1/(4K)).
 \tag{4}
\]
Indeed reveal the coordinates in order, and take increments of the conditional expectations of \(Y\).
Each increment, given the past and present coordinates, is the average over the future of \(Y\) minus its mean in the present coordinate with all others fixed.
For almost all fixed other coordinates the resulting one-variable polynomial is nonzero by (3).
Convexity of the exponential and (5) of C542 bound the conditional exponential moment of that increment given the past by \(\exp(48K^3t^2)\).
Iteration proves (4).

Apply this to products of \(n\) matrices given by any fixed rational rule as above, including the cyclic products.
We can also take a fixed linear functional of the product when the resulting rational function is nonzero.
Clear a common Laurent denominator at each step.
Each letter occurs in at most \(r+1\) factors, so the numerator and denominator have bounded exponent sets per coordinate, independently of \(n\).
There are at most \(a(n+r)\) coordinates.
For matrices the Euclidean norm of the entries differs from the operator norm by a bounded factor.
Consequently if \(Y_n\) is the logarithm of the norm, or of the modulus of the chosen functional, then
\[
 \mathbb E\exp(t|Y_n-\mathbb E Y_n|)
       \le 2\exp(Ct+Cnt^2)\qquad(0<t\le t_0).
 \tag{5}
\]
Here and below the positive constants may depend on the fixed rule.
Indeed take the difference of the two centered logarithms using Cauchy–Schwarz in (4) with \(2t\) and \(-2t\), and bound the change of norm and its mean by constants.
The same reasoning applies to products sampled at a fixed stride by grouping consecutive letters, or to a fixed diagonal block in a common block triangular form with invertible diagonal blocks.

### Norm growth

For any such invertible rule \(B\), denote its length-\(n\) product on the line by \(B^{(n)}\), with the latest factor on the left.
Write \(\gamma(B)\) for the limit of \(n^{-1}\mathbb E\log\|B^{(n)}\|\).
These means converge to their infimum by subadditivity of the unnormalized means and division into blocks of any fixed length with a bounded remainder.
The limit is finite since both \(\log^+\|B\|\) and \(\log^+\|B^{-1}\|\) are integrable by (3).
For the periodic product the mean changes by \(O(1)\) before normalization.
Indeed the first \(n-r\) factors agree, and adding or removing each of the last \(r\) factors costs at most the sum of its direct and inverse positive log norms.
Thus (5), with a sufficiently small fixed \(t\) for each deviation, proves the exponential estimate for both normalized log norms.
This applies in particular to \(B:=\bigwedge^k A\) and yields the first two limits of (1).

We record also the behavior under a common invariant flag.
Suppose the rule is block upper triangular with \(p\) diagonal blocks \(B_j\).
Then
\[
                         \gamma(B)=\max_j\gamma(B_j).
 \tag{6}
\]
Each diagonal product is a compression in an adapted orthonormal basis.
For the reverse inequality expand a block of the product along nonincreasing paths of block indices, in time order.
There are at most \(C_p(n+1)^p\) terms, each with at most \(p-1\) off-diagonal factors and at most \(p\) diagonal intervals.
Let \(Z_n\) be the largest absolute deviation from the mean among the log norms of all diagonal interval products and of the full single factors.
By (5) and summation over \(O_p((n+1)^2)\) choices, \(\mathbb E Z_n=O(\sqrt n\log(n+1))\), using \(t=1/\sqrt n\) for large \(n\) and Jensen's inequality.
For any \(\eta>0\) a diagonal interval of length \(l\) has expected log norm at most
\(l(\max_j\gamma(B_j)+\eta)+C_\eta\) by convergence of the means.
Bound every off-diagonal factor by the norm of the full step.
The log norm of the sum is therefore at most
\[
       n(\max_j\gamma(B_j)+\eta)+O_{p,\eta}(1+\log(n+1)) + 2pZ_n .
\]
The bounded term absorbs the missing lengths at the switches even for negative rates.
Taking means and sending first \(n\) to infinity and then \(\eta\) to zero proves (6).

### Spans with prescribed endpoints

The eigenvalue estimate will use the rule \(Q:=\bigwedge^k A\) at certain indices \(k\).
First we prove a structural fact for any invertible rational rule \(Q\) on a finite-dimensional complex space \(W\).
We may take \(r\ge1\) by allowing an unused letter.
Call the \(r\)-tuple \(x_j:=(t_j,\ldots,t_{j+r-1})\) the state at \(j\).
One step goes from \(x_j\) to \(x_{j+1}\) and uses the \(r+1\) letters starting at \(j\).

For \(m\ge r\) prescribe initial state \(x\) and final state \(y\).
The \(m\)-step product uses the concatenation of \(x\), an arbitrary word of \(m-r\) letters, and \(y\).
Let \(V_m(x,y)\subseteq\operatorname{End}(W)\) be the linear span of the resulting products at points where every factor is defined and invertible.
For almost all independent \(x,y\), the dimension \(D_m\) of this span is constant, and any full measure set of interior words gives the same span.
To see this, clear denominators and take the matrix whose columns are the vectorized coefficients in the interior letters.
A linear functional vanishing on almost every evaluation vanishes on all those coefficients by (3).
The matrix has constant rank almost everywhere by a maximal nonzero minor in the endpoint variables.
In particular the spaces can be chosen measurably, using the coefficient columns.
All assertions with independent states below hold almost everywhere under their product Haar law, simultaneously for the countably many lengths used.

For independent \(x,y,z\), concatenation gives
\[
             V_n(y,z)V_m(x,y)\subseteq V_{m+n}(x,z),\qquad m,n\ge r ,
 \tag{7}
\]
where a product of spaces denotes the span of their products.
Each space contains an invertible matrix.
It follows that \(D_{m+n}\ge\max(D_m,D_n)\).
After a length attaining the largest dimension one can append any length at least \(r\).
Thus \(D_m=D\) for all \(m\ge m_0\) for some \(D,m_0\).

Write \(V:=V_m(x,y)\), \(U:=V_n(y,z)\) for \(m,n\ge m_0\).
For any invertible \(P\in V\) and \(R\in U\), (7) gives
\[
                       UP=RV=UV=V_{m+n}(x,z).
\]
We obtain the following algebra at the middle state \(y\).
\[
 \mathcal B_y:=\{L:UL\subseteq U\}
       =VP^{-1}=R^{-1}U=\{L:LV\subseteq V\}.
 \tag{8}
\]
Indeed \(VP^{-1}\) lies in the first space by \(UV=UP\), and the injective map \(L\mapsto RL\) sends that space into \(U\).
Both bounds on its dimension are \(D\), giving the first two equalities.
The same reasoning on the other side gives the last equality.
The first space depends only on \(y,z,n\), the last only on \(x,y,m\).
By Fubini one can fix a generic \(z,n\) to define the common measurable algebra for almost every \(y\), independently of the other endpoint and of the length.
It is unital, and
\[
                      V_m(x,y)=\mathcal B_y P=P\mathcal B_x .
 \tag{9}
\]
The right equality uses (8) with an earlier segment ending at \(x\).

We now change basis at each state so that the long product spans become constant.
Fix a state \(b\) for which all preceding almost everywhere assertions with initial state \(b\) hold for almost all remaining states.
Choose a fixed interior word at length \(m_0\) for which the corresponding product \(S_y\) from \(b\) to \(y\) is invertible for almost all \(y\).
This is possible by Fubini.
The matrix \(S_y\) is rational in \(y\) and (9) gives
\[
                  \mathcal B_y=S_y\mathcal B S_y^{-1},
                 \qquad \mathcal B:=\mathcal B_b .
\]
Use the one-step matrices
\[
                     T_j:=S_{x_{j+1}}^{-1} Q_j S_{x_j}.
 \tag{10}
\]
These form another rational rule.
The two endpoint factors cost \(O(1)\) in expected log norm on the line by (3), also on each exterior power.
Around a circle the entire product changes by similarity.

For independent states write \(\widetilde V_m(x,y):=S_y^{-1}V_m(x,y)S_x\).
For paths beginning at the fixed reference state \(b\) use the identity at the source, so in particular \(\widetilde V_{m_0}(b,y)=\mathcal B\).
By (9) every long transformed space is stable under multiplication by \(\mathcal B\) on both sides.
For \(n\ge m_0\) the equality in (7) gives
\[
 \widetilde V_{m_0+n}(b,z)=\widetilde V_n(y,z)\mathcal B
                           =\widetilde V_n(y,z).
\]
Thus \(\widetilde V_n(y,z)\) depends only on \(z\), say \(H_n(z)\).
For \(m,n\ge m_0\), with an invertible \(R\in H_n(z)\) fixed independently of \(y\), the same equality gives
\[
                          H_{m+n}(z)=R H_m(y).
\]
Fixing a generic \(z\) shows that \(H_m(y)\) is itself a constant space \(H_m\).
Its left and right stabilizers in (8) are both \(\mathcal B\).

For almost every one-step matrix \(T\) from \(x\) to \(y\) we have
\(T H_m=H_{m+1}\) for \(m\ge m_0\).
Indeed take a further initial state independent of this step and prepend \(m\) steps from there to \(x\).
Both pairs consisting of that initial state and \(x\) or \(y\) are generic, although \(x,y\) may overlap.
Concatenation gives the inclusion, and both dimensions are \(D\).
Comparing the left stabilizers gives \(T\mathcal B T^{-1}=\mathcal B\).
Fix one such matrix \(J\).
Then \(TJ^{-1}\) stabilizes \(H_{m+1}\) on the left, so
\[
              T\in\mathcal B J,\qquad
              J\mathcal B J^{-1}=\mathcal B,\qquad
              H_m=\mathcal B J^m\quad(m\ge m_0).
 \tag{11}
\]
For the last equality, products of \(m\) generic steps belong to \(\mathcal B J^m\) and for almost all endpoints their values on a full measure set of interior words span \(H_m\).
Both spaces have dimension \(D\).
All one-step assertions also hold almost surely around each circle of length \(n>r\), since every single step has its original marginal law.

### A simple quotient with maximal growth

Suppose now that \(\dim W\ge2\) and
\[
              \gamma(\textstyle\bigwedge^2 Q)<2\gamma(Q).
 \tag{12}
\]
Let \(\mathcal C\) be the unital algebra generated by \(\mathcal B,J,J^{-1}\).
Take a maximal flag of \(\mathcal C\)-invariant subspaces in \(W\).
Each successive quotient is simple, meaning that its only invariant subspaces are zero and itself.
All steps in (10) preserve the flag by (11), and their induced maps are invertible.
By (6) some quotient \(E\) carries a rule \(T_E\) satisfying
\[
                         \gamma(T_E)=\gamma(Q).
\]
If \(\dim E\ge2\), the second exterior power of its product is a diagonal compression of the second exterior power of the full product in an adapted orthonormal basis.
Hence \(\gamma(\bigwedge^2 T_E)\le\gamma(\bigwedge^2 Q)\) by (10).

We claim that \(\mathcal B\) itself acts irreducibly on \(E\).
Use the same letters for the actions on this quotient.
Choose a simple nonzero \(\mathcal B\)-submodule \(U\subseteq E\).
The subspaces \(J^j U\), \(j\in\mathbb Z\), are simple by normalization and span \(E\) by \(\mathcal C\)-simplicity.
A finite subfamily gives a direct sum decomposition, since a simple submodule escaping a previous sum intersects it trivially.
Every simple submodule is isomorphic to one summand, by a nonzero coordinate projection.
Conjugation by \(J\) transports module isomorphisms to module isomorphisms, and likewise for \(J^{-1}\).
Thus the isomorphism types form one finite cycle of length \(l\).

We can arrange that a representative of the type of \(U\) is carried to itself by \(J^l\).
Take a \(\mathcal B\)-isomorphism \(R:U\rightarrow J^l U\) and set \(D_0:=J^{-l}R\) on \(U\).
For \(b'\in\mathcal B\) we have \(D_0 b'=(J^{-l}b'J^l)D_0\).
Consequently \(f\mapsto J^l f D_0\) is an invertible linear map of the nonzero complex space \(\operatorname{Hom}_{\mathcal B}(U,E)\).
An eigenvector \(f\) is injective by simplicity and its image \(U'\) satisfies \(J^l U'=U'\).
It follows that
\[
                      E=\bigoplus_{j=0}^{l-1}J^j U'.
\]
The sum is direct because the types are distinct, and the sum is all of \(E\) by invariance under \(\mathcal C\).

Each step of \(T_E\) carries these spaces cyclically to one another by (11) and invertibility.
If \(l>1\), sample at intervals of length \(l\).
The products preserve all summands, and their rates on those summands are equal.
Indeed shift an interval of length \(nl\) by one.
Its product on the next summand is obtained by multiplying the old product on the left by the last added step and on the right by the inverse of the first removed step, with the appropriate restrictions.
In a norm making the summands orthogonal the restrictions and their inverses are bounded by the corresponding full norms.
The expected log norms thus differ by \(O(1)\), and the shifted law agrees with the unshifted one by stationarity.
By (6) the common rate per original step is \(\gamma(Q)\).
Wedging norm-maximizing unit vectors of two different summands now gives a lower bound of \(2\gamma(Q)\) for \(\gamma(\bigwedge^2 T_E)\), since the two images are orthogonal as well.
This contradicts (12), proving \(l=1\).

We therefore have
\[
             \mathcal B|_E=\operatorname{End}(E),\qquad
             H_m|_E=\operatorname{End}(E)\quad(m\ge m_0).
 \tag{13}
\]
The first assertion uses [Burnside's theorem, CKMYZ26, Lemma 5.3](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) on the nonzero finite-dimensional complex space \(E\).
I accept the statement checked on p. 43 of arXiv v2 for any irreducible unital subalgebra, without a new review of the original proof.
The second assertion follows from (11) and invertibility of \(J\) on \(E\).

### Closing the product

Fix \(m\ge\max(m_0,r+1)\).
For \(n\ge m+r\) form a circle from \(n\) independent letters.
The first \(n-m\) steps on \(E\) give a product \(P\) from \(x\) to \(y\) with the law of the open product of that length.
The two states are independent, and the remaining \(m-r\) letters \(w\) are independent of \(P,x,y\).
They give the \(m\)-step product \(R(y,x,w)\) on \(E\) closing the path from \(y\) to \(x\).

For almost all \(x,y\), (13) gives
\[
           \mathbb E_w\log|\operatorname{Tr}(R(y,x,w)P)|
                   \ge \log\|P\|-C(x,y)
 \tag{14}
\]
for every nonzero \(P\in\operatorname{End}(E)\), where \(C\) is integrable.
Indeed multiply \(R\) by a fixed scalar Laurent denominator \(b(y,x,w)\) to clear its entries.
The vector of coefficients in \(w\) of \(\operatorname{Tr}(bRP)\) is a linear function of the entries of \(P\), with Laurent polynomial coefficients in \(y,x\).
It is injective for generic \(x,y\) because the possible \(R\) span \(\operatorname{End}(E)\) and the trace pairing is nondegenerate.
Fix a maximal square minor \(h(y,x)\) of the coefficient map that is nonzero as a polynomial.
By the adjugate formula and boundedness of the entries on the torus, the largest coefficient modulus is at least \(c|h(y,x)|\|P\|\) for some \(c>0\).
The number of possible monomials in \(w\) is fixed.
Applying (3) to that numerator, integrating the lower tail and using a constant upper bound on \(|b|\) proves (14) with \(C(x,y):=C_0+|\log|h(y,x)||\) for suitable \(C_0\).
Its integrability follows again from (3).

Let \(Q^{\circ(n)}\) denote the cyclic product of the original rule \(Q\).
Similarity in (10), triangularity and the elementary eigenvalue bound for the trace give
\[
      \log|\operatorname{Tr}(RP)|-\log\dim E
             \ \le\ \log\rho(Q^{\circ(n)})\ \le\ \log\|Q^{\circ(n)}\|.
 \tag{15}
\]
The mean of the lower bound divided by \(n\) has lower limit at least \(\gamma(Q)\) by (14) and the choice of \(E\).
The upper bound has this same limiting normalized mean.
Moreover \(\operatorname{Tr}(RP)\) is a fixed linear functional of the length-\(n\) cyclic product of the rational rule \(T_E\) and is nonzero almost surely by (14).
So (5) applies to both outer quantities.
It follows that the middle quantity divided by \(n\) deviates from \(\gamma(Q)\) by any fixed positive amount with exponentially small probability.

### All exterior powers

For \(Q:=\bigwedge^k A\) with \(0<k<d\), (12) reads
\[
                          \lambda_{k-1}+\lambda_{k+1}<2\lambda_k.
\]
Indeed the two largest singular values of \(\bigwedge^k P_n\) are products of the first \(k\) singular values of \(P_n\) and of the first \(k-1\) with the \((k+1)\)-st, respectively.
The sequence \((\lambda_k)_{0\le k\le d}\) is concave by the same ordering and passage to the limits of the means.
We have proved the third estimate in (1) at every strict bend, and at \(0,d\) it follows from the one-dimensional norm formula.

For each \(n\), the logarithms of the cyclic exterior spectral radii are also concave in \(k\), since they are the partial sums of the decreasing logarithms of the eigenvalue moduli, as seen by triangularization.
Between successive strict bends or endpoints, use the chord joining those two random values as a lower bound and the corresponding log exterior norm as an upper bound.
Both bounds after division by \(n\) have the desired exponential deviation estimate because \(\lambda_k\) is affine on this interval.
Taking a finite union proves the estimate for (1).

Summing the probabilities gives almost sure convergence for any coupling by taking a countable sequence of tolerances tending to zero.
The absolute values in (1) are bounded by \(d\) times the average over the steps used of \(\log^+\|A_j\|+\log^+\|A_j^{-1}\|\), using the respective letter convention.
These averages are bounded in every finite \(L^p\) by (3) and convexity.
Applying Cauchy–Schwarz on the exceptional events using the \(2p\)-moment gives the asserted \(L^p\) convergence.
Taking differences gives the individual eigenvalue conclusion.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:58 |
| status | open |
| reason | The proposed proof detects each strict bend in the exterior growth rates by closing a long product with a fixed number of fresh letters. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All exterior powers, the periodic letter convention, finite moments, almost sure convergence and exponential deviation probabilities. |
| argument | [Argument](#argument) | Concentration, the algebra of paths between two states, simple quotients, the trace estimate and interpolation. |
| dependency | [C542](Yin_C_A0542_v1.md#one-variable-in-a-determinant) | The one-variable logarithmic estimates (4) and (5) for arbitrary complex vector coefficients. |
| dependency | [CKMYZ26](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3 on p. 43 of arXiv v2 for the action of the unital algebra on the simple quotient in (13). |

### Decision reviewed-cyclic-products

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:08 |
| status | proved |
| reason | I accept the logarithmic concentration, the endpoint spans and the closing estimate on the simple quotient. The interpolation between strict bends covers the remaining exterior powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All exterior powers, the periodic letter convention, finite moments, almost sure convergence and exponential deviation probabilities. |
| argument | [Argument](#argument) | Concentration, the algebra of paths between two states, simple quotients, the trace estimate and interpolation. |
| dependency | [C542](Yin_C_A0542_v1.md#one-variable-in-a-determinant) | The one-variable logarithmic estimates (4) and (5) for arbitrary complex vector coefficients. |
| dependency | [CKMYZ26](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3 on p. 43 of arXiv v2 for the action of the unital algebra on the simple quotient in (13). |
| review | [R1158](../audits/reviews/Yin_R_A1158_v1.md#finding) | Full statement, proof, the polynomial and irreducibility inputs and the scope of the comparison with independent increments. |
