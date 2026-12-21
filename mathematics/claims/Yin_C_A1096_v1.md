---
author: Yin
---

# One exponent for all congruences and the primes detected by rank distance

For [A0008](../tasks/Yin_T_A0008_v2.md#contract) on 21 December 2026 UTC, I compared the two observations of [C1078](Yin_C_A1078_v1.md#definition) on integral lifts of the identity.
Use all matrix sizes on all finite direct powers of a group.
At a positive exponent the existence of even one strict decrease of a normalized moment has the same answer at every modulus.
At exponent zero, each prime has its own inverse test.
Both questions can be read from scalar closures on the same auxiliary group.

## Statement

Let \(G\) be a discrete group.
Use left convolution, regular trace \(\tau\), summed matrix trace \(\mathrm t\) and logarithmic determinant \(\mathcal P\) omitting zero as in [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
For a square matrix \(X\) of size \(d\) define
\[
       m_0(X)=\operatorname{rk}(X)/d,\qquad
       m_s(X)=\mathrm t(|X|^s)/d\quad(s>0).
\]
Here rank is the trace of the range projection.
For each integer \(b>1\) set
\[
       \eta_s(b)=\inf\{m_s(X):
                 X\in M_d(\mathbb Z[G^j]),\ d,j\ge1,\
                 X\equiv I_d\bmod b\}.                              \tag{1}
\]
For \(s=0\) this uses the exact point given by the regular rank.
For \(0<s<2\) it uses just the quadratic point at empty background.
In its notation,
\[
 m_s(X)=\frac{1}{2d\,c_s}
     \int_0^\infty F(\sqrt t\,X\mid\varnothing)\,\frac{dt}{t^{1+s/2}},
     \qquad
 c_s=\int_0^\infty\frac{u^{-s/2}}{1+u}\,du .                        \tag{2}
\]

### The exponent and the inverse test

There is a number \(\sigma(G)\in[0,1]\) such that at **every** \(b>1\),
\[
                \eta_s(b)=
                  \begin{cases}
                    0 & 0<s<\sigma(G),\\
                    1 & s>0,\ s\ge\sigma(G).
                  \end{cases}                                      \tag{3}
\]
In particular, the following condition has the same answer for a single prescribed \(b\) as for all \(b>1\).
\[
      \text{Every }X\text{ tested in (1) is injective and }
                            \mathcal P(X)\ge0.                       \tag{4}
\]
It holds exactly when \(\sigma(G)=0\).
If \(\sigma(G)>0\), for each \(b\) there is a test with nonzero kernel or strictly negative logarithm.
Either case contradicts \(D^\infty(G)\), using [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) for the kernel.

Let \(\mathcal S(G)\) be the set of primes \(p\) at which some square integral matrix on some \(G^j\) is invertible modulo \(p\) and has a nonzero regular kernel.
Thus this records precisely the failures of the inverse requirement, with no rational relation test.
Then
\[
       \eta_0(b)=
       \begin{cases}
          0 &\text{every prime dividing } b\text{ belongs to }\mathcal S(G),\\
          1 &\text{otherwise}.
       \end{cases}                                                   \tag{5}
\]
By [C738](Yin_C_A0738_v1.md#statement) the primes outside \(\mathcal S(G)\) are exactly those admitting the symmetric multiplicative family of modular ranks there, dominated by all regular lifts.
In particular \(\sigma(G)=0\) forces \(\mathcal S(G)=\varnothing\).
We do not infer (4) from emptiness alone, or \(D^\infty(G)\) from (4).

### Two scalar closures

Write \(B_v=\mathbb F_{2^v}^2\rtimes\mathbb F_{2^v}\) with additive coordinates and action \(c(x,y)=(x+cy,y)\).
Use the restricted products
\[
          W=G^{(\mathbb N)}\times
                 \bigoplus_{v\ge1} B_v^{(\mathbb N)} .              \tag{6}
\]
Thus we have independently commuting copies even of the auxiliary finite groups.
For a group \(J\), let \(E_0(J)\) denote the closure of \(\mathbb ZJ\) in the affiliated algebra for rank distance.
For \(s>0\) let \(E_s(J)\) be the closure of \(\mathbb ZJ\) in tracial \(L^s\), using convergence \(m_s(x_i-x)\rightarrow0\).
Use \(L^s_{\mathbb R}(J)\) for the elements fixed by coefficientwise conjugation in the group basis.

Then
\[
 \boxed{
 \begin{aligned}
       E_0(W)\cap\mathbb Q&=\mathbb Z[1/p:p\in\mathcal S(G)],\\
       \sigma(G)>0 &\ \Longleftrightarrow\
          E_s(W)\cap\mathbb R\ne\mathbb Z\text{ for some }s>0\\
         &\ \Longleftrightarrow\
          E_s(W)=L^s_{\mathbb R}(W)\text{ for some }0<s<1 .
 \end{aligned}}                                                     \tag{7}
\]
In the latter case the last equality holds for all sufficiently small \(s>0\).
The positive exponent in the scalar assertion can be smaller than an exponent working in (1).
Every pair consisting of a prescribed element of \(L^s_{\mathbb R}(W)\) at such a small exponent and arbitrary prescribed elements in all \(\mathcal B_p(W)=\varprojlim_a(\mathbb Z/p^a)W\) can be approximated simultaneously by a sequence in \(\mathbb ZW\).

### Simultaneous approximation in rank and in a positive moment

If \(\mathcal S(G)\) contains **every** prime, arbitrary prescriptions at all primes can instead be combined with any target in the rank closure of \(\mathbb QW\), using rank distance.
For any target in \(\mathbb QW\) one may require convergence both in rank and in one fixed positive moment.
All these assertions persist with \(W\) replaced in the targets and the approximants by any overgroup \(J\) containing \(W\).

More precisely, there is \(0<s<1\) independent of the target and the modulus.
Given \(T\in\mathbb QJ\), \(b>1\), and \(B\in\mathbb ZJ\), for each \(0<\epsilon<1\) one can choose \(Y\in\mathbb ZJ\) with
\[
   Y\equiv B\bmod b,\qquad
   m_0(Y-T)+m_s(Y-T)\le\epsilon,\qquad
   \|Y\|_{\ell^1}\le C\epsilon^{-C}.                                  \tag{8}
\]
Here \(C\) may depend on \(b,B,T\) and the group.
The sum of absolute coefficients is used for \(\|\cdot\|_{\ell^1}\).
For \(T=0,B=1\) one can take positive \(Y\) with the same conclusion, decreasing the fixed exponent if necessary.
In particular rational nonintegers occur as eigenvalues of selfadjoint integral **scalars** with mass arbitrarily close to one.

The rank convergence controls the geometry at all scales.
For a pair \((S,C_1)\) of bounded matrices with the same number of columns put
\[
       K_{u,v}= C_1(vI+uS^*S+C_1^*C_1)^{-1} C_1^*
                         \quad(u,v>0)
\]
and let \(E\) project onto the visible solutions \(C_1\ker S\) on affiliated columns, as in [C1076](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows).
If corresponding matrices are replaced by \(S',C'_1\), write \(\delta=\operatorname{rk}([S-S';C_1-C_1'])\) using the vertical stack.
Then
\[
       \sup_{u,v>0}\|K_{u,v}-K'_{u,v}\|_1\le 2\delta,\qquad
                     \|E-E'\|_1\le2\delta .                           \tag{9}
\]
The norms use the summed trace.
This applies in particular to all fixed matrix systems approximated entrywise in (8).

There is one **two-generated finitely presented** \(J\) with (8) such that all group algebras of all finite direct powers over all fields are stably finite.
All finite subgroups of \(J\) are 2-groups of exponent dividing four and class at most two, with unbounded orders.
The scalar conclusion on this \(J\) does not give a torsion-free scalar example.

## Argument

### Moment comparisons and independent copies

For (2), [C1078 (2)](Yin_C_A1078_v1.md#what-the-points-are) gives the trace of \(t|X|^2/(1+t|X|^2)\) after division of \(F\) by two.
At a positive singular value \(x\) substitute \(u=t x^2\) and integrate nonnegative functions.
Zero contributes nothing.
The constant \(c_s\) is finite and positive in the indicated range.

We record elementary estimates in a finite tracial algebra with normalized trace.
For \(s>0\),
\[
 m_s(A+B)\le 2^s(m_s(A)+m_s(B)),\qquad
 m_s(C A),\ m_s(A C)\le \|C\|^s m_s(A)                               \tag{10}
\]
for \(A,B\in L^s\) and bounded \(C\).
Indeed the intersection of the subspaces of \(|A|,|B|\) at or below \(t/2\) has codimension at most the sum of the two tail masses.
On this intersection the sum has norm at most \(t\), so the tail above \(t\) has at most this codimension by intersecting with its spectral subspace.
Integrate with \(s t^{s-1}dt\).
The product estimate on the left follows on a single spectral subspace, and on the right by adjoints and polar decomposition.
At \(s=0\) use rank subadditivity and the product inequality.

On separate group coordinates the external matrix product satisfies
\[
                        m_s(X\boxtimes Y)=m_s(X)m_s(Y)                \tag{11}
\]
at all \(s\ge0\), by the tensor product of the spectral measures of the absolute values, including the support projections at zero.
It preserves congruence to the identity.
Thus (1) takes only the values zero and one.
The identity itself is available, and a single value strictly below one yields values tending to zero.

Suppose now \(s>0\) and \(\eta_s(b)=0\).
Choose matrices \(X_i\equiv I\bmod b\) with moments tending to zero.
The integral matrices \(A_i=(I-X_i)/b\) approximate \(I/b\) in normalized \(s\)-moment, with the size of the identity always that of the approximant.
For fixed \(h\ge1\), \(A_i^{\boxtimes h}\) approximates \(I/b^h\) in the same sense.
Expand the difference by a telescoping sum.
The moments of \(A_i\) stay bounded by (10), and every summand has moment tending to zero by (11).
The number of summands is fixed for this limit.

Given another modulus \(c>1\), choose \(h\) and an integer \(a\) with \(2^s |1-ca/b^h|^s<1\), possible by rounding as \(h\) grows.
Then
\[
                          I-ca A_i^{\boxtimes h}
\]
is integral and congruent to \(I\) modulo \(c\), with moment less than one for large \(i\) by (10).
This proves independence of the modulus **without changing \(s\)**.

If \(m_s(X)<1\), the same is true at every smaller positive exponent by concavity on the probability law of \(|X|^s\).
The strict inequality also persists on an open interval about \(s\) by boundedness.
At exponent one the diagonal coefficients at the group identity of a tested \(X\) are nonzero integers.
Multiply the rows by signs making these coefficients positive.
The trace of the resulting matrix is at least \(d\) and bounded above by \(\mathrm t |X|\), by polar decomposition and the trace inequality for a contraction against a positive operator.
This proves (3), taking the supremum of the bad exponents together with zero.

If the regular kernel is nonzero then \(\lim_{s\downarrow0}m_s(X)=m_0(X)<1\).
Otherwise
\[
                   \lim_{s\downarrow0}\frac{m_s(X)-1}{s}
                         =\mathcal P(X)/d .
\]
This follows from the decreasing difference quotients at \(s\downarrow0\) on each positive spectral value with a common upper bound for \(0<s\le1\).
It includes a negative infinite right side.
Thus \(m_s(X)<1\) for some \(s>0\) exactly in the two cases stated, proving the equivalence with (4).

For (5), reduction of \(X\) modulo a prime dividing \(b\) gives the necessary inverse failure when \(X\) has nonzero kernel.
Conversely an inverse failure at \(p\) gives an integral \(X\equiv I\bmod p\) with nonzero kernel by multiplication on the left by a lift of the inverse.
Use \(I-(I-X)^a\) for \(p^a\), which still kills that kernel.
For each exact prime power dividing \(b\), use (11) to make the rank fraction less than the reciprocal of the number of these prime powers.
Take common powers of the group by inclusion and common matrix sizes by diagonal repetition.
Multiply each matrix by an integer equal to one modulo its prime power and zero modulo the others, and add.
This has the required congruence and rank fraction less than one, proving (5).

### One scalar test over a finite additional group

A scalar over \(W\) has support in \(G^j\times D\) for a finite product \(D\) of the \(B_v\)'s.
Use the finite regular representation on \(D\).
An integral scalar congruent to one modulo \(b\) gives an integral matrix over \(G^j\) congruent to \(I\) modulo \(b\) with the same normalized moments at all \(s\ge0\).
Indeed the regular trace on the finite group equals the normalized matrix trace of this representation, and restriction to a subgroup preserves the regular spectral measure by decomposition over right cosets.

For the converse take \(X\equiv I\bmod p\) of size \(d\) over \(\mathbb Z[G^j]\).
Choose \(b_0=2^v\ge d\), \(v\ge1\).
The [matrix units of C762](Yin_C_A0762_v1.md#matrix-units-from-groups-of-exponent-four) in \(\mathbb QB_v\) give a copy of \(M_d(\mathbb Q)\) whose units have denominator dividing \(b_0^2\), with each diagonal unit of trace \(b_0^{-2}\).
Tensor with the coefficients on \(G^j\).
Denote the resulting map by \(\Phi\) and put \(e=\Phi(I_d)\).
It is a \(*\)-homomorphism into the corner over \(e\), scaling the summed trace by \(b_0^{-2}\).

Set \(A=X^*X\) and take
\[
                         y=\lambda(1-e+\Phi(A^k)) .                 \tag{12}
\]
For \(p\ne2\) take \(\lambda\) a positive multiple of \(b_0^2\) congruent to one modulo \(p\), and any integer \(k\ge1\).
For \(p=2\) take \(\lambda=1\) and \(k=2^{2v}\).
Successive squaring raises the congruence of \(A\) to \(I\) from modulo two to modulo \(2^{2v+1}\).
In both cases write the expression as \(\lambda(1+\Phi(A^k-I))\).
It is a positive integral scalar congruent to one modulo \(p\).
If \(X\) has nonzero kernel, so does \(y\).
If \(X\) has full rank and \(\mathcal P(X)<0\), then
\[
                \mathcal P(y)=\log\lambda+
                                2k b_0^{-2}\mathcal P(X)
\]
by spectral calculus.
At odd primes choose \(k\) sufficiently large, and at two the displayed choice already gives a negative value.
In either case of failure of (4), \(m_s(y)<1\) at some \(0<s<1\).

Any such scalar can be multiplied on independent copies in \(W\).
This gives integral scalars congruent to one modulo \(p\), with moments decaying geometrically at the chosen exponent, also at exponent zero in the kernel case.
Independence is available for every finite number of factors since the groups in (6) occur with arbitrary multiplicity.

### The two closures

The rank closure of a subring is a ring by the rank inequalities.
The kernel case of (12) and products just constructed give \(1/p\in E_0(W)\) whenever \(p\in\mathcal S(G)\), by subtracting each product from one and dividing by \(p\).
If \(a/c\in E_0(W)\) in lowest terms, \(c>1\), Bézout's identity gives \(1/c\in E_0(W)\), hence \(1/p\) for each \(p\mid c\).
Approximate the latter by integral \(z_i\).
Then \(1-pz_i\) has rank less than one eventually.
The finite regular representation above gives the required matrix on a power of \(G\).
This proves the first assertion of (7).

For \(s>0\), the scalar intersection \(E_s(W)\cap\mathbb R\) is a closed subring of \(\mathbb R\).
For addition use (10).
For multiplication first fix a bounded integral approximant to the first scalar and then approximate the second sufficiently closely, using the product estimate.
Closedness follows by the same sum estimate with a sequence of real scalars converging in the ordinary sense.
If the intersection contains a noninteger it contains an element strictly between zero and one.
Its powers tend to zero, so their integer multiples give a dense set in \(\mathbb R\).
In this case approximation of \(1/2\) gives \(m_s(1-2z)<1\) for some integral scalar \(z\).
The finite representation implies \(\eta_s(2)=0\), hence \(\sigma(G)>0\).
Conversely, if \(\sigma(G)>0\), apply (12) to a failure at two.
The independent products give \(1/2\in E_s(W)\) at some \(0<s<1\), and hence all real scalars.

For this exponent, finite sums and translation give all of \(\mathbb RW\) in the closure.
These are dense in \(L^s_{\mathbb R}(W)\).
Truncate the absolute value of a real affiliated operator by its bounded spectral intervals, with the polar part unchanged.
The tails tend to zero in \(s\)-moment.
Approximate the bounded real truncations in trace Hilbert norm by finite sums with real coefficients, using their columns at the identity.
The normalized \(s\)-moment error is bounded by the \(s\)-th power of the Hilbert norm error.
Conversely conjugation is an isometry, so the closure consists of real operators.
The same reasoning works at every smaller positive exponent.
It works in any overgroup once all real scalars can be approximated.
A prescribed residue \(B\) modulo an integer \(b>1\) costs no additional approximation condition.
Approximate \((T-B)/b\) by integral scalars \(z\) and use \(B+bz\).
At step \(i\) impose the prescribed reductions at the first \(i\) primes each to precision \(i\), using ordinary simultaneous congruences on a finite union of supports.
This gives simultaneous convergence.

### Rank and moment at the same time

When all primes belong to \(\mathcal S(G)\), every overgroup \(J\) of \(W\) has all rational scalars in \(E_0(J)\).
Thus \(E_0(J)\) equals the rank closure of \(\mathbb QJ\).
For a target there, the argument using \((T-B)/b\) applies with rank distance.

For (8) choose \(s_0\in(0,1)\) working in (7).
Given any modulus \(c>1\), first take \(R\in\mathbb ZW\) congruent to one modulo \(c\) with rank less than \(1/2\).
Next choose \(H\in\mathbb ZW\) congruent to one modulo \(c\) with \(m_{s_0}(H)<1/(2\max(1,\|R\|^{s_0}))\).
Then \(RH\) is still congruent to one and has both rank and \(s_0\)-moment less than \(1/2\).
The positive scalar \(V=(RH)^*(RH)\) satisfies
\[
           V\equiv1\bmod c,\qquad
           m_0(V)<1/2,\qquad m_s(V)<1/2,\quad s=s_0/2.
\]
Use \(V_k\) equal to the product on \(k\) independent copies.
Both errors are less than \(2^{-k}\), and \(\|V_k\|_{\ell^1}\le\|V\|_{\ell^1}^k\).

Take an integer \(d\ge1\) clearing the coefficients of \(T\), use \(c=db\), and set
\[
                   Y=(1-V_k)T+V_k B .
\]
This is integral and has the prescribed congruence.
The error is \(V_k(B-T)\).
It has rank at most \(2^{-k}\) and \(s\)-moment at most \(2^{-k}\|B-T\|^s\), regardless of commutation with the targets.
The coefficient norm is at most \(\|T\|_{\ell^1}+\|V\|_{\ell^1}^k\|B-T\|_{\ell^1}\).
This proves (8) by taking \(k\) the first positive integer with \(2^{-k}(1+\|B-T\|^s)\le\epsilon\).
For \(T=0,B=1\) it gives \(V_k\) itself.
For a rational number \(a/b\) with \(b>1\), the integral selfadjoint scalar \(a(1-V_k)/b\), with \(c=b\), acts as \(a/b\) on the kernel of \(V_k\).

For (9), \(K_{u,v}\) is the compression to the \(C_1\) output of the graph projection for
\(X=v^{-1/2}[\sqrt u\, S;C_1]\), by using the column \([I;X]\) for this graph.
The graph of \(X'\) intersects it in a space of dimension the input width minus \(\delta\), by restriction to \(\ker(X-X')\).
Subtract the common subprojection from both graph projections.
The two remainders are positive of trace \(\delta\), so the trace norm of the compressed difference is at most \(2\delta\).
Now let \(u\) tend to infinity and \(v\) tend to zero in [C1076 (2)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows) to obtain the same bound on the solution projections.
A fixed matrix error has rank at most the sum of the individual entry ranks.

### One finitely presented example

Take \(G\) equal to the diffuse two-generated finitely presented group of [C755](Yin_C_A0755_v1.md#statement).
It has \(\mathcal S(G)\) equal to all primes, belongs to the class \(\mathcal C\) of [C747](Yin_C_A0747_v1.md#statement) and passes the stable finiteness tests on all powers over fields.
Apply [the embedding assertion of C750](Yin_C_A0750_v1.md#statement) with input
\[
                     G\times\bigoplus_{v\ge1} B_v .
\]
This is recursively presented and its restricted direct power contains \(W\).
The hypotheses for stable finiteness in positive characteristic follow exactly as in [C762 (8)](Yin_C_A0762_v1.md#a-single-finite-presentation-and-all-the-stable-finiteness-tests).
Indeed for a finite product \(D\) of these auxiliary groups the regular matrix representation handles stable finiteness, and the negative groups of the coefficient algebra \(kD\) vanish for every field \(k\) of positive characteristic by that calculation.
Each \(G^j\) is in \(\mathcal C\), so [C747 (ii)](Yin_C_A0747_v1.md#free-products-and-field-coefficients) gives rational vanishing of the negative groups with those coefficients.
It passes to the directed unions as in C762.
This verifies the embedding hypothesis for each field of positive characteristic.
Characteristic zero holds for every group by [C755](Yin_C_A0755_v1.md#simultaneous-tests).
The finite subgroup argument at the end of the indicated section of C762 applies unchanged, since \(G\) is torsion-free and the finite factors are the same.
Thus the resulting group \(J\) has all the properties stated above.

## Current assessment

[Selected decision](#decision-reviewed-moment-threshold)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:58 |
| status | open |
| reason | The threshold independent of the modulus, both scalar closures, the geometric comparison and the example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Moment dichotomy on powers, congruences, scalar closures, simultaneous approximation and a finitely presented example. |
| argument | [Argument](#argument) | External products, change of modulus, one scalar, the two metrics, solution systems and preservation under embedding. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The two observations for the regular point. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Trace norm convergence to the visible solution projection. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The inverse requirement under the determinant bound. |
| dependency | [C738](Yin_C_A0738_v1.md#decision-reviewed-modular-inverses) | Characterization of the primes passing the inverse tests on powers. |
| dependency | [C762](Yin_C_A0762_v1.md#decision-reviewed-positive-tests) | Rational matrix units, negative groups of finite products, directed unions and torsion control. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Input group failing every inverse test, its class and all-power field conclusions. |
| dependency | [C747](Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) | Closure of the class and rational vanishing with the finite coefficient algebras. |
| dependency | [C750](Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) | Embedding the restricted product and retaining stable finiteness on every power. |

### Decision reviewed-moment-threshold

| Field | Value |
| --- | --- |
| date | 2026-12-21T14:15 |
| status | proved |
| reason | R1053 verifies the common positive threshold, the separate rank criterion, both scalar closures and simultaneous approximation on the stated groups. The converse to the full determinant inequality remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Moment dichotomy on powers, congruences, scalar closures, simultaneous approximation and a finitely presented example. |
| argument | [Argument](#argument) | External products, change of modulus, one scalar, the two metrics, solution systems and preservation under embedding. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The two observations for the regular point. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Trace norm convergence to the visible solution projection. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The inverse requirement under the determinant bound. |
| dependency | [C738](Yin_C_A0738_v1.md#decision-reviewed-modular-inverses) | Characterization of the primes passing the inverse tests on powers. |
| dependency | [C762](Yin_C_A0762_v1.md#decision-reviewed-positive-tests) | Rational matrix units, negative groups of finite products, directed unions and torsion control. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Input group failing every inverse test, its class and all-power field conclusions. |
| dependency | [C747](Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) | Closure of the class and rational vanishing with the finite coefficient algebras. |
| dependency | [C750](Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) | Embedding the restricted product and retaining stable finiteness on every power. |
| review | [R1053](../audits/reviews/Yin_R_A1053_v1.md#finding) | Entire statement and proof, including both endpoints, the trace and rank comparisons and the finite presentation. |
