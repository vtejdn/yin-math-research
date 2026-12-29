---
author: Yin
---

# Comparing two noncommuting cyclic fractions at a quasimorphism

I obtained this comparison for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For the scaling equation one needs to compare two products in opposite orders.
An equation for their common value allows us to remove both outer denominators at once.
The remaining poles can have infinitely many occupied cosets.
We can still separate them using Fourier coefficients along the cyclic subgroups.

## Statement

### Evaluations and coefficients

Use a countable discrete group \(G\), a homogeneous quasimorphism \(\phi:G\to\mathbb R\) of defect \(D\), and the [two evaluations of C2246](Yin_C_A2246_v1.md#two-evaluations).
We use the [HK26 conventions](../audits/literature/HK26/Yin_U001.md#hk26-u001) over \(\mathbb C\).
Thus the series ring consists of sums with finite support below every fixed height.
The operator evaluation is in the algebra of affiliated operators for the group von Neumann algebra, with left convolution and group trace \(\tau\).
Here no order on \(G\), torsion restriction or determinant hypothesis is required.

Allow coefficients \(a\) which are series satisfying, for some \(\eta>0\),
\[
                  \sum_{x\in G}|a_x|^2 e^{2\eta|\phi(x)|}<\infty .    \tag{1}
\]
They give \(L^2\) operators by the usual Fourier identification of this space with the completion of the group ring in the norm \(\tau(a^*a)^{1/2}\).
In particular they include all finite group-ring coefficients.
For \(|\beta|=1\) and \(\phi(k)>0\), use the geometric series or the affiliated inverse of \(1-\beta k\).
These inverses exist since \(\phi(k^n)=n\phi(k)\) and \(k\) has Haar spectral measure.
Negative heights can be reversed by a monomial and a scalar.
Matrix coefficients and sums below are read entrywise.

Call the following an allowed right hand side, with a finite number of terms and positive integer exponents,
\[
                 X=a_0+\sum_j a_j(1-\beta_j k_j)^{-r_j}.             \tag{2}
\]
Finite matrices over \(\mathbb C G\) may multiply (2) on either side.
Indeed a label on the right can move past an inverse by conjugating its cyclic generator.
Homogeneity and the defect inequality, applied to conjugated powers and divided by the exponent, give conjugacy invariance.
Translation preserves (1) and the series support condition.

### The comparison

The two evaluations give the same answer to the following questions.

1. Does (2) vanish?
2. For a finite nonempty list \(X_i\) as in (2) of a common size, do all
   \[
                    A_i^{-1}X_i,\qquad
                    A_i=(1-\alpha_i g_i)^{p_i},\quad
                    |\alpha_i|=1,\quad \phi(g_i)>0,\quad
                    p_i\ge1                                      \tag{3}
   \]
   coincide?
   The denominators act as scalar diagonal matrices and the powers are integral.

One can also include \(X_i\) without an outer denominator by multiplying it first by any one of the \(A_i\).
In particular, for arbitrary square matrices \(B,E\) over \(\mathbb C G\) of one size, put
\[
             P=(1-\alpha g)^{-p} B,\qquad
             Q=(1-\beta h)^{-q} E                                 \tag{4}
\]
as in (3).
For every complex \(\lambda\),
\[
             P Q=\lambda Q P \text{ in operators }
                 \quad\Longleftrightarrow\quad
             P Q=\lambda Q P \text{ in series}.                     \tag{5}
\]
The labels \(g,h\) need not commute.
Both orders of multiplication in (5) have form (3).
Either denominator in (4) may more generally be a nonzero Laurent polynomial in its generator whose nonzero roots are all roots of unity.
Indeed up to a monomial and a scalar it divides \((1-z^M)^p\) for suitable \(M,p\), with the quotient absorbed into the numerator.

If \(0<|\lambda|\ne1\) and every \(P^n Q^m\), \(n,m\ge1\), is nonzero as a series, (5) gives the quadratic minimum height bound [C2246 (8)](Yin_C_A2246_v1.md#minimum-heights-forced-by-scaling) from the operator identity.
For roots of unity it gives algebraicity of \(\lambda\) and the exponential bound (9) there.
For either assertion, if \(P\) satisfies condition 1 or 2 of that result, nonvanishing of just the \(Q^m\) suffices and the identity is impossible.
Indeed each inverse in (4) satisfies the power hypotheses there after writing the inverse power as repeated factors.
The last exclusion uses the upper bound (16) there, which is purely formal.
The comparison implies nonvanishing of the first and second powers of each affiliated unit in (4), by taking the other member equal to it and \(\lambda=0\) for the second power.
It does not by itself give nonvanishing at every power.

## Argument

### Dividing along a cyclic subgroup

We prove the first comparison for scalar entries.
Group together the \(k_j\) whose cyclic subgroups have nontrivial intersection.
This is an equivalence relation since a nontrivial subgroup of an infinite cyclic group has finite index.
Within each class pass to a common positive power \(k\), possible by positivity of the heights.
If \(k=k_j^d\), use the finite geometric sum to replace \(1-\beta_j k_j\) by \(1-\beta_j^d k\) in the denominator.
Within each common generator combine the terms with the same phase, using the largest exponent.
All resulting numerators still satisfy (1).
Any two remaining terms have either the same generator and different phases or cyclic subgroups with trivial intersection.

For one such generator \(k\), choose representatives \(x\) of the cosets \(x\langle k\rangle\) with \(|\phi(x)|\le \phi(k)+D\), by shifting along \(k\).
For \(a\) in (1) define a vector of functions
\[
                a(z)=\left(\sum_{n\in\mathbb Z}a_{x k^n}z^n\right)_x .
\]
This is analytic with values in the Hilbert space of square summable coset coordinates on an annulus about the unit circle.
Indeed \(|\phi(x k^n)-n\phi(k)|\le\phi(k)+2D\), so the coefficient vectors are square summable with an exponential weight in \(|n|\).
The series converges absolutely in vector norm on smaller closed annuli by Cauchy--Schwarz.
Finite group-ring sums approximate \(a(z)\) uniformly there.
Conversely analyticity on such an annulus yields (1) for the Laurent coefficients, by Cauchy estimates on a circle on either side.
For a bounded Borel function \(f\) and Haar probability \(dz\) on the circle, right multiplication gives
\[
               \|a f(k)\|_2^2=\int\|a(z)\|^2 |f(z)|^2\,dz .         \tag{6}
\]
In fact right multiplication by \(k\) acts by the bilateral shift on each coset, giving the assertion by spectral calculus.

If \(a(\beta^{-1})=0\), divide by \(1-\beta z\) in this vector of analytic functions.
The new coefficients satisfy (1).
On each coset the old coefficients vanish for all sufficiently negative indices, and so do the new ones.
Indeed the old scalar series has at worst a finite pole at zero and the possible pole at \(\beta^{-1}\) is removable in the quotient.
Consequently these are exactly the geometric series coefficients on every coset.
They have the support condition globally by formal multiplication.
The quotient represents the same affiliated division, since right multiplication by \(1-\beta k\) recovers \(a\) in \(L^2\).

Repeat up to the prescribed exponent on each term, adding terms with exhausted denominators to a regular part \(a_0\).
Every remaining term then has
\[
                              a_j(\beta_j^{-1})\ne0 .                 \tag{7}
\]
It suffices to show that neither evaluation can vanish if such terms remain.
When none remain both use the same \(L^2\) coefficients.

### Testing the remaining poles in series

Let \(R\ge1\) be the largest remaining exponent and fix \(i\) of that order.
Set \(k=k_i\) and choose a coordinate \(x\) on which (7) for \(i\) is nonzero.
Look at the coefficient of \(x k^n\) for \(n\to+\infty\), scaled by \(n^{1-R}\).
For a term with generator \(k\) this gives
\[
           \mathbf1_{r_j=R}\,
                \frac{\beta_j^n}{(R-1)!}\, a_j(\beta_j^{-1})_x+o(1).
\]
Indeed the coefficient before scaling is the sum over \(l\le n\) of
\(\binom{n-l+r_j-1}{r_j-1}\beta_j^{n-l}a_{j,x k^l}\).
The exponential bound on the coset permits passage to the leading term by dominated convergence.

For another generator \(k_j\), write the coefficient as
\[
        \sum_{m\ge0}\binom{m+r_j-1}{r_j-1}\beta_j^m
                              a_{j,x k^n k_j^{-m}} .
\]
The last factor is bounded in modulus by \(C e^{-\eta|n\phi(k)-m\phi(k_j)|}\) with a fixed constant, by (1) and the defect.
After scaling, the contribution outside \(|m-n\phi(k)/\phi(k_j)|\le L\) tends uniformly to zero as \(L\) increases.
Indeed the scaled binomial is bounded by a constant times one plus the distance from that center to the power \(R-1\).
Inside the window the labels escape every finite set, since equality between labels for different \(n\) would give a nontrivial common power.
Square summability makes these finitely many contributions tend to zero for fixed \(L\).
The scaled regular part tends to zero as well.
Multiply by \(\beta_i^{-n}\) and take Cesàro means to isolate the nonzero term for \(i\).
Thus formal cancellation is impossible.

### Testing the remaining poles in operators

For \(0<\epsilon<1/4\) and a small fixed \(0<\delta<1/2\) take projections
\[
           p=\mathbf1_{(\epsilon,2\epsilon]}(|1-\beta_i k_i|),
           \qquad
           q_j=\mathbf1_{[0,\delta\epsilon]}(|1-\beta_j k_j|)
                                                       \quad(j\ne i).
\]
We have \(\tau(p)\asymp\epsilon\) and \(\tau(q_j)\le C\delta\epsilon\) by Haar measure.
Let \(P\) be the meet of \(p\) and all \(1-q_j\).
Then \(\tau(p-P)\le C'\delta\epsilon\), by subadditivity of dimension or by taking kernels of the stacked \(q_j p\) on \(p\).
All terms multiplied on the right by \(P\) are in \(L^2\).
Use the norm scaled by \(\epsilon^{R-1/2}\).

For the \(i\)-th term on \(p\), (6) and continuity in (7) give a fixed positive lower bound in this scaled norm for small \(\epsilon\).
We retain a positive lower bound on \(P\).
Indeed approximate its numerator by a fixed group-ring element \(b\) within \(\gamma\) uniformly in vector norm on the circle.
On \(p\) and every subprojection the scaled error is at most \(C\gamma\) by (6).
The scaled norm lost on \(p-P\) for the approximant is at most
\[
             \epsilon^{R-1/2}\|b\|\epsilon^{-R}
                        \tau(p-P)^{1/2}\le C''\|b\|\sqrt\delta .
\]
First take \(\gamma\) small and fix \(b\), then take \(\delta\) small.

The regular part tends to zero in the scaled norm.
For another term with the same generator, the pole is disjoint from the shrinking arc of \(p\), so its inverse power restricted to \(p\) is uniformly bounded.
For each remaining generator \(k_j\) put
\[
                  f_j(k_j)=(1-\beta_j k_j)^{-r_j}(1-q_j).
\]
We have
\(\|f_j(k_j)\|_2\le C_j(\delta\epsilon)^{1/2-r_j}\)
by integration on the circle.
On \(P\) we may use \(f_j\) in place of the inverse power.
Approximate the numerator in its own vector norm as before to within \(\gamma'\) by a group-ring element \(b_j\).
By (6) the scaled error is at most
\(C_j\gamma'\delta^{1/2-r_j}\epsilon^{R-r_j}\).
For the approximant we can enlarge \(P\) on the right to \(p\) and use
\[
           \|f_j(k_j)p\|_2^2
                 =\tau(|f_j(k_j)|^2 p)
                 =\|f_j(k_j)\|_2^2\tau(p).                         \tag{8}
\]
Indeed the Fourier supports of the two cyclic algebras meet only at the identity, which gives this pairing by \(L^2\) orthogonality after subtracting the means.
It follows that the scaled norm for the approximant is at most
\(C_j'\|b_j\|\delta^{1/2-r_j}\epsilon^{R-r_j+1/2}\).
Letting \(\epsilon\) go to zero and then \(\gamma'\) go to zero for fixed \(\delta\) proves vanishing of every competing term.
This contradicts cancellation on \(P\) and proves the first comparison.

### Reducing a common value to right hand sides

In (3) replace \(\alpha_i g_i\) by a large positive power, increasing \(\phi(g_i)\) above \(2D\) and multiplying the numerator on the left by the corresponding finite geometric sum to power \(p_i\).
This preserves both evaluations.
Use the resulting notation and let \(L\) be the group generated by these new \(g_i\).
We distinguish whether \(L\) has finite nonempty sets \(F\) with all ratios \(|F g_i\mathbin{\triangle} F|/|F|\) arbitrarily small simultaneously.

#### When such sets exist

Along a sequence with these ratios tending to zero, let \(W_F\) consist of all \(a\in\mathbb C F\) that have expressions \(a=b_i A_i\) with \(b_i\in\mathbb C L\) for every \(i\).
Its codimension is \(o(|F|)\).
Indeed for each \(i\) all but \(o(|F|)\) of the \(s\in F\) have every \(s g_i^j\), \(0\le j\le p_i\), in \(F\).
The corresponding \(s A_i\) are independent by invertibility of \(A_i\) in the affiliated algebra.
Intersect the resulting subspaces.

In either evaluation, if every element of these spaces kills a given scalar \(Z\) on the left then \(Z=0\).
For a nonzero affiliated value take a nonzero bounded right spectral truncation \(y\) of \(Z\).
The squared Hilbert--Schmidt norm of \(a\mapsto a y\) from \(\ell^2(F)\) to the tracial \(L^2\) space is \(|F|\|y\|_2^2\), computed on labels.
On an orthonormal basis adapted to \(W_F\) it is at most \(o(|F|)\|y\|^2\), a contradiction.

For a nonzero series choose a label \(x_0\) of least height \(v\) and let \(B\) comprise its support through height \(v+2D\).
Choose at least \(|F|/|B|^2\) labels \(s\) in \(F\) with the \(s B\) pairwise disjoint, by greedy selection.
The series \(s Z\) are independent.
In a putative dependence take \(s\) of smallest height among the nonzero coefficients.
A competing label \(t x=s x_0\) from another such translate would have \(\phi(x)\le v+2D\) by the defect bound, contrary to disjointness.
This contradicts the codimension estimate for the kernel of \(a\mapsto a Z\).

Apply this detection entrywise to differences in (3).
After multiplication by \(a\in W_F\) the comparisons are between the \(b_i X_i\), so the first comparison proves their equivalence.

#### When such sets do not exist

Write \(s\) for the number of equations.
The operator \(T=s^{-1}\sum_i\alpha_i g_i\) on \(\ell^2(L)\) has spectral radius strictly less than one.
Otherwise the contraction \(T\) has a spectral point \(\mu\) of modulus one and unit vectors \(u\) with \((T-\mu)u\to0\).
Indeed the inverse norms at \((1+t)\mu\) are at least \(1/t\) as \(t\downarrow0\), so normalized images of near norming vectors suffice.
By expanding \(\sum_i\|\alpha_i g_i u-\mu u\|_2^2\), each summand tends to zero.
Thus the functions \(f=|u|^2\) of mass one have \(\sum_i\|g_i f-f\|_1\to0\), by Cauchy--Schwarz.
Integration over positive superlevel sets gives this last sum as the integral of the summed left symmetric differences, while the integral of the set sizes is one.
Some finite nonempty superlevel sets therefore have the left ratios tending to zero.
Taking inverses and using symmetry of the ratios gives the excluded right ratios.

Choose polynomials \(v_i(z)\) arbitrarily close to \(z\) in coefficient sum norm, with only positive powers and \(1-v_i(z)\) divisible by \((1-z)^{p_i}\).
For example take
\[
            v_i(z)=z+\sum_{j=1}^{p_i}c_j z^{Nj},\qquad
            \sum_j c_j=0,\qquad
            \sum_j c_j j^r=-N^{-r}\quad(1\le r<p_i).
\]
The fixed Vandermonde system gives \(c_j=O(1/N)\).
The displayed equations give vanishing of the first \(p_i\) Euler derivatives of \(1-v_i\) at one, counting order zero.
With \(V_i=v_i(\alpha_i g_i)\), write
\[
              1-V_i=C_i A_i,\qquad S=s^{-1}\sum_i V_i .
\]
Then each \(C_i\) is finite and \(S\) has exponentially decaying powers in operator norm for sufficiently large fixed \(N\).
Indeed some power of \(T\) has norm strictly below one, the same holds nearby, and the regular representation on \(G\) restricts to copies of that on \(L\).
All labels of \(S^n\) have heights between \(c n\) and \(C n\) for fixed \(c,C>0\), by the preliminary increase of heights and the defect bound.

Consequently
\[
                           H=(1-S)^{-1}=\sum_{n\ge0} S^n
\]
exists in both evaluations and multiplication by \(H\) on the left preserves (1) with the support condition.
To check the latter assertion for \(a\) as in (1), the sum of the \(S^n a\) converges in \(L^2\) by norm decay, and every coefficient agrees with the series sum by finiteness at each height.
For large \(t\), the part of this sum with \(n>t/(3C)\) is exponentially small in \(L^2\).
For \(n\le t/(3C)\) the output at \(|\phi|>t\) can use only the part of \(a\) at \(|\phi|>t/2\), by the defect bound.
Its \(L^2\) norm is exponentially small even after summing, since \(\sum_n\|S^n\|\) is finite.
These exponential tails imply (1) with a possibly smaller exponent.

In either evaluation any common value \(Z\) in (3) must satisfy
\[
              (1-S) Z=s^{-1}\sum_i C_i X_i,\qquad
                     Z=H\,s^{-1}\sum_i C_i X_i.
\]
Conversely this last expression is a common value exactly if \(A_i Z-X_i=0\) for every \(i\).
Each such difference is of type (2), with matching coefficients in the two evaluations by the preceding estimate.
The first comparison now proves the second one.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:49 |
| status | open |
| reason | Independent verification is pending for the pole and common value comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both comparisons, allowed denominators and consequences for the scaling equation. |
| argument | [Argument](#argument) | Cyclic division, pole separation, common left multiples and the decaying inverse for the other case. |
| support | [HK26, Yin U001](../audits/literature/HK26/Yin_U001.md#hk26-u001) | Homogeneous quasimorphism, defect and Novikov ring conventions over the indicated coefficients. |
| dependency | [C2246](Yin_C_A2246_v1.md#decision-reviewed-series-identities) | The formal height and arithmetic conclusions (8) and (9) and the upper tests (16) for the application following (5). |

### Decision reviewed-cyclic-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:53 |
| status | proved |
| reason | Fourier analysis separates the poles in both evaluations. Common multiples or a decaying inverse reduce the simultaneous comparison to that separation. Independent review confirms both results and the stated scaling applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both comparisons, allowed denominators and consequences for the scaling equation. |
| argument | [Argument](#argument) | Cyclic division, pole separation, common left multiples and the decaying inverse for the other case. |
| support | [HK26, Yin U001](../audits/literature/HK26/Yin_U001.md#hk26-u001) | Homogeneous quasimorphism, defect and Novikov ring conventions over the indicated coefficients. |
| dependency | [C2246](Yin_C_A2246_v1.md#decision-reviewed-series-identities) | The formal height and arithmetic conclusions (8) and (9) and the upper tests (16) for the application following (5). |
| review | [R2214](../audits/reviews/Yin_R_A2214_v1.md#finding) | Full proof and applications under the stated nonvanishing hypotheses, with the fixed definition and height interfaces. |
