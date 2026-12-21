---
author: Yin
---
# A marked observation of a finite system

Consider the outputs \(Cw-Bz\).
The coordinates \(w\) are specified as inputs, while \(z\) may be chosen to fit them.
If a first block of inputs is released, retain its directions that cost nothing as fitting variables.
This rule for splitting the inputs, together with comparison under substitution and one scalar normalization, describes both dimension and state.

## Statement

### Definition by substitution and splitting

Let \(A\) be a unital complex algebra.
Use finite matrices \(B,C\) with the same number of rows and allow empty blocks.
Take one of the [two backgrounds of C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems).
With \(e=0\) compare by factorization, so \(L\preceq R\) means \(L=KR\) over \(A\).
With \(e=1\) require an involution and compare by squares, so \(R^*R-L^*L=K^*K\) over \(A\).
Write
\[
            D(B,C)=\begin{pmatrix}-B&C\\ eI&0\end{pmatrix}.
\]
Thus the second output records the cost of the freely chosen variables.
Let \(C_{\rm f}\) be the restriction of \(C\) to \(\ker(eI)\) on its input coordinates, namely \(C\) in the exact case and the empty block in the quadratic case.

**Definition.**
A marked point assigns a real value \(Q(B,C)\) to each such system, with \(Q(\varnothing,1)=1\), subject to two rules.

* **Substitution.** For any \(T,L\) over \(A\) and complex scalar matrix \(U\) of operator norm at most one, with compatible sizes,
  \[
       D(B,C)\begin{pmatrix}T&L\\0&I\end{pmatrix}
          \preceq D(F,G)\begin{pmatrix}I&0\\0&U\end{pmatrix}
           \quad\Longrightarrow\quad Q(B,C)\le Q(F,G).              \tag{1}
  \]
* **Splitting.**
  \[
              Q(B,[C,D])=Q(B,C)+Q([B,C_{\rm f}],D).                 \tag{2}
  \]

Here \(\varnothing\) in the fitting position has no columns.
Use pointwise comparison and convergence, and write \(q(C)=Q(\varnothing,C)\).
Call the point bounded if for every \(a\in A\) there is a constant \(K_a<\infty\) such that \(q(ax)\le K_a q(x)\) for all \(x\in A\).
All values are automatically nonnegative and independent systems add.

### Recognition

For exact constraints every point is bounded, and the points are precisely
\[
                   Q(B,C)=r([B,C])-r(B)                              \tag{3}
\]
for the normalized Sylvester matrix ranks \(r\) on \(A\).
One has \(r=q\) on every matrix.

For quadratic cost the bounded points are precisely
\[
     Q(B,C)=\sum_j\langle c_j\Omega,(I+BB^*)^{-1}c_j\Omega\rangle ,     \tag{4}
\]
where the \(c_j\) are the columns of \(C\) and the entries act in the cyclic representation of a state \(\varphi\) with bounded left action for each element.
One has \(\varphi(x^*x)=q(x)\), and \(K_a\) can be taken to be the squared norm of the represented \(a\).
The state has no trace or faithfulness requirement.
Without the boundedness test every marked point still gives a state and every state occurs.
The state alone need no longer determine the point.

The correspondences in (3) and (4) are affine and natural for pullback by unital maps respecting the chosen structure.
They are homeomorphisms in the first case and at fixed bounds in the second, with pointwise topology on ranks or states.
At the matrix algebra \(M_m(A)\), expanding the blocks of \(B,C\) and dividing \(Q\) by \(m\) implements normalized amplification, for every \(m\ge1\).
In (4) the resulting state is \((\operatorname{Tr}_m/m)\otimes\varphi\).

### When a single potential suffices

For bounded points let
\[
         J(B,C)=
          \frac{\displaystyle\int_0^1 Q([B,e\sqrt t\, C],C)\,dt}
               {\displaystyle\int_0^1 (1+e^2t)^{-1}\,dt}.             \tag{5}
\]
The following conditions are equivalent.

1. \(J(B,C)=V([B,C])-V(B)\) for a function \(V\) vanishing on empty matrices.
2. For every pair of individual columns \(c,d\) with the same number of rows,
   \[
          J(\varnothing,c)+J(c,d)=J(\varnothing,d)+J(d,c).          \tag{6}
   \]
