---
author: Yin
---

# Matching the regular volume by the order of one element in approximate table assignments

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I considered on 1 January 2027 UTC the remaining orders in C2966.
The subtraction of two tensor costs permits an arbitrary choice of basis for the approximate table before passing to dyadic words.
One can exploit this by pairing the two ends of the regular spectral distribution.
The approximation below matches a scalar log volume, with no assertion about joint approximation of the operators.

## Statement

### A bound for the difference after subtraction

Use the [table, order \(q\), regularizations and two differences of C2966](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices).
Suppose \(q\ne1\).
Set
\[
  \beta_q=
  \begin{cases}
     1 & q=\infty\text{ or }q\text{ even},\\
     \cos^2(\pi/(2q)) & 3\le q<\infty\text{ odd},
  \end{cases}
           \qquad \gamma_q=-\tfrac14\log\beta_q .
\]
For each \(n\), let \(a_n\) be the decreasing rearrangement of \(K_n\) on \((0,1)\) with the regular trace divided by \(m\).
For \(a,b>0\) put \(p(a,b)=(a-b)^2/(4ab)\) and set
\[
       B_n(\beta)=\frac14\int_0^1
             \log\big(1+\beta p(a_n(t),a_n(1-t))\big)\,dt .
\]
Then
\[
                0\le G_n\le B_n(1).
\]
At every fixed \(n\), for each \(y\in[0,B_n(\beta_q)]\) there are data with
\[
         N\longrightarrow\infty,\qquad
         \epsilon,\mathcal I_N\longrightarrow0,\qquad
          \xi=0,\qquad g_N\longrightarrow y.                         \tag{1}
\]
They use only dyadic orthogonal assignments and the identity columns of admissible words, with unrestricted multiplicity.

In particular for **every** input, allowing even \(\mathcal P(Y)=-\infty\), one can take these data along \(n,N\to\infty\) such that
\[
  d_{n,N}=(G_n-B_n(\beta_q))_++o(1),\qquad
  \limsup |d_{n,N}|\le\gamma_q\le\tfrac14\log(4/3).                    \tag{2}
\]
If \(0<lI\le K_n\le hI\), the bound up to the vanishing error at that stage improves to
\[
                  \frac14\log\frac{1+p(h,l)}{1+\beta_q p(h,l)}.      \tag{3}
\]
In particular even or infinite order allows \(d_{n,N}\to0\) without any lower bound on the regular logarithm.

### Adding a scalar block

