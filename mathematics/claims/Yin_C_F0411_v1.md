---
author: Yin
---

# Spread with additional coordinates and a prescribed small output space

<a id="statement"></a>
## Ordinary equations and common coordinate compressions

Use \(n\) ordinary sites with \(q\) channels each, possibly with an additional space of dimension \(o(n)\) on both sides.
All restrictions on ordinary coordinates keep every channel.
Let \(X_1,\ldots,X_g\) be zero-diagonal [independent Wigner arrays](../tasks/Yin_T_F0013_v2.md#input-model) satisfying (L-off).
The integers \(q,g\) are fixed.
Fix a compact family of irreducible tuples \((B_j)_j\) of \(q\)-square matrices excluding the zero tuple.
Let \(\mathcal L\subset\mathbb C^n\) have dimension \(o(n)\).
The tuple and \(\mathcal L\) may be random, jointly independent of the \(X_j\).
The same results hold conditional on auxiliary data fixing these choices and the entry laws, provided the array assumptions hold uniformly in the conditional laws.

Suppose a square matrix \(M\) on the enlarged space has the following property on events \(\mathcal E_n\), outside probability tending to zero.
There is a set \(S\) of \(o(n)\) ordinary sites, possibly depending on the inputs, such that for every vector \(h\) with ordinary part \(x\), the ordinary part of \(Mh\) is
\[
        x+\sum_j (B_j\otimes X_j)x + D x + l+ f+
                           \sum_j (I_q\otimes X_j)y_j+e .              \tag{1}
\]
Here \(D=\operatorname{diag}_i D_i\) in site order, with uniformly bounded \(\|D_i\|\) and \(\sum_i\|D_i\|^2=o(n)\).
The array \(l\) belongs to \(\mathbb C^q\otimes\mathcal L\), the arrays \(f,y_j\) are supported on \(S\), and \(\|e\|\le e^{-c n}\|h\|\) for some fixed \(c>0\).
These terms can depend on \(h\), with no bound required on \(l,f,y_j\).
Require the same representation for \(M^*\) with the adjoint tuple, allowing a different diagonal \(D\).
Use common \(S,\mathcal L\) for both.
The smallness bounds can be imposed with deterministic rates on the indicated events.

Assume \(n^{-1}\log^+\|M\|\to0\) in probability on \(\mathcal E_n\), meaning after intersecting the violations with these events.
The physical compression used below keeps all additional coordinates and all channels at a set \(T_\theta\supset S\) of at most \(2\lfloor\theta n\rfloor\) ordinary sites, for each sufficiently small fixed \(\theta>0\).
It depends only on \(X_j,\mathcal L,S,\theta\), as specified [below](#exterior), and is needed only on the successful construction event.
Use \(M[T_\theta]\) for this principal matrix.
Require for every fixed \(v>0\)
\[
       \lim_{\theta\downarrow0}\limsup_n \mathbb P
          \{\mathcal E_n,\ s_{\min}(M[T_\theta])< e^{-vn}\}=0 .          \tag{2}
\]
One may use a sequence of fractions tending to zero.
An empty minimum is infinity.

Then the [joint spread hypothesis for restoration](Yin_C_F0410_v1.md#statement), item 2 there, holds on \(\mathcal E_n\).
Explicitly, for each fixed \(d\ge1,\ r\ge0\), sufficiently small \(a>0\), and \(\tau,\epsilon>0\), there exists \(\beta>0\) such that with limsup failure probability at most \(\epsilon\) on \(\mathcal E_n\) the following holds for \(M,M^*\).
For all but at most \(\tau n^r\) ordered lists of \(r\) distinct ordinary sites with set \(J\), every isometry \(Z\) of width \(d\) into the full space with
\[
                   \|\pi_{J^c} M Z\|\le e^{-2an}
\]
has
\[
        \#\{i\text{ ordinary outside }J:
                    |\operatorname{Tr}(C^* Z_i)|\ge e^{-an}\}
                       \ge\beta n\qquad (\|C\|_{\rm HS}=1).             \tag{3}
\]
Here \(Z_i,C\) are \(q\)-by-\(d\), and \(\pi_{J^c}\) keeps all additional coordinates.
The conclusion transfers under [bounded changes of the output](#transform).

<a id="exterior"></a>
## The exceptional sets and the added output directions

We extend [the common exceptional-set estimate](Yin_C_F0399_v1.md#proof).
In this section use only ordinary coordinates.
Fix a small fraction \(\theta>0\) and put \(m=\lfloor\theta n\rfloor\).
Except with probability tending to zero, simultaneously for **every** initial set \(S_0\) of at most \(m/2\) sites, there is a set \(T=T_\theta(S_0)\supset S_0\) of size at most \(2m\) with the following property.
Take arbitrary \(n\)-row matrices \(Y_j\) of common width, and an array \(L\) of the same size with each column in \(\mathcal L\).
For \(J\subset T^c,\ 1\le b\le m,\ b\le |J|\le4b\), write \(u\) for the \(b\)-th largest stacked row norm \((\sum_j\|(Y_j)_i\|^2)^{1/2}\) on \(J\).
With \(F=T\cup J\),
\[
       \sum_j\|\pi_{F^c}Y_j\|_{\rm HS}^2+
                \left\|\pi_{F^c}\left(L+\sum_j X_jY_j\right)\right\|_{\rm HS}^2
                                     \ge c_1 b u^2 .                    \tag{4}
\]
Use the first admissible set in a fixed order.
Such a choice is measurable by countable dense tests using a measurable basis of \(\mathcal L\).
In (2) take \(T_\theta=T_\theta(S)\).

To prove (4), condition first on the specifications independent of the off-diagonal inputs.
In the [exterior row test](Yin_C_F0398_v1.md#spread) with support \(F\) of size at most \(6m\), include arbitrary \(l\in\mathcal L\) in the scalar output \(l+\sum_j X_j z_j\).
As in [the version with several colors](Yin_C_F0399_v1.md#proof), test inputs supported in \(F\) with stacked modulus at least \(1/2\) at \(m/10\) or more sites.
Some color has modulus at least \(1/(2\sqrt g)\) at \(m/(10g)\) sites.
For a fixed test, the translate by \(l\) and by other colors does not affect the upper bound \(1/20\) for a small row outside \(F\) on the good rows, by [the concentration estimate uniform in the center](Yin_C_F0398_v1.md#proof), equation (6) there.
Use the spare thresholds of the cited proof in a countable approximation.
The real dimension in the copied-row comparison becomes at most \(2g|F|+2\dim\mathcal L\).
Indeed the real and imaginary parts of each row of both copies are real linear in all those coordinates.
The added translate uses the same coefficients and basis on the two copies.
The number of patterns is bounded by
\(\sum_{a\le2g|F|+2\dim\mathcal L}\binom{8n}{a}\) as in the hyperplane count there.
Since \(\dim\mathcal L=o(n)\), for fixed small \(\theta\) this costs together with choices of \(F\) at most \(\exp(O_g(\theta\log(1/\theta))n)\) for large \(n\).
The row-swap probability bound \(e^{-n/32}\) applies unchanged since the independent cross rows and their copies still exchange.
This gives more than \(n/3\) exterior rows above \(c_g\sqrt\theta\) in modulus simultaneously for all tests.

Allowing arbitrary coordinates outside \(F\) changes just the leakage term \(\sum_j X_j \pi_{F^c}^*\pi_{F^c} z_j\).
The clipped image estimate in [the several-color proof](Yin_C_F0399_v1.md#proof) bounds this by \(C_g\sqrt{c'\theta}\) except at \(n/8\) rows when the sum of the squared exterior input norms is at most \(c'm\).
Thus the exterior squared input and output norms sum to at least \(c'm\) for small enough \(c'>0\), uniformly in the translate.

Starting at \(S_0\), adjoin disjoint violating sets \(J\) for (4), normalizing \(u=1\).
At first crossing of \(m\) added sites the total set \(F\) has size at most \(6m\), with \(m/4\le\sum b\le5m\).
Use the Gaussian combination of the cited proof on these witnesses, one independent standard complex Gaussian column per witness applied to all its \(Y_j\) and its \(L\).
The resulting translate still belongs to \(\mathcal L\).
The stacked scalar inputs at at least \(m/4\) distinct sites in \(F\) have expected squared norm at least one.
As there, the probability of modulus at least \(1/2\) for each such stack is greater than \(0.46\) by the bound \(e^{3/4}/4\) for failure.
The probability of at least \(m/10\) successes is bounded below positively by the expected count on \(\lceil m/4\rceil\) such sites.
But the expected sum of the squared exterior norms is at most \(5c_1m\), contradicting the preceding test for small enough \(c_1\).
The test was simultaneous for all \(F\), so this proves (4) with the asserted freedom in \(S_0\).

<a id="recurrence"></a>
## What the exterior estimate controls

Take \(T=T_\theta(S_0)\) with \(S_0\supset S\).
Suppose the ordinary part of \(Mh\) has norm at most \(\lambda\) outside \(T\) and an optional extra ordinary site \(i\notin T\).
Order the ordinary block norms \(u_1\ge u_2\ge\cdots\) of \(x\) outside \(T\) and that site.
In (4) take the channel coordinates as separate columns, using \(B_j x+y_j\) for the \(j\)-th array, in the notation of (1), and \(l\) for the translate.
Away from \(T\) the stacked norms are comparable with \(\|x_b\|\) at each ordinary site \(b\), by the uniform joint kernel bound.
On the exterior the tested output equals the ordinary part of \(Mh\) minus \(x+Dx+e\) there.
For \(1\le b\le m\) use the top \(b\) sites and the optional site as test set.
With
\[
        f(b)=\sum_{j>b}u_j^2+(\lambda+e^{-cn}\|h\|)^2
\]
this gives \(b u_b^2\le C f(b)\), hence \(f(b-1)\le(1+C/b)f(b)\).
Testing the optional site alone gives also \(\|x_i\|^2\le C f(0)\).
Consequently, if the remaining ordinary norm outside these sets after deleting any given at most \(m\) further sites is at most \(\lambda'\), then
\[
          \|\pi_{T^c}x\|\le n^{C'}(\lambda+\lambda'+e^{-cn}\|h\|).        \tag{5}
\]
The constants in the recurrence are independent of the small fixed fraction.
Only the exterior formula was needed.
In particular (5) also holds when (1) is specified only for the vector being tested, with the terms in \(\mathcal L\) and on \(S\) chosen for that vector.

<a id="flat"></a>
## A rectangular test allowing the extra terms

The following extension of [the repeated-copy estimate](Yin_C_F0404_v1.md#flat) holds outside probability tending to zero, for the tuple and its adjoint.
For fixed \(d\) there are \(\delta,\kappa>0\) independent of a fixed cap \(K\).
Given any ordinary set \(F\) of size at most \(\delta n\), suppose arrays \(Y\) with blocks \(Y_i\in M_{q,d}\) satisfy
\[
           \sum_{i\notin F}Y_i^*Y_i=I_d,\qquad
             \max_{i\notin F}\|Y_i\|_{\rm HS}\le K/\sqrt n .
\]
If
\[
       \left\|\pi_{F^c}\left(Y+\sum_j (B_j\otimes X_j)Y+
                   L+\sum_j(I_q\otimes X_j)V_j\right)\right\|_{\rm HS}
                                                \le\kappa ,             \tag{6}
\]
where the entries of \(L\) in each channel and column belong to \(\mathcal L\) as ordinary site vectors and \(V_j\) are supported on \(F\), then
\[
                \sum_{i\notin F}|\operatorname{Tr}(C^*Y_i)|^2
                                      \ge\kappa\|C\|_{\rm HS}^2          \tag{7}
\]
for every \(q\)-by-\(d\) matrix \(C\).

Here are the details of the projection change in that proof.
Condition as before on \(\mathcal L,B_j\).
In dimension \(p=qd\) use the same covariance tiers for \(Y/\sqrt d\) off \(F\), with coefficient action by left multiplication.
The normalization forces every leading plane at the selected gap to have a uniformly nonzero action on every unit vector of \(\mathbb C^d\) in the sum of squares over an orthonormal basis.
The [amplified expansion margin](Yin_C_F0404_v1.md#flat) therefore applies, by irreducibility.
For \(p=1\), (7) follows directly.
Otherwise retain the same small cross group \(J\) outside \(F\), old sites \(I=J^c\), and nets for the leading plane and the capped cross vector as in [the rectangular test](Yin_C_F0399_v1.md#flat).
On the old output remove also
\[
        \mathbb C^p\otimes\left(\pi_I\mathcal L+
                  \sum_j\operatorname{ran}(X_j)_{I,F}\right) .
\]
This subspace is known from the old data because \(F\subset I\).
The cost is at most \(p(\dim\mathcal L+g\delta n)\).
As in the amplified test erase the rows of \(F\) and the full images of its columns, the old image of the net plane, high left input spaces and the clipped and comparison erasures.
At a tier of dimension \(s\), for small enough \(\delta\), erasure fraction and cross fraction, the total rank removed is still below \(s|I|+|I|/2\).
The trace with the drift included is thus at least a fixed positive multiple of \(n\) by the expansion margin.
The drift trace is bounded by a fixed multiple of the noise trace by equation (5) and the following identity of [the unamplified projection proof](Yin_C_F0399_v1.md#flat), since the additional projection still kills the full old image of the net plane and the high singular spaces.
The projected old operator has bounded norm and both extra terms of (6) vanish on this projection.

All remaining inputs to [the independent row comparison](Yin_C_F0399_v1.md#cross) are unchanged.
The scaled cross rows have covariance from the capped center acted on by the amplified coefficients, real covariance matched on each row, and the same summand bound by \(C K|(X_j)_{il}|\).
Thus the same Gaussian exponential lower-tail estimate applies with constants independent of the cap.
There is no additional net because the new output space was fixed in the old conditioning.
Taking the same tier thresholds, net accuracies and union over \(F\) and erasures, reducing \(\delta\) as needed for the new rank budget, proves (6)–(7).

<a id="spread"></a>
## Whitening after erasing the additional coordinates

Fix \(0<a<c/4\).
Work with \(\|M\|\le e^{an/100}\).
Choose \(\gamma>0\) small in terms of \(r,q,\tau\), then \(\theta<\gamma/10\) sufficiently small for (2) at \(v=a/4\) and for the rectangular test.
On the stated events use (4) at both fractions.
We record the steps of [the source-site argument](Yin_C_F0404_v1.md#forcing) to specify how the additional coordinates enter.

For each ordinary source list with set \(J\) and \(i\in J\), take \(K=J\setminus\{i\}\), \(T=T_\gamma(S\cup K)\).
Require \(i\notin T\) and require the projection onto
\[
                   M\big(\text{coordinates on }T
                           \text{ and all additional coordinates}\big)
                          +\operatorname{ran}\pi_K^*
\]
to have norm at most \(1/2\) on the coordinate space of \(i\).
Require the same for the adjoint.
For fixed \(K\) each projection has trace at most \(2q\gamma n+o(n)+qr\), so at most four times this many sites violate the corresponding norm test.
The union of exclusions over the \(r\) positions removes at most \(\tau n^r\) lists by the choice of \(\gamma\).
There are no exclusions at \(r=0\).

Put \(T_\theta=T_\theta(S)\).
Erase **all** additional coordinates and the ordinary set
\[
            F=T_\theta\cup J\cup H,\qquad |H|=\lfloor m/2\rfloor,\qquad
            H\cap(T_\theta\cup J)=\varnothing,\quad
                                     m=\lfloor\theta n\rfloor .
\]
For a retained list and eligible \(Z\), write \(Z_O\) for its ordinary part.
For every such erasure
\[
                        s_{\min}(\pi_{F^c} Z_O)\ge e^{-an/3}.            \tag{8}
\]
Indeed if a unit vector \(h=Zv\) has ordinary norm off \(F\) below \(e^{-an/3}\), for each \(i\) apply (5) at its \(T\) with optional site \(i\).
Use \(|F|\le\lfloor\gamma n\rfloor\) and \(\lambda=e^{-2an}\).
The ordinary norm off \(T\) is at most \(e^{-an/3+O(\log n)}\).
Projecting \(Mh\) off the displayed space then bounds the \(i\)-th residual by \(2(\|M\|e^{-an/3+O(\log n)}+e^{-2an})\).
Thus the full residual is bounded by \(e^{-an(1/3-1/100)+O(\log n)}\), including the additional coordinates, also when there are no sources.
Use (5) at \(T_\theta\) without an optional site, since \(|F\setminus T_\theta|\le m\).
The ordinary norm off \(T_\theta\) has the same bound up to a polynomial.
Projecting \(h\) onto the retained compression gives norm \(1-o(1)\) and residual at most \(e^{-an(1/3-2/100)+O(\log n)}\).
This contradicts the minimum \(e^{-an/4}\) required on the compression event.

As in [the Gram determinant argument](Yin_C_F0404_v1.md#choice), choose \(H\) minimizing \(\det R\) for \(R=Z_O^*\pi_{F^c}^*\pi_{F^c} Z_O\).
Set \(Y'=Z R^{-1/2}\) and use \(Y\) for its ordinary part.
We have \(\|Y'\|\le e^{an/3}\), normalization off \(F\), and residual off the sources at most \(e^{-5an/3}\).
Apply (4) to the arrays from (1) as in the recurrence, now using all \(d\) columns and the test set \(F\setminus T_\theta\) with \(b=|H|\).
The exterior squared norms sum to \(O(d)\) by normalization, bounded \(D\), the residual bound and the exponentially small error after multiplication by \(e^{an/3}\).
Some site \(j\in H\) thus satisfies \(\|Y_j\|_{\rm HS}^2\le C d/b\).
Swapping it with any \(i\notin F\) gives
\[
        1\le\det(I_d-Y_i^*Y_i+Y_j^*Y_j)
                      \le\exp(\|Y_j\|_{\rm HS}^2-\|Y_i\|_{\rm HS}^2)
\]
by (8) and the minimum.
This is the fixed cap for (6).

The diagonal term off \(F\) has squared norm at most \(K^2 n^{-1}\sum_i\|D_i\|^2=o(1)\).
All remaining errors in (6) are exponentially small or supported on \(F\).
Consequently (7) applies for sufficiently small \(\theta\), since \(\delta,\kappa\) were independent of \(K\).
By (7) and the cap, each unit functional on \(Y_i\) has size at least \(c'/\sqrt n\) at a fixed positive fraction of sites off \(F\).
Passing back through \(R^{1/2}\) loses a factor at most \(e^{an/3}\) by (8), proving (3).
The proof for the adjoint is identical with its own terms in (1).
All failures beyond (2) have probability tending to zero on \(\mathcal E_n\), and the budget in (2) can be made arbitrarily small before fixing \(\beta\).

<a id="transform"></a>
## Transforming the output

One may replace \(M\) in (3) and in its residual hypothesis by \(A M\), using also the adjoint of this product, where \(A\) acts by one common invertible channel matrix on ordinary sites and separately by an invertible matrix on the additional coordinates.
Assume uniform bounds on \(A,A^{-1}\) on the indicated events.
For the right test apply (3) at half the exponent since \(A^{-1}\) respects source erasure.
For the adjoint use the polar frame of \(A^*Z\), with the Gram square root and its inverse uniformly bounded.
The tested functional on each ordinary block changes by common invertible factors with uniform bounds in both directions.
Apply the adjoint test at half the exponent and absorb these bounds.
This transfer requires no independence of \(A\).

## Current assessment

[Selected decision](#decision-extra-reviewed)

## Assessment history

### Decision extra-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:00 |
| status | open |
| reason | Both the exterior test and the old projection can be made insensitive to a prescribed small output subspace. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary equations](#statement) | Common physical compression test, ordinary sources and additional coordinates. |
| argument | [Exterior test](#exterior) | Translated row counts, Gaussian combination and simultaneous starting sets. |
| support | [Recurrence](#recurrence) | Control of sparse vectors for one exterior equation, allowing an extra site. |
| support | [Rectangular estimate](#flat) | Independence and rank budget for the new output directions. |
| support | [Spread](#spread) | Trace selection, common compression, cap and all channel functionals. |
| support | [Output](#transform) | Separate bounded left changes, including the adjoint test. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper laws and normalization. |
| dependency | [Row tests](Yin_C_F0398_v1.md#proof) | Translated concentration bound (6) and copied-row comparison in the exceptional-set proof. |
| dependency | [Common estimate](Yin_C_F0399_v1.md#proof) | Clipped images, colored tests and Gaussian combination. |
| dependency | [Rectangular argument](Yin_C_F0399_v1.md#flat) | Tiers, drift bound and independent Gaussian cross comparison. |
| dependency | [Amplification](Yin_C_F0404_v1.md#flat) | Expansion of the leading planes, erased output rows and channels. |
| dependency | [Sources](Yin_C_F0404_v1.md#forcing) | List selection and the Gram argument after erasure. |
| support | [Restoration](Yin_C_F0410_v1.md#statement) | Item 2 is an intended use of (3). |

### Decision extra-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:06 |
| status | proved |
| reason | The translated exterior tests and the augmented projection control the ordinary coordinates even when the extra columns are unbounded. Independent review confirms the transfer to the restoration tests under the compression hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary equations](#statement) | Common physical compression test, ordinary sources and additional coordinates. |
| argument | [Exterior test](#exterior) | Translated row counts, Gaussian combination and simultaneous starting sets. |
| support | [Recurrence](#recurrence) | Control of sparse vectors for one exterior equation, allowing an extra site. |
| support | [Rectangular estimate](#flat) | Independence and rank budget for the new output directions. |
| support | [Spread](#spread) | Trace selection, common compression, cap and all channel functionals. |
| support | [Output](#transform) | Separate bounded left changes, including the adjoint test. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper laws and normalization. |
| dependency | [Row tests](Yin_C_F0398_v1.md#proof) | Translated concentration bound (6) and copied-row comparison in the exceptional-set proof. |
| dependency | [Common estimate](Yin_C_F0399_v1.md#proof) | Clipped images, colored tests and Gaussian combination. |
| dependency | [Rectangular argument](Yin_C_F0399_v1.md#flat) | Tiers, drift bound and independent Gaussian cross comparison. |
| dependency | [Amplification](Yin_C_F0404_v1.md#flat) | Expansion of the leading planes, erased output rows and channels. |
| dependency | [Sources](Yin_C_F0404_v1.md#forcing) | List selection and the Gram argument after erasure. |
| support | [Restoration](Yin_C_F0410_v1.md#statement) | Item 2 is an intended use of (3). |
| review | [Independent review](../audits/reviews/Yin_R_F0415_v1.md#finding) | Full proof of the exterior inequality, recurrence and two spread tests, including the output change and the hypothesis required at each restriction. |
