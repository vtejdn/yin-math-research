---
author: Yin
---
# The optimal error of comparison through a trace

Consider two normal weights, with no restriction on their masses.
To compare a left quadratic measurement with a right one, allow a fixed error on the operator unit ball.
The least error equals the least total mass of two positive corrections that let a trace intervene between the weights.
One can determine this number on unitarily conjugate projections.

I developed this result for Yin on 22 December 2026 UTC in the [weight calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It gives a quantitative description of the [two equal finite ideals in C1264](Yin_C_A1264_v1.md#three-tests-with-finite-corners).
On the semifinite part the two density cuts to compare move in opposite directions.
The point where their comparison changes supplies the density of the trace.

## Statement

### Two weights and an intervening trace

Let \(\varphi,\psi\) be any normal weights on a von Neumann algebra \(\mathcal M\).
Write
\[
  D(\varphi,\psi)=
      \sup_{\|x\|\le1,\ \psi(x^*x)<\infty}
                    \big\{\varphi(xx^*)-\psi(x^*x)\big\}.
\]
This is the least uniform additive error in the comparison on contractions, with \(+\infty\) allowed.
The restriction in the supremum avoids all subtractions of infinities.
For projections \(p,q\) write \(p\sim_u q\) for unitary equivalence in \(\mathcal M\).
Then
\[
\begin{aligned}
 D(\varphi,\psi)
   &=\sup_{p\sim_u q,\ \psi(q)<\infty}\big\{\varphi(p)-\psi(q)\big\}\\
   &=\inf\big\{\omega(1)+\eta(1):
       \varphi\le\sigma+\omega,\quad \sigma\le\psi+\eta,\quad
       \sigma\text{ a normal trace},\quad
       \omega,\eta\in\mathcal M_*^+\big\}.                          \tag{1}
\end{aligned}
\]
Use pointwise order on positive elements and \(\inf\varnothing=\infty\).
The trace is a weight, possibly zero and possibly nonsemifinite.
The two corrections are bounded normal positive functionals.
If the value is finite the infimum is attained.
If \(\psi\) is semifinite the minimizing trace in the finite case can be taken semifinite.
If \(\psi=L\varphi\) with \(1\le L<\infty\), even restricting the first line of (1) to \(pq=0\) gives the same answer.

For \(k\ge1\) use the summed extensions to \(M_k(\mathcal M)\).
Then
\[
                        D(\varphi_k,\psi_k)=kD(\varphi,\psi).         \tag{2}
\]
On a type III algebra
\[
             D(\varphi,\psi)=\varphi(z),\qquad
             z=\bigvee_{\psi(e)<\infty} c(e),                         \tag{3}
\]
where \(e\) runs through projections and \(c(e)\) is their central support.

### Which weights allow arbitrary finite corners

For a normal semifinite weight \(\varphi\), all the tests of [C1264](Yin_C_A1264_v1.md#three-tests-with-finite-corners) are equivalent to each of the following conditions.

* \(D(\varphi,L\varphi)<\infty\) for some finite \(L\ge1\).
* There is a normal semifinite trace \(\sigma\), possibly nonfaithful, with
  \(\mathfrak n_\varphi=\mathfrak n_\sigma\).
* There are \(1\le L<\infty\), a normal semifinite trace \(\sigma\) and bounded normal positive functionals \(\omega,\eta\) such that
  \[
                          \varphi\le\sigma+\omega,\qquad
                          \sigma\le L\varphi+\eta .                    \tag{4}
  \]

In particular on a type III algebra the tests hold exactly at finite mass.
For \(L=1\) and error zero, (4) reduces to traciality.
The general criterion only involves finiteness of the error at some scale.

## Argument

### Elementary bounds and comparison of projections

Let \(d\) denote the projection supremum in (1), imposing orthogonality also in the proportional case specified there.
Take a partial isometry with initial projection \(q\) and final projection \(p\).
This gives \(d\le D(\varphi,\psi)\).
Any admissible trace and corrections give
\[
 \varphi(xx^*)\le\sigma(xx^*)+\omega(1)
      =\sigma(x^*x)+\omega(1)\le\psi(x^*x)+\omega(1)+\eta(1)
\]
for contractions, so \(D\) is at most the infimum.
It remains to construct the three objects when \(d\) is finite.
For a central projection \(w\) let \(d_w\) be the same projection supremum within that summand.
For disjoint central summands the sum of their \(d_w\)'s is at most \(d\), by taking finite sums of pairs and extending the corresponding unitaries by the identity.
This argument also works with any central summand as ambient algebra.

Here are the projection facts used below, with proofs.
Use \(p\precsim q\) if \(p\) is equivalent by a partial isometry to a subprojection of \(q\).
The join of all unitary conjugates of \(p\) is \(c(p)\), since it is invariant under every unitary and hence central by taking the unitaries \(\exp(it a)\) for selfadjoint \(a\).
If \(c(p)c(q)\ne0\), some unitary translate of \(p\) has nonzero product with \(q\).
Polar decomposition gives nonzero equivalent subprojections.
Take a maximal family of matches with disjoint initial projections in \(p\) and disjoint final projections in \(q\).
Their sum is a partial isometry by orthogonality.
The two remainders have disjoint central supports.
Thus on one central summand \(p\precsim q\) and on the complement \(q\precsim p\).
There is a largest central summand with the former property, since disjoint sums preserve it and a maximal disjoint family exhausts every such summand.

With a faithful normal semifinite trace \(\tau\), two equivalent projections of finite \(\tau\)-mass inside a projection \(r\) are unitarily conjugate in \(r\mathcal M r\).
Indeed their join \(u\) has finite \(\tau\)-mass since \(u-p\) is equivalent to a subprojection of \(q\) by polar decomposition of \((1-p)q\).
The complementary projections in \(u\) have equal traces on each central summand, so comparison and faithfulness make them equivalent.
Combine the partial isometries and extend by \(r-u\).
In particular, suppose \(p,q\) have finite \(\tau\)-mass, \(q\precsim p\precsim r\) and \(q\le r\).
One can place a copy of \(p\) inside \(r\) that **contains** \(q\).
First place any copy, then move its subprojection equivalent to \(q\) onto \(q\) by a unitary in the corner.
For orthogonal equivalent projections, unitary equivalence always follows by interchanging them and fixing their complement.

### The part invisible to the finite ideal

Use \(z\) in (3) on the whole algebra.
Every nonzero positive element in \(1-z\) has infinite \(\psi\)-mass, as one sees by cutting at some strictly positive threshold.
There take the trace infinite on nonzero positive elements and zero at zero, with both corrections zero.
It is normal by inspection and tracial since \(xx^*=0\) exactly when \(x^*x=0\).
If \(\psi\) is semifinite, \(z=1\) by the [finite approximations of the unit](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
In \(z\), every nonzero central projection contains a nonzero projection of finite \(\psi\)-mass.

Split \(z\) into the join of the central supports of its finite projections in the Murray–von Neumann sense and the complementary type III part.
On the join, every nonzero central summand contains a nonzero finite projection, by intersecting with one whose central support meets it.
This is the semifinite part and has a faithful normal semifinite trace by [Hiai, Section 1.4, p. 5](../literature/pdf/Hia20--arxiv-v1.pdf#page=5).

### Type III

In this paragraph work on the type III part of \(z\).
The following proof of \(d_w=\varphi(w)\) there uses only orthogonal pairs and also works for an infinite supremum.
It is enough to partition the part into central blocks and prove the equality on each block, by normality and addition of finite families.

In any remaining nonzero central summand choose a nonzero projection \(e\) of finite \(\psi\)-mass.
It is infinite, so choose \(v^*v=e\), \(vv^*<e\).
The nonzero projection \(a=e-vv^*\) has mutually orthogonal equivalent copies \(a_j=v^j a(v^*)^j\) in \(e\) for \(j\ge0\).
Take the block \(w=c(a)\) and use a maximal disjoint family of such blocks.
For \(t_n=\sum_{j\ge n} a_j\) we have \(\psi(t_n)\longrightarrow0\), since \(\psi(e)<\infty\).
Partition \(w-t_n\) into orthogonal projections subequivalent to \(a\), using a maximal family and the central support property.
Any finite sum \(p\) of these is equivalent to a projection \(q\le t_n\) by using distinct copies.
Thus \(d_w+\psi(t_n)\ge\varphi(p)\).
Take the supremum over finite sums and let \(n\) tend to infinity to obtain \(d_w\ge\varphi(w)\).
The converse bound uses only \(p\le w\).
Together with the invisible part this proves (3), since any admissible \(x\) has \(x=xz=zx\).
In the finite-error construction use \(\sigma=0,\ \omega=\varphi,\ \eta=0\) on this type III part of \(z\).

### Oppositely moving cuts

Work now on the semifinite part of \(z\), with unit denoted by \(1\), and fix the faithful normal semifinite trace \(\tau\).
Use [C1256, (2)](Yin_C_A1256_v1.md#bounded-density-coordinates) for the two weights.
Write \(A,B\) for the extended densities of \(\varphi,\psi\), obtained from their positive contractions by \(s\mapsto s/(1-s)\) with value \(\infty\) at \(1\).
All uses of extended densities mean nonnegative spectral calculus.
For a density \(H\) and \(h\ge0\) the notation \(\tau_H(h)\) means
\[
            \sup_n\tau\big(h^{1/2}\min(H,n)h^{1/2}\big).
\]
The bounded truncations give the same answer as the approximants of C1256 by taking the supremum of their pairwise minima and using normality in each index.
In particular \(\tau_A=\varphi,\ \tau_B=\psi\).
In using a central spectral variable together with either density we use their commuting spectral projections, so pointwise sums of nonnegative functions give sums of weights by truncation and normality.
No joint calculus for \(A,B\) is used.

For \(t>0\) rational put
\[
                P_t=1_{(t,\infty]}(A),\qquad Q_t=1_{[0,t)}(B).
\]
Set \(Q_0=0\) and also allow \(P_0=1_{(0,\infty]}(A)\).
Let \(z_t\) be the largest central projection where \(P_t\precsim Q_t\).
These increase with \(t\), and on \(1-z_t\) we have \(Q_t\precsim P_t\).
The \(Q_t\)'s together have full central support, since on any central complement \(B\) would be identically infinite, contradicting the choice of \(z\).

We have \(\bigvee_{t>0}z_t=1\).
Otherwise on the complement choose a nonzero projection \(q\le Q_t\) of finite \(\tau\)-mass for some \(t\).
Such projections exhaust every projection, by semifiniteness and traciality of \(\tau\) or [C1264](Yin_C_A1264_v1.md#exhaustions) in each corner.
For \(b>t\) rational put a copy \(p\) of \(q\) inside \(P_b\) on this complement.
The finite-trace comparison above gives \(p\sim_u q\), and \(d\ge(b-t)\tau(q)\), a contradiction.
In the proportional case \(B=L A\) by scaling the spectral truncations, so \(P_b\perp Q_b\) and the orthogonality requirement holds here too.

Define the nonnegative central spectral variable \(c\) to be the infimum of the thresholds where the comparison holds.
Explicitly,
\[
                 1_{\{c<s\}}=\bigvee_{0<t<s,\ t\in\mathbb Q} z_t
                      \qquad(s>0).
\]
These increasing projections, continuous from below in \(s\), define the spectral resolution, with no mass at infinity by the preceding paragraph.
On any central block \(w\) where \(a<c<b\) for rational \(0<a<b\), we have
\[
                          Q_a\precsim P_a,\qquad P_b\precsim Q_b       \tag{5}
\]
after restriction.
We may also take \(a=0\) whenever \(0\le c<b\), since \(Q_0=0\).

### Matching both sides of a threshold

We claim on each such block that
\[
                \tau\big(w(A-b)_+\big)+\tau\big(w(a-B)_+\big)
                              \le d_w .                               \tag{6}
\]
Here \(wH\) denotes restriction and extension by zero, and \(\tau(H)=\tau_H(1)\).
Work within the block.
Take any projections \(p\le P_b,\ q\le Q_a\) of finite \(\tau\)-mass and compare them centrally.
If \(q\precsim p\), use (5) to put a copy \(q'\) of \(p\) in \(Q_b\) containing \(q\).
Then
\[
   \varphi(p)-\psi(q')\ \ge\
       \big(\varphi(p)-b\tau(p)\big)+\big(a\tau(q)-\psi(q)\big)
\]
because \(\psi(q'-q)\le b(\tau(p)-\tau(q))\).
If \(p\precsim q\), put a copy \(p'\) of \(q\) in \(P_a\) containing \(p\).
Then
\[
   \varphi(p')-\psi(q)\ \ge\
       \big(\varphi(p)-b\tau(p)\big)+\big(a\tau(q)-\psi(q)\big)
\]
because \(\varphi(p'-p)\ge a(\tau(q)-\tau(p))\).
All source costs are finite.
The pairs are unitarily equivalent and, for \(B=L A,\ L\ge1\), orthogonal within each block.
Combining the two central pieces therefore bounds the right side by \(d_w\).

Approximate \(P_b,Q_a\) from below by such \(p,q\) independently.
For \(p\le P_b\) we have
\(\varphi(p)-b\tau(p)=\tau_{(A-b)_+}(p)\), by spectral calculus on the supporting cut.
The identity for \(q\le Q_a\) is \(a\tau(q)-\psi(q)=\tau_{(a-B)_+}(q)\).
These formulas use only the support restrictions, without requiring the approximating projections to commute with the densities.
Normality gives (6).

Take the central step functions
\[
            a_n=2^{-n}\max(0,\lceil 2^n c\rceil-1),\qquad
            b_n=2^{-n}(\lfloor 2^n c\rfloor+1).
\]
They increase and decrease respectively to \(c\), staying strictly on the required sides except at the allowed lower endpoint zero.
Sum (6) on their countably many joint level sets.
Monotone convergence in the commuting calculi now gives
\[
          \tau((A-c)_+)+\tau((c-B)_+)\le d_1                         \tag{7}
\]
where \(d_1\) here means the projection supremum on this semifinite part alone.
Set
\[
                \sigma=\tau_c,\qquad
                \omega=\tau_{(A-c)_+},\qquad
                \eta=\tau_{(c-B)_+}.
\]
The first is a normal semifinite trace by centrality and absence of an infinite spectral part, by C1256.
The last two are bounded normal positive functionals by (7).
The inequalities \(A\le c+(A-c)_+\) and \(c\le B+(c-B)_+\) prove the required comparisons.

Adding the constructions on the three central parts gives a total error at most \(d\).
This proves (1), including attainment whenever finite and the asserted choice for semifinite \(\psi\).
For (2), repeat a contraction \(k\) times on the diagonal for the lower bound.
For finite \(D\) amplify the minimizing triple by summing diagonal entries for the upper bound.
These extensions preserve normality and traciality, the latter by summing the trace identities over all entries, and the two correction masses multiply by \(k\).

### The ideal criterion

Suppose \(\mathfrak n_\varphi\) is invariant under adjoints.
The seminorm \(x\mapsto\varphi(xx^*)^{1/2}\) on this ideal is finite and lower semicontinuous in the complete norm \(\|x\|+\varphi(x^*x)^{1/2}\).
Apply the [closed sublevel argument of C1264](Yin_C_A1264_v1.md#right-multiplication) and square to get
\[
             \varphi(xx^*)\le L\varphi(x^*x)+L\|x\|^2
\]
for a finite \(L\ge1\).
This gives finite \(D(\varphi,L\varphi)\).
By (1) at that scale we get (4).
Since the corrections are bounded on each \(x^*x\), (4) gives equality of the two ideals.
The finite ideal of a trace is adjoint invariant, closing the implications.
For type III the conclusion follows from (3) and semifiniteness.
At zero error both corrections vanish, giving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-trace-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:33 |
| status | open |
| reason | The proposed trace comparison uses a central threshold and matches finite projections on both sides of it. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact error and its attainment, orthogonality at proportional weights, type III, amplification and finite corner criteria. |
| argument | [Argument](#argument) | Projection comparison, central decomposition, type III construction, density thresholds, joint matching and converse bounds. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Bounded coordinates for arbitrary normal weights on a semifinite algebra, trace and endpoint detection. |
| dependency | [C1264](Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Exhaustions, completeness and closed sublevels, adjoint invariance and convergence tests. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Normality, finite positive approximation of the identity and finite ideals. |
| dependency | [Hiai, Section 1.4](../literature/pdf/Hia20--arxiv-v1.pdf#page=5) | Semifiniteness via central projections and existence of a faithful normal semifinite trace. |

### Decision reviewed-trace-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:38 |
| status | proved |
| reason | I accept R1216 on the exact equalities, including its [source checks](../audits/reviews/Yin_R_A1216_v1.md#inputs-and-attribution). The ideal criterion uses the four equivalent tests in C1264. Monotonicity there has the separate trace criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact error and its attainment, orthogonality at proportional weights, type III, amplification and finite corner criteria. |
| argument | [Argument](#argument) | Projection comparison, central decomposition, type III construction, density thresholds, joint matching and converse bounds. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Bounded coordinates for arbitrary normal weights on a semifinite algebra, trace and endpoint detection. |
| dependency | [C1264](Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Exhaustions, completeness and closed sublevels, adjoint invariance and convergence tests. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Normality, finite positive approximation of the identity and finite ideals. |
| dependency | [Hiai, Section 1.4](../literature/pdf/Hia20--arxiv-v1.pdf#page=5) | Semifiniteness via central projections and existence of a faithful normal semifinite trace. |
| review | [R1216](../audits/reviews/Yin_R_A1216_v1.md#finding) | Independent inspection of both optimizations, finite attainment, proportional and type III cases, amplification, ideal consequences and all inputs. |
