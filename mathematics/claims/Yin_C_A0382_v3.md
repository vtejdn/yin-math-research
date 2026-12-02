---
author: Yin
---

# Bounded opposite-root Schur descent and the unbounded coefficient-extraction gap

## Statement

Let
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\quad
 b=I+3E_{12},\quad u=I+3E_{21},\quad
 H=\langle b\rangle,\quad T=\langle u\rangle.
\]
Use the canonical actual subgroup von Neumann and affiliated algebras inside \(N_V=\mathcal N(V)\) and \(U(V)\), with canonical trace \(\tau\) and trace-preserving conditional expectation \(E_H:N_V\to\mathcal N(H)\).
All group-ring coefficients are complex.
The following assertions hold.

1. For every \(v\in V\),
   \[
                         H\cap vTv^{-1}=\{1\}.
   \]
   Consequently every set \(vTw\), with \(v,w\in V\), meets H in at most one element.

2. For every bounded \(r\in\mathcal N(T)\) and arbitrary \(B,C\in\mathbb CV\),
   \[
                             E_H(BrC)\in\mathbb CH.
   \]
   Its support is contained in the finite set
   \[
      \Sigma(B,C)=H\cap
          \bigcup_{\substack{v\in\operatorname{supp}B\\w\in\operatorname{supp}C}}vTw,
      \qquad |\Sigma(B,C)|\le
              |\operatorname{supp}B|\,|\operatorname{supp}C|.
   \]
   Thus, for every \(a\in\mathbb CV\),
   \[
                a-BrC\in U(H)\quad\Longrightarrow\quad a-BrC\in\mathbb CH,
   \]
   with support contained in \((\operatorname{supp}a\cap H)\cup\Sigma(B,C)\).
   This applies in particular to \(r=p(u)^{-1}\) whenever the Laurent polynomial \(p\in\mathbb C[z,z^{-1}]\) has no zero on the unit circle.
   No group-ring-unit hypothesis is imposed on B or C, and their finite supports may involve arbitrary elements of V.

3. Choose one representative g for each double coset in \(H\backslash V/T\).
   Multiplication defines an injective complex-linear map of algebraic finite sums
   \[
       \bigoplus_{HgT\in H\backslash V/T}U(H)\otimes_{\mathbb C}U(T)
             \longrightarrow U(V),\qquad f\otimes r\longmapsto fgr.
   \]
   This is the specified one-right-subgroup-leg map; it is not an injectivity assertion for arbitrary two-sided expressions \(BrC\) with unbounded r and multiple right translated coefficient algebras.

4. For \(0<\rho<1\), the cyclic Poisson kernel
   \[
      P_\rho(u)=\frac{1-\rho^2}{(1-\rho u)(1-\rho u^{-1})}
   \]
   is bounded, tends to zero in measure as \(\rho\uparrow1\), and satisfies \(E_H(P_\rho(u))=1\) for every \(\rho<1\).
   Each \(P_\rho(u)\) is the inverse of an actual unit in the fixed group-ring space \(\operatorname{span}_{\mathbb C}\{1,u,u^{-1}\}\), but its operator norms are not uniformly bounded.
   Thus fixed pencil size and fixed coefficient space, together with measure convergence to a bounded element of \(\mathcal N(H)\), do not make conditional expectation continuous along that family.

The general cyclic descent of \(a-Bd^{-1}C\), for arbitrary nonzero \(d\in\mathbb CV\), remains unresolved here.
Even the specified opposite-root denominator \(d=1-u\) remains outside assertion 2's bounded-inverse application when neither scalar clearing nor a valid right-leg elimination is supplied.
These conclusions do not prove the infinite-index intersection of C382 v1, a tensor-kernel counterexample or a nonintegral canonical matrix rank.
The complete proof is independently checked in the selected assessment below.

## Inputs

