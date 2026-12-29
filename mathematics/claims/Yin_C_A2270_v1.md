---
author: Yin
---

# Fixed kernels and logarithmic loss at exponential and doubly exponential scales

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S10](../strategies/Yin_S_A0010.md#route).
It concerns the positive spectrum in torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and gives a criterion for [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The rank test of [C2267](Yin_C_A2267_v1.md#statement) is replaced by a fixed difference of logarithms with the **same kernel projection**.
In the amenable failure alternative the matrices are scalar squares and all logarithms omitting zero are finite and nonnegative.

## Statement

### A conditional family of integral scalar squares

Use \(G_{L,D},F=F(a,t)\) of [C2267](Yin_C_A2267_v1.md#universal-questions).
The two groups to compare will be
\[
           G_{L,\varnothing},\qquad G_{L,D_L},\qquad
           D_L=\{L,L+1,\ldots,2L\},\quad L\ge2.
\]
They are torsion-free virtually nilpotent, and agree with \(F\) on the identity test for every product of at most \(2L+1\) powers of \(a,t\).
For a bounded matrix \(B\) write \(\mu_B\) for the trace law of its absolute value with summed matrix trace,
\[
  \mathcal P(B)=\int_{(0,\infty)}\log x\,d\mu_B(x),\qquad
  H_t(B)=\tfrac12\int_{(0,\infty)}\log(x^2+e^{-2t})\,d\mu_B(x).
\]
Here the subscript \(t\) of \(H_t\) is a real depth, independent of the group letter of the same name.
Put \(E_t(B)=H_t(B)-\mathcal P(B)\) for finite \(\mathcal P(B)\).

If A0002 fails, there is one finitely generated torsion-free amenable group \(Q\), with one integral scalar word square \(B=z^*z\) on \(Q\times G\), evaluated at \(G=G_{L,D}\) or \(F\).
Besides fixed coefficient group labels and \(a,t\), allow one power slot \(u^d\), \(u\in Q\) fixed, \(d\ge0\), possibly used several times.
All these evaluations have rank \(1/2\) and the very same kernel projection from the coefficient group, for every \(L,D,d\).
Use \(p=2^{-d-2}\), \(q=1-p\), \(M=(4L+2)L\), and set
\[
   \mathcal R=\{r\ge1: 2r-1\bmod M\in \{0\}\cup D\cup(-D)\pmod M\},
   \qquad
   \beta=p^2\sum_{r\in\mathcal R}q^{r-1}.
\]
Take \(\mathcal R=\varnothing\) in the free comparison.
There are constants \(C_0\ge0,\ \lambda>0\), independent of every parameter, such that
\[
 \begin{cases}
  \mathcal P(B)=C_0 &(\beta>0),\\
  \mathcal P(B)\ge C_0+\lambda\log2 &(\beta=0).
 \end{cases}                                                            \tag{1}
\]
In particular the first case holds for \(D_L\), the second for the empty set since \(M\) is even.

For \(\beta>0,\ t\ge1\) one has
\[
  \lambda\log 2-C\beta(t+1)\le E_t(B)
       \le C e^{-c\beta t}+\omega(t),\qquad
                   \lim_{t\to\infty}\omega(t)=0,                       \tag{2}
\]
where \(c,C>0\) and the nonnegative function \(\omega\) are common to these evaluations.
In particular along \(\beta\to0\) the excess stays bounded below by a positive constant for \(t=o(1/\beta)\) and tends to zero if \(\beta t\to\infty\).
For all sufficiently small \(\beta>0\),
\[
                       \mu_B((0,e^{-c'/\beta}])\ge c'\beta             \tag{3}
\]
for a fixed \(c'>0\).

For \(D_L\) and \(d=\lfloor\log_2 L\rfloor\) one has \(\beta\asymp1/L\).
Thus the loss occurs at positive singular scales \(\exp(-\Theta(L))\).
For **fixed** \(d\) one has \(\beta\asymp q^{\lfloor L/2\rfloor}\), giving doubly exponential scales without any change of the coefficient labels.
One can also use a fixed word with \(p=1/2\) by using the first bit directly.
These scale statements describe the transition in (2), without specifying an asymptotic profile within that range.

Consequently A0002 is equivalent to the following assertion.
For every such \(Q\) and every fixed integral scalar square on \(Q\times F\), if both virtually nilpotent specializations have rank \(1/2\) and a common kernel from \(Q\) for all large \(L\), the difference of their omitted-zero logarithms tends to zero.
The forward implication uses exclusion of rank \(1/2\) on the two amenable products.
The converse already uses a fixed word with no power parameter.

### Other half projections

The bounded operator construction below works unconditionally with any trace-half projection in the group von Neumann algebra of a finitely generated torsion-free group, for example a semicircle indicator in the infinite cyclic Fourier model.
Its scalar operator \(Y\) is injective and satisfies (1)–(3) with \(C_0=0,\lambda=1\).
Here and below the same conclusions also hold for the direct bit choice \(p=1/2\).

If the bit is given by a rational regular expression as in the first or last row of [C2267](Yin_C_A2267_v1.md#a-marker-of-changing-probability), the proof gives a fixed square integral system with common kernel, zero kernel for the last row.
In the first row the coefficient group can be the universal group \(U\) there.
For one fixed square integral matrix \(L_0\) over the coefficient group the following alternatives hold.

* If \(\mathcal P(L_0)>-\infty\), (1)–(3) hold for this system with \(\lambda=1\) and a finite constant \(C_0\) of unrestricted sign.
* If \(\mathcal P(L_0)=-\infty\), every system here also has omitted-zero logarithm \(-\infty\).

The regular expression hypothesis concerns only the initial bit.
[C2267](Yin_C_A2267_v1.md#the-alternative-under-failure) supplies one under failure of the respective rank assertion.
No existence of a fractional integral rank on a torsion-free group is asserted.

## Argument

### Reading only odd distances

Use the construction in [C2267, the marker](Yin_C_A2267_v1.md#a-marker-of-changing-probability).
Take the trace-half bit \(b\) and its cylinder \(P_d\) given there by a first return and a central commutator.
Thus \(e=P_d\) has trace \(p\).
For \(p=1/2\) take just \(e=b\).
Place these marks at independent sites of the outer restricted wreath product by the integers with shift \(S\).
These choices give the same coefficient group constructions as in C2267, retaining the unused factors when convenient.
In the representation by independent marks a shift acts on the site index and the trace is the expected diagonal trace at the origin.
This follows as in [C248 v2](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) by the product trace and zero trace of nonzero heights.

With \(v=ta\) and the notation \(V_g=W_1^* W_g,\ W_g=e(1-Sg(1-e))^{-1} Sg e\) of C2267 for the outer return, put
\[
  A=1-e+V_{v^2}v^{-1},\qquad
  Z=[a,AaA^*],\qquad
  D_*=1-e Z,\qquad
  Y=1-2 S D_* .                                                        \tag{4}
\]
On a marked site followed by the next mark at distance \(r\), the operator \(A\) acts by \(v^{2r-1}\).
On other sites it is the identity.
Thus \(D_*\) acts diagonally in the sites with values \(1\) off the marks, and \(1-[a,v^{2r-1}a v^{1-2r}]\) on them.
By [C2266 (1)](Yin_C_A2266_v1.md#statement) these latter values are zero exactly for \(r\in\mathcal R\), never in \(F\).
Those zero sites will be called cuts, deleting the outgoing step.
Every other value has full logarithm zero by the infinite cyclic Fourier law for any nonidentity group element, as in [C2197](Yin_C_A2197_v1.md#two-independent-readings).
The cut probability at any given site is \(\beta\).

If \(\beta=0\) the diagonal coefficient is an affiliated unit with finite logarithm zero.
It lies in the von Neumann algebra of the height-zero subgroup, since each distance event does and the sum converges strongly there.
Apply [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) to
\(S^{-1}Y=S^{-1}-2D_*\), taking \(S^{-1}\) as the positive shift.
This gives injectivity and \(\ell(Y)\ge\log2\), with \(\ell\) the full trace logarithm of the absolute value.
The same applies to \(Y^\circ\) obtained by replacing the zeros of \(D_*\) by ones when \(\beta>0\).
The correction to \(Y\) has rank \(\beta\) and norm at most two.

Suppose \(\beta>0\).
The probability of no cut starting in a specified interval of \(m\) consecutive sites is at most \(C e^{-c\beta m}\) with absolute constants.
Indeed the number of marks there is binomial with parameters \(m,p\).
The probability of fewer than \(mp/2\) marks is at most
\[
              e^{mp/2}(1-p+p/e)^m\le e^{-(1/2-1/e)mp}
\]
by the exponential moment, with \(e\) in this display the base of natural logarithms.
Beginning with the first mark at or after the interval's left end, the successive gaps are independent with probabilities \(p q^{r-1}\).
If the interval has at least \(k=\lfloor mp/2\rfloor\) marks but no cut, then all the first \(k\) gaps avoid \(\mathcal R\).
Their unconditional avoidance probability is \((1-\beta/p)^k\le\exp(1-\beta m/2)\).
This proves the claim without conditioning the gaps on the count.

Almost surely the line therefore splits at the cuts into finite intervals.
A uniformly sampled site in the stationary law lies in an interval of more than \(m\) sites with probability at most \(C e^{-c\beta m}\), by testing for a cut on each side within \(\lfloor m/2\rfloor\) edges.
On an interval of \(j\) sites, \(Y\) is unit triangular with one off-diagonal of norm at most four, hence has norm at most five and inverse norm at most \(4^j\) by the finite geometric sum.
Its full logarithm is zero by determinant multiplicativity on elementary shears.
Summing the origin trace over the possible positions in the interval gives the whole interval trace weighted by the probability of starting such an interval at zero, including the conditional law of its entries.
This is the stationary summation of [C248 v2 (6)](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions).
Both logarithmic parts are summable since each positive part is at most \(j\log5\) and the negative part equals it.
Thus \(Y\) is injective and \(\ell(Y)=0\).

On \(j\log4\le t/2\) the total regularization error on the interval is at most \(j e^{-t}/2\) by the inverse norm.
On the other intervals it is at most \(j\log 6\) by the norm and zero full logarithm.
Consequently
\[
                             E_t(Y)\le C e^{-c\beta t}.               \tag{5}
\]
All these estimates hold with no commutation required among the nonzero weights.

### Passing through a fixed integral system

First keep \(b\) as a letter.
Realize the scalar \(Y\) by a square system \(T\) over these letters as in [C2197](Yin_C_A2197_v1.md#charging-a-fixed-cost-for-the-singular-bits).
Compute sums and products in separate coordinates and swap inputs and outputs for inversions, moving adjoints inwards.
The original input and a final equation setting the output to zero complete the square.
Each multiplication by \(b\) is a separate instruction.
All inversions here are actual, since \(b\) is still a letter.
The inverted elements are the stopped shift denominators \(1-Sg(1-e)\) of the two readings, their counterparts at the inner shift, a central generator minus one, and adjoints.
They have full logarithm zero.
For a stopped shift this follows by the same interval decomposition as above with unitary weights and positive mark probability, as in [C2197 (4)](Yin_C_A2197_v1.md#two-independent-readings).
Also \(Y\) has finite full logarithm in both cases.
Elimination therefore gives a bounded matrix \(T\) with
\[
                              \ell(T)=\ell(Y).                        \tag{6}
\]
Indeed each additional diagonal pivot besides identities is an operator being inverted or its negative after eliminating earlier gates.
The off-diagonal shears have logarithm zero by conjugation to their inverses.
Here and throughout we use [the logarithmic ring and multiplicativity in HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with summed traces, also in finite corners after normalization.
Every inverse in this calculation has integrable positive logarithm.
The entries of \(T^{-1}\) are finite sums of products of the gate data, the indicated inverses and \(Y^{-1}\), by the same triangular eliminations.

For the integral result take a fixed rational regular expression for \(b\).
Use a square auxiliary system over the rational group ring
\[
                       L_* w+B_0 x=0,\qquad y=D_0 x+C_1 w             \tag{7}
\]
for each instruction \(y=b x\).
It is solvable for every affiliated input, and \(y\) is unique.
To see that one can take \(L_*\) square, use as many new variables as equations for each elementary operation.
For a relative inverse gate \(y=R^\dagger x\), introduce \(w_0\) and impose
\[
                R^*R R^* w_0=R^*x,\qquad y=R^*w_0 .
\]
This is the relative inverse graph in [C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) after substitution.
Its solvability follows from the support identities in the affiliated ring, and the first equation has the same number of rows as the size of \(w_0\).
The subexpressions again take one fresh coordinate per equation, allowing a separate copy at each occurrence.
Actual inverse gates can use the swap above.
Thus for a bit using only actual inverses the auxiliary block is itself an affiliated unit.
In the amenable failure case use **only**
\[
                       c_1^2 w=c_1 x,\qquad y=c_1 w                  \tag{8}
\]
with \(c_1\) the positive integral scalar of rank \(1/2\) of [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question), and \(b\) its support, as in C2197 (9).

Let \(P,F_0\) be the initial and final support projections of \(L_*\).
Solvability gives \(F_0 B_0=B_0\) and uniqueness gives \(C_1 P=C_1\).
Thus the discarded columns \(1-P\) and rows \(1-F_0\) have no interaction with the other entries of the resulting square system.
On the retained coordinates identify the two support spaces by the polar isometry of \(L_*\).
The auxiliary diagonal is then a direct sum \(\mathcal Q\) of copies of \(|L_*|\) on its support, with Schur complement exactly \(T\).
The retained matrix is an affiliated unit.
The full kernel consists precisely of the discarded columns, a projection in the coefficient group independent of \(d,L\) as parameters and of the choice of the second factor.
Keep at least one bit instruction in the fixed computation of the marker.

When \(\mathcal P(L_*)\) is finite, elimination gives the omitted-zero logarithm \(\ell(Y)+m\mathcal P(L_*)\), where \(m\) counts the copies of (7).
When \(\mathcal P(L_*)=-\infty\), finiteness of the retained logarithm would put all entries of the retained inverse in the logarithmic ring.
Writing that inverse as \((J_{ij})_{1\le i,j\le2}\) with original coordinates first, block inversion gives
\[
                J_{11}=T^{-1},\qquad
                   \mathcal Q^{-1}=J_{22}-J_{21}T J_{12}.
\]
This is impossible because \(T\) is bounded and \(\mathcal Q^{-1}\) does not have integrable positive logarithm.
This argument includes finite corners by extending the retained matrix by the identity on the complement after the polar identification.
Clearing a fixed common denominator throughout adds a fixed finite logarithm proportional to the constant rank.
Write \(B_0'\) for the resulting integral matrix and \(L_0\) for the fixed auxiliary matrix with its denominators cleared.
This proves the alternatives and (1) at matrix level.
In (8) the logarithm is finite by the [amenable finite-section argument in C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms).

### Keeping rank one half

In the amenable row use the scalar compression in [C2267](Yin_C_A2267_v1.md#a-scalar-in-the-amenable-case).
If \(s_0\) is the size of \(B_0'\), its rank is \(r_*=s_0-m/2>0\) by (8).
Let \(\rho=4^{-s_0},\ \alpha=1/2-\rho r_*\).
Take the same auxiliary positive integral scalars \(h_0,h_1,h_2\) of orthogonal supports and ranks \(1/4,1/4,\alpha\), and the independent copies and rotation \(g\) there.
For \(h_*=h_0\otimes h_1^{\otimes(s_0-1)}\) set
\[
      z=h_2^{[0]}+\sum_{0\le i,j<s_0}g^i h_* (B_0')_{ij} h_* g^{-j}.
\]
The two summands act on orthogonal fixed corners.
On the second corner the fixed partial isometry in C2267 transports the matrix \(B_0'\otimes h_*^2\) restricted to the support of \(h_*^2\) in the second factor.
Thus \(z\) and \(B=z^*z\) have common rank \(\alpha+\rho r_*=1/2\) and fixed kernel in the coefficient group, including the unused complement.
The positive singular laws on tensor products are the product laws under multiplication, by polar decomposition and the tensor trace.
All additional logarithms here are finite by amenability.
Consequently
\[
         \mathcal P(B)=2\mathcal P(h_2)+2\rho\mathcal P(B_0')
                                 +4r_*\mathcal P(h_*).
\]
This proves (1) with \(\lambda=2\rho\).
The constant \(C_0\) is nonnegative by applying the amenable integral bound on \(Q\times G_{L,D_L}\).
In particular all coefficient groups used for this scalar assertion are torsion-free amenable and finitely generated.

### A lower estimate by replacing the cuts

In the system for \(Y\) the last equation can be written \(x-2S D_*x=0\) using the already computed output \(D_*x\).
Modify just this equation by subtracting \(2S P_{\rm cut} x\), where \(P_{\rm cut}\) is the diagonal projection onto the cuts.
This replaces \(Y\) by \(Y^\circ\).
For a cleared system multiply the correction by the same denominator.
All preceding pivots are identical, and the same projection is discarded.
This comparison system is allowed to have von Neumann algebra entries.
Its omitted-zero logarithm is at least \(C_0+\lambda\log2\) at each level under consideration with finite pivot cost, by the same elimination and, when used, the same compression.
Its norm and that of the original system are bounded by a fixed constant since all matrices before elimination are bounded words of fixed format with unitary labels and the added projection is contractive.
The change has rank at most \(C\beta\), also after compression and taking the scalar square, by subadditivity and the product rank bounds.

For matrices differing by rank at most \(b_0\), the two input singular distribution functions differ by at most \(b_0\).
Indeed restrict the low singular space of the first to the kernel of the difference, losing at most \(b_0\), and compare with the high singular space of the second.
Interchange the roles for the other direction.
With equal kernel traces this applies after omitting zero.
Integrating the increasing function \(\tfrac12\log(x^2+e^{-2t})\) on the common bounded spectral interval gives a difference at most \(b_0(t+C)\), by its total variation.
The corrected comparison value \(H_t\) dominates its omitted-zero logarithm.
This proves the lower half of (2) for the integral systems and for \(Y\) itself.

### An upper estimate through all pivots

Assume finite pivot cost.
For a possibly affiliated matrix \(X\) put \(f_X(t)=\mathrm t\mathbf1_{(e^t,\infty)}(|X|)\) and \(I_X(t)=\int_t^\infty f_X(s)\,ds\).
On any fixed sizes and \(t\ge1\),
\[
 f_{X+Z}(2t)\le f_X(t)+f_Z(t),\qquad f_{XZ}(2t)\le f_X(t)+f_Z(t).
\]
For addition intersect the two spaces of norm at most \(e^t\) from spectral truncation.
For multiplication keep the low space of \(Z\) and there impose that \(Z\) have zero component on the high input space of \(X\).
The codimension of that extra condition is at most \(f_X(t)\) by polar decomposition.
These restrictions are in the domains of the indicated operations and give the inequalities by intersection with their high spaces.
It follows by integration and iteration that \(I_X(t)\) for any fixed sum and product expression is bounded for large \(t\) by a constant times the sum of the input integrals at \(c t\) for some \(c>0\).

All inverses in the auxiliary system have uniformly vanishing integrals \(I(t)\) as \(t\to\infty\), excluding the final \(Y^{-1}\).
For the fixed bit pivot this follows from finite cost on its support, and for the central generator from its circle law.
A stopped shift denominator \(H=1-Sg(1-e)\) has a singular law depending only on the mark probability, since the unitary weights are removed on each finite interval by diagonal unitary conjugation.
Its norm is at most two and \(\ell(H)=0\).
For \(p\to0\) the law tends weakly to that of \(1-Sg\) by the rank bound \(p\) for the change.
The latter law is the same circle law of the distance from one, with full logarithm zero.
Therefore
\[
          I_{H^{-1}}(t)=\mathrm t\log\max(|H|,e^{-t})-\ell(H)
\]
tends uniformly to zero over our mark probabilities.
Indeed for any fixed truncation the right side converges as \(p\to0\) to its value for the circle law, which can be made arbitrarily small by choosing the truncation deep enough.
Use monotonicity in \(t\) for that tail of the sequence of probabilities, and individual convergence for the remaining finite list.
Adjoints have the same bounds.

The relative inverse of the integral matrix is obtained from the retained inverse by the fixed support identifications, zero on the discarded coordinates.
Block elimination in (7) and the formula after (6) thus give
\[
             I_{(B_0')^\dagger}(t)\le C I_{Y^{-1}}(c t)+o(1) ,
\]
uniformly as \(t\to\infty\).
In the scalar case the fixed orthogonal blocks and tensor products give the same estimate, changing constants, for \(I_{B^\dagger}\).
Indeed on the tensor component the inverse on supports is transported from \((B_0')^\dagger\otimes(h_*^2)^\dagger\).
This is a product on the tensor factors, and the other inverse is fixed with integrable positive logarithm.
Use also \((z^*z)^\dagger=z^\dagger(z^\dagger)^*\) and the fixed inverse on the support of \(h_2\).

For bounded \(B\) of input mass \(n\),
\[
    I_{B^\dagger}(t)\le E_t(B)
       \le n e^{-t}/2+2 I_{B^\dagger}(t/2)\qquad(t\ge1).
\]
In fact the integral of the positive part of \(\log(1/x)-t\) on the positive singular law is \(I_{B^\dagger}(t)\).
The error integrand is \(\tfrac12\log(1+e^{-2t}/x^2)\).
For \(\log(1/x)\le t/2\) it is at most \(e^{-t}/2\).
For larger values, writing \(z=\log(1/x)-t/2\), the integrand is at most \(e^{-t}/2+z\) since its derivative in \(z\) is at most one.
These estimates and (5) prove the upper half of (2), enlarging the constants on bounded depths.
At bounded depths one can also use the uniform norm and the fixed value \(C_0\) on the cut side.

### Positive mass and the two depths

Choose fixed \(0<a_1<a_2\) with \(a_1\) small and \(a_2\) large in (2).
For small \(\beta>0\), \(E_{a_1/\beta}-E_{a_2/\beta}\) is bounded below by a fixed positive number.
For \(t\) between these depths the absolute derivative of the positive-spectrum integrand is \(1/(1+x^2e^{2t})\).
It is at most \(e^{-a_1/\beta}\) for \(x>e^{-a_1/(2\beta)}\), and at most one elsewhere.
Integrating proves (3), after decreasing \(c'\) if necessary.

For \(D_L\), \(\mathcal R\) starts at \(\lfloor L/2\rfloor+1\) and contains every integer from there through \(L\).
For fixed \(p\) the first term and the full geometric tail give the asserted order.
For \(1/(4L)\le p<1/(2L)\), use that whole initial run for a lower bound and \(\beta\le p\) for the upper bound.
This finishes the scale comparisons.

Finally, under A0002 the scalar injectivity argument in [C2189](Yin_C_A2189_v1.md#the-scalar-case) excludes rank \(1/2\) on the amenable products.
Under failure (1) gives a fixed positive gap even for a single fixed scalar square on \(Q\times F\) under the two indicated specializations.
This proves the equivalence.

## Current assessment

[Selected decision](#decision-reviewed-spectral-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:34 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common kernels, full versus cut logarithms, depth transition, singular mass, scalar criterion and pivot alternatives. |
| argument | [Argument](#argument) | Odd distances, dependent cuts, triangular intervals, auxiliary systems, comparison with cuts removed, uniform tail estimates and both scales. |
| dependency | [C2267](Yin_C_A2267_v1.md#decision-reviewed-rank-stability) | Coefficient groups, bit and power readings, uniform parameter slot, embeddings and scalar compression. |
| dependency | [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | Torsion-free virtually nilpotent pairs, power tests and exact commutation sets. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent site representation and stationary interval traces. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Height inequality (2) over a logarithmically invertible constant term. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Stopped denominators, amenable logarithms, circle law, singular bit realization and triangular eliminations. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in finite tracial corners. |
| dependency | [C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) | Relative inverse graph equations. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral rank-half scalar and orthogonal scalar positions in the amenable failure case. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Scalar injectivity under A0002. |

### Decision reviewed-spectral-scales

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:42 |
| status | proved |
| reason | I accept (1)–(3) after R2239. The integral scalar example requires failure in the amenable row. In the other integral cases, comparing two finite values requires the finite auxiliary logarithm specified in the statement. Neither difference subtracts infinite quantities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common kernels, full versus cut logarithms, depth transition, singular mass, scalar criterion and pivot alternatives. |
| argument | [Argument](#argument) | Odd distances, dependent cuts, triangular intervals, auxiliary systems, comparison with cuts removed, uniform tail estimates and both scales. |
| dependency | [C2267](Yin_C_A2267_v1.md#decision-reviewed-rank-stability) | Coefficient groups, bit and power readings, uniform parameter slot, embeddings and scalar compression. |
| dependency | [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | Torsion-free virtually nilpotent pairs, power tests and exact commutation sets. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent site representation and stationary interval traces. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Height inequality (2) over a logarithmically invertible constant term. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Stopped denominators, amenable logarithms, circle law, singular bit realization and triangular eliminations. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in finite tracial corners. |
| dependency | [C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) | Relative inverse graph equations. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral rank-half scalar and orthogonal scalar positions in the amenable failure case. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Scalar injectivity under A0002. |
| review | [R2239](../audits/reviews/Yin_R_A2239_v1.md#finding) | Independent inspection of the whole conditional and bounded operator constructions, the two scales and all input interfaces. |
