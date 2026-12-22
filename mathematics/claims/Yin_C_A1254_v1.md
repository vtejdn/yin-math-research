---
author: Yin
---
# When finite corner observations extend to a normal weight

Suppose an increasing family of corners has finite normal observations, with the masses retained.
When are they restrictions of a single normal observation?
Agreement under restriction alone is insufficient.
The missing condition can be read from how nearly bounded normal functionals attain each prescribed mass.
It also has a formulation by operators on one Hilbert space constructed from the data.

I developed this criterion for Yin on 22 December 2026 UTC for [the localization test in A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
All assertions about weights apply to their [extended quadratic observations](Yin_C_A1253_v1.md#extended-quadratic-observations).
In particular, normalization of each corner separately would discard an input of the criterion.

## Statement

### Data and the mass test

Let \(\mathcal M\) be a von Neumann algebra, \(p_i\uparrow1\) an increasing net of projections and \(\varphi_i\) a bounded normal positive functional on \(p_i\mathcal M p_i\) for each index.
Assume \(\varphi_j|_{p_i\mathcal M p_i}=\varphi_i\) whenever \(j\ge i\).
Use \(m_i=\varphi_i(p_i)\) and put
\[
  D=\{\omega\in\mathcal M_*^+:
             \omega|_{p_i\mathcal M p_i}\le\varphi_i\text{ for every }i\},
       \qquad
  \Phi(h)=\sup_{\omega\in D}\omega(h)\quad (h\in\mathcal M_+).          \tag{1}
\]
Here inequalities of functionals are tested on positive elements.
Use the weight conventions of [Hiai](../audits/literature/Hia20/Yin_U001.md#hia20-u001).

1. The function \(\Phi\) is always the greatest normal weight whose corner values are bounded above by the data.
   A normal weight extending the data exists if and only if
   \[
                         \sup_{\omega\in D}\omega(p_i)=m_i
                                \quad\text{for every }i.             \tag{2}
   \]
   Then \(\Phi\) is the greatest extension and every normal extension is semifinite.
   In (2) one can equivalently use one increasing net in \(D\) for all the masses.
2. If each \(\varphi_i\) is tracial then extension always holds, and among **all** normal weights there is a unique extension.
   It is a trace and satisfies
   \[
                   \Phi(h)=\lim_i\varphi_i(p_i h p_i).               \tag{3}
   \]
   In particular the formula is independent of the increasing exhaustion when the data come from one normal trace.
3. For general data there may be no normal extension, or there can be two different faithful normal semifinite extensions, even for an increasing sequence of finite-dimensional corners of \(\mathcal B(\ell^2)\).

### A test and a description of all extensions using the commutant

On the left ideal \(E=\bigcup_i\mathcal M p_i\) take the Hilbert space quotient and completion \(H\) for the form
\[
            \langle\Lambda(a),\Lambda(b)\rangle=\varphi_i(a^*b)
                         \quad(a,b\in\mathcal M p_i).
\]
Use the representation \(\pi\) by left multiplication, \(N=\pi(\mathcal M)'\) and \(\xi_i=\Lambda(p_i)\).
Call \(T\in N_+\) finite for these data if
\[
                            \sup_i\langle \xi_i,T\xi_i\rangle<\infty.
\]
For such \(T\), define \(\eta_T=\lim_i T^{1/2}\xi_i\) in \(H\).

The mass condition (2) is equivalent to triviality of the common kernel of all these finite \(T\).
The normal extensions, when they exist, are exactly
\[
          h\longmapsto
          \sum_{\alpha}\langle\eta_{T_\alpha},\pi(h)\eta_{T_\alpha}\rangle,
         \qquad T_\alpha\in N_+\text{ finite},\qquad
                      \sum_\alpha T_\alpha=I_H.                      \tag{4}
\]
The last sum is the strong limit of finite partial sums.
No uniqueness of the decomposition is asserted.
Uniqueness of the extension is equivalent to independence of (4) from this choice on every projection of \(\mathcal M\), provided (2) holds.

## Argument

### Bounded pieces seen in the commutant

The form on \(E\) is well defined by directedness and compatibility, and the null space is a left ideal by \(b^*a^*ab\le\|a\|^2 b^*b\).
The same bound and moving adjoints in the form give a unital star representation \(\pi\).
It is normal.
Indeed on a vector \(\Lambda(b)\) with \(b=bp_i\), the positive coefficient of \(h\) equals \(\varphi_i(b^* h b)\).
This preserves increasing bounded suprema by strong convergence of bounded increasing positive nets and normality in the corner.
Approximation of arbitrary vectors on a norm-bounded net gives normality for every positive vector coefficient.
In particular \(\pi(p_i)\uparrow I_H\), and \(\pi(p_i)\xi_j=\xi_i\) for \(j\ge i\).

For finite \(T\), the vectors \(T^{1/2}\xi_i\) are the orthogonal projections of later ones by \(\pi(p_i)\).
Boundedness of the squared norms makes this a Cauchy net, by subtracting squared norms for comparable indices and using a common upper index otherwise.
Consequently \(\eta_T\) exists and \(\pi(p_i)\eta_T=T^{1/2}\xi_i\).
The bounded normal positive functional
\(\omega_T(h)=\langle\eta_T,\pi(h)\eta_T\rangle\) satisfies
\[
              \omega_T(a^*b)=\langle\Lambda(a),T\Lambda(b)\rangle
                           \quad(a,b\in E).                          \tag{5}
\]
Use a common \(p_i\) and \(\pi(a)=\pi(a)\pi(p_i)\) to see this.
These identities determine \(\omega_T\), since for every \(h\) the uniformly bounded compressions \(p_i h p_i\) tend strongly to \(h\), hence ultraweakly.
They show additivity in \(T\) on the finite cone and preservation and reflection of order there.

Conversely, for \(\omega\in D\) the form \(\omega(a^*b)\) on \(E\) is positive and bounded above on the diagonal by the form defining \(H\).
It descends by Cauchy–Schwarz and is represented by a unique positive contraction \(T\) on \(H\).
Moving a left multiplier to its adjoint in the other variable gives \(T\in N\).
It is finite since \(\langle\xi_i,T\xi_i\rangle=\omega(p_i)\le\omega(1)\).
Equation (5) gives \(\omega=\omega_T\).
Thus the finite positive contractions in \(N\) correspond exactly and in order to \(D\).

### Simultaneous approximation

The finite positive operators \(T\) in \(N\) of norm strictly less than one form an upward directed set.
For two such operators \(T,S\), set
\[
     Z=T(I-T)^{-1}+S(I-S)^{-1},\qquad U=I-(I+Z)^{-1}.
\]
Both terms of \(Z\) are finite by comparison with constant multiples of \(T,S\).
Since \(0\le U\le Z\), \(U\) is finite, and \(\|U\|\le\|Z\|/(1+\|Z\|)<1\).
The inequality \(I+Z\ge (I-T)^{-1}\) and order reversal under inversion give \(U\ge T\), and likewise \(U\ge S\).
For comparison, [Blackadar III.2.2.21, p. 271](../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) gives the directedness result of Combes for a normal weight.
Here the normal weight to be extended need not yet exist.

Scaling contractions by positive numbers less than one does not change the supremum of their values.
Thus (1) is the increasing limit of the functionals \(\omega_T\) over this directed set.
Directedness gives additivity, and interchanging two suprema gives normality.
By construction \(\Phi\) lies below the prescribed data on each corner.
Every normal weight satisfying these upper bounds is the supremum of its dominated bounded normal positive functionals by [Hiai, Theorem 7.2 (iv)](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
Those functionals all belong to \(D\), proving maximality.
On each corner equality of the masses forces equality on all the positive elements by domination, since each \(0\le h\le p_i\) has complement \(p_i-h\) there.
This proves (2) and the simultaneous approximation assertion.
Each extension has \(p_i\) in its finite left ideal, hence has \(\sigma\)-weakly dense finite left ideal by \(a p_i\rightarrow a\) strongly on a bounded net.
Thus it is semifinite.

### Common kernel and all extensions

Let \(P\) be the strong supremum in \(N\) of the directed strict contractions just used.
It is the projection onto the orthogonal complement of the common kernel in the statement.
Indeed each contraction vanishes on that kernel.
For any finite positive \(T\) and integer \(n\ge1\), the strict contraction \(nT(I+nT)^{-1}\le nT\) is among the tests.
It increases strongly to the support of \(T\) by bounded spectral calculus.
Thus \(P\) dominates every such support, proving the assertion since \(P\le I\).

The two sides of (2) are \(\langle\xi_i,P\xi_i\rangle\) and \(\|\xi_i\|^2\).
They agree for all \(i\) exactly when \(P\xi_i=\xi_i\) for all \(i\).
As \(P\) commutes with \(\pi(\mathcal M)\) and the span of \(\pi(\mathcal M)\xi_i\) over all \(i\) is dense, this is equivalent to \(P=I\).

Every resolution in (4) gives a normal weight by summing positive normal functionals.
For \(a\in E\) its value at \(a^*a\) is \(\|\Lambda(a)\|^2\) by (5), which suffices by taking square roots in each corner.
Conversely, any normal extension is a sum of bounded normal positive functionals by [Hiai, Theorem 7.2 (v)](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
Represent each summand by a finite positive contraction in \(N\) as in (5).
Their finite partial sums are contractions by (5) on the dense subspace \(\Lambda(E)\).
Their supremum has quadratic form \(\|\Lambda(a)\|^2\) there, hence is the identity.
This proves (4).
Since all the extensions are normal, equality on projections implies equality by increasing positive spectral steps.

### Tracial data

For \(h\ge0\), the functions \(h\mapsto\varphi_i(p_i h p_i)\) increase with \(i\).
Indeed in a larger corner \(p_j\), traciality makes the off-diagonal terms for \(p_i,p_j-p_i\) vanish and leaves an extra nonnegative diagonal term.
The supremum is a normal weight \(\tau\) agreeing with the data.
For any \(a\in\mathcal M\),
\[
 \begin{aligned}
 \varphi_i(p_i a^*a p_i)
   &=\lim_{j\ge i}\varphi_i(p_i a^* p_j a p_i)\\
   &=\lim_{j\ge i}\varphi_j(p_j a p_i a^* p_j)\le\tau(aa^*).
 \end{aligned}
\]
Take the supremum and repeat with \(a^*\) to obtain the trace identity.
Moreover every \(\omega\in D\) satisfies \(\omega(h)=\lim_i\omega(p_i h p_i)\le\tau(h)\), so \(\tau=\Phi\).

Suppose \(\psi\) is any normal extension.
Then \(\psi\le\tau\), so on the finite positive cone of \(\tau\) the difference \(\delta=\tau-\psi\) is nonnegative, additive and monotone.
For \(h\) in that cone,
\[
                 h\le2p_i h p_i+2(1-p_i)h(1-p_i).
\]
Both compressions have finite trace and their traces sum to \(\tau(h)\), by traciality applied to \(h^{1/2}p_i\) and \(h^{1/2}(1-p_i)\).
The first has \(\delta\)-value zero.
Hence \(0\le\delta(h)\le2(\tau(h)-\tau(p_i h p_i))\rightarrow0\).
For arbitrary \(h\ge0\), \(h^{1/2}p_i h^{1/2}\uparrow h\) has finite trace at every index since \(p_i h p_i\le\|h\|p_i\).
Normality proves equality everywhere.

### The two failures for nontracial data

On \(K=\ell^2(\mathbb N)\) write \(e_j\) for its basis starting at \(j=1\) and \(\theta_v\) for the operator \(u\mapsto v\langle v,u\rangle\), with inner product linear in the second variable.
First let \(p_n\) project onto the first \(n\) coordinates and take the vector functional of \(\sum_{j=1}^n e_j\) on this corner.
The restrictions agree.
For every \(\omega\in D\), \(\omega(\theta_v)=0\) whenever \(v\) has finite support and coordinate sum zero.
Such vectors are dense in \(K\), since a prescribed correction to the coordinate sum can be spread equally over arbitrarily many unused coordinates at arbitrarily small norm.
By continuity \(\omega(p_1)=0\), although \(m_1=1\).
Thus no normal extension exists.

Now let \(p_n\) project onto the subspace of the first \(n+1\) coordinates with sum zero.
By the same density argument \(p_n\uparrow1\).
Put
\[
  u_j^\pm=2^j e_j\ \pm\ 2^{-j}\Big(e_j+2\sum_{k<j}e_k\Big),\qquad
  \psi_\pm(h)=\operatorname{Tr}(h)+\sum_{j\ge1}\langle u_j^\pm,h u_j^\pm\rangle .
\]
Here \(\operatorname{Tr}\) is the usual trace on \(\mathcal B(K)\).
Both weights are faithful and normal.
For finite support \(v=(v_j)\) put \(s_j=\sum_{k\le j}v_k\), \(s_0=0\).
Both values on \(\theta_v\) are finite since the tails involve only \(2^{-j}\) times a constant.
Their difference is
\[
 \psi_+(\theta_v)-\psi_-(\theta_v)
 =4\sum_{j\ge1}\operatorname{Re}\big(\overline{v_j}(s_j+s_{j-1})\big)
 =4\sum_{j\ge1}(|s_j|^2-|s_{j-1}|^2)
 =4\left|\sum_j v_j\right|^2 .
\]
Thus the weights agree on every \(p_n\mathcal B(K)p_n\) by finite-dimensional diagonalization.
Their restrictions there are finite, so both are semifinite.
They differ on \(\theta_{e_1}\) by four.

### Sources and scope

The passage between weights and observations uses [C1253 (3)](Yin_C_A1253_v1.md#recognition-and-finite-approximations).
For data in a corner the matrix expressions in that formula remain in the corner, since the added identity on the complement in the ambient inverse acts on zero marks.
The inverse map reads the mass and the functional directly.
The bounded-net and spectral facts used above are [AP18, Section 2.2](../literature/pdf/AP18.pdf#page=37) and [Theorem 2.4.1, p. 36](../literature/pdf/AP18.pdf#page=42), including its use of the Hilbert space representation of bounded forms.
For normal functionals on bounded sets use [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270), and for inversion [II.3.1.9 (iii)](../literature/pdf/Bla06--author-2017-02-08.pdf#page=75).
I use these established inputs at statement and applicability depth without auditing their foundational proofs.

## Current assessment

[Selected decision](#decision-reviewed-finite-corners)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:54 |
| status | open |
| reason | The commutant of the representation of the corner data gives a directed approximation and a proposed description of all extensions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mass and common kernel tests, maximality, all extensions, tracial uniqueness and both failures. |
| argument | [Argument](#argument) | Commutant parametrization, directedness, tracial estimates, two examples and passage to observations. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Recognition of observations, finite ideal criterion, normality and equality on projections. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Hiai Theorem 7.2 (iv) and (v) on suprema and sums for arbitrary normal weights. |
| dependency | [AP18 Section 2.2](../literature/pdf/AP18.pdf#page=37) | Bounded spectral calculus and approximation, including support projections. |
| dependency | [AP18 Theorem 2.4.1](../literature/pdf/AP18.pdf#page=42) | Strong convergence of bounded increasing nets and representation of bounded forms on a Hilbert space. |
| dependency | [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Normal functionals on bounded nets converging strongly. |
| dependency | [Blackadar II.3.1.9](../literature/pdf/Bla06--author-2017-02-08.pdf#page=75) | Order reversal for positive invertible elements. |

### Decision reviewed-finite-corners

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:59 |
| status | proved |
| reason | The commutant test produces the greatest dominated normal weight and describes all extensions. I accept R1205 on the two tests, tracial uniqueness, the examples and the source inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mass and common kernel tests, maximality, all extensions, tracial uniqueness and both failures. |
| argument | [Argument](#argument) | Commutant parametrization, directedness, tracial estimates, two examples and passage to observations. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Recognition of observations, finite ideal criterion, normality and equality on projections. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Hiai Theorem 7.2 (iv) and (v) on suprema and sums for arbitrary normal weights. |
| dependency | [AP18 Section 2.2](../literature/pdf/AP18.pdf#page=37) | Bounded spectral calculus and approximation, including support projections. |
| dependency | [AP18 Theorem 2.4.1](../literature/pdf/AP18.pdf#page=42) | Strong convergence of bounded increasing nets and representation of bounded forms on a Hilbert space. |
| dependency | [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Normal functionals on bounded nets converging strongly. |
| dependency | [Blackadar II.3.1.9](../literature/pdf/Bla06--author-2017-02-08.pdf#page=75) | Order reversal for positive invertible elements. |
| review | [R1205](../audits/reviews/Yin_R_A1205_v1.md#finding) | Full proof and all inputs for arbitrary increasing nets of finite data, including normal extensions that need not be tracial. |