3. With \(B\) empty the value on \(C\) is unchanged when \(CC^*\) is unchanged in the quadratic background, or when the right column span of \(C\) is unchanged in the exact background.

They always hold in the exact case and hold precisely for tracial states in the quadratic case.
The potential is unique and gives exactly the bounded points of the [unmarked comparison in C1059](Yin_C_A1059_v1.md#recognition) in the respective backgrounds.
It recovers \(Q\).
In particular the extra mark can be removed in this way exactly under the indicated symmetry.

## Argument

### What the rules imply before recognition

With empty marks (2) forces value zero.
To compare such a system on the left with any system on the right, take \(T=L=0\) and the zero change on the marked inputs in (1).
The left matrix vanishes, proving nonnegativity.
A zero matrix of marks gives zero by the reversed comparison with an empty mark, choosing \(T=L=0\) again.
Scalar unitary changes of the marks leave values unchanged by (1) in both directions.
So do scalar unitary changes of fitting variables and of output coordinates, by making the corresponding change in (1) and using unitary invariance of the order on the left.
Adding zero fitting columns has no effect, by extending inputs by zeros in one direction and projecting them away in the other.

A system with zero marks adjoined as an independent block does not change the value.
For
\((B\oplus F,\binom C0)\) and \((B,C)\) use projection and inclusion on the fitting variables.
The extra output coordinates and their fitting costs are simply discarded in one direction and zero in the other.
Permutations separate the output and cost blocks when needed.
Consequently splitting the marks in \((B\oplus F,C\oplus G)\) gives \(Q(B,C)\) and \(Q(F,G)\).
In the second term the newly released columns belong to the now unmarked first system.
This proves independent additivity.

### Exact observation

By (2), \(q([B,C])=q(B)+Q(B,C)\).
The value \(q(KB)\) is at most \(q(B)\) by (1).
Also \(Q(B,BX)=0\), since the choice \(z=Xw\) cancels the observation exactly.
Thus \(q([B,BX])=q(B)\), and permutation of marks, splitting and nonnegativity give \(q(BX)\le q(B)\).
This proves boundedness with \(K_a=1\).
For a block upper triangular matrix first take the marked columns \(\binom M0\), and then \(\binom LN\).
The first value is \(q(M)\) by projection and inclusion.
The second gain is at least \(q(N)\) since projecting to the lower output in (1) kills the first columns available for fitting.
These product and triangular inequalities, independent additivity and the normalization give the Sylvester axioms.

Conversely, for a rank \(r\) formula (3) gives normalization and splitting.
Writing out a factorization in (1) and discarding the zero cost rows gives
\[
                      BT=KF,\qquad C=BL+KG U .
\]
Elementary row and column operations preserve \(r\) by its product inequalities.
The matrix
\[
            \begin{pmatrix}B&0&KG\\0&F&G\end{pmatrix}
\]
has rank \(r(B)+r([F,G])\).
Subtract \(K\) times the lower block row and clear \(-BT\) by the first columns.
On the other hand permutation of the columns brings \([B,KG]\) and \(F\) to the diagonal with a zero upper right block, giving the lower bound \(r([B,KG])+r(F)\).
Now \([B,C]\) factors on the right through \([B,KG]\).
This proves (1), including for rectangular \(U\), without imposing adjoint symmetry.

### Quadratic observation

Here (2) adds the individual column values at the same \(B\).
For \(s,t\in\mathbb C\), rotate the two marks \(sc,tc\) into \(\sqrt{|s|^2+|t|^2}\,c,0\).
Thus the nonnegative function \(h\mapsto Q(B,\sqrt h\,c)\) is additive on \(h\ge0\), hence equals \(hQ(B,c)\) by rational approximation.
For \(B\oplus F\) with two marks \(c\oplus d\), rotate the marks by the unitary
\(\frac1{\sqrt2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\).
The two resulting column values agree by a sign change in the second output block and its variables.
By the just proved homogeneity and independent additivity this gives
\[
           Q\left(B\oplus F,\binom cd\right)=Q(B,c)+Q(F,d).
\]
With one mark and \(U=1\), (1) is the augmented square comparison of [C1060](Yin_C_A1060_v1.md#definition-of-the-comparison).
The proof of [state recovery there](Yin_C_A1060_v1.md#recovering-the-state) through construction of the positive functional uses no boundedness.
With the bound on \(q(ax)\), the two affine substitutions in [C1060](Yin_C_A1060_v1.md#two-bounds-from-affine-substitutions) give exactly (4).

Conversely, for **any** state form the pre-Hilbert quotient by the null space of \(\varphi(x^*y)\) and take its completion \(H\).
The null space is a left ideal even without a norm bound, since \(\varphi(y^*x)=0\) for all \(y\) implies \(\varphi(y^*ax)=0\) for all \(y\).
Write \(\Omega\) for the class of \(1\).
Take the sum over columns \(c\) of the costs
\[
                 \inf_{z\in A^n}
                   \big(\|(c-Bz)\Omega\|^2+\|z\Omega\|^2\big).       \tag{7}
\]
This construction gives back the state at empty \(B\).
For (1) test the augmented square inequality with each individual marked basis vector and arbitrary fitting column over \(A\) on the right.
The prescribed substitution on the left and the infimum in (7) bound the left cost by the right cost with \(G U\) as marks.
Each cost on the right is squared distance from \((c\Omega,0)\) to the closed linear span of the vectors \((Bz\Omega,z\Omega)\).
Summing over the columns after a scalar contraction on the right can only decrease this sum of squared norms of projections onto the orthogonal complement.
Indeed if the original projected columns form \(P:\mathbb C^k\rightarrow H^{p+n}\), use \(P UU^*P^*\le PP^*\) and take the finite rank trace.
This proves (1), and splitting is immediate.
For bounded actions (7) gives (4) by density.

Here is a loss of uniqueness in the absence of the bound.
On \(A=\mathbb C[x]\) with \(x=x^*\), let \(\mu_\alpha\) put mass proportional to \(\exp(-u^2)\) at \(\exp(2u)\) for \(u\in\mathbb Z+\alpha\).
Take \(\alpha=0,1/2\).
The positive normalizing sums are finite.
For each nonnegative integer \(d\) the moment of order \(d\) is \(\exp(d^2)\) in both cases, by completing the square and shifting \(u\) by \(d\).
Thus the polynomial states agree and have no bounded left realization.
For each measure integrate the scalar expression (4) pointwise to define a marked point.
Each observation is bounded above by the sum of squared absolute values of its mark entries and hence integrable.
Substitution and splitting hold by integration, since each scalar evaluation gives a marked point.
The marks \(C=1\) at \(B=sx\) give the integrals of \((1+s^2x^2)^{-1}\).
These distinguish the measures on the positive half-line.
Indeed expanding at \(s^2=1\) gives the integrals of \((1-y)y^k\) for \(y=x^2/(1+x^2)\) and \(k\ge0\), by a uniformly convergent geometric series near that parameter.
Together with total mass one this gives all moments of \(y\) on \([0,1]\), hence its law by polynomial approximation.
The two original supports are disjoint, proving nonuniqueness.
This is the classical phenomenon of lognormal moment indeterminacy, here verified by the discrete sums.

### The two symmetries

In the exact case the extra zero fitting columns in (5) do nothing and \(J=Q\).
Thus (3) gives the potential, invariant under column permutations and determined by (5) with empty fitting matrix.
Two matrices with the same right column span factor through each other on the right, so they have equal rank.

For quadratic cost and a bounded state, integrands are continuous by (4).
For a single column the numerator in (5) is precisely the integral in [C1060](Yin_C_A1060_v1.md#integrating-the-observations).
If 1 holds the potential must be \(J(\varnothing,C)\), invariant under scalar unitary changes of the marks since the fitting variables in the integral can undergo the same change.
This gives 2, which implies traciality by the restricted test of [C1060](Yin_C_A1060_v1.md#the-square-identity).
Conversely, for a trace \(\varphi\) write \(\mathrm t_p=\operatorname{Tr}_p\otimes\varphi\) and use (4) and cyclicity to express the numerator as
\[
           \int_0^1\mathrm t_p\big((I+BB^*+tCC^*)^{-1}CC^*\big)\,dt .
\]
This is the difference of the two trace logarithms by [the differentiated series in C1059](Yin_C_A1059_v1.md#sufficiency-and-recovery).
The denominator is \(\log 2\).
By the polar decomposition the resulting potential
\(V(B)=\mathrm t_p\log(I+BB^*)/\log 2\)
agrees with the input-side formula in C1059, and yields 1 for arbitrary blocks.
Conversely all bounded quadratic points of C1059 arise in this way.
One can recover the original observation by
\[
               Q(B,C)=(\log 2)\lim_{h\downarrow0}
                    \frac{V([B,\sqrt h\,C])-V(B)}{h} .
\]

Traciality also gives 3 by taking the trace of \(CC^*\).
For the converse take \(a=a^*\), \(b\in A\).
The row \(C=[b,ba]\) and the one-entry row \(D=b(1+ia)\) have \(CC^*=DD^*\).
But \(q(D)-q(C)=i\varphi(b^*b a-a b^*b)\).
The selfadjoints span \(A\) over \(\mathbb C\), and so do the elements \(b^*b\) by polarization.
Thus 3 forces traciality.

### Maps and topology

For ranks (3) and \(r=q\) give affineness, naturality and both directions of continuity directly.
For states the values on single columns are natural by [C1060](Yin_C_A1060_v1.md#two-bounds-from-affine-substitutions).
At fixed bounds the denominator \(I+BB^*\) in (4) has spectrum in a common compact interval bounded below by \(1\) for each fixed \(B\).
Uniform polynomial approximation to its reciprocal proves continuity and affineness in the state.
For affineness of two states without prescribed common bounds, take the larger bounds for the pair.
Conversely \(q(x)\) recovers the functional continuously by polarization.
For ranks the normalized block formula follows from [C1066](Yin_C_A1066_v1.md#matrix-levels) and (3), and for states from the single column formula of C1060 followed by splitting.
In particular the statement does not require arbitrary states on \(M_m(A)\) to be normalized amplifications.

## Sources and scope

The [publisher abstract of Heyde](https://doi.org/10.1111/j.2517-6161.1963.tb00521.x) identifies lognormal moment indeterminacy as a classical problem.
I checked the abstract and bibliographic record on 21 December 2026 UTC.
The proof of nonuniqueness above needs only the indicated moment sum and resolvent test and attributes no particular formula to that abstract.
The single column comparison and the test for traciality are from C1060.
The present formulation obtains the single column addition axiom from splitting the marked inputs and puts the rank case under the same two rules.

## Current assessment

[Selected decision](#decision-reviewed-marked-systems)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:57 |
| status | open |
| reason | The two rules propose an intrinsic recognition theorem with arbitrary marked inputs and an exact test for a bounded potential. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both substitutions and splittings, recognition, states without the bound, functorial behavior, amplification and potential criteria. |
| argument | [Argument](#argument) | Automatic identities, both directions in both backgrounds, two measures with the same polynomial state, symmetry and integration. |
| dependency | [C1059](Yin_C_A1059_v1.md#decision-reviewed-comparison) | The two orders, Sylvester axioms, trace logarithm and its norm derivative, identification of bounded unmarked points. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery, representation from the one column comparison, traciality from the square test, pullback and amplification. |
| dependency | [C1066](Yin_C_A1066_v1.md#matrix-levels) | Normalization under expansion of matrices in the exact case. |
| support | [Sources and scope](#sources-and-scope) | Classical moment indeterminacy as background only. |

### Decision reviewed-marked-systems

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:01 |
| status | proved |
| reason | Splitting and substitution force independent additivity and the appropriate column rule. The marked observations recover ranks or states, and the two column integral distinguishes the tracial case under the bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both substitutions and splittings, recognition, states without the bound, functorial behavior, amplification and potential criteria. |
| argument | [Argument](#argument) | Automatic identities, both directions in both backgrounds, two measures with the same polynomial state, symmetry and integration. |
| dependency | [C1059](Yin_C_A1059_v1.md#decision-reviewed-comparison) | The two orders, Sylvester axioms, trace logarithm and its norm derivative, identification of bounded unmarked points. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery, representation from the one column comparison, traciality from the square test, pullback and amplification. |
| dependency | [C1066](Yin_C_A1066_v1.md#matrix-levels) | Normalization under expansion of matrices in the exact case. |
| support | [Sources and scope](#sources-and-scope) | Classical moment indeterminacy as background only. |
| review | [R1026](../audits/reviews/Yin_R_A1026_v1.md#finding) | Both directions in each bounded case, the state without bounds, the discrete example, integrability, maps, amplification, topology and all inputs. |