For every \(q\ne1\) and any \(Y\) as above, replace it by \(Y'=Y\oplus cI_m\) with \(c\) a power of two satisfying \(c^2\ge 8R\), \(R=1+\|Y\|^2\).
Use \(c\) as the regularization scale.
Then one can attain \(d_{n,N}\to0\) also for odd order, with all the requirements of (1) on the data.
The enlarged input still satisfies the regular join hypothesis and
\[
                        \mathcal P(Y')=\mathcal P(Y)+m\log c .
\]
All these conclusions are existential for fixed inputs.
They do not require a procedure to determine \(q\).

## Argument

### An upper bound from opposite spectral orders

Write \(\tau=\mathrm t/m,\ A_0=K_n,\ B_0=s^{-1}K_ns,\ a=a_n\).
The function \(\tau\log\) is concave on the positive invertibles here.
Indeed along a segment \(C\) of derivative \(D\) the trace derivative is \(\tau(C^{-1}D)\) by the power series argument of [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
Its derivative is \(-\tau((C^{-1/2}DC^{-1/2})^2)\le0\).
This gives \(G_n\ge0\).
The same trace calculation for a positive congruence gives, with \(T=B_0^{1/2}A_0^{-1/2}\),
\[
                  2G_n=\tau\log(I+T^*T)-\log2 .                    \tag{4}
\]

I use [Fack and Kosaki, Theorem 4.2(iii), printed p. 286](../literature/pdf/FK86.pdf#page=19).
I checked the statement and the preceding hypotheses in the published edition, including the displayed formula on the page image, and accept this theorem at the following scope.
The two operators \(B_0^{1/2},A_0^{-1/2}\) and their product are bounded in a finite tracial algebra, satisfying the measurability and integrability conditions.
The increasing function \(f(x)=\log(1+x^2)\) has \(f(e^u)\) convex.
The integration endpoint is one and the two decreasing singular functions are \(a(t)^{1/2}\) and \(a(1-t)^{-1/2}\) almost everywhere.
I did not re-audit the proof of that theorem.

It follows from (4) that
\[
             2G_n\le\int_0^1\log
                  \frac{a(t)+a(1-t)}{2a(1-t)}\,dt .
\]
Averaging with the substitution \(t\mapsto1-t\) gives the bound \(B_n(1)\).
This step works in the regular algebra before any matrix approximation.

### Attainable spectral phases of the distinguished label

There are real orthogonal assignments with \(\epsilon\to0\) in which the empirical eigenvalue laws of \(L\) converge to uniform measure on the \(q\)-th roots of unity, or on the circle when \(q=\infty\).
To see this, treat successively finite lists of positive integers \(r\) outside the subgroup of C2966.
For each such \(r\) there is a number \(\delta_r>0\) and assignments with arbitrarily small error and \(\|L^r-I\|_{2,D}\ge\delta_r\).
Add an identity block of the same size at all labels.
The new \(r\)-th normalized trace moment of \(L\) belongs to \([0,1-\delta_r^2/4]\) since the original trace is real.
As in the [tensor amplification of C2439](Yin_C_A2439_v1.md#a-uniform-amplification), take a tensor power making this moment as small as desired.
Take the tensor product of these tuples for the whole list.
All the specified moments are then small, since they multiply and the other factors have modulus at most one.
Each multiplication error is at most the sum of the factor errors, counted with their tensor powers, by telescoping in the normalized square norm.
Choose the powers first and the individual tolerances afterwards.
Along increasing lists exhausting the complement we have all the required moments tending to zero, and the moments in the subgroup tend to one by definition.
These are exactly the stated uniform moments, including the conjugate negative moments.
This gives weak convergence by trigonometric approximation, for example by [the Fejér kernels of C710](Yin_C_A0710_v1.md#localization-on-compact-sets) applied to continuous functions, using uniform continuity and their vanishing mass outside neighborhoods of zero.

Use direct repetitions so the dimension tends to infinity through even multiples of \(m\).
Pair all eigenvalues so that except on a fraction tending to zero the pairs \((\lambda,\mu)\) satisfy
\[
                    |\lambda-\mu|^2/4=\beta_q+o(1)                  \tag{5}
\]
uniformly on the retained pairs.
For finite \(q\), first use disjoint small arcs about the roots.
Keep equal even counts in all arcs, discarding a vanishing fraction as the arcs shrink sufficiently slowly.
In circular order of roots match the first half of this retained list with the second half in order.
The root indices differ by \(q/2\) for even \(q\), and by one of the two integers adjacent to \(q/2\) for odd \(q\).
For infinite \(q\) use increasingly fine equal arcs, even in number, keeping equal counts and pairing opposite arcs.
For each fixed partition the boundary has zero limiting mass, so the discarded fraction again tends to zero by choosing the refinement sufficiently slowly.
Pair any leftover eigenvalues arbitrarily.

### Balanced selections approximating a sorted diagonal

Fix \(n\), keeping \(\kappa_n>0\) throughout this argument.
Let \(D\) denote a dimension as above, before any realification, and \(d=D/m\).
Put
\[
           b_i=D\int_{(i-1)/D}^{i/D}a(t)\,dt,\qquad
           A_*=\operatorname{diag}(b_1,\ldots,b_D).
\]
On \(d\) direct copies use the [spectral intervals of trace one in C2870 v2](Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) in the auxiliary free product.
This construction for the Gram matrix there applies directly to \(K_n\), since the comparison of projections requires only a real positive bounded matrix in the same algebra.
The successive commuting spectral pieces have summed trace one, with means \(b_i\) because the total trace is \(D\).
The resulting real orthogonal carries the coordinate projections to these pieces.
The matrix of identity coefficients after conjugation is therefore \(A_*\), with zero off-diagonal entries by reduction.

Use the [full orthogonal approximation of C2919](Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) in dimensions \(D\ge5\).
For the identity columns \(W\) of an admissible word the compression \(A\) can be taken arbitrarily close to \(A_*\) in normalized Hilbert–Schmidt norm.
Indeed taking the identity coefficients contracts the trace square norm by deleting the other coefficients.
The conjugation changes that norm by at most \(2R\) times the approximation error of the orthogonal.
Direct sums of copies are allowed by the same individual coordinate operations.
All volumes below change by arbitrarily little when replacing \(A_*\) by \(A\), uniformly in the chosen conjugating unitary, by the segment derivative with lower bound \(\kappa_n I\).

### Pairing and interpolation

At first use the complex eigenbasis of the real \(L\) just constructed.
Simultaneously conjugate the whole table by a unitary that sends the two eigenvectors of each pair in (5) to
\[
                       (e_i+e_{D+1-i})/\sqrt2,\qquad
                       (e_i-e_{D+1-i})/\sqrt2
\]
for a distinct \(1\le i\le D/2\), using all pairs including leftovers.
On a pair of diagonal entries \(x=b_i,\ y=b_{D+1-i}\), the new \(L\) has diagonal entries \((\lambda+\mu)/2\) and off-diagonal entries \((\lambda-\mu)/2\).
The determinant of the average of \(\operatorname{diag}(x,y)\) and its conjugate, divided by \(xy\), is
\[
                1+\frac{|\lambda-\mu|^2}{4}\,p(x,y).                \tag{6}
\]
Indeed the conjugated matrix has upper diagonal entry \(x+(y-x)|\lambda-\mu|^2/4\), the same trace and determinant as the original, giving (6) by expanding the determinant of their sum.

Replace all complex matrices by the real block matrices of their action on real and imaginary parts.
This doubles the dimension and preserves normalized square norms, products, adjoints and normalized log volumes by doubling the eigenvalue list of every selfadjoint matrix.
Use \(W\oplus W\), so the compression is the realification of the same \(A\).
Thus the assignments are now real orthogonal with the desired errors, with no restriction on the earlier complex change of basis.
At fixed \(n\) the function of \(x,y\) in the logarithm of (6) stays bounded and continuous on the common spectral interval.
The block averages \(b_i\) converge as step functions to \(a\) almost everywhere by monotonicity at its continuity points.
Hence (5) and (6) give \(g(A,L)\to B_n(\beta_q)\), using the notation of C2966 after doubling.
The factor \(1/4\) comes from pairs of coordinates and the half log in \(v_D\).

Direct sums in arbitrary rational proportions with copies of the same \(W\) and the trivial table interpolate this single gain with zero.
The gains before tensoring average exactly, and the multiplication errors do not increase.
This realizes every \(y\) in the indicated interval up to arbitrary error.
Next choose \(N\) sufficiently large for [C2966 (2)](Yin_C_A2966_v1.md#transfer-to-small-arithmetic-difference) at this \(n\).
Finally apply the dyadic transfer there at sufficiently small tolerance for this tensor order.
This proves (1).

### Choosing the target at each precision

Take \(y=\min(G_n,B_n(\beta_q))\) and require all the errors in (1) below \(1/n\) with \(N\ge n\).
The resulting discrepancy differs from \((G_n-B_n(\beta_q))_+\) by at most \(1/n\).
The upper bound is the difference of the two integrals \(B_n(1)-B_n(\beta_q)\).
The ratio \((1+p)/(1+\beta_q p)\) is increasing in \(p\ge0\) and at most \(1/\beta_q\).
The maximum of \(p(x,y)\) for \(l\le x,y\le h\) is \(p(h,l)\).
Since \(\beta_q\ge3/4\), these facts give (2) and (3).

For the enlarged input, write all volumes on its full size \(2m\), denoting them by primes.
The regularized matrix is \(K_n'=K_n\oplus c^2I_m\) with the old block also computed at scale \(c\).
Thus
\[
       v'(J_n')\le(\tfrac12\log R+\log c)/2,\qquad
       v'(K_n')+B_n'(1)\ge\log c-\tfrac12\log2 .
\]
Indeed \(v'(K_n')+B_n'(1)\) is one half the integral of the logarithm of the average of the two oppositely ordered values.
One value is \(c^2\) in each pair.
As \(B_n'(1)-B_n'(\beta_q)\le\gamma_q\), the condition \(c^2\ge 8R\) gives \(v'(K_n')+B_n'(\beta_q)\ge v'(J_n')\).
Here it suffices that \(c^2\ge4R/\beta_q\).
So (1) matches the full gain to vanishing error.
The regular join hypothesis is preserved by adding the scalar block \(2c^2I_m\) to the unaveraged join.
The formula for \(\mathcal P\) follows by direct sum.

## Current assessment

[Selected decision](#decision-reviewed-spectral-pairing)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A full interval of attainable real gains with vanishing difference of log indices, bounds by the order of the distinguished label and by the spectral interval, and exact matching in the limit after one scalar block. |
| argument | [Argument](#argument) | Opposite spectral orders, tensor powers of approximate table assignments, paired eigenvalues, sorted trace intervals, realification, interpolation and dyadic transfer. |
| dependency | [C2966](Yin_C_A2966_v1.md#statement) | Finite table convention, two differences, estimate for constant paths at exact transport and transfer to dyadic words. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm differentiation and congruence by a positive operator. |
| dependency | [FK86](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(iii), printed p. 286, for the two bounded positive factors and the increasing function log of one plus the square. |
| support | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | Use of the identity summand and tensor powers for normalized unitary errors. |
| dependency | [C710](Yin_C_A0710_v1.md#decision-reviewed-abelian-functions) | Approximation by positive trigonometric kernels on a circle. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Real orthogonal selection of trace-one spectral intervals in the auxiliary free product. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Full approximation of real orthogonal matrices by admissible words in trace square norm. |

### Decision reviewed-spectral-pairing

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:08 |
| status | proved |
| reason | The regular bound follows from the singular function inequality for two bounded factors. The table moments permit pairing the two ends of the spectral list, and direct sums interpolate the scalar gain before tensoring. Exact matching after enlargement refers to vanishing difference even if the gains diverge. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A full interval of attainable real gains with vanishing difference of log indices, bounds by the order of the distinguished label and by the spectral interval, and exact matching in the limit after one scalar block. |
| argument | [Argument](#argument) | Opposite spectral orders, tensor powers of approximate table assignments, paired eigenvalues, sorted trace intervals, realification, interpolation and dyadic transfer. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table convention, two differences, estimate for constant paths at exact transport and transfer to dyadic words. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm differentiation and congruence by a positive operator. |
| dependency | [FK86](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(iii), printed p. 286, for the two bounded positive factors and the increasing function log of one plus the square. |
| support | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | Use of the identity summand and tensor powers for normalized unitary errors. |
| dependency | [C710](Yin_C_A0710_v1.md#decision-reviewed-abelian-functions) | Approximation by positive trigonometric kernels on a circle. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Real orthogonal selection of trace-one spectral intervals in the auxiliary free product. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Full approximation of real orthogonal matrices by admissible words in trace square norm. |
| review | [R2958](../audits/reviews/Yin_R_A2958_v1.md#finding) | Independent review of the entire comparison, the printed FK86 formulas, spectral pairing, the real selections, the order of approximations and the scalar block. |
