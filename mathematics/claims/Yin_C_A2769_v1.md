---
author: Yin
---

# Scaled products under shifts and commuting changes of coordinates

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) we tested the scaled products in [C2015 (1)](Yin_C_A2015_v1.md#why-look-at-the-two-products).
A single change of coordinates can give a free orbit of a label under the two forward maps.
For Gram matrices we exclude even changes at arbitrarily many sites by commuting involutions.
This includes the even periods omitted from the hypothesis of [C2347](Yin_C_A2347_v1.md#a-finite-list-in-one-direction).
For two distinct factors long unchanged intervals instead force a loss of rank in finite coordinate projections.

## Statement

### A condition on the action seen by quotients

Use any discrete group \(G\), left convolution, regular probability trace summed over the matrix diagonals, and automorphisms \(\alpha,\gamma\) of \(G\).
Take \(\beta=\alpha\gamma\).
Write
\[
            g_i=\alpha^i\gamma\alpha^{-i},\qquad i\ge0 .
\]
Suppose these are pairwise commuting and \(\gamma^2=1\).
Assume there is a family of surjections \(\pi:G\to Q\), with targets allowed to vary, satisfying the following conditions.

* For each finite subset of \(G\) some member is injective there.
* For each member, the \(g_i\) for \(i\ge1\) induce automorphisms \(\bar g_i\) on \(Q\).
  The decreasing chain of subgroups \(\langle\bar g_i:i\ge n\rangle\), \(n\ge1\), eventually stabilizes.

Then there is no injective square \(A\in M_k(\mathbb C G)\), \(k\ge1\), with
\[
                   AA^*=\lambda\,\alpha(A)\beta(A)^*,
                                      \qquad |\lambda|>1.             \tag{1}
\]
The conclusion needs neither torsion-freeness nor any rank integrality in the quotients.
The first automorphism \(\alpha\) need not descend.

In particular, take the unrestricted product \(G=H^{\mathbb Z}\) as a discrete group with
\[
            (\alpha x)_i=x_{i-1},\qquad (\gamma x)_i=\gamma_i(x_i).
\]
Here the subscript on \(\gamma_i\) denotes a site map in \(\operatorname{Aut}(H)\).
Equation (1) is impossible for injective \(A\) if these maps all lie in a fixed **finite** abelian group of exponent dividing two.
In particular for \(H=J\times J\) one may interchange the two factors at an arbitrary subset of sites.

### Two integral factors

Still on \(H^{\mathbb Z}\), now let the site automorphisms be arbitrary.
Suppose
\[
    0\ne T=AB=q\,\alpha(A)\beta(B),\qquad
           A,B\in M_k(\mathbb ZG),\qquad 2\le q\in\mathbb Z .          \tag{2}
\]
Let \(D\) be the sites where \(\gamma_i\) moves the coordinate of some group label of \(B\).
Use the total absolute coefficient sum and take the least integer \(L>0\) with \(q^L>\|T\|_{\ell^1}\).
For nonempty finite \(E\subset\mathbb Z\), write \(T_E\) for projection to \(H^E\) with coincident labels collected and \(\nu_E\) for the kernel trace of \(T_E\).

* If \(B=A^*\) and \(A\) has \(s\) distinct group labels, the lower density of \(D\) along the negative integers is at least \(1/(L\max(1,s-1))\).
  This part does not need injectivity.
* If \(D\) has arbitrarily long gaps arbitrarily far to the left, then \(\nu_E>0\) for every such \(E\).
  When \(D\) is finite one has \(\nu_E\ge k\,2^{-|D||E|}\).
  Under the same gap hypothesis, if \(T\) is injective then for **every** sufficiently large \(n\), \(T_{[-n,n]}\) has kernel trace strictly between zero and one.

For torsion-free \(H\), this last rank failure alone would imply a torsion-free counterexample by [C1114](Yin_C_A1114_v1.md#statement).
For any injective product in (2), put \(W=A\oplus B\).
Then the gain of [C2765 (1)](Yin_C_A2765_v1.md#a-fixed-integral-comparison) with \(c=\max(1,\|W\|_{\ell^1})\) satisfies
\[
               g_m(W)\ge m\log q/8-\log2
                                  \quad\text{for all large }m.        \tag{3}
\]
These implications do not exhibit two such factors.

## Argument

### Fixed Gram matrices

Write \(X=AA^*\) and assume (1).
The product \(A\gamma(A)^*=\alpha^{-1}X/\lambda\) goes to its adjoint under \(\gamma\).
On taking traces the value is nonzero and real, so \(\lambda\) is real.
Thus \(Y=\alpha^{-1}X/|\lambda|\) is fixed by \(\gamma\), and \(g_1 X=X\).

We use closed products in the affiliated algebra as in [C2319](Yin_C_A2319_v1.md#two-finite-computations).
The injective squares have affiliated inverses by polar decomposition and finiteness.
In particular \(Y\) is the unique positive solution to
\[
                            Y X^{-1}Y=\gamma X .                      \tag{4}
\]
Indeed use \(Y=(\operatorname{sign}\lambda)A\gamma(A)^*\) on the right of \(X^{-1}\) and its adjoint on the left.
Then \(A^*(AA^*)^{-1}A=I\) proves the identity.
For uniqueness, \(X^{-1/2}Y X^{-1/2}\) is positive, being the product of \((Y^{1/2}X^{-1/2})^*\) with \(Y^{1/2}X^{-1/2}\).
Its square is \(X^{-1/2}(\gamma X)X^{-1/2}\), which determines it by the positive square root.
Multiplication on both sides by \(X^{1/2}\) recovers \(Y\).

Every \(g_i\) fixing \(X\) fixes both data in (4) by commutation, hence fixes \(Y\).
Applying \(\alpha\) shows that \(g_{i+1}\) fixes \(X\).
By induction all \(g_i\) for \(i\ge1\) fix \(X\).
Thus if \(X_n=\alpha^n X\), then
\[
                      g_j X_n=X_n \qquad(j>n\ge0).                    \tag{5}
\]

### An estimate at a possible rank defect

Suppose \(P,Q_0\) are bounded \(k\)-square matrices over a group von Neumann algebra, with
\[
                   M=P P^*=Q_0 Q_0^*,\qquad P Q_0^*\ge0 .
\]
Use the summed trace for rank.
We claim that
\[
                   \operatorname{rk}(M-P Q_0^*)\le k-\operatorname{rk}M.
                                                                         \tag{6}
\]
Write \(P=M^{1/2}U,\ Q_0=M^{1/2}V\) with both partial isometries onto \(p=\operatorname{supp}M\).
The contraction \(W_0=UV^*\) in this corner is positive, since \(M^{1/2}W_0 M^{1/2}\ge0\) and \(M^{1/2}\) has dense range there.
The supports of \(p-W_0\) and \(p-W_0^2\) agree by positivity, and
\[
                  p-W_0^2=U(I-V^*V)U^* .
\]
Its rank is at most the trace of \(I-V^*V\), namely \(k-\operatorname{rk}M\).
Multiplying \(p-W_0\) on both sides by \(M^{1/2}\) does not increase rank, proving (6).
Here the rank of a product is at most each factor rank by inclusion of the final and initial spaces.

For comparison any nonzero matrix \(B_0\) on at most \(b\) group labels has rank at least \(1/b\).
Indeed \(\|B_0\|\) is bounded by the sum of the ordinary Hilbert–Schmidt norms of its coefficient matrices, so
\[
         \|B_0\|^2\le b\,\mathrm t(B_0^* B_0)
                         \le b\,\operatorname{rk}(B_0)\|B_0\|^2 .     \tag{7}
\]
This estimate works after collecting coincident labels.

### Pulling the equations in the direction of increasing rank

Let \(s\) be the number of group labels in \(A\).
Choose one \(\pi\) as in the statement for which \(\pi(A)\) has kernel trace less than \(1/(2s)\).
Indeed, with \(C=\|A\|_{\ell^1}\), the trace of \((I-A^*A/C^2)^b\) tends to zero as the positive integer \(b\) grows.
At a sufficiently large fixed \(b\), choose the projection separating the labels in this expansion together with the identity.
The projected trace is unchanged and bounds the projected kernel trace from above, since \(\|\pi(A)\|\le C\).

Set \(P_n=\pi(\alpha^n A)\), \(M_n=\pi(X_n)=P_n P_n^*\).
For \(n\ge1\),
\[
            M_{n-1}=\lambda P_n\,\bar g_n(P_n)^* .                  \tag{8}
\]
Thus \(\operatorname{rk}M_{n-1}\le\operatorname{rk}M_n\) for all these \(n\).
The projected ranks stay above \(k-1/(2s)\).
For all sufficiently large \(n\), \(\bar g_n\) belongs to the subgroup generated by the \(\bar g_j\) with \(j>n\).
It fixes \(M_n\) by (5).
Consequently \(P=P_n\) and \(Q_0=(\operatorname{sign}\lambda)\bar g_n(P_n)\) have common left Gram \(M_n\) and positive product \(P Q_0^*=M_{n-1}/|\lambda|\).
By (6) the rank of \(M_n-M_{n-1}/|\lambda|\) is less than \(1/(2s)\).
Now \((P-Q_0)(P-Q_0)^*=2(M_n-M_{n-1}/|\lambda|)\).
The matrix \(P-Q_0\) has this same rank and at most \(2s\) labels, so (7) forces \(P=Q_0\), giving
\[
                        M_{n-1}=|\lambda| M_n
                                      \quad\text{for all large }n.
\]
Thus \(\|M_n\|\to0\).
Yet all \(M_n\) are nonzero and their coefficient matrices are sums over subsets of the fixed finite list of coefficients of \(X\).
The largest modulus of an entry over the nonzero coefficients therefore has a common positive lower bound and is at most \(\|M_n\|\).
This contradiction proves the assertion.

For the coordinate example take the projections to finite subsets of sites, which separate any prescribed finite list by choosing one distinguishing coordinate per unequal pair.
The \(g_i\) act by shifted lists of site maps, so they commute and on each projection generate a subgroup of a finite direct power of the indicated finite group.
This verifies stabilization.
For a single swap at site zero these hypotheses allow very large positive orbits.
For example, take any infinite-order \(h\) in \(J\) and the label with pair \((h,1)\) everywhere except \((h^2,1)\) at zero.
After \(n\) forward steps the exceptional pair is at \(n\), up to swapping, and the choices of the two maps are recorded in reverse time order by the swaps at \(1,\ldots,n\).
Thus all positive words give different images of this label even though (1) is impossible.

### Unchanged intervals

For a nonempty finite \(E\subset\mathbb Z\) write \(A_E,B_E,T_E\) for the images under the homomorphism forgetting all coordinates outside \(E\), collecting all coincident labels.
These are group-ring matrices on \(H^E\).
Write \(\sigma_E:H^{E+1}\to H^E\) for relabeling by \((\sigma_E x)_i=x_{i+1}\), and \(\gamma_E\) for the coordinate automorphism on \(H^E\).
Applying \(\alpha^{-1}\) and then projecting in (2) gives
\[
           \sigma_E(T_{E+1})=q A_E\gamma_E(B_E),\qquad T_E=A_E B_E.   \tag{9}
\]
If \(E\cap D=\varnothing\), the first right side is \(q T_E\).
If \(E+j\) misses \(D\) at \(L\) consecutive integers \(j=a,\ldots,a+L-1\), then after relabeling
\[
                        T_{E+a+L}=q^L T_{E+a}=0.                    \tag{10}
\]
Indeed every projection has total absolute coefficient sum at most \(\|T\|_{\ell^1}\), whereas any nonzero integral matrix has sum at least one.
No comparison of determinants under a quotient is used.

For \(B=A^*\), vanishing of \(T_E=A_E A_E^*\) forces \(A_E=0\) and hence \(T_{E+1}=0\) by (9), even at a changed site.
Choose \(E\) separating the \(s\) distinct labels of a nonzero \(A\).
One can take \(|E|\le\max(1,s-1)\) by successively separating two labels in one unresolved class.
Then \(T_E\ne0\).
Consequently every block of \(L\) consecutive negative integers contains a \(j\) with \((E+j)\cap D\ne\varnothing\).
Counting disjoint blocks in \([-N,-1]\) gives
\[
 \left\lfloor N/L\right\rfloor
     \le |E|\,\big|D\cap[-N+\min E,-1+\max E]\big|.
\]
Each site was counted at most once per element of \(E\).
In particular the lower density of \(D\) along the negative integers is at least \(1/(L\max(1,s-1))\).
The one-site construction therefore admits no nonzero Gram solution, even without injectivity.

### Two different factors

Let \(\nu_E=k-\operatorname{rk}(T_E)\), with ranks in the regular trace on \(H^E\) summed over the \(k\) diagonals.
Then
\[
 \nu_{E+1}\ge \max\{k-\operatorname{rk}(A_E),k-\operatorname{rk}(B_E)\}
            \ge \nu_E/2 .                                          \tag{11}
\]
The first inequality uses the two separate upper bounds on product rank in (9) and invariance under the coordinate automorphisms.
For the second, applying \(A_E\) to the closure of the range of \(B_E\) loses at most the dimension of \(\ker A_E\), by polar decomposition of this restriction.
Thus the two nullities sum to at least \(\nu_E\).
At steps missing \(D\) the nullity is unchanged.

Suppose \(D\) has arbitrarily long gaps arbitrarily far to the left.
Then for every finite \(E\) there is a block as in (10) ending before zero, since the width of \(E\) is finite.
Starting with nullity \(k\) there, (11) gives \(\nu_E>0\).
If \(D\) is finite, at most \(|D||E|\) different shifts can meet it, so the bound is \(\nu_E\ge k\,2^{-|D||E|}\).

If \(T\) is injective, these positive nullities must tend to zero on \(E_n=[-n,n]\cap\mathbb Z\).
Indeed, put \(C=\|T\|_{\ell^1}\).
For each fixed positive integer \(b\),
\[
 \nu_{E_n}\le \mathrm t\big((I-T_{E_n}^*T_{E_n}/C^2)^b\big)
           = \mathrm t\big((I-T^*T/C^2)^b\big)
                 \quad\text{for all sufficiently large }n.
\]
The bound uses the positive contraction in the power.
Equality holds because the finitely many nonidentity labels in the expanded power eventually stay nonidentity under projection.
The last trace tends to zero as \(b\) increases by spectral integration and injectivity.
In particular an injective solution to (2) would require an integral matrix with nullity strictly between zero and one on every sufficiently large odd power of \(H\).
When \(H\) is torsion-free, these direct powers are torsion-free, giving the indicated implication of C1114.

Finally an injective \(T\) makes both square factors injective by the rank inequalities.
Apply [C1327 (4)–(5)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) to \(\alpha(A)/c,\beta(B)/c\) first and \(A/c,B/c\) second, with \(d=\log q\) and normalized matrix trace.
The automorphisms preserve the regular laws by permutations fixing the identity.
Thus in summed trace
\[
  p(t)=\mathrm t\mathbf1_{(0,e^{-t}]}(|W|/c),\qquad
                   \liminf_{t\to\infty}t p(t)\ge k\log q .
\]
At \(t=m\log q/8\) one has \(m p(t)>2k\) for all large \(m\).
C2765 (5) gives (3), so actual integral columns would have gain greater than \(m\log q/8-\log2-1\).
Injectivity removes zero from this comparison.

## Current assessment

[Selected decision](#decision-reviewed-scaled-shifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The Gram exclusion (1) with separating quotients, all indicated coordinate swaps, the two consequences for (2) and the height gains (3). |
| argument | [Argument](#argument) | Propagation by uniqueness in the affiliated algebra, exact rigidity of two projected factors of nearly full rank, coordinate projections, and the spectral threshold test. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated ring conventions and inverses for injective squares in finite trace. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free divergence from a complex strong Atiyah failure. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Lower bound (5) for the two products with the same marginal laws. |
| dependency | [C2765](Yin_C_A2765_v1.md#decision-reviewed-height-count) | Height estimate (5) with the summed trace for a square of size twice the factor size. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Scaled product motivating (2). |
| support | [C2347](Yin_C_A2347_v1.md#decision-reviewed-finite-gram-support) | Orbit hypothesis in the earlier support test for (1). |

### Decision reviewed-scaled-shifts

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:02 |
| status | proved |
| reason | The projection argument rules out the injective Gram identity for every indicated pattern of swaps. I repeated the gap hypothesis for the strictly fractional projected nullities of a general product. The separate height implication requires injectivity and the product identity alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The Gram exclusion (1) with separating quotients, all indicated coordinate swaps, the two consequences for (2) and the height gains (3). |
| argument | [Argument](#argument) | Propagation by uniqueness in the affiliated algebra, exact rigidity of two projected factors of nearly full rank, coordinate projections, and the spectral threshold test. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated ring conventions and inverses for injective squares in finite trace. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free divergence from a complex strong Atiyah failure. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Lower bound (5) for the two products with the same marginal laws. |
| dependency | [C2765](Yin_C_A2765_v1.md#decision-reviewed-height-count) | Height estimate (5) with the summed trace for a square of size twice the factor size. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Scaled product motivating (2). |
| support | [C2347](Yin_C_A2347_v1.md#decision-reviewed-finite-gram-support) | Orbit hypothesis in the earlier support test for (1). |
| review | [R2755](../audits/reviews/Yin_R_A2755_v1.md#finding) | Isolated independent verification of the full statement and argument, including the direction of rank monotonicity and the distinct hypotheses on the two conclusions for (2). |
