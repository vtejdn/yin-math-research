---
author: Yin
---

# Spreading the coefficients of a resolvent, its solution column and its residual by one integral row construction

I obtained this construction for Yin on 29 December 2026 UTC on [S4](../strategies/Yin_S_E0004.md#route) for [E0002](../tasks/Yin_T_E0002_v1.md#completion-criteria).
It preserves the entire scalar spectral law.
The input row has finite support even though the inverse fields used to spread its coefficients have infinite support.
Their tails will be important for comparing transitions between sets of very different sizes.

## Statement

### Definition of the normalized coefficient products

Use the regular trace \(\tau\) on a countable discrete group.
For a nonzero bounded column \(X\) over its group von Neumann algebra, including a scalar, put
\[
 |X|=(X^*X)^{1/2},\qquad \|X\|_2^2=\tau(X^*X),\qquad
 p_X(g)=\frac{\|(X\delta_e)(g)\|^2}{\|X\|_2^2},
 \qquad \alpha_X=\frac{(\tau|X|)^2}{\|X\|_2^2}.
\]
Thus \(p_X\) is a probability with every atom at most \(\alpha_X\le1\).
Indeed testing a coefficient against any unit vector is pairing \(X\) with a contraction for the trace.
After polar decomposition the absolute value of this pairing is at most \(\tau |X|\), by positivity of the functional with density \(|X|\).

For \(k\ge2\) take arbitrary such columns and group elements \(a_i,b_i\), and \(\sigma_i=1\) or \(-1\).
Use the nonnegative weight and cap
\[
     w(g)=\prod_{i=1}^k p_{X_i}(a_i g^{\sigma_i}b_i)^{1/2},
     \qquad m=\prod_{i=1}^k\sqrt{\alpha_{X_i}}.                    \tag{1}
\]
This is the product of the normalized Euclidean norms at a common group coordinate with independent translations and reversals.
It dominates the absolute value of any norm-one multilinear contraction there, allowing also conjugated arguments.
We have \(w\le m\) and \(\sum w\le1\) by using two factors in Cauchy–Schwarz and bounding every other factor by one.

### One row for all fields

Let \(G\) be countable and \(L=[T\ E]\), with \(T\in M_n(\mathbb Q G)\) injective, \(E\in\mathbb Q^{n\times 1}\) constant and
\(0<\lambda I\le LL^*\le K I\).
Put
\[
 P=LL^*,\qquad D=1-E^*P^{-1}E,\qquad
 U_c=(1+cD)^{-1},\qquad z_c=((1+c)TT^*+EE^*)^{-1}E.
\]
Use the same notation with primes for a new row.
For each \(0<\epsilon\le10^{-4}\), there is a construction over
\[
                G'=G*\mathbb Z^s*\mathbb F_{2l}
\]
of an integral finite row \(L'=[T'\ E']\) with \(nl\) rows and \(nl+1\) columns, injective \(T'\) and \(D'=VDV^*\) for a unitary \(V\in C_r^*(\mathbb Z^s)\).
The integers \(s,l\) depend only on \(\epsilon\).
Fixed word templates with common denominators and common row bounds give a fixed output template with common positive lower and finite upper row bounds.

Use any nonzero fields of the forms
\[
       f(D'),\qquad z'_0 f(D'),\qquad T'^* z'_0 f(D'),               \tag{2}
\]
with bounded Borel \(f\) on \([0,1]\).
These include the resolvent \(U'_c\), solution \(z'_c\) and residual \(T'^*z'_c\) for every \(c\ge0\), their differences, and all linear combinations within each type.
Indeed \(0\le D\le1\) by the kernel projection formula and \(z_c=P^{-1}EU_c\) by multiplication, also for the primed row.

Simultaneously for all (1) built from (2), there is a decomposition
\[
    w=d\delta_t+h,\quad 0\le d\le m,\quad h\ge0,\quad
    \|h\|_1\le1-d,\quad \|h\|_\infty\le\epsilon\min(m,1-d),\quad
    \|\lambda_{G'}(h)\|\le\epsilon(1-d),                          \tag{3}
\]
where \(\lambda_{G'}\) is left convolution.
For \(w=p_X\) without translates or reversal one can take \(t=e,\ d=p_X(e)\).
Also, for all nonempty finite \(A,B\subset G'\),
\[
 \sum_{x\in A,\,y\in B} w(x^{-1}y)
    \le\sum_{i\in I_{|A|},\,j\in I_{|B|}} m r^{|i-j|},
 \qquad r=\frac{1-m}{1+m},                                      \tag{4}
\]
where \(I_a\) is the interval of the first \(a\) points in \(0,1,-1,2,-2,\ldots\), with the point mass convention at \(m=1\).
Neither the order \(k\) nor the number or separation of scales is restricted.

## Argument

### Changing the row

Write \(H=\mathbb Z^s\) with generators \(u_i\), and set
\[
           A_0=\prod_i(2u_i-1),\qquad B_0=\prod_i(2-u_i),
           \qquad V=A_0 B_0^{-1}.
\]
Both products are invertible with absolute values between \(1\) and \(3^s\), and \(A_0^* A_0=B_0^* B_0\).
The row \([A_0 T\ \ B_0 E]\) is \(A_0 L\operatorname{diag}(I_n,V^*)\) since \(E\) is constant.
Hence its last projection entry is \(VDV^*\).

Take \(l\) a power of four and \(J\) the normalized Walsh matrix of size \(l\), with first column \(l^{-1/2}(1,\ldots,1)^{\mathsf T}\).
For the two disjoint lists \(b,\tilde b\) of \(l\) free generators each, use the unitaries
\[
              W_b=(\operatorname{diag}(b_i)J)\otimes I_n,
              \qquad W_{\tilde b}=(\operatorname{diag}(\tilde b_i)J)\otimes I_n .
\]
Pad the square part by \(l-1\) identity blocks and the column by zeros.
With \(\iota\) inclusion in the first block define
\[
 \begin{split}
       T'&=h_0 W_b\operatorname{diag}(A_0 T,I,\ldots,I)W_{\tilde b}^*,\\
       E'&=h_0 W_b\iota B_0 E ,
 \end{split}
\]
where the positive integer \(h_0\) clears the coefficient denominators.
All operations here preserve finite word support and \(T'\) is injective.
Extension of the regular calculus uses the right cosets of the old subgroup.
The new row bounds can be taken as \(h_0^2\min(\lambda,1)\) and \(h_0^2\max(9^s K,1)\).
Padding, the unitaries and the scalar do not affect the last projection entry.

For any \(f\) the three resulting fields in (2) are
\[
      V Y V^*,\qquad
      h_0^{-1}W_b\iota A_0^{-*} Z V^*,\qquad
      W_{\tilde b}\iota R V^*,                                    \tag{5}
\]
with \(Y=f(D),\ Z=z_0 f(D),\ R=T^*z_0 f(D)\) respectively and \(A_0^{-*}=(A_0^*)^{-1}\).
This follows by applying the inverse row Gram matrix to the last column and using \(A_0^{-1}B_0=V^*\).

### A uniform estimate for a single field

Choose \(0<\eta\le(\epsilon/4)^2\).
We prove (3) for each \(p_X\) with \(\eta\) in place of \(\epsilon\), \(t=e\) and \(d=p_X(e)\).
In addition, for every set \(B\) of size \(b\),
\[
                1-p_X(B)\ge \tfrac34(1-d)4^{-\alpha_X b/32}.        \tag{6}
\]

The coefficient probabilities of \(V\) on \(H\) form a product \(\rho\).
For a single generator the coefficients of \((2u-1)/(2-u)\) are \(-1/2\) at zero and \((3/4)2^{-(j-1)}\) at \(j\ge1\).
Thus \(\|\rho\|_\infty=(9/16)^s\).
The normalized squared coefficients of \(A_0^{-*}\) and \(B_0^{-*}\) are products of shifted or reflected geometric probabilities \((3/4)4^{-j}\) for \(j\ge0\), since the individual factors are \(u/(2-u)\) and \(1/(2-u^{-1})\).
The two unnormalized squared norms are both \(3^{-s}\).
Each of these product probabilities, including \(\rho\) and its reflection, leaves mass at least \((3/4)4^{-N}\) after deletion of any \(N\) atoms.
For one coordinate this follows even by using just the positive-index tail for \(V\).
For products, condition on all but one coordinate and apply the same bound.

For \(X=VYV^*\), \(\alpha_X=\alpha_Y\) and \(d=p_Y(e)\).
At \(g\in G\setminus\{e\}\) the words \(u g v^{-1}\) for \(u,v\in H\) are distinct across all three indices.
The contribution from \(g=e\) is at the identity alone.
Thus
\[
        p_X=d\delta_e+\rho*\nu*\check\rho,\qquad
        \nu=p_Y-d\delta_e,\qquad \check\rho(u)=\rho(u^{-1}).
\]
The remaining atoms have size at most \(\|\rho\|_\infty^2\min(\alpha_X,1-d)\).
All coefficient calculations in (5) hold by approximation in trace square norm, since the auxiliary factors have absolutely summable coefficients.

For \(g\ne e\) in \(G\),
\[
         \|\lambda(\rho)\lambda(g)\lambda(\check\rho)\|
                       \le 2\|\rho\|_2.
\]
Indeed let \(\pi\) project onto the words not starting with a nontrivial \(H\) syllable, including the empty word.
The subspaces \(\lambda(u)\operatorname{im}\pi\), \(u\in H\), are disjoint coordinate subspaces, so \(\|\lambda(\rho)\pi\|=\|\pi\lambda(\check\rho)\|=\|\rho\|_2\).
Split after the right factor using \(\pi+(1-\pi)\), and use that \(\lambda(g)(1-\pi)\) has range in \(\operatorname{im}\pi\).
This gives the desired bound after summation if \(2\sqrt{\|\rho\|_\infty}\le\eta\).

For (6) assume \(d<1\).
Condition the normalized off-identity mass on \(g,v\).
The weights of those fibers are at most
\[
       \|\rho\|_\infty \min(1,\alpha_X/(1-d))
                                  \le 2\|\rho\|_\infty\alpha_X,
\]
using \(d\le\alpha_X\).
Within each fiber the law in \(u\) is \(\rho\).
The mean number of atoms removed per fiber by \(B\), weighted by the fiber probabilities, is at most \(2\|\rho\|_\infty\alpha_X b\) by disjointness.
Convexity of \(4^{-x}\) gives (6) once \(2\|\rho\|_\infty\le1/32\).
Fix \(s\ge1\) meeting these bounds.

### The two columns

For the second field of (5), first omit \(W_b\iota\) and the scalar.
At \(g\ne e\) the coefficients on \(u g v^{-1}\) give the probability \(p_Z(g)\) times the two independent laws from \(A_0^{-*}\) and \(V^*\).
At \(g=e\) the product \(A_0^{-*}V^*=B_0^{-*}\) gives the single corresponding law multiplied by \(p_Z(e)\).
These are the normalized weights since both squared norms are \(3^{-s}\).
For the third field before \(W_{\tilde b}\iota\), use \(p_R(g)\) and the single law of \(V^*\) at all \(g\).
In both descriptions the indicated word sets are disjoint.

The cap for the second field obeys \(\alpha_X\ge 9^{-s}\alpha_Z\).
Indeed \(\|A_0^{-*}\|\le1\) and its inverse has norm at most \(3^s\), so the trace norm decreases by at most a factor \(3^s\) and the square norm does not increase.
For the trace norm inequality, factor \(Z=A_0^*(A_0^{-*}Z)\) and test against the polar partial isometry of \(Z\).
Right unitary multiplication, left isometric inclusion and nonzero scalar multiples preserve the cap.
For the third field \(\alpha_X=\alpha_R\).

The first block column of each Walsh unitary adds an independent uniform initial letter on its list of \(l\) free generators.
It follows that \(d=0\) and the probability is a convolution of this uniform law with a probability supported on \(G*H\).
Its regular norm is at most \(2/\sqrt l\).
Indeed, in multiplying a vector by the sum of the \(l\) left translations, split for each letter into inputs starting with its inverse and all other inputs.
The first sum has norm at most \(\sqrt l\) times the input norm by disjointness of the input pieces and Cauchy–Schwarz.
The other sum has the same bound by disjointness of the outputs.
In the probability description fix the initial letter, the old word \(g\) and all auxiliary choices except one product law from \(H\).
These disjoint fibers have weights at most \(9^s\alpha_X/l\).
Choose \(l\) so \(2/\sqrt l\le\eta\) and \(9^s/l\le\min(\eta,1/32)\).
This bounds every atom and proves (6) by the same deletion argument.

### Mixed products

Write \(p_i(g)=p_{X_i}(a_i g^{\sigma_i}b_i)\), with distinguished site \(t_i\) mapping to the identity, distinguished mass \(d_i\), and \(\alpha_i=\alpha_{X_i}\).
The preceding estimates hold at the new sites, since translations and reflection preserve the regular norm of a real weight.
We will prove (3) and
\[
           1-w(B)\ge (1-d)4^{-mb/16}/16
                    \qquad (|B|=b).                              \tag{7}
\]

First suppose all sites agree.
Take \(t\) that site and \(d=\prod_i\sqrt{d_i}\).
We have
\(\prod_i\sqrt{1-d_i}\le1-d\)
by applying Cauchy–Schwarz to the first two indices and bounding the remaining factors by one.
Off the site, multiplication gives the entry bound in (3).
For \(k=2\), the regular norm of the off-site geometric mean is bounded by the geometric mean of the two regular norms.
Indeed test against nonnegative unit vectors, applying Cauchy–Schwarz to the sum over pairs of coordinates.
These vectors suffice by entrywise positivity.
For \(k\ge3\), use the off-site square-norm bounds on two square roots and their off-site supremum bounds on all others.
This gives \(\|h\|_1\le\eta^{(k-2)/2}(1-d)\), proving the regular estimate and (7).

For \(k=2\), (6) gives
\[
          1-w(B)\ge 1-\sqrt{p_i(B)}
               \ge \tfrac38(1-d_i)4^{-\alpha_i b/32}               \tag{8}
\]
for either index, regardless of site agreement.
If \(m\le1/2\) take the smaller cap, which is at most \(m\), so \(1-d_i\ge1/2\).
If \(m>1/2\) and the sites agree, take the smaller \(d_i\), using \(\alpha_i\le1\le2m\) and \(d_i\le d\).
This proves (7) for common sites.

For different sites take \(d=0\) and select two indices with distinct sites, numbered 1 and 2.
At each coordinate at least one of these factors is off site, so \(w\le\sqrt\eta\,m\).
On the complement of the first site use the off-site bound for index 1 and on that site use the off-site bound for index 2.
For \(k=2\), the regular norm of the sum is then at most \(2\sqrt\eta\) by the same geometric mean estimate, using the full probability in the other slot.
For \(k\ge3\), taking the supremum of the specified off-site factor and applying Cauchy–Schwarz to two others gives \(\|w\|_1\le 2\sqrt\eta\).
This gives (3) and also (7) for \(k\ge3\).
For \(k=2,\ m>1/2\), (8) still suffices if \(d_1\le1/2\).
If \(d_1>1/2\), the first site contributes at most \(\sqrt\eta\), and the rest at most \(\sqrt{1-d_1}\), which gives (7).

### Rectangular sums at every size

Write \(a=|A|\le b=|B|\), transposing and reflecting \(w\) if necessary.
Reflection preserves (3) and (7).
Divide both sides of (4) by \(a\), denoting the results by \(F\) and \(J\).
If \(b=1\) use the atom bound, and if \(m=1\) use the mass bound.
Otherwise
\[
  F\le d+\min\{\epsilon m b,\ \epsilon(1-d)\sqrt{b/a}\}.
\]
Indeed the distinguished translation contributes at most \(d\), and for the second bound use (3) on the two indicator functions.
The operator with kernel \(h(x^{-1}y)\) is conjugate to left convolution by inversion.

Each point of \(I_a\) lies in \(I_b\) with at least \(\lfloor b/2\rfloor\) available neighbors on one side.
Since \(r\le e^{-2m}\) we get
\[
       J\ge m+\tfrac12(1-m)(1-r^{\lfloor b/2\rfloor})
          \ge m+\tfrac18(1-m)\min(1,mb).
\]
Here \(\lfloor b/2\rfloor\ge b/3\), and concavity on \([0,1]\) gives \(1-e^{-2x/3}\ge\min(1,x)/4\) for \(x\ge0\).
If \(mb\le32\) and \(m\le1/2\), the first error bound gives \(F\le J\).
If \(mb\le32\) and \(m>1/2\), then \(b<64\), so \(F\le d+8\epsilon(1-d)\le m+8\epsilon(1-m)\le J\).
For \(mb>32\) and \(b\le2a\) the same last estimate works.

Finally suppose \(mb>32,\ b>2a\).
Each point of \(I_a\) has at least \(\lfloor(b-a)/2\rfloor\) neighbors on **each** side within \(I_b\).
Consequently
\[
  1-J\le (1-m)r^{\lfloor(b-a)/2\rfloor}
       \le (1-m)e^{-mb/3}
       \le (1-d)4^{-mb/16}/16
       \le 1-F.
\]
The last step applies (7) separately in each row.
This is where a uniform tail after arbitrary deletions is needed even with arbitrarily small off-site regular norm.

## Current assessment

[Selected decision](#decision-reviewed-row-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:55 |
| status | open |
| reason | The proposed uniform construction and the estimates for mixed fields await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral row construction, common spectral law and bounds (3) and (4) for all normalized products (1) from (2). |
| argument | [Argument](#argument) | Clearing denominators, distinct reduced words, regular norm control, mass after deletions and comparison of all rectangle sizes. |

### Decision reviewed-row-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:59 |
| status | proved |
| reason | The independent review verifies the finite realization and uniform estimates, including distinct translated sites and arbitrarily unequal windows. The constant last column is required at input only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral row construction, common spectral law and bounds (3) and (4) for all normalized products (1) from (2). |
| argument | [Argument](#argument) | Clearing denominators, distinct reduced words, regular norm control, mass after deletions and comparison of all rectangle sizes. |
| review | [R2](../audits/reviews/Yin_R_E0002_v1.md#finding) | Independent check of the construction and both comparisons for every product of the stated fields. |
