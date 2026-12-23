---
author: Yin
---
# Lifting ordered division at proper cuts through all prime powers

The ordered division ring of [C1464](Yin_C_A1464_v1.md#statement) over a residue field gives a length comparison at every finite precision.
The argument allows a larger residue division ring, obtained by approximating operators on initial segments.
This avoids assuming vanishing of a self-Tor group.
In particular, under the order hypotheses below all denominator primes disappear from the last determinant in terminating two-row elimination.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C1463](Yin_C_A1463_v1.md#statement) and [C1464](Yin_C_A1464_v1.md#recovering-a-leading-term-after-cancellation) with the length argument of [C1454](Yin_C_A1454_v1.md#dividing-a-row-over-the-complete-ring).
Compare [C1453](Yin_C_A1453_v1.md#statement) for the lift using first self-Tor.

## Statement

### A valuation ring of actions

Let \(V\) be a commutative discrete valuation ring with central uniformizer \(\pi\), normalized valuation \(v\), residue field \(k\) and quotients \(V_N=V/\pi^N V\).
Suppose \(G\) has a right order with cofinal order-preserving left translations and the stabilizer of each nonempty proper lower segment has a right Ore group algebra over \(k\).
Write \(D\) for the division ring \(D_+\) of [C1464](Yin_C_A1464_v1.md#hypotheses-and-the-series-ring).

There exists a complete discrete valuation ring \(\mathcal O\), possibly noncommutative, containing \(VG\) with central uniformizer \(\pi\) and residue division ring \(D'\) containing \(D\) over \(kG\).
Its ring \(\mathcal O[1/\pi]\) is a division ring, and \(\mathcal O_N=\mathcal O/\pi^N\mathcal O\) acts faithfully on the \(V_N\)-series with reverse well-ordered support by right actions extending that of \(V_N G\).
These actions commute with reduction.
In particular for matrices over \(VG\),
\[
                \operatorname{rk}_{D}(\bar A)
                        \le\operatorname{rk}_{\mathcal O[1/\pi]} A. \tag{1}
\]
No identification of \(D'\) with \(D\) or of the lifted rank with the regular rank is needed.

### Length and the last determinant

Take \(T\in M_{n,m}(VG)\) with labels \(a_i,b_j\in G\) satisfying \(a_i s\le b_j\) on every term \(s\) of \(T_{ij}\).
Use \(B_{ij}=(T_{ij})_{a_i^{-1}b_j}\).
For the action on columns, with right module lengths, one has
\[
           \operatorname{len}_{\mathcal O_N}\operatorname{coker}(T\bmod\pi^N)
            \ \le\
           \operatorname{len}_{V_N}\operatorname{coker}(B\bmod\pi^N)
                      \qquad(N\ge1).                                \tag{2}
\]
If \(B\) has full row rank, the length of the cokernel of \(T\) over \(\mathcal O\) is at most \(\min_{|J|=n}v(\det B_{*,J})\).

For a matrix over \(V[\{g:g\le1\}]\), a polynomial row \(\psi\) over \(VG\) with \(\bar\psi\ne0\) and \(\psi T=0\bmod\pi^N\) forces
\[
                        v(\det [T]_{1,*,J})\ge N\qquad (|J|=n),       \tag{3}
\]
where the subscript \(1\) means coefficient at the identity.
In the [terminating integral elimination of C1449](Yin_C_A1449_v1.md#application-to-the-logarithmic-determinant), there is no denominator loss at any prime \(l\) where the order hypotheses hold over \(\mathbb F_l\).
In particular, if the left translations as above are cofinal and all proper nonempty cut stabilizers are amenable, at rank two the last determinant \(\Delta\) is a nonzero integer and
\[
                             \mathcal P_G(A)\ge\log|\Delta|\ge0 .     \tag{4}
\]
Here \(\mathcal P_G\) omits zero and uses the summed regular trace.
At rank one the nonnegative sign already follows from C1449.
There is no bound required on the number of subtractions and no conclusion of general termination.

## Argument

### Finite precision and the two orders

For either order let \(E_N^\pm\) be the \(V_N\)-modules of series with the corresponding support properties of [C1464](Yin_C_A1464_v1.md#hypotheses-and-the-series-ring).
Use right actions in order of application.
We use compatible systems \(F\) of \(V_N\)-linear actions \(F_N\) on \(E_N^+\) with adjoints on \(E_N^-\), compatible also for the adjoints.
The pairing is \(\sum_g\xi_g\eta_g\), a finite sum separating both spaces by monomials.
An adjoint system uses the opposite multiplication.
All systems considered commute on both sides with the order-preserving left translations.
Use \(E_{\le x}\) and \(E_{<x}\) for the two support restrictions on the plus side at the indicated precision, and the analogous opposite restrictions for the minus side.

Call an action small at \((N,x,y)\) when
\[
                         E_{\le x} F_N\subset E_{<y}.                \tag{5}
\]
By pairing with monomials, equivalently its adjoint takes the minus space supported at or above \(y\) into the one strictly above \(x\).
Smallness persists at smaller precisions by lifting inputs on their supports.
Any finite list of such tests is implied by one with maximum precision, largest input and smallest output label.

Say an action is bounded on initial segments if at each \(N,x\) it sends \(E_{\le x}\) into some \(E_{\le y}\), and likewise in the reverse order for the adjoint.
As a consequence for each \(N,y\) there is a \(b\) for which \(E_{<b} F_N\subset E_{<y}\), by the bound on the adjoint.
No change to an open segment with a last element is required.
Sums and products preserve these boundedness properties.

A compatible system with both actions invertible at precision one is invertible at each precision, preserving adjunction and compatibility.
Indeed the successive layers of \(E_N^\pm\) under multiplication by \(\pi\) are the original field spaces at precision one, by coefficient lifting.
Use the finite filtration argument of [C1462](Yin_C_A1462_v1.md#acting-on-the-right-at-all-precisions).
If the original system is bounded on initial segments and its residue has increasing leading bijections on both spaces, its inverse is bounded on initial segments too.
Given an output supported at most at \(y\), first solve at precision one, with a bound on the input by the inverse leading map at \(y\).
Lift that solution on the same support, subtract its image and divide the residual by \(\pi\).
The residual has a support bound independent of the particular output by the assumed boundedness.
Induction at the lower precision gives the desired bound, and the reverse proof is identical.

### Lifting an upper bound modulo the uniformizer

Let \(S\) consist of systems obtained from \(VG\) by arithmetic and by inverting expressions whose action at precision one is nonzero.
Induction using C1464 proves that these inversions are defined on both sides, since the nonzero residue actions have increasing leading bijections and the inverse lifts as above.
These are bounded systems because polynomials are bounded and the inverse step preserves boundedness.
They form a ring and the map \(S\to D\) is onto by lifting the coefficients in any rational expression for a member of \(D\).
We do not assume that its kernel equals \(\pi S\).

An action respects \(x,y\) through precision \(N\) when at that precision it takes \(E_{\le x}\) into \(E_{\le y}\) and \(E_{<x}\) into \(E_{<y}\).
Its scalar at these levels is the action between the one-coordinate quotients, in \(V_N\).
The following implication for \(s\in S\) is crucial, allowing \(x s_1=0\):
\[
 \operatorname{supp}(x s_1)\subseteq\{g:g\le y\}
 \quad\Longrightarrow\quad
 \begin{cases}
           s=L+\pi Q,\qquad L,Q\in S,\\
           L\text{ respects }x,y\text{ at every precision}.
 \end{cases}                                                       \tag{6}
\]
Here \(x\) on the left is a monomial.
Its output at \(y\) gives the residue of the scalar of \(L\).
When the output there is zero, we can require **smallness** of \(L\) at \((N,x,y)\) for every \(N\).

To see this, in [the tuple argument of C1464](Yin_C_A1464_v1.md#three-evaluations-and-the-finite-rules) use the additional component \(S/\pi S\) in place of the analytic component.
The group ring \(kG\) maps to that ring by coefficient lifting, since different lifts of polynomial coefficients give differences in \(\pi S\).
Every element there whose residue in \(D\) is nonzero is a unit by the definition of \(S\).
Thus the polynomial inverses in [C1463](Yin_C_A1463_v1.md#simultaneous-replacements) evaluate there, as do all inverses used for the tuples.
The finite equations in [C1464, (4) and (5)](Yin_C_A1464_v1.md#passing-an-upper-part-through-an-expression) only use those inverses and ring identities.
At an inverse node the child has an expression in the same tuple ring by induction on the original inversion depth.
This proves (5) of C1464 with the new component, even at zero series value.
In particular it gives a finite expression at \(x,y\) for the actual class of \(s\) in \(S/\pi S\).

Lift field coefficients in this expression to \(V\).
One can ensure that every step with coefficient zero has scalar **exactly zero** at every precision.
For a sum, once its children have been lifted, their scalar sum is some \(c\in V\).
If its residue is zero, append the monomial \(-c x'^{-1}y'\) to this sum at the current labels \(x',y'\).
This leaves its class in \(S/\pi S\) unchanged.
For products a zero field coefficient already has a zero factor, and strict widening gives zero exactly.
Zero and monomial rules are immediate.
For an inverse the child has scalar a unit of \(V\).
At precision one it gives bijections on both support restrictions because the leading bijection takes its input label to its output label.
At every higher precision these two restrictions remain bijective by lifting on the prescribed supports through the finite filtration.
Hence the inverse respects the exchanged levels, with scalar the inverse in \(V\).
This induction gives (6) including the strict version.

### Approximation on initial segments

Define \(\mathcal O\) to consist of the compatible systems as above which for each \((N,x,y)\) admit \(s\in S\) with \(F-s\) small at that test.
They are bounded on initial segments by approximation, using the adjoint equivalence for the reverse side.
They form a ring.
For a product \(F G'\), first choose \(s\) so that \((F-s)G'\) is small at the desired test, using the bound on the adjoint of \(G'\).
Then choose \(t\) so that \(s(G'-t)\) is small, using the bound on \(s\).

For every \(F\in\mathcal O\) the action of \(F_1\) either vanishes or has a strictly increasing leading bijection with inverse the leading bijection of the adjoint.
Here is a direct proof.
If \(x F_1=0\), approximate at \((1,x,y)\) for arbitrary \(y\).
Then \(x s_1\) is supported below \(y\), so every input supported at most at \(x\) is sent below \(y\) by \(s_1\), by the leading map of its residue or by vanishing.
This holds for \(F_1\) too.
Vary \(y\) and use cofinal left translations as in [C1464](Yin_C_A1464_v1.md#from-one-leading-term-to-a-bijection) to get \(F_1=0\).
The same argument applies to the adjoint.

Otherwise take \(y=v_+(x F_1)\) for each \(x\).
Approximation at \((1,x,y)\) gives the same top term on \(x\) for \(s_1\), hence the full leading rule at \(x\) for \(F_1\), with all smaller inputs giving strictly smaller labels.
The adjoint approximation gives leading label \(x\) on \(y\) by C1464 for \(s_1\).
Starting on the reverse side gives the other composition.
Both actions are bijective by [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).

The inverse of such an \(F\) belongs to \(\mathcal O\).
Indeed its compatible inverse is bounded by the lifting argument above.
Fix \((N,x,y)\) and take \(a\) with \(E_{\le x}F_N^{-1}\subseteq E_{\le a}\).
Choose \(s\in S\) so that
\[
                        K=(s-F)F^{-1}
                  \quad\text{is small at }(N,\max(a,y),y).
\]
This is possible by boundedness of the adjoint of \(F^{-1}\).
Now \(1+K=sF^{-1}\) acts as the identity on the boundary quotient at \(y\).
In particular \(s_1\ne0\), so \(s^{-1}\in S\).
The leading bijection of \(1+K_1\) fixes \(y\) by the product rule and this quotient.
The inverse of \(1+K\) consequently preserves \(E_{<y}\) at precision \(N\) by the same restriction and lifting argument as for (6).
Thus
\[
                   s^{-1}-F^{-1}=-F^{-1}K(1+K)^{-1}
\]
is small at \((N,x,y)\), as needed.

### Division by the uniformizer

If \(F_1=0\) then \(F\) is uniquely divisible by \(\pi\) among compatible systems.
Define the quotient at precision \(N\) by lifting an input to \(N+1\), applying \(F_{N+1}\) and dividing the output by \(\pi\) to obtain an element at precision \(N\).
Changing the lift contributes zero since \(F_{N+1}\) maps into \(\pi E_{N+1}^+\).
All support conditions for series persist under this operation.
The adjoint is obtained by the same construction, using the pairing at precision \(N+1\) and cancelling \(\pi\).
Compatibility and commutation with the left translations follow on lifts.
Uniqueness follows since \(\pi\) kills no nonzero compatible system, by looking one precision higher.

For \(F\in\mathcal O\) the quotient is still in \(\mathcal O\).
For a desired test \((N,x,y)\), approximate \(F\) by \(s\in S\) at \((N+1,x,y)\).
Then \(s_1\) is small at \((1,x,y)\).
Use (6) with \(L\) small at all these levels.
We have
\[
                     F/\pi-Q=(F-s+L)/\pi .
\]
This passes (5) at \((N,x,y)\), by lifting inputs on the same support.
This proves the asserted divisibility within the ring of approximable actions.

The image \(D'\) at precision one is therefore a division ring containing \(D\).
The reduction map on \(\mathcal O\) has kernel \(\pi\mathcal O\).
By iteration, vanishing at precision \(N\) is equivalent to membership in \(\pi^N\mathcal O\), proving faithfulness at each precision.
The ring is complete because a compatible family of classes gives the actions at each precision and their unique adjoints, and each required approximation only uses one precision.
Every nonzero member is \(\pi^j\) times a unit by the first nonvanishing precision and the inverse argument.
This proves the valuation assertions, including the division ring after inverting \(\pi\).
The action of \(VG\) is faithful by testing monomials at every precision.
A square submatrix invertible in \(D\) after reduction is invertible over \(\mathcal O\) by lifting the residue inverse and correcting on both sides by geometric series.
This also gives (1).

### Lifts through a given precision and the length bound

For \(0\ne q\in D'\) and \(y=m_q(x)\), there is a lift \(t\in\mathcal O\) respecting \(x,y\) through any **prescribed** precision \(N\), with unit scalar.
Take any lift \(F\), approximate at \((N,x,y)\) by \(s\in S\) and apply (6) to \(s\).
Then \(t=L+F-s\) has residue \(q\), respects the levels through \(N\) and has the required scalar.
The lift can depend on \(N\).

We detail why fixed precision suffices for the [row division of C1454](Yin_C_A1454_v1.md#dividing-a-row-over-the-complete-ring).
Consider a square matrix over \(\mathcal O\) whose entries respect \(a_i,b_j\) through precision \(M\), with scalar matrix over \(V_M\) of determinant valuation \(d<M\).
This valuation is independent of the lifts to \(V\).
We claim the length over \(\mathcal O\) of its cokernel is at most \(d\).
If the residue is invertible the claim follows from completeness.
Otherwise take a nonzero row \(\eta\) over \(D'\) annihilating the residue on the left.
Set
\[
         x=\min_{\eta_i\ne0}m_{\eta_i}^{-1}(a_i),
\]
and take \(j\) achieving the minimum.
The elements \(q_i=a_j^{-1}x\eta_i\) have leading outputs from \(a_j\) at most \(a_i\) when nonzero, with equality at \(j\).
Lift to \(t_i\) respecting \(a_j,a_i\) through precision \(M\), using zero at zero and widening where needed.
In particular \(t_j\) is a unit with unit scalar.

Replace row \(j\) by \(\sum_i t_i T_i\), with \(T_i\) denoting the current rows, then divide that row by \(\pi\).
The first step is invertible on the target of the column map, and the division is possible because the residue row is zero.
The scalar determinant before division changes by a unit factor since the level scalars multiply and add.
It follows already that \(d\ge1\).
After division the new row respects its labels through \(M-1\) with the divided scalars, by lifting inputs on their supports.
The determinant valuation is \(d-1<M-1\).
Induction gives length at most \(d-1\) on this new matrix.
Scaling the target coordinate back by \(\pi\) is injective with simple cokernel \(D'\), so the length before division is greater by exactly one.
This proves the claim without requiring a single lift to work through all precisions.

For the original polynomial matrix \(T\), the label conditions hold at every precision.
Use the claim on each nonzero scalar minor at a precision larger than its determinant valuation.
At full row rank, restoring further columns only decreases the length.
For (2), a scalar minor \(B_{I,J}\) of size \(r\) with nonzero determinant gives the bound
\[
             (n-r)N+v(\det B_{I,J})
\]
on the left side, by reducing and adding columns on those rows and then restoring the omitted target coordinates, each costing at most \(N\).
The empty minor is permitted.
The minimum equals the right side by [the minor argument of C1454](Yin_C_A1454_v1.md#truncating-the-length-bound), or by diagonalizing the scalar matrix over \(V\) and summing the valuations truncated at \(N\), including missing rows.
The same diagonal elimination over \(\mathcal O_N\) gives equal lengths for the left row kernel and the right column cokernel, since entries are powers of the central \(\pi\) times units.
A row in (3) has at least one unit entry over \(\mathcal O_N\) by the faithful residue action on group polynomials.
Its multiples alone supply length \(N\) in the left kernel, proving (3) by (2).

Finally take \(V=\mathbb Z_{(l)}\) and the [translated order and relation of C1449](Yin_C_A1449_v1.md#from-the-last-comparison-to-a-congruence).
Comparing \(xg,xh\) transports the given order by a right-equivariant bijection, so corresponding cut stabilizers are unchanged.
Order-preserving left translations are conjugated under this transport and their orbits remain cofinal.
For positive denominator exponent \(N_l\), (3) applies to the constant determinant \(l^{N_l}\Delta\), giving \(v_l(\Delta)\ge0\).
The exponent-zero case is immediate.
This proves (4) by C1449.

## Current assessment

[Selected decision](#decision-reviewed-valuation-at-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:33 |
| status | open |
| reason | The finite expression lift, approximation and inverse arguments, saturation and applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A complete discrete valuation ring of actions with enlarged residue division ring, length bounds at all precisions and the nonnegative sign under the indicated order hypotheses at termination. |
| argument | [Argument](#argument) | Lift a finite leading expression in an additional quotient, approximate operators on initial segments, divide the kernel by the uniformizer and work at a prescribed precision for row division. |
| dependency | [C1463](Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) | Simultaneous identities in the algebra presented by polynomial inversions. |
| dependency | [C1464](Yin_C_A1464_v1.md#decision-reviewed-division-at-cuts) | Division at proper cuts, both leading actions and the argument with a further component. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Invertibility from leading bijections and amenable stabilizers. |
| dependency | [C1462](Yin_C_A1462_v1.md#decision-reviewed-divided-row) | Lifting an action along the coefficient filtration. |
| dependency | [C1454](Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) | Row division and truncated length comparison by minors. |
| dependency | [C1449](Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Translated order, determinant, primitive relation and logarithmic inequality. |
| support | [C1453](Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Comparison with the valuation lift for locally indicable groups. |

### Decision reviewed-valuation-at-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:37 |
| status | proved |
| reason | I accept the proof after R1421. The lifted expression retains the required congruence in the extra quotient, and approximation through one higher precision makes the kernel divisible inside the same ring. The finite precision loss is exactly matched in the length induction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A complete discrete valuation ring of actions with enlarged residue division ring, length bounds at all precisions and the nonnegative sign under the indicated order hypotheses at termination. |
| argument | [Argument](#argument) | Lift a finite leading expression in an additional quotient, approximate operators on initial segments, divide the kernel by the uniformizer and work at a prescribed precision for row division. |
| dependency | [C1463](Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) | Simultaneous identities in the algebra presented by polynomial inversions. |
| dependency | [C1464](Yin_C_A1464_v1.md#decision-reviewed-division-at-cuts) | Division at proper cuts, both leading actions and the argument with a further component. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Invertibility from leading bijections and amenable stabilizers. |
| dependency | [C1462](Yin_C_A1462_v1.md#decision-reviewed-divided-row) | Lifting an action along the coefficient filtration. |
| dependency | [C1454](Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) | Row division and truncated length comparison by minors. |
| dependency | [C1449](Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Translated order, determinant, primitive relation and logarithmic inequality. |
| support | [C1453](Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Comparison with the valuation lift for locally indicable groups. |
| review | [R1421](../audits/reviews/Yin_R_A1421_v1.md#finding) | Independent inspection of the approximation, inverse and division operations, the valuation ring and all rank, length and termination consequences. |