The [actual vertex and cyclic interface](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) supplies the known actual division ring D(V) and the precise scalar-fraction exclusion used for the initial clearing cases.
The [finite-index and tower result](Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries) retains the separate failed finite-index reduction and does not supply the new opposite-root conclusion.
The [C370 bounded-cutoff and trivial-intersection arguments](Yin_C_A0370_v3.md#bounded-cutoffs-separate-distinct-double-cosets) and [C373 cutoff construction](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) provide the actual denominator and Hilbert-space mechanisms adapted completely below.
The standard cyclic Haar functional calculus and canonical group conditional expectation are used at their actual bounded-operator scopes.
No affiliated conditional expectation or continuity under unbounded measure limits is assumed.

## Argument

### Scope and the already cleared cases

Use the actual vertex and cyclic target of [C382 v2](Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries):
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\qquad
 b=I+3E_{12},\quad H=\langle b\rangle,\quad
 R=\mathbb CV,\quad D=D(V).
\]
All affiliated rings use the canonical subgroup inclusions into U(V).
The selected two-by-two question is whether
\[
 a,B,C,d\in R,\quad d\ne0,\quad
 s=a-Bd^{-1}C\ne0,\quad s\in U(H)
                      \quad\Longrightarrow\quad s\in\mathbb C(b).
                                                               \tag{1}
\]
The known D is a division ring, so every nonzero d in R is an actual affiliated unit.
This does not make d a unit of R.
General (1) remains unresolved; the assertions proved below have the exact scope in the Statement.

