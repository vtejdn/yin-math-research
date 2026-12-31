---
author: Yin
---

# Comparing the supports of equal-weight columns at the table primes

On [S49](../strategies/Yin_S_A0049.md) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), [C2801](Yin_C_A2801_v1.md#statement) removes the unequal weights used in [C2798](Yin_C_A2798_v1.md#equations).
We compare columns on one output row by the cyclic groups of the two-term residuals.
Projecting to cyclic orbits then lets us count occupied positions at the original table primes.
This also gives a cost for extra variables that could change these counts.

## Statement

### A common cyclic subgroup

Let \(G\) be torsion-free and discrete, with left regular affiliated algebra \(U_G\).
Take \(F\in U_G^n\) and a finite nonempty family of nonidentity elements \(h_i\) with
\[
                   X_i=F(1-h_i)\in(\mathbb QG)^n .
\]
For \(K\le G\) write \(\pi_K\) for the map on finite columns summing the coefficients on each left coset \(xK\), separately in each input coordinate.
If \(F\notin(\mathbb CG)^n\), then
\[
            \langle h_i:i\rangle=\langle t\rangle,\qquad
            h_i=t^{m_i},\quad m_i\ne0,\qquad
            C=F(1-t)\in(\mathbb QG)^n.                                  \tag{1}
\]
The column \(\pi_{\langle h_i\rangle}X_i\) consists of \(|m_i|\) copies of \(\pi_{\langle t\rangle} C\), with simultaneous sign \(\operatorname{sgn}(m_i)\).
Precisely, on each of the \(|m_i|\) subcosets of \(x\langle t\rangle\) the coefficient vector is this sign times the vector at that coset of \(\langle t\rangle\).
Conversely, a nonzero projection \(\pi_{\langle h_i\rangle}X_i\) for even one \(i\) ensures \(F\notin(\mathbb CG)^n\).

### The equal weights

Take [C2801](Yin_C_A2801_v1.md#a-longer-line-with-a-prescribed-initial-segment) with \(a_b=1\) for all \(b\), using its nonnegative representatives for the right interpolation factors and those of [C1108](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) for the sheet stacks.
Call the data group \(H\le G\).
Use the notation of [C2799](Yin_C_A2799_v1.md#original-columns-and-placements) with the new \(N=2r_0-1+s\).
Thus \(s=\lfloor P^{1-\delta}\rfloor,\ \delta=10^{-9},\ R=\lfloor P^{10^{-6}}\rfloor,\ S=32PR+1\), and \(Q\) is the product of \(h=\lfloor P/\log_2 P\rfloor\) primes in \((P,16P)\).
Use any nonempty set \(J\) of original columns from all copies.
In the original column matrix with the identity below \(-B_*^{-1}V\), assign the occupied rows to **distinct** pairs \((d,wH)\), multiplying each row on the left by \(e_d w\), \(1\le d\le n\).
Extra assigned rows with entries in \((1/Q)\mathbb ZH\) are allowed on further pairs disjoint from all original pairs.
Let \(M\) count all assigned pairs and \(W_i\in(\mathbb QG)^n\) be the resulting columns, using \(i\in J\).
The original rows include the correction positions for the deleted lines.

Suppose that an injective \(k\)-by-\(n\) matrix \(Y\) over the group von Neumann algebra of \(G\) satisfies
\[
                YW_i=a e_{r_i} g_i(1-\eta_i),\qquad
      g_i\in G,\quad \eta_i\in H\setminus\{1\},                         \tag{2}
\]
with the same nonzero scalar \(a\) throughout.
This allows the binomial in C2801 (2), since the extra unitary on the right can be moved to the left by conjugation.
No normality of \(H\) or centrality in \(G\) is assumed.

Use the projections \(\pi_{\langle\eta_i\rangle}W_i\).
Let \(L\) be the maximum number of their strictly positive scalar coefficients, counting the coordinate as part of the position.
For \(p\mid Q\) prime let \(e_i(p)\) count the nonzero scalar coefficients modulo \(p\) of the projection of \(Q W_i\) **on the extra pairs only**.
Put
\[
                          E=\max_{i\in J}\frac{\sum_{p\mid Q}e_i(p)}{h P^{20}},
\]
where the sum uses primes.
With constants independent of the assignments, \(k,n,Y\), and \(J\), the following hold at all sufficiently large stages.

* For each fixed copy and \(u,b',l\) the number of selected \(b\)'s is at most \(C_1 k L(1+E)\).
  With no extra rows it is at most \(k\), so keeping every original column requires \(k\ge s\).
* One has
  \[
               \frac{P|J|}{M}\le C_2 k L(1+E)
                                P^{-0.1+10^{-6}+\delta}\log P.          \tag{3}
  \]
  Thus if \(k L(1+E)\le P^\theta\) for fixed \(\theta<0.1-10^{-6}-\delta\), the product of depth and the trace guaranteed by [C2799 (3)](Yin_C_A2799_v1.md#dimension-on-the-assigned-cosets) tends to zero when using \(a=D_0/Q\).
  This last conclusion concerns the dimension estimate alone.

For a separate restriction, if \(Y\) is integral and \(a=D_0/Q\), at least one of the coefficients used in producing the term at \(g_i\) in row \(r_i\) must have a denominator containing primes from at least
\[
                         c\, P^{0.1}/(\|Y\|_{\ell^1}\log P)            \tag{4}
\]
distinct tables, for every \(i\).
Here the coefficient belongs to \(W_i\), and the norm of \(Y\) sums absolute coefficients over all entries.
Thus even one such equation with bounded coefficient sum needs mixing between tables outside the original positions.

## Argument

### Common periods

Since \(1-h_i\) is invertible in \(U_G\) by infinite order, \(F\) is a sum of fractions on finitely many left cosets of \(\langle h_i\rangle\) for each \(i\).
The denominator \(1-h_i\) is primitive.
Intersect these descriptions one by one using [C2797 (1)](Yin_C_A2797_v1.md#coefficients-and-intersections).
The new cosets are actual intersections, so their subgroups at the end are
\[
                            L_0=\bigcap_i\langle h_i\rangle .
\]
This group must be infinite cyclic, since a trivial intersection would give a finite column.
For a generator \(z\) of \(L_0\) put \(A=F(1-z)\).
This is a finite rational column by geometric summation at any \(h_i\), using \(z=h_i^{b_i}\) for nonzero integers \(b_i\).
The vector \(\pi_{L_0}A\) is nonzero.
Otherwise each finite Laurent polynomial on a coset of \(L_0\) would vanish at one and be divisible by \(1-z\), again making \(F\) finite.

Write \(K=\langle h_i:i\rangle\).
It centralizes \(L_0\), and
\[
                          A(1-h_i)=X_i(1-z).
\]
Thus \(\pi_{L_0} A\) is invariant under the right action of \(K\).
The induced action of \(K/L_0\) on \(G/L_0\) is free, so this nonzero finitely supported vector forces \(K/L_0\) finite.
To see that \(K\) is cyclic, take representatives \(s\) of \(K/L_0\) and for \(u\in K\) write \(us=s' z^{a(u,s)}\).
Then \(u\mapsto\sum_s a(u,s)\) is a homomorphism to \(\mathbb Z\) by the permutation of the representatives.
On the central subgroup it takes \(z\) to the index.
Every \(u\) has a positive power in that subgroup, so the kernel consists of torsion elements and is trivial.

Choose \(t\) as in (1).
The set of integers \(b\) for which \(F(1-t^b)\) is a finite rational column is a subgroup by the product difference identity.
It contains all \(m_i\), which generate \(\mathbb Z\).
Hence \(C\) is finite rational and \(X_i=C(1-t^{m_i})/(1-t)\).
The geometric quotient uses one representative per subcoset with the asserted sign, proving the projection formula.
The converse follows by summing a finite difference on each orbit.

### Copies and signs

For one output row \(r\) in (2) put \(F=aY^\dagger e_r\).
For its columns, injectivity gives
\[
              W_i g_i^{-1}=F(1-h_i),\qquad h_i=g_i\eta_i g_i^{-1}.
\]
Right translation by \(g_i^{-1}\) takes each \(x\langle\eta_i\rangle\) bijectively to \(x g_i^{-1}\langle h_i\rangle\).
In the projection of \(W_i\), every orbit stays in a single pair since \(\eta_i\in H\).
The private identity term therefore survives as a positive coefficient one.
Apply (1), which in particular gives \(1\le |m_i|\le L\), because a positive coefficient must occur in every copy of the signed profile.
For a given row and absolute exponent the counts of nonzero coefficients of the projected \(Q W_i\) modulo any \(p\mid Q\) coincide.
Indeed the profiles agree up to simultaneous sign and reindexing there, and the projected columns multiplied by \(Q\) are integral.

Without extra rows each column has exactly one positive coefficient in the projection.
To see this, each main entry on a fixed column comes from the one block and sheet of that input in \(\widetilde V_g\), followed by an integer sheet coefficient from \((J'_g)^{\mathsf T}\).
The right factor is a product of the nonnegative representatives \(c_{g,t}, F_g(t,b), J_g(y,b')\) and a single point label.
Each deleted-line position also selects just one such term.
The minus sign in \(-B_*^{-1}V\) thus makes every nonidentity-row coefficient nonpositive.
Moreover on any original pair at most one label occurs, so projection does not change any original count.

### The nonzero weights needed for the comparison

Use \(M_0=2r_0-1=84(s-1)+1\) and write
\[
                 C_*(X)=(1-X)^{M_0}\sum_{j=0}^{s-1}
                                           \binom{M_0+j}{j} X^j
                         =\sum_{t<N} c_t X^t .
\]
The initial coefficients are one by C2801.
Differentiate the product to obtain
\[
                   ((1-X) C_*(X))'=
                       -s\binom{M_0+s}{s}X^{s-1}(1-X)^{M_0} .
\]
Indeed the successive coefficients in the truncated sum satisfy \((j+1)B_{j+1}=(M_0+j+1)B_j\), leaving only the last term.
For \(t=s+j,\ 0\le j<2s\), this gives
\[
      c_t-c_{t-1}=(-1)^{j+1}\frac{s}{s+j}
                              \binom{M_0+s}{s}\binom{M_0}{j}.
\]
The first magnitude exceeds two.
The ratio of consecutive magnitudes is \((M_0-j)(s+j)/((j+1)(s+j+1))>3\) for \(0\le j<2s-1\).
Thus the last change dominates all previous changes and the initial one, so \(c_t\ne0\) throughout \(s\le t<3s\).
The bit bound \(O(s)\) from C2801 implies that for each such \(t\) at most \(O(s/\log P)=o(h)\) of the chosen primes divide \(c_t\), uniformly in \(t\).

### Counting at one prime and then at all primes

Fix a copy and \(u,b',l\).
For \(p\mid Q\) only its own table \(g\) contributes to the original positions of the reduced \(Q W_i\), since the denominator in every other table divides \(Q/p\).
By the sheet reduction of [C1108 before (10)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), each \(t,y\) in the main array uses the unique sheet \(l-pu\bmod S\).
Its coefficient, apart from a label and the nonzero scalar \(-Q/Q_g\bmod p\), is
\[
           c_t f(t-b)\prod_{a=1}^{20} f(y_a-b'_a),\qquad
           f(v)=(-1)^{s-1}\binom{v-1}{s-1}\binom{v+s-1}{s-1}.
\]
The number \(D_p\) of \(y\in\{0,\ldots,16P-1\}^{20}\) for which the product over \(a\) survives is at least \((p-2s)^{20}\ge c P^{20}\), by the degree bound on the nonzero polynomial \(f\bmod p\) in each of the first \(p\) values.
This count is independent of \(b\) and \(t\).
Among \(t<s\) exactly the site \(t=b\) contributes.
At \(t\ge s\) the factor \(f(t-b)\) is nonzero modulo \(p\) precisely when \(t\ge s+b\), by the binomial products since \(N+s<p\) eventually.

For selected \(b_1<b_2\) in the fixed copy and positions the difference of the main counts, in this order, is therefore
\[
                     D_p\,\#\{s+b_1\le t<s+b_2:p\nmid c_t\}.
\]
Summing over \(p\mid Q\) gives at least \(c h P^{20}(b_2-b_1)\) by the preceding calculation.
The deleted-line positions can change this difference in absolute value by at most \(O(h S P^9)=o(hP^{20})\).
The extra rows can change it by at most \(2 E h P^{20}\).
When the output row and absolute exponent coincide, the total difference is zero.
Thus the diameter of any such class is at most \(C E\) for large \(P\), since for positive diameter the deleted-line error can be absorbed in half the lower bound.
This proves the first assertion by summing over at most \(k L\) classes.
When there are no extra rows, \(E=0,\ L=1\), giving the sharper assertion.

For \(2s\le t<3s\), use one prime with \(p\nmid c_t\) in each table containing such a prime.
There are at least \(cP^{0.1}/\log P\) such tables for each \(t\), since at most \(P^{0.9}\) primes are in one table.
For every selected column the main position at \(t,\ y=b'\) and the indicated sheet is occupied because \(t-b\ge s\) and \(f(0)=1\).
Each position fixes the copy, \(t,b'\), table and shifted sheet.
The prime chosen for that table and \(t\) is fixed, so each \(u\) determines the original sheet \(l\).
The local bound just proved leaves at most \(C_1 R k L(1+E)\) columns per position.
The distinct original pairs therefore number at least
\[
                  \frac{c |J|sP^{0.1}}
                          {R k L(1+E)\log P}.
\]
This gives (3).
For the trace estimate the argument of C2799 uses only the private identity pairs, injectivity, the polynomial bound on \(|J|,D_0\) and the small output norm, now at most \(2 D_0\sqrt{|J|}/Q\).
Thus its lower bound still applies and (3) gives the limit asserted here.

### Mixing tables in a single coefficient

Finally take the integral \(Y\) and scalar of (4).
The output coefficient at \(g_i\) is \(D_0/Q\), since \(\eta_i\ne1\).
The polynomial bound on \(D_0\) allows only \(O(1)\) of the chosen primes as its divisors.
Hence at least \(c P^{0.1}/\log P\) tables contribute primes to the reduced denominator.
This coefficient is a sum of at most \(\|Y\|_{\ell^1}\) signed coefficients from \(W_i\), counting repetitions.
Every prime in its denominator must occur in a summand denominator, proving (4).
Each original coefficient uses at most one table by construction.

## Current assessment

[Selected decision](#decision-reviewed-orbit-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common cyclic generator and copied coefficients, the local bound for equal weights with extra positions and the cost of obtaining even one residual coefficient. |
| argument | [Argument](#argument) | Intersection descent, finite invariance, the cyclic transfer, the signs of the original entries, support counts and the resulting dimension estimate. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Coset intersection decomposition (1) on the denominator subgroups. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal-weight formulas, sizes and representations of the new column matrix. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Right factors, sheet reductions and main array, including the convention for removed lines. |
| dependency | [C2799](Yin_C_A2799_v1.md#decision-reviewed-position-count) | Placement notation and dimension comparison. |
| support | [C2798](Yin_C_A2798_v1.md#decision-reviewed-binomial-weights) | Earlier obstruction using different binomial weights, for comparison. |

### Decision reviewed-orbit-counts

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:40 |
| status | proved |
| reason | I accept the proof. A common period follows from intersection descent and the finite invariant vector. The actual table primes see the missing sites despite the correction rows. Extra variables enter by their projected counts, which can still be large. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common cyclic generator and copied coefficients, the local bound for equal weights with extra positions and the cost of obtaining even one residual coefficient. |
| argument | [Argument](#argument) | Intersection descent, finite invariance, the cyclic transfer, the signs of the original entries, support counts and the resulting dimension estimate. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Coset intersection decomposition (1) on the denominator subgroups. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal-weight formulas, sizes and representations of the new column matrix. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Right factors, sheet reductions and main array, including the convention for removed lines. |
| dependency | [C2799](Yin_C_A2799_v1.md#decision-reviewed-position-count) | Placement notation and dimension comparison. |
| support | [C2798](Yin_C_A2798_v1.md#decision-reviewed-binomial-weights) | Earlier obstruction using different binomial weights, for comparison. |
| review | [R2790](../audits/reviews/Yin_R_A2790_v1.md#finding) | Independent review of the entire statement and argument, including the cyclic action, signs, multiplicities and denominator estimate. |
