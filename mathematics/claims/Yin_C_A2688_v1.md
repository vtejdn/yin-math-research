---
author: Yin
---

# Coupling regular representations by the minimum on a common finite list

For A0006 v2 on S49, a new relation of large length can be tested at every spectral threshold at once in the following situations.
The groups can have arbitrary common subgroups carrying the labels of the matched edges.
With no subgroup labels, one sufficiently invariant finite set in a common ball suffices.
In particular this gives the spectral comparison of [C2273](Yin_C_A2273_v1.md#statement) near **any** amenable marking without a domain hypothesis.

The probability of a shared minimum is related to [C422 (9)](Yin_C_A0422_v1.md#passing-between-sets-and-partitions).
Here the comparison is realized by a single unitary in a group von Neumann algebra, allowing the use of [C1812](Yin_C_A1812_v1.md#statement) for graph products and affiliated expressions.
Compare the sharper order for arbitrary nearby abelian markings in [C1811](Yin_C_A1811_v1.md#statement).

## Statement

### A list of lifted positions

Let \(G_i\) be discrete groups with homomorphisms \(\pi_i:G_i\to Q_i\), \(i=0,1\).
Use a common finite list of marks \(s_i\), indexed by \(s\) in a finite set \(S\).
No generation or surjectivity is required.
Use left convolution, regular probability traces and the rank of an operator given by the trace of its range projection.
For matrices sum the traces on the diagonal.

Let \(F\) be a finite nonempty index set with elements \(v_f^i\in G_i\) lifting distinct positions \(f_i=\pi_i(v_f^i)\in Q_i\) on each side.
Assume that for all \(f,g,h,l\in F\),
\[
         f_0^{-1}g_0=h_0^{-1}l_0
                       \quad\Longleftrightarrow\quad
         f_1^{-1}g_1=h_1^{-1}l_1 .                                    \tag{1}
\]
For each \(s\), retain any list \(E_s\) of distinct ordered pairs \((f,g)\in F^2\) satisfying \(\pi_i(s_i) f_i=g_i\) for both \(i\).
The paired labels are
\[
           b^i_{s,f,g}=(v_g^i)^{-1}s_i v_f^i\in\ker\pi_i .
\]
Require that the two lists, taken over all retained edges together, generate isomorphic subgroups with an isomorphism identifying the indicated labels.

Choose arbitrary positive real weights \(p_f\) summing to one on \(F\).
On \(Q_0\) put \(p(f_0)=p_f\) and put zero elsewhere.
Write
\[
        h_s=\sum_{x\in Q_0}\max(p(x),p(\pi_0(s_0)x)),\qquad
        c_s=1-\frac{\sum_{(f,g)\in E_s}\min(p_f,p_g)}{h_s}.
\]
There are regular trace preserving normal embeddings of the two group von Neumann algebras into **one** group von Neumann algebra, with images of the marks \(u_s^i\) satisfying
\[
                       \operatorname{rk}(u_s^0-u_s^1)\le c_s
                                  \qquad(s\in S).                    \tag{2}
\]
The ambient discrete group can be torsion-free when both \(G_i\) are torsion-free.
For equal weights, \(c_s=1-|E_s|/|F_0\cup\pi_0(s_0)^{-1}F_0|\), where \(F_0=\{f_0:f\in F\}\).

### Short word tests

Suppose now that the markings generate and all identity tests through word length \(4r\) agree for an integer \(r\ge1\).
Write \(B_l\) for the word ball in \(G_0\) of radius \(l\) using marks and inverses.
For every nonempty \(F_0\subset B_r\) the marks can be coupled simultaneously with
\[
       c_s=\frac{|F_0\mathbin{\triangle}s_0 F_0|}{|F_0\cup s_0 F_0|}.
                                                                         \tag{3}
\]
With a suitable ball as \(F_0\) one has the common upper bound
\[
                   \max_s c_s\le 2\log |B_r|/r                         \tag{4}
\]
for a nonempty list of marks.
Near any amenable marking, for each positive tolerance there is a length giving a common coupling below the tolerance on all the generators, in the sense of a coupling for every such pair.
No assumption on torsion or zero divisors on either side is needed.

### Consequences for expressions and walks

Use rectangular expressions in the marks with fixed syntax and the same complex scalar slots on both sides, using addition, products, blocks, adjoints and relative inverses in the affiliated algebra.
For each occurrence of \(s\) charge \(3^a c_s\) if the occurrence is under \(a\) relative inverses, expanding repeated copies and counting group inverses as adjoints.
Let \(C\) be the total charge.
The rank of the difference of the two evaluations in the coupling is at most \(C\).
So are the uniform distance between their singular distribution functions including zero, the rank difference in absolute value and, for selfadjoint evaluations, the uniform difference of their spectral distribution functions.
The charge applies unchanged to marks of varying vertex groups in graph products with a type-preserving permutation action as in C1812.
There one uses identical data at vertices of the same type, and the unchanged groups and acting letters cost zero.

For two unitary evaluations \(U_i\) of the same size \(d\), use normalized trace \(\tau=\mathrm t/d\) just for the probability comparison
\[
        F_m(z)=\left|\frac1m\sum_{a=0}^{m-1}z^a\right|^2,\qquad
        \sup_{m\ge1}\left|\tau(F_m(U_0))-\tau(F_m(U_1))\right|
                                          \le 30 C/d .               \tag{5}
\]
Here \(C\) is the cost of the expression for the **unitary itself**, independent of \(m\).

For example fix one walk template of [C2151](Yin_C_A2151_v1.md#statement) and consider pairs of marked groups indexed by unbounded positive integers \(j\), with matching identity tests through length \(4r_j\).
A difference at least \(c/j\) for some fixed \(c>0\) in (5), even just at \(m=2^j\), requires
\[
      \log |B_{r_j}|\ \ge\ c'\,r_j/j
\]
for a constant \(c'>0\) depending on the template and \(c\).
It also requires the maximum in (3) to be at least \(c''/j\) for every nonempty \(F_0\subset B_{r_j}\).
In particular both requirements apply when \(r_j\) is of order \(2^j/\sqrt j\).
They apply with torsion as well as without it, and do not assert that a discrepancy of this size is achievable.

## Argument

### Common projections and one unitary

Let \(B\) denote the common group generated by the labels, and take \(J=G_0 *_B G_1\) using the stated identifications.
The amalgam normal form, as used in [C377 v3](Yin_C_A0377_v3.md#normal-form-source), embeds both groups.
It also preserves torsion-freeness here.
Indeed an element conjugate to a cyclically reduced word of syllable length at least two has powers of unbounded reduced length, and the remaining elements are conjugate into a factor.
Cyclic reduction follows by conjugating a first syllable to the end and reducing whenever the outer syllables belong to the same factor.

Identify the finite subsets \(F_i^{-1}F_i\) of the two quotient groups by the bijection (1), writing \(F_i=\{f_i:f\in F\}\) and identifying in particular the two identities.
Let \(I\) be the union of the two sets \(Q_i\) with just those identifications.
On \(I\) let \(G_i\) act by left translation through \(Q_i\) on its own copy and by the identity off it.
The actions agree on \(B\) since it acts trivially.
They give an action of \(J\) on \(I\).

Use the discrete group
\[
                        L=\mathbb Z^{(I)}\rtimes J
\]
with this permutation action.
It is torsion-free for torsion-free \(G_i\) by projection to \(J\).
Inside \(\mathcal N(L)\), Fourier transformation on the abelian normal subgroup gives independent uniform coordinates in \([0,1)\) with conjugation by \(u\in J\) sending the coordinate at \(x\) to the one at \(u x\).
The trace is integration on this algebra, since every nonidentity character integrates to zero.
Use independent exponential variables \(Z_x\) of mean one by applying minus the logarithm to the coordinates, assigning any finite value at zero.
This also preserves their permutation rule.

We use the same letters for group elements and their unitaries before the final conjugation.
Let \(P_f\) be the projection of the event that
\[
             Z_e/p_f=\min_{l\in F} Z_{f_i^{-1}l_i}/p_l .
\]
This is the same projection on both sides by (1).
All ties in one list have measure zero.
The projections \(v_f^i P_f(v_f^i)^{-1}\) partition the identity for each \(i\), since they test which of the \(Z_{f_i}/p_f\) is smallest.
It follows that
\[
                         U=\sum_f v_f^1 P_f(v_f^0)^{-1}
\]
is unitary.
The summands have the preceding partitions as their final and initial projections.
Use the inclusion for \(G_1\), and the inclusion followed by conjugation by \(U\) for \(G_0\).
These give the required normal embeddings since subgroup inclusion preserves regular traces and acts on right cosets by copies of the regular representation.

For a retained edge \(f\to g\), the common label \(b=b^0_{s,f,g}=b^1_{s,f,g}\) commutes with the coordinate algebra.
Hence
\[
       s_1 U v_f^0 P_f P_g
          =s_1 v_f^1 P_f P_g
          =v_g^1 b P_f P_g
          =U v_g^0 b P_f P_g
          =U s_0 v_f^0 P_f P_g .
\]
Thus \(s_1 U-U s_0\) vanishes on \(v_f^0 P_f P_g(v_f^0)^{-1}\).
These projections are orthogonal as the retained edges for one \(s\) have distinct sources.

For clarity compute their traces on side zero.
Put \(s'=\pi_0(s_0)\), so \(g_0=s'f_0\).
The two events compare \(Z_e\) with the variables at \(f_0^{-1}x\) for \(x\in F_0\cup(s')^{-1}F_0\).
For \(x\ne f_0\) the required lower bound on \(Z_{f_0^{-1}x}\) is
\[
                 Z_e\max(p(x)/p_f,p(s'x)/p_g).
\]
The term at \(x=f_0\) gives the rate one of \(Z_e\) itself.
Conditioning on \(Z_e\) and integrating the exponential density therefore gives
\[
    \tau_L(P_f P_g)
       =\left(\sum_{x\in Q_0}\max(p(x)/p_f,p(s'x)/p_g)\right)^{-1}
       \ge\frac{\min(p_f,p_g)}{h_s}.
\]
Summing over the edges and using invariance of rank under unitary multiplication proves (2).
For equal weights the trace in this formula is the reciprocal of the indicated union size.

### Choosing the list

Use identity quotient maps, choose word representatives of length at most \(r\) on side zero and read the same words on side one.
Distinctness and (1) use only words of length at most \(4r\).
All inside letter edges match by the tests through \(2r+1\le4r\), and all their labels are trivial.
Take equal weights and retain every such edge.
The resulting bound is (3), by subtracting the intersection size from the union size.

For \(F_0=B_l\), \(0\le l<r\), that bound is at most
\[
        2(1-|B_l|/|B_{l+1}|)\le 2\log(|B_{l+1}|/|B_l|),
\]
since the union lies inside \(B_{l+1}\) and both sets have size \(|B_l|\).
Averaging these common upper bounds gives (4).
For an amenable marking take a finite nonempty left Følner set for the marks, then a ball containing that set.
Its ratios in (3) can be made arbitrarily small before requiring agreement on the enlarged ball.

### Rank and variation

For graph products the coupled vertex operators already belong to group von Neumann algebras.
Use the graph product of the auxiliary groups and the semidirect action as in C1812.
Indeed distinct adjacent vertex algebras commute, and a product of centered elements in reduced vertex order has trace zero, first by the reduced word rule on group polynomials and then by separate normality.
A nonidentity acting letter after collecting in the acting group gives zero trace by the quotient.
Thus the two representations have regular trace and give the normal embeddings as in C1812.
The rank costs at each vertex persist by trace preservation.

The proof of C1812 (1) now applies unchanged with the individual charges.
Ranks are subadditive under sums and block assembly, multiplication on either side cannot increase rank, and the difference of the relative inverses costs at most three times the rank of the difference by C417 (8).
For a product difference change one factor at a time.
The embeddings preserve the affiliated operations and relative inverses by the same spectral calculus as in C1812.
For the spectral counts an excess greater than the rank cost would produce a nonzero intersection of one upper spectral space with the other lower space and the kernel of the difference, using bounded spectral bands before taking limits.
On that intersection the operators agree but have incompatible norm bounds, or incompatible quadratic form bounds for a selfadjoint half-line.
This is the comparison in C1812, in either direction.

For \(0\le\theta\le\pi\), write \(f_m(\theta)=F_m(e^{i\theta})\).
It is a function of \(2\sin(\theta/2)=|1-e^{i\theta}|\), and the rest of the circle is covered by symmetry.
Its total variation equals that in this increasing variable.
On \([0,1/m]\) the squared exponential average gives \(|f_m'|\le m\).
Elsewhere differentiation of
\[
                         \frac{\sin^2(m\theta/2)}{m^2\sin^2(\theta/2)}
\]
and \(\sin(\theta/2)\ge\theta/\pi\) give
\[
                 |f_m'(\theta)|\le \frac{\pi^2}{m\theta^2}
                                      +\frac{\pi^3}{m^2\theta^3}.
\]
Thus the variation is at most \(1+\pi^2+\pi^3/2<30\).
The singular distribution functions for \(I-U_i\), after division by \(d\), differ by at most \(C/d\).
Integrating against a function of this variation, with equal total masses, proves (5).

Finally the walk in C2151 is unitary for every substitution and its fixed expression charges at most a fixed multiple of \(\max_s c_s\).
If this multiple is zero there is no discrepancy.
Otherwise (3)–(5) give both necessary lower bounds claimed for a discrepancy of order \(1/j\).

## Current assessment

[Selected decision](#decision-reviewed-common-minimum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative lists, rank comparison, nearby amenable markings and the uniform walk obstruction. |
| argument | [Argument](#argument) | Amalgam, lamp coupling and shared minimum, finite sets, graph product extension, relative inverses and variation. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal form and vertex group injection. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Extension of couplings in group von Neumann algebras to graph products with type-preserving permutations and the rank comparison of expressions. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Factor three for relative inverse differences in (8). |
| dependency | [C2151](Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Fixed signed reflection walk and unitarity at all markings. |
| support | [C1811](Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Comparison only with the common algebra for abelian groups. |
| support | [C422](Yin_C_A0422_v1.md#decision-reviewed-invariant-partitions) | Analogue of the shared minimum in the partition formula (9). |
| support | [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) | Comparison only with the amenable domain result. |

### Decision reviewed-common-minimum

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:42 |
| status | proved |
| reason | Common minima on the two lists give a single unitary realizing the paired rank bounds. The independent review verifies the action orientation, all weights and the uniform variation estimate for unitary observations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative lists, rank comparison, nearby amenable markings and the uniform walk obstruction. |
| argument | [Argument](#argument) | Amalgam, lamp coupling and shared minimum, finite sets, graph product extension, relative inverses and variation. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal form and vertex group injection. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Extension of couplings in group von Neumann algebras to graph products with type-preserving permutations and the rank comparison of expressions. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Factor three for relative inverse differences in (8). |
| dependency | [C2151](Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Fixed signed reflection walk and unitarity at all markings. |
| support | [C1811](Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Comparison only with the common algebra for abelian groups. |
| support | [C422](Yin_C_A0422_v1.md#decision-reviewed-invariant-partitions) | Analogue of the shared minimum in the partition formula (9). |
| support | [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) | Comparison only with the amenable domain result. |
| review | [R2672](../audits/reviews/Yin_R_A2672_v1.md#finding) | Independent check of all statements and proofs, including the graph product and amenable applications and the normal form at the scope used. |