If B is a unit of R, then
\[
              (dB^{-1})s=dB^{-1}a-C\in R,
\]
with \(0\ne dB^{-1}\in R\).
If C is a unit of R, then
\[
                    s(C^{-1}d)=aC^{-1}d-B\in R,
\]
with \(0\ne C^{-1}d\in R\).
In either case the [single scalar-fraction exclusion](Yin_C_A0382_v1.md#the-exact-first-possible-two-term-failure) already gives \(s\in\mathbb C(b)\).
This covers nonzero scalar multiples of single group elements in either outer position.
The equations do not apply merely because B or C is a unit in the larger D.
If B or C is zero, s=a belongs to R and its membership in U(H) puts it in \(\mathbb CH\) by bounded Fourier support.

### Opposite roots have no nontrivial conjugate cyclic intersection

Put
\[
                         u=I+3E_{21},\qquad T=\langle u\rangle.
\]
For every \(v\in V\),
\[
                          H\cap vTv^{-1}=\{1\}.             \tag{2}
\]
Indeed, suppose \(v u^m v^{-1}=b^\ell\) with nonzero integers m and \(\ell\).
As \(E_{21}^2=E_{12}^2=0\), this is exactly
\[
                         m vE_{21}v^{-1}=\ell E_{12}.
\]
The integer matrix \(vE_{21}v^{-1}\) is primitive: its entries have gcd one.
Conjugating by the integer unimodular matrices v and \(v^{-1}\) expresses its entries as integer combinations of those of \(E_{21}\), and the reverse conjugation expresses the single nonzero entry one of \(E_{21}\) as an integer combination of its entries.
Taking gcds of the entries in the displayed equality therefore gives \(|m|=|\ell|\).
After cancelling m over the integers,
\[
                         vE_{21}v^{-1}=\pm E_{12}.
\]
But \(v\equiv v^{-1}\equiv I\pmod3\), so its left side reduces to \(E_{21}\), which is neither \(E_{12}\) nor \(-E_{12}\) over \(\mathbb F_3\).
This contradiction proves (2), including powers divisible by arbitrarily high powers of three.
The primitive-matrix step occurs before reduction modulo three; no division by a possibly zero residue of m is made.

Consequently, for every \(v,w\in V\), the set
\[
                              vTw\cap H
\]
has at most one element.
If both \(v u^k w=h\) and \(v u^j w=h'\) lie in H, then
\(hh'^{-1}=v u^{k-j}v^{-1}\) belongs to the intersection in (2), forcing k=j and h=h'.

### A finite polynomial conditional expectation for every bounded cyclic coefficient

Let \(r\in\mathcal N(T)\) be arbitrary and bounded, and write
\[
                  \widehat r(k)=\tau(r u^{-k})\qquad(k\in\mathbb Z).
\]
For \(v,w\in V\), the canonical conditional expectation satisfies
\[
 E_H(vrw)=
 \begin{cases}
  \widehat r(k)h,&v u^k w=h\in H\text{ for the unique such }k,\\
  0,&vTw\cap H=\varnothing.
 \end{cases}                                                \tag{3}
\]
To prove this, approximate r in \(L^2(T)\) by its finite Laurent Fourier sums.
Multiplication on the two sides by group unitaries preserves the L2 norm, and E_H is the L2 orthogonal projection onto \(L^2(H)\).
On every finite Fourier sum it retains precisely the group labels belonging to H.
The preceding uniqueness leaves at most the single term in (3), and the L2 limit proves the same bounded-operator identity for r.
Only bounded conditional expectations are used.

For arbitrary finite sums \(B=\sum_v\beta_vv\) and \(C=\sum_w\gamma_ww\) in R, it follows that
\[
       E_H(B r C)
          =\sum_{\substack{v\in\operatorname{supp}B,\ w\in\operatorname{supp}C\\
                           v u^{k(v,w)}w=h(v,w)\in H}}
               \beta_v\gamma_w\widehat r(k(v,w))h(v,w)
                            \in\mathbb CH.                  \tag{4}
\]
There are at most \(|\operatorname{supp}B|\,|\operatorname{supp}C|\) contributions before collecting equal H labels.
Their possible H labels depend only on the two finite outer supports, not on r.
The outer coefficients may involve arbitrary elements of V; they are not confined to a free subgroup or the centralizer of b.

In particular, let \(p\in\mathbb C[z,z^{-1}]\) have no zeros on the unit circle, put \(d=p(u)\), and let \(r=d^{-1}\).
The cyclic Haar functional calculus makes r bounded, so (4) applies.
For every \(a,B,C\in R\),
\[
                 s=a-Bp(u)^{-1}C\in U(H)
                     \quad\Longrightarrow\quad s\in\mathbb CH.
                                                               \tag{5}
\]
Indeed s is bounded in N(V), so its affiliation to H puts it in N(H); hence
\(s=E_H(a)-E_H(Bp(u)^{-1}C)\), which is a finite H polynomial by (4).
This proves more than membership in \(\mathbb C(b)\) for this denominator class.
It does not require either B or C to be a group-ring unit or assume that a single scalar group-ring denominator can be found for the resulting Schur complement.
Its output support has at most
\(|\operatorname{supp}a\cap H|+|\operatorname{supp}B|\,|\operatorname{supp}C|\)
labels before possible cancellations.
The zero Schur complement is allowed in (5).

Assertion (5) allows unrestricted finite outer support in V with this opposite-root denominator.
The statement is not a new whole-group canonical-rank theorem and does not settle a denominator involving several group directions.
Nor does it settle cyclic p with a unit-circle zero, where its actual inverse is unbounded.

### What the double-coset cutoff argument actually supplies

For the specific H and T above, the bounded-cutoff proof in [C370 v3](Yin_C_A0370_v3.md#bounded-cutoffs-separate-distinct-double-cosets) and its trivial-intersection Hilbert tensor step adapt to the actual map
\[
 \bigoplus_{HgT\in H\backslash V/T}
                U(H)\otimes_{\mathbb C}U(T)
      \longrightarrow U(V),\qquad f\otimes r\longmapsto fgr,
                                                               \tag{6}
\]
where one g is chosen for each double coset and all sums are finite.
This map is injective.
Here both ends are actual affiliated rings; no assertion that U(T) is a division ring is made.

For completeness, take a proposed finite relation and choose one bounded positive affiliated unit \(\alpha\in\mathcal N(H)\) making all left coefficients \(\alpha f_i\) bounded, and one \(\beta\in\mathcal N(T)\) making all right coefficients \(r_i\beta\) bounded.
The [common left and right cutoff formulas](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) provide these units with their respective multiplication orders.
The bounded terms for distinct double cosets have orthogonal Fourier supports in HgT, so each component relation vanishes separately.
Within a fixed component, (2) makes
\[
 H\times T\longrightarrow HgT,\qquad(h,t)\longmapsto hgt
\]
a bijection and hence induces a unitary \(\ell^2(H)\bar\otimes\ell^2(T)\to\ell^2(HgT)\).
For bounded left and right coefficients, their product vector is the image of the corresponding Hilbert tensor, by finite-group-ring approximation and the L2 product estimate.
Choose the finitely many left factors of the original algebraic tensor to be complex-linearly independent.
Multiplication by the affiliated unit \(\alpha\) preserves their independence; Hilbert tensor independence then forces every \(r_i\beta=0\), and cancellation of \(\beta\) gives every \(r_i=0\).
This proves (6), with no scalar Ore clearing.

The unresolved expression \(BrC\), for unbounded \(r\in U(T)\), is not in the displayed form with a fixed right U(T) leg merely because C is a finite group-ring element.
Its expansion contains terms \(v r w\), whose right translation w occurs after the affiliated coefficient.
Moving w to the left replaces T by \(w^{-1}Tw\), generally giving several different right coefficient algebras.
A common right cutoff chosen in U(V) for that enlarged list need not lie in U(T) and need not preserve the double-coset Fourier supports used above.
Thus (6) does not by itself establish the required intersection for this two-sided list.
No injection for that enlarged multi-subgroup sum or elimination of the right translated affiliated coefficients has been proved here.

### Fixed-size rational approximants still do not justify passing conditional expectation

For \(0<\rho<1\), consider the actual cyclic Poisson kernel
\[
 P_\rho(u)
 =\frac{1-\rho^2}{(1-\rho u)(1-\rho u^{-1})}
 =\left(\frac{1+\rho^2}{1-\rho^2}
       -\frac{\rho}{1-\rho^2}(u+u^{-1})\right)^{-1}.
                                                               \tag{7}
\]
Each term is bounded and is the inverse of an actual unit in the fixed group-ring space
\(\operatorname{span}_{\mathbb C}\{1,u,u^{-1}\}\).
On the Haar circle it converges to zero at every point except the null singleton one, hence converges to zero in measure as \(\rho\uparrow1\).
Its norm is \((1+\rho)/(1-\rho)\), so these norms are not uniformly bounded.

The norm-convergent Fourier series for each fixed \(\rho<1\) is
\[
           P_\rho(u)=1+\sum_{k\ge1}\rho^k(u^k+u^{-k}).
\]
Since \(H\cap T=\{1\}\), formula (3) gives
\[
                          E_H(P_\rho(u))=1
                              \quad\text{for every }\rho<1.
                                                               \tag{8}
\]
Thus the conditional expectations do not converge to the conditional expectation of the measure limit zero, even though the approximants are inverse entries of a fixed-size pencil with a fixed finite-dimensional coefficient space and the limit belongs to N(H).
This does not contradict [C385](Yin_C_A0385_v1.md#decision-reviewed-fixed-pencil-limit): the measure limit zero is rational, as that theorem requires.
It shows that the theorem alone cannot identify the conditional expectation of an unbounded or merely measure-convergent expression.
No arbitrary affiliated conditional expectation is assigned in this argument.

## Remaining test and stopping boundary

The new sufficient interface closes (1) for every bounded inverse of a Laurent polynomial in the opposite-root u, with arbitrary finite V coefficients on both sides, and identifies the answer as a finite H polynomial.
The adapted double-coset injection is valid in its stated one-right-subgroup-leg form but leaves the general two-sided unbounded list outside its coverage.
The Poisson-kernel calculation excludes using measure convergence and fixed pencil size alone to cross that gap.

The first remaining instance within this denominator direction is \(d=1-u\), with both outer coefficients genuinely outside the group-ring-unit clearing cases and with multiple right translates not absorbed into one U(T) leg.
The conditional expectation used in (3)--(5) cannot simply be applied to this inverse.
A proof would need bounded coefficient extraction for the complete two-sided expression or a separately justified elimination of those right translates.
No such extraction or elimination is supplied here, and no search over larger word sets was undertaken.
For a negative answer to the original scaling-HNN tensor question, a proposed nonrational \(f(b)\) must still satisfy \(f(b^2)\in D(V)\), as in C382 v1.
Neither an intersection counterexample, a nonzero tensor kernel nor a nonintegral canonical rank has been constructed.

## Assessment history

### Decision opposite-root-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T13:39 |
| status | open |
| reason | The opposite-root conjugacy separation, bounded polynomial expectation and Schur descent, actual one-right-leg injection and fixed-pencil Poisson control await independent whole-chain inspection; general unbounded Schur descent remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions with arbitrary finite V outer supports, actual subgroup rings, bounded cyclic coefficients, the exact tensor domain and the nonuniformly bounded Poisson family. |
| argument | [Argument](#argument) | Whole scalar-unit clearing control, primitive integer-matrix and mod-three proof, translated cyclic support formula, bounded L2 expectation passage, two ordered cutoffs and Hilbert tensor injection, and exact Poisson computation. |
| dependency | [Actual vertex and scalar-fraction input](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) | The actual congruence vertex and division ring, canonical cyclic affiliates and the scalar group-ring denominator exclusion; no new intersection equality is inherited. |
| dependency | [Double-coset cutoff mechanism](Yin_C_A0370_v3.md#bounded-cutoffs-separate-distinct-double-cosets) | Ordered common cutoffs and disjoint bounded double-coset supports only, with the new different-subgroup actual map proved here. |
| dependency | [Trivial-intersection tensor mechanism](Yin_C_A0370_v3.md#a-trivial-intersection-gives-an-actual-hilbert-tensor-product) | The explicit group-basis Hilbert tensor identification and independence argument, adapted to the two actual affiliated coefficient rings without declaring either one a division ring. |
| dependency | [Actual common cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | The correct left and right finite-list bounded cutoff formulas and cancellation by their actual affiliated inverses. |

### Decision reviewed-opposite-root-descent

| Field | Value |
| --- | --- |
| date | 2026-12-02T13:53 |
| status | proved |
| reason | Independent whole-proof review verifies opposite-root conjugacy separation, bounded polynomial descent, the exact one-right-subgroup-leg injection and the Poisson expectation-continuity counterexample; unbounded two-sided descent remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions with arbitrary finite V outer supports, actual subgroup rings, bounded cyclic coefficients, the exact tensor domain and the nonuniformly bounded Poisson family. |
| argument | [Argument](#argument) | Whole scalar-unit clearing control, primitive integer-matrix and mod-three proof, translated cyclic support formula, bounded L2 expectation passage, two ordered cutoffs and Hilbert tensor injection, and exact Poisson computation. |
| dependency | [Actual vertex and scalar-fraction input](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) | The actual congruence vertex and division ring, canonical cyclic affiliates and the scalar group-ring denominator exclusion; no new intersection equality is inherited. |
| dependency | [Double-coset cutoff mechanism](Yin_C_A0370_v3.md#bounded-cutoffs-separate-distinct-double-cosets) | Ordered common cutoffs and disjoint bounded double-coset supports only, with the new different-subgroup actual map proved here. |
| dependency | [Trivial-intersection tensor mechanism](Yin_C_A0370_v3.md#a-trivial-intersection-gives-an-actual-hilbert-tensor-product) | The explicit group-basis Hilbert tensor identification and independence argument, adapted to the two actual affiliated coefficient rings without declaring either one a division ring. |
| dependency | [Actual common cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | The correct left and right finite-list bounded cutoff formulas and cancellation by their actual affiliated inverses. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0326_v1.md#whole-opposite-root-finding) | All four statements, the entire argument, declared dependencies, preliminary clearing cases and exact unresolved boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-opposite-root-descent)
