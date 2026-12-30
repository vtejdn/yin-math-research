---
author: Yin
---

# Stationary principal submatrices with a lower spectral bound

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) I wanted a common bounded right inverse after selecting rows on an arbitrary group.
I obtained the following result on 30 December 2026 UTC.

The lower bound agrees with the finite principal submatrix estimate obtained by applying [Ravichandran, Proposition 3.4](../audits/literature/Rav20/readme.md#yin) to the negative of a matrix.
The finite argument deletes one coordinate at a time.
On an infinite set we delete many coordinates at once according to the diagonal of an inverse.
A temporary positive correction keeps this inverse bounded.
The total trace of the corrections tends to zero.

## Statement

Let \(G\) be a countable discrete group with sites \(I=G\times\{1,\ldots,k\}\), \(k\ge1\).
Use random operators on \(\ell^2(I)\) with jointly stationary law under right translations.
Write
\[
           \tau T=\frac1k\sum_{j=1}^k
              \mathbb E\langle \delta_{(1,j)},T\delta_{(1,j)}\rangle .
\]
A selection is a random diagonal projection and its density is its trace.
We allow a joint law extending the given one.
The densities are expectations, also for finite groups and for laws with several ergodic components.

Let \(F\) be a selection of density \(d>0\) and \(S=FSF\) a uniformly bounded selfadjoint operator.
Fix \(a\in\mathbb R\) such that \(S-aF\ge\epsilon F\) almost surely for some \(\epsilon>0\).
All corner inverses are taken on the range of the indicated projection and extended by zero.
Set
\[
             f_0=\tau (S-aF)^{-1}_{F},\qquad
             b_p=a+\frac{d-p}{f_0}\qquad (0<p\le d).
\]
Then there are nested stationary selections \(E_p\le F\), increasing in \(p\), with \(E_d=F\), satisfying
\[
 \boxed{\quad \tau E_p=p,\qquad
             E_p S E_p\ge b_p E_p\quad (0<p\le d).\quad}               \tag{1}
\]
The inequalities hold simultaneously almost surely.
At each fixed \(p\) one also has
\[
       \tau\big(E_p S E_p-b_p E_p\big)^{-1}_{E_p}\le f_0 .           \tag{2}
\]
Here (2) uses spectral integration of \(1/x\) in the corner, counting zero as \(+\infty\), and does not require bounded invertibility at \(b_p\).

In particular for \(0\le S\le F\) let \(\rho=\tau S/d>0\).
For each \(0<c<\rho\) there is a selection \(E\le F\) of density \(cd\) with
\[
             E S E\ \ge\
       \left(\sqrt{\rho(1-c)}-\sqrt{c(1-\rho)}\right)^2 E.            \tag{3}
\]
The optimizing choice of \(a\) here can depend on \(c\).
For \(c=\rho/4\) the bound is at least \(\rho/4\).

## Argument

### One deletion

Use the stationary trace algebra of [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds), dividing its trace by the number of types.
We may use the joint field of entries as the probability space and include independent arrays of uniform random variables.
The bounded operators constructed by corner inversions and continuous spectral functions are measurable and covariant.
All trace estimates use the same normalization on smaller corners.

Fix a minimum density \(p_*>0\) less than \(d\).
Choose \(M\ge\epsilon\) with \(S-aF\le MF\) and fix \(0<\eta<\epsilon\).
At the beginning take \(E=F\), \(b=a\), \(K=0\).
At each step we have a positive correction \(K=EKE\) with
\[
        B=ESE+K,\qquad
        \eta E\le B-bE\le M E,\qquad
        R=(B-bE)^{-1}_{E},\qquad f=\tau R .
\]
Thus \(f\ge p_*/M\) while the density is at least \(p_*\).

For a small step \(h>0\) reduce the density by \(h\) without going below \(p_*\).
Take \(hM/p_*\le\eta/2\) and write \(\Delta=h/f\).
Conditionally on the current operators delete the sites independently with probabilities
\[
                         \Delta R_{ii}\qquad(i\in I).
\]
They are at most \(1/2\), and zero off \(E\).
For the projection \(D\) onto the deleted sites, \(\tau D=h\).
Set \(E'=E-D\), \(C=E'BE'\), and \(R'=(C-bE')^{-1}_{E'}\).
Then
\[
        R'=R-RD(DRD)^{-1}_D DR\le R .                               \tag{4}
\]
Indeed the difference on the right annihilates \(D\) on both sides and left multiplication by \(E'(B-bE)\) gives \(E'\).

Let \(J\) be the diagonal of \(R\).
In the trace square norm \(\|X\|_2^2=\tau X^*X\) we have
\[
  \|D(R-J)D\|_2^2
       \le(\Delta/\eta)^2 \|R\|_2^2,\qquad
  \|DR^2D\|_2\le\eta^{-2}\sqrt h .
\]
The first bound uses the product of two conditional deletion probabilities for every pair of distinct sites in a column.
Both \(DRD\) and \(DJD\) dominate \(M^{-1}D\).
Consequently their corner inverses differ in trace square norm by at most \(M^2\|D(R-J)D\|_2\).
In (4) take the trace, cycle the factors and replace the inverse by the diagonal inverse.
Cauchy–Schwarz gives
\[
 \begin{split}
        f-\tau R'
          &=\tau\big((DJD)^{-1}_D DR^2D\big)+O_\eta(h^{3/2})\\
          &=\Delta\,\tau R^2+O_\eta(h^{3/2}).                         \tag{5}
 \end{split}
\]
For the last identity the conditional probability cancels the diagonal inverse at every site in \(E\).
Constants here and below can also depend on \(M,p_*\), uniformly over all steps and laws.

### Shifting the lower bound

Increase \(b\) to \(b'=b+\Delta\).
We have
\[
 \tau(C-b'E')^{-1}_{E'}
     \le \tau R'+\Delta \tau (R')^2+2\Delta^2\eta^{-3}
     \le f+O_\eta(h^{3/2}).
\]
The scalar expansion uses \(\Delta/\eta\le1/2\).
The second inequality follows from (5) and
\(\tau (R')^2\le\tau R^2\) by (4) and trace positivity on products of positive operators.

To restore the gap \(\eta\) put
\[
       W=((b'+\eta)E'-C)_+,\qquad K'=E'KE'+W .
\]
This raises the lower part of the spectrum in the corner to \(b'+\eta\), so the inverse trace can only decrease.
The upper bound \(M\) on the shifted operator is preserved, since \(C-b'E'\le(M-\Delta)E'\) and \(\eta\le M\).
Thus the next \(f\) is at most \(f+O_\eta(h^{3/2})\).
Moreover \(W\le\Delta E'\), and on its support \(R'\) has values at least \(1/(\eta+\Delta)\).
By (4),
\[
             \tau K'\le\tau K+\Delta(\eta+\Delta)f
                        \le\tau K+h(\eta+hM/p_*).                     \tag{6}
\]

### Simultaneous limits

Take finitely many target densities including \(p_*\) and partition the decrease from \(d\) to \(p_*\) into steps of maximum length \(u\) hitting all targets.
The accumulated upper error in \(f\) is at most \(C_\eta\sqrt u\).
Since each shift is \(h/f\), at density \(p\) we now have
\[
       b\ge a+\frac{d-p}{f_0+C_\eta\sqrt u},\qquad
       \tau K\le\eta+u M/p_* .
\]
Here \(d\le1\).
First choose \(\eta\) small and then the mesh sufficiently fine.

Exhaust a countable dense subset of \((0,d)\) by finite lists, with \(p_*\) the smallest entry of the current list.
At stage \(j\) make \(C_\eta\sqrt u\) and \(\eta+u M/p_*\) at most \(1/j\), including the possible dependence of the constant on the list.
Take a subsequential limit of the joint laws of the original field and the diagonal bits at the target densities.
Ignore missing entries on initial lists, or fill them by repeating an adjacent selection.
The entries of \(S\) lie in a product of compact disks, and the bound on the operator is closed by testing finite vectors.
All the coordinates form a compact metrizable space.
The limit preserves the original marginal, stationarity, nesting and expected densities.

At every fixed target the expected diagonal of \(K\) at any one site is at most \(k/j\) by stationarity and positivity.
Cauchy–Schwarz bounds the expected absolute value of any entry by the same quantity.
Thus on fixed finite vectors the contribution of \(K\) tends to zero in mean.
The finite vector inequalities pass to the limit with \(b_p\) in place of \(b\), since the deterministic lower bound on \(b\) tends to \(b_p\).
For instance the expectation of the negative part of the uncorrected quadratic form at that lower bound tends to zero.
Use a countable dense set of finite vectors to get (1).

For (2), put \(V=E_p S E_p-b_p E_p\).
The inverse quadratic form at a site \(i\) is
\[
   \sup_z \Big(2\operatorname{Re}\langle\delta_i,E_p z\rangle
                                      -\langle z,Vz\rangle\Big) ,
\]
where \(z\) runs through a countable dense set of finite vectors including zero.
This follows by first replacing \(V\) by \(V+\lambda E_p\) with \(\lambda>0\), completing the square on the corner, then decreasing \(\lambda\) to zero.
It includes infinite values on the kernel.
Take any finite maximum inside the supremum.
At stage \(j\) use the deterministic lower bound on \(b\) in place of \(b_p\).
With the correction added, the averaged maximum over the root types is at most \(f_0+1/j\) by the inverse trace bound, as the actual shift \(b\) can be larger.
Removing the correction costs \(o(1)\) by the finite vector estimate.
The uncorrected finite maxima are bounded continuous functions of the entries and bits for the limiting shift, so their limiting average is at most \(f_0\).
Increasing the finite list proves (2).

For every remaining \(p<d\) take the union of selections below it on the dense set.
This has density \(p\) by monotone convergence and gives a simultaneous stationary nested family.
Finite vector tests pass along increasing sequences by pointwise convergence of the bits, with (2) following again by finite maxima.
At \(d\) both claims hold for \(F\) itself.

### Positive contractions

Choose \(a=-t\), \(t>0\).
The chord bound on \(1/(x+t)\) for \(0\le x\le1\) gives
\[
       f_0\le d\left(\frac{1-\rho}{t}+\frac{\rho}{1+t}\right).
\]
Thus at \(p=cd\), (1) gives at least
\[
             \frac{t(\rho-c-ct)}{1-\rho+t}.
\]
For \(\rho<1\) substitute \(t=\sqrt{\rho(1-\rho)(1-c)/c}-(1-\rho)>0\) to obtain (3).
For \(\rho=1\), faithfulness gives \(S=F\), which suffices for (3) on any selection of the desired density.
Finally \(2\sqrt{1-\rho/4}\ge 1+\sqrt{1-\rho}\) by squaring, giving the last assertion.

For this comparison I checked the local work on ordered cuts, tensor powers and stationary operators, the local literature on paving, and the public ACME discovery search recorded in [C2516](Yin_C_A2516_v1.md#argument) on 30 December 2026 UTC.
I searched for invariant restricted invertibility, Riesz sequences, paving, and principal submatrix bounds using a resolvent.
The finite comparison is identified above.
The construction of the stationary law and all estimates here are independent of any finite dimensional selection theorem.

## Current assessment

[Selected decision](#decision-reviewed-stationary-selections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The whole nested family, the bound in each corner with zero counted, and the positive contraction corollary. |
| argument | [Argument](#argument) | Independent thinning, the trace estimate on the inverse after compression, control of the corrections and passage to a joint stationary law. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Covariant operator fields and the expected trace used on the original and extended laws. |
| support | [Rav20](../audits/literature/Rav20/readme.md#yin) | Attribution for the finite principal submatrix comparison only. |

### Decision reviewed-stationary-selections

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:58 |
| status | proved |
| reason | The inverse trace decrement offsets the shift on the whole remaining corner. The accumulated positive correction has vanishing trace, which allows the finite vector tests and the inverse quadratic forms to pass to the joint limit. I accept the nested selections, with the separate optimization for (3). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The whole nested family, the bound in each corner with zero counted, and the positive contraction corollary. |
| argument | [Argument](#argument) | Independent thinning, the trace estimate on the inverse after compression, control of the corrections and passage to a joint stationary law. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Covariant operator fields and the expected trace used on the original and extended laws. |
| support | [Rav20](../audits/literature/Rav20/readme.md#yin) | Attribution for the finite principal submatrix comparison only. |
| review | [R2503](../audits/reviews/Yin_R_A2503_v1.md#finding) | Independent review of the entire proof, the simultaneous scope in (1), the inverse integral at fixed density in (2), (3) and the finite comparison. |
