---
author: Yin
---

# The maximal support of a relative independence test

The support of a partial isometry enters the two-letter test linearly.
For a family of alternating tests of arbitrary length, the largest asymptotic trace of the support is the value of a convex optimization with just these linear constraints.
It also has a spectral formula involving positive parts in the given corner.

## Statement

### Attainable supports

Use the finite tracial algebra \(M\), its subalgebra \(Q\), the relative commutant \(D\), the finite list \(\mathcal P\) including \(D\), and the assumptions \(Q\nprec_M P\) for \(P\in\mathcal P\) of [C1004](Yin_C_A1004_v1.md#prescribed-support).
Use the original trace \(\tau\), also for elements of a corner.
Fix a projection \(f\in Q\) and a set \(X\subset M\).
Consider nets \(v_\alpha\in fQf\) of partial isometries, allowing zero, with
\[
                        v_\alpha^*v_\alpha=v_\alpha v_\alpha^*=e_\alpha .
\]
Require convergence to zero in \(L^1\) after \(E_P\) for every fixed product
\[
          a v_{\alpha,1} x_1 v_{\alpha,2}\cdots
                            x_{l-1}v_{\alpha,l} b
\]
where \(P\in\mathcal P,\ l\ge1,\ a,b\in M,\ x_i\in X\) and the letters are fixed choices of \(v_\alpha\) or \(v_\alpha^*\).
The set of possible weak-star limits of \(e_\alpha\) is exactly
\[
          \mathcal K=\{h\in Q:0\le h\le f,\quad
                               E_D(hx)=0\ \text{for all }x\in X\}.   \tag{1}
\]
For each \(h\) in (1) the net may even be chosen with
\[
                 \|E_P(a(e_\alpha-h)b)\|_1\longrightarrow0
                    \qquad(a,b\in M,\ P\in\mathcal P).              \tag{2}
\]
These are pointwise requirements on tests, with no uniformity on the full unit ball.

### A dual spectral formula

For \(T=T^*\in fQf\), put
\[
 \mathcal L_X=
    \left\{f\operatorname{Re}E_Q\left(\sum_{i=1}^{r} x_i d_i\right) f:
                r\ge0,\quad x_i\in X,\ d_i\in D\right\},
       \qquad \operatorname{Re}z=(z+z^*)/2 .
\]
Then
\[
             \max_{h\in\mathcal K}\tau(hT)
                    =\inf_{L\in\mathcal L_X}\tau((T-L)_+).          \tag{3}
\]
Taking \(T=f\) gives the largest possible limiting trace of the supports.
Every limsup of those traces is bounded by the same number.

If the infimum is attained with \(B=T-L\) having zero kernel on \(f\), the unique maximizing \(h\) is the projection \(p=1_{(0,\infty)}(B)\).
Every net as above with \(\tau(e_\alpha T)\) tending to the value in (3) then satisfies \(\|e_\alpha-p\|_2\to0\).
More precisely for any such finite expression for \(L\), any projection \(e\in fQf\), and \(t>0\),
\[
 \|e-p\|_2^2
   \le \tau(f\,1_{[-t,t]}(B))+
       \frac{\tau(B_+)-\tau(eT)+\sum_i\|d_i\|\|E_D(e x_i)\|_1}{t},   \tag{4}
\]
where \(p=1_{(0,\infty)}(T-L)\) even if this choice is not optimal.

If \(X\) is finite and \(D\) is finite-dimensional, every value \(\tau(hT)\) in (3) attained by a feasible \(h\) is also attained by a projection in \(\mathcal K\).
In general even a singleton \(X\) centered over \(D\) can give maximum support trace \(3/8\) in (3) with **no** nonzero projection in (1).

## Argument

### From alternating words to effects and back

For any projection \(e\in Q\) and \(x\in M\), \(E_D(e x e)=E_D(e x)\) by the trace pairing with \(D\).
Thus the length-two test with identity endpoints gives \(\|E_D(e_\alpha x)\|_1\to0\) by [C1004](Yin_C_A1004_v1.md#prescribed-support).
Every weak-star cluster point of the supports is in (1) by testing against each \(d\in D\).
The positive contractions in the corner form a weak-star compact set, and (1) is closed in it.
This compactness can also be seen by embedding the unit ball of a von Neumann algebra in the product of the closed disks of evaluations on its predual.
The bounded linearity constraints define the closed image, and positivity is tested by normal positive functionals.

First we show that **every** \(0\le h\le f\) can be approximated as in (2) by projections \(e\le f\).
Work with any finite sets of left and right tests.
Approximate \(h\) in norm by a finite spectral sum \(\sum_i t_i p_i\) with orthogonal nonzero \(p_i\le f\) and dyadic \(t_i\in[0,1]\).
The norm error bounds the error after each test up to its two operator norms.
By [the halving construction of C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence), \(p_i\) has an orthogonal partition into equivalent pieces with any prescribed power of two as their number.
Take a sum \(r_i\) of the fraction \(t_i\) of them.
The expectations of equivalent pieces in \(Q\) onto \(D\) coincide by pairing with \(D\) and moving the partial isometry through each test element there.
Hence \(E_D(r_i-t_i p_i)=0\).

Apply C1004 to support \(p_i\), the one interior coefficient \(r_i-t_i p_i\) and the prescribed tests as endpoints.
The compression by \(p_i\) fixes this coefficient.
The resulting unitary \(u_i\in p_i Qp_i\) gives arbitrarily small
\[
                   \|E_P(a u_i(r_i-t_i p_i)u_i^* b)\|_1
\]
on the given finite lists.
Summing gives the desired approximation by \(e=\sum_i u_i r_i u_i^*\), a projection because the supports are orthogonal.

Now let \(h\in\mathcal K\).
Choose the finite tests for \(e\) to include \(E_D(e x)\) for every letter in a given finite \(F\subset X\), making their \(L^1\) norms arbitrarily small.
If \(e=0\) take the zero partial isometry.
Otherwise replace the interior entries by
\[
              y_x=e x e-E_{De}^{eMe}(e x e).
\]
They are centered in the required corner by [C1004, (3)](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence), and
\[
               \|e x e-y_x\|_1=\|E_D(e x)\|_1 .
\]
Their operator norms are at most \(2\|x\|\).
Choose a unitary of \(eQe\) by C1004 for these centered entries and the desired finite list of endpoints and lengths.
In each word the interior coefficients can be compressed to \(e\) since all the letters have both supports \(e\).
Replacing \(y_x\) by \(e x e\) costs at most the sum of the \(L^1\) errors with the other factors bounded by their operator norms, by telescoping.
Those bounds are fixed by the finite test data before choosing \(e\).
This gives arbitrary accuracy on all prescribed tests at once.
Directing by inclusion of the lists and decreasing error gives (2) and the alternating limits.
In particular the supports converge weak-star to \(h\), since their pairings against all bounded elements converge by (2), and bounded densities are dense in \(L^1\) by spectral truncation.
Equivalently, compactness and separation by the bounded trace pairings give a unique weak-star cluster point.

### Separation and the value of the support

Among \(0\le h\le f\) the constraints of (1) are exactly \(\tau(hL)=0\) for \(L\in\mathcal L_X\).
Indeed \(\tau(hx d)=\tau(E_D(hx)d)\), and both real and imaginary parts are tested by varying \(d\).
For \(B=T-L\),
\[
                \max_{0\le h\le f}\tau(hB)=\tau(B_+),
\]
since \(B=B_+-B_-\) and the upper spectral projection of \(B\) for the positive half-line attains the upper bound.
This proves one direction of (3).

For the reverse inequality let \(c\) be strictly above the left side in (3).
By compactness a finite list \(L_1,\dots,L_j\) already rules out \(\tau(hT)\ge c\) subject to these constraints.
The compact convex image of the corner interval under
\[
             h\mapsto(\tau(hL_1),\ldots,\tau(hL_j),\tau(hT))
\]
misses the ray \(\{0\}^j\times[c,\infty)\).
A nearest pair gives strict linear separation by their difference, by testing directional derivatives of the squared distance at that pair.
The coefficient of the last coordinate in a functional larger on the ray is nonnegative by unboundedness and strictly positive since the image contains zero.
Dividing by it yields a real linear combination \(L\) of the \(L_i\) with \(\tau(h(T-L))<c\) on the entire interval.
As \(\mathcal L_X\) is a real linear space this proves (3).
Every cluster point associated with a limsup of the support traces is feasible by the first part, and each maximum is attained by a feasible \(h\) by compactness.

For any \(0\le h\le f\) the deficit \(\tau(B_+)-\tau(hB)\) is
\[
                        \tau((f-h)B_+)+\tau(h B_-).
\]
If \(B\) is injective on the corner, zero deficit forces \(h=p\) by positivity and faithfulness on the two spectral supports.
For a projection \(e\) the squared distance to \(p\) equals
\(\tau((f-e)p)+\tau(e(f-p))\).
Off the spectral interval \([-t,t]\) this sum is bounded by the deficit divided by \(t\), and on the interval it costs at most the trace of the corner cut.
Use \(|\tau(eL)|\le\sum_i\|d_i\|\|E_D(e x_i)\|_1\) to obtain (4).
For a maximizing net, first take the limsup with \(t\) fixed and then send \(t\) to zero.
The kernel hypothesis makes the final spectral trace vanish.

### Exact projections and an obstruction

When \(f\ne0\) the corner \(fQf\) has no minimal projections by C1004.
If \(X\) is finite and \(D\) finite-dimensional, (1) imposes just finitely many real constraints from selfadjoint normal linear functionals, by taking a basis of \(D\) and testing both parts of the trace pairings.
[Akemann and Weaver, Theorem 3.1](../audits/literature/AW03/readme.md#yin) therefore applies to this corner with additional functional \(h\mapsto\tau(hT)\) on its selfadjoint part.
I accept the image equality of that theorem at the inspected statement and proof scope there.
It gives a projection in the same constrained set with the required value.
For \(f=0\) everything is zero.

In the opposite direction let \(Q_0\) be a separable \(\mathrm{II}_1\) factor with tracial state \(\tau_0\), for example the group factor of the free group on two generators.
Use
\[
       M=Q_0\bar\otimes\ell^\infty(\mathbb N),\qquad
       Q=Q_0\otimes I,\qquad D=I\otimes\ell^\infty(\mathbb N)
\]
with any strictly positive probability weights on the second factor.
The description of \(D\) follows coordinatewise from factoriality.
Take only \(D\) in the list \(\mathcal P\).
Nonembedding holds since the target is abelian and every nonzero corner of \(Q\) is nonabelian.

Identify elements of \(Q_0\) with constant sequences.
Choose \(p\le f\) of traces \(1/4,1/2\) respectively, and put \(h_0=(f+p)/2\).
In the real trace Hilbert space of the selfadjoint part of the corner take a sequence of bounded selfadjoints \(a_j\) of norm at most one with real span dense in the hyperplane orthogonal to \(h_0\).
To obtain it use separability, approximate by bounded elements, subtract the \(h_0\)-component and rescale each vector.
Let \(X=\{x\}\) with
\[
                       x_j=a_j-2\tau_0(a_j)(I-f)
\]
in coordinate \(j\) of \(M\).
Then \(x\) is bounded and \(E_D(x)=0\).
For \(0\le h\le f\) the condition \(E_D(hx)=0\) is exactly \(\tau_0(h a_j)=0\) for every \(j\).
Consequently \(\mathcal K\) is the interval of real multiples \(s h_0\), \(0\le s\le1\).
Since \(h_0\) takes the two nonzero values \(1\) and \(1/2\) on \(f\), no nonzero member of this interval is a projection.
Its largest trace is \(3/8\), as claimed.

## Current assessment

[Selected decision](#decision-reviewed-support-value)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:33 |
| status | open |
| reason | Identify the asymptotically attainable supports when full support is impossible and compare with exact feasible projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full weak-star limit set with simultaneous conditional approximation, the dual formula and spectral estimate, finite-dimensional output and a singleton obstruction. |
| argument | [Argument](#argument) | Approximation by conjugated dyadic cuts, centered substitution, compactness and separation, the optimizer estimate, the finite constraints theorem and the infinite-output example. |
| dependency | [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Full support for compressed centered tests with arbitrary endpoints, equivalent partitions and conditional norm comparison. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace pairing of conditional expectations. |
| dependency | [AW03](../audits/literature/AW03/readme.md#yin) | Theorem 3.1 for exact images of finite sets of constrained normal functionals on a diffuse corner. |
| support | [C991](Yin_C_A0991_v1.md#consequences) | Factoriality of the regular representation of an ICC group in the example. |

### Decision reviewed-support-value

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:36 |
| status | proved |
| reason | Conjugating dyadic subprojections realizes all feasible effects in the specified topology. Separation gives the spectral value. Exact attainment by projections in a fixed algebra can fail with one coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full weak-star limit set with simultaneous conditional approximation, the dual formula and spectral estimate, finite-dimensional output and a singleton obstruction. |
| argument | [Argument](#argument) | Approximation by conjugated dyadic cuts, centered substitution, compactness and separation, the optimizer estimate, the finite constraints theorem and the infinite-output example. |
| dependency | [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Full support for compressed centered tests with arbitrary endpoints, equivalent partitions and conditional norm comparison. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace pairing of conditional expectations. |
| dependency | [AW03](../audits/literature/AW03/readme.md#yin) | Theorem 3.1 for exact images of finite sets of constrained normal functionals on a diffuse corner. |
| support | [C991](Yin_C_A0991_v1.md#consequences) | Factoriality of the regular representation of an ICC group in the example. |
| review | [R963](../audits/reviews/Yin_R_A0963_v1.md#finding) | Full result including the compressed interior tests, weak-star limits, dual formula and stability, the finite constraint input and the sharp support discrepancy. |
