---
author: Yin
---

# Relative changes of sparse sums under short translations

For a sparse sum of characters, the chance that translation by a short group element increases its modulus by a large factor has two simultaneous savings.
One is linear in the translation length.
The other is the usual small-value power of the reciprocal factor.
The estimate holds even when the small coordinate lifts of the translation cannot be joined to zero within the group by a short straight line.

I obtained the estimates on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
They sharpen the short translation analysis of [C1798](Yin_C_A1798_v1.md#logarithmic-changes-under-a-short-translation).
The interval sublevel bound used below is a bounded-frequency case of [Nazarov, Theorem I, p. 5](../literature/pdf/Naz93.pdf#page=3).
We give a local proof together with the other interval estimates.

## Statement

Let \(G\) be a closed connected subgroup of a torus, with Haar probability.
Let \(s\ge2\) and
\[
           f(y)=\sum_{a=1}^s c_a\chi_a(y)
\]
for distinct characters of \(G\) and nonzero complex coefficients.
For \(v\in G\) write \(\chi_a(v)=e^{2\pi i\theta_a}\), \(|\theta_a|\le1/2\), and \(\delta=\max_a|\theta_a|\).
Then
\[
        \Pr\{|f(y)|<\varepsilon |f(y+v)|\}
                    \le C_s\delta\,\varepsilon^{1/(s-1)}
                                 \qquad(0<\varepsilon\le1/2).         \tag{1}
\]
The two powers are simultaneously sharp.

Put \(A=|f|^2\), and define almost everywhere
\[
       D_1=\frac{|A(y+v)-A(y)|}{A(y)},\qquad
       D_2=\frac{|A(y+v)+A(y-v)-2A(y)|}{A(y)} .
\]
Then for \(B=D_1^2+D_2\) and \(\gamma=1/(4(s-1))\),
\[
         \Pr(B>t)\le C_s\delta
           \begin{cases}
                t^{-1/2},&0<t\le1,\\
                t^{-\gamma},&t\ge1 .
           \end{cases}                                                \tag{2}
\]
For \(s=1\) the events are empty.

## Argument

### Estimates on an interval

Consider \(p(t)=\sum_{a=1}^m b_a e^{i\omega_a t}\) on an interval \(I\) of positive length, where \(m\le M\), \(M\ge2\), and \(|\omega_a||I|\le K\) for real frequencies.
Write \(\|p\|_I\) for the supremum of its modulus.
Uniformly in these frequencies, for \(j=1,2\),
\[
 \begin{split}
      \|p^{(j)}\|_I &\le C |I|^{-j}\|p\|_I,\\
      \big|\{t\in I: |p(t)|\le x\|p\|_I\}\big|
                         &\le C x^{1/(M-1)} |I|
                   \qquad(p\ne0,\ 0<x\le1),                         \tag{3}
 \end{split}
\]
where \(C\) depends only on \(M,K\).
The supremum on either half of \(I\) is at least \(c\|p\|_I\) by the second estimate.

Rescale to \([0,1]\), padding the list of frequencies by zeros to length \(M\).
The functions solve the equation with differential operator \(\prod_a(\partial_t-i\omega_a)\).
The state of the first \(M\) derivatives starting at order zero evolves by a matrix exponential with a bounded companion matrix.
Consequently the maximum norm of the state at any point is comparable to \(\|p\|_I\) uniformly.
Indeed the initial state bounds the supremum by the exponential series, and for initial states of norm one the supremum has positive minimum by compactness, continuity and uniqueness of the solution with given derivatives.
The forward and backward state changes over length at most one are uniformly bounded.
This also bounds every fixed higher derivative by a constant times \(\|p\|_I\).

After normalization to supremum one, partition the interval into a bounded number of sufficiently short equal intervals.
On each, a real or imaginary component of one derivative of order \(j\le M-1\) has absolute value bounded below by \(c>0\), by the state lower bound at its midpoint and the upper bound for the next derivative.
For \(j=0\) the sublevel estimate on this piece follows directly.
For \(j>0\), if the sublevel set there has measure \(l>0\), choose \(j+1\) points of the set separated by at least \(l/(4j)\).
At each of the first \(j\) selections an interval of length \(l/(2j)\) can be excluded.
The divided difference of order \(j\) of the component of \(p\) at these points has modulus at most \(C_M x/l^j\) by interpolation and at least \(c/j!\) by repeated Rolle's theorem.
Thus \(l\le C x^{1/j}\), giving (3).

We will also separate two groups of frequencies on \([0,1]\).
If the frequencies of \(p_1,p_2\) lie in \([0,K]\) with pairwise distance at least \(\eta>0\) across the two lists, then
\[
                 \|p_1\|_{[0,1]}+\|p_2\|_{[0,1]}
                        \le C_{M,K,\eta}\|p_1+p_2\|_{[0,1]} .         \tag{4}
\]
Otherwise normalize the left side to one and take a sequence with sums tending uniformly to zero.
Pass to fixed list sizes, limiting frequencies and limiting initial states by the preceding bounds.
Here use each list's own length in its differential equation, with no padding, and the same compactness argument, also valid for one frequency.
The limits would be opposite nonzero solutions of two constant coefficient equations with coprime characteristic polynomials.
Bézout's identity applied to the differential operators rules this out.

### Counting large relative differences along integer translates

By [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies), after scaling the largest coefficient modulus to one the probability of \(|f|<x\) is at most \(C_s x^{1/(s-1)}\) for \(0<x\le1\).
The characters generate a torsion-free abelian group by connectedness.
Thus \(A>0\) almost everywhere.
This bound and \(|f|\le s\) also give (1) directly for \(\delta\ge1/100\).
The case \(\delta=0\) is immediate.
Assume \(0<\delta<1/100\) and let \(T=\lfloor1/(10\delta)\rfloor\).

For each \(y\) the function
\[
             a(t)=\left|\sum_i c_i\chi_i(y)e^{2\pi i\theta_i t}\right|^2
                         \qquad(0\le t\le T)
\]
has at most \(C_s\) intervals of monotonicity, by the derivative and Rolle argument of [C1798](Yin_C_A1798_v1.md#logarithmic-changes-under-a-short-translation).
The angular frequencies of \(a\) are at most \(4\pi\delta\) in absolute value.
At an integer \(j\) of distance \(d\ge1\) from the nearest endpoint of its monotonicity interval, the supremum of \(a\) over \([j-d,j+d]\) is at most \(C_s a(j)\).
Indeed on one half \(a\le a(j)\), so (3) applies.
The first and second derivative estimates of (3) on this same interval now give
\[
          |a(j+1)-a(j)|\le C_s a(j)/d,\qquad
          |a(j+1)+a(j-1)-2a(j)|\le C_s a(j)/d^2 .                    \tag{5}
\]
For an identically zero function both inequalities hold directly.

Only integers \(j\) can be used as translates in \(G\).
Among \(0\le j<T\), at most \(C_s/\sqrt t\) indices can have \(B(y+jv)>t\) for \(0<t\le1\), by (5) and counting near the endpoints.
We ignore null sets where a denominator vanishes.
Averaging and dividing by \(T\) gives the first line of (2), immediate also for \(\delta\ge1/100\) with an enlarged constant.
We will use the pointwise consequence
\[
       \#\{0\le j<T: |f(y+jv)|<\tfrac12 |f(y+(j+1)v)|\}\le C_s .       \tag{6}
\]
It holds for every \(y\) by the first inequality of (5), even when a value is zero.

### A second direction and a division into intervals

We prove (1) by induction on \(s\), starting with the empty event for a single term.
There is a continuous one-parameter subgroup \(w(t)\) of \(G\) along which the characters have angular frequencies with range of length one and at least two distinct values.
Indeed a closed connected torus subgroup is a torus, as follows also by taking a basis of its finitely generated torsion-free character group.
Choose a real direction separating two characters and rescale it.
Subtract the minimum frequency by multiplying every sum on this path by the same unit phase, so the resulting frequencies lie in \([0,1]\).

For fixed \(y\), put \(p_j(t)=f(y+jv+w(t))\) with that phase removed, \(0\le t\le1\), for each \(0\le j\le T\).
For almost all \(y\) these functions are nonzero at \(t=0\).
For \(j<T\) write \(p=p_j,\ q=p_{j+1}\) and put \(Z_j=\|p\|_{[0,1]}/\|q\|_{[0,1]}\).
We estimate the measure of
\[
                       E_j=\{t: |p(t)|<\varepsilon |q(t)|\}.
\]
It suffices first to treat \(0<\varepsilon<1/8\), since (6) suffices above this range.

Suppose \(Z_j>1/8\).
Select the maximal dyadic subintervals \(I\) of \([0,1]\) on which \(\|p\|_I\le\|q\|_I/8\).
They cover \(E_j\) up to endpoints by continuity and are disjoint up to endpoints for each \(j\).
The parent fails the test, so (3) applied to \(p\) on the parent gives
\[
                       c_s\|q\|_I\le\|p\|_I\le\|q\|_I/8 .
\]
Thus \(|I\cap E_j|\le C_s\varepsilon^{1/(s-1)}|I|\) by (3).
At the same time \(|q|\ge\|q\|_I/2\) on a portion of length at least \(c_s|I|\), by the derivative bound.
There \(|p|<|q|/2\).
Consequently the sum of the lengths of all these intervals over all such \(j\) is at most \(C_s\), by integrating (6) at \(y+w(t)\).
This bounds the corresponding sum of \(|E_j|\) by \(C_s\varepsilon^{1/(s-1)}\).

### When a full interval passes the test

By the same argument using the derivative bound on \(q\) and (6), there are at most \(C_s\) indices with \(Z_j\le1/8\) for each \(y\).
For these indices (3) gives
\[
                  |E_j|\le C_s\min\{1,(\varepsilon/Z_j)^{1/(s-1)}\}.
                                                                        \tag{7}
\]
To exploit this, separate the ordered path frequencies into two nonempty lists at a gap of at least \(1/(s-1)\), possible because their range has length one.
Write \(f_1,f_2\) for the corresponding sums on \(G\).
By (4) both parts of \(p\) have suprema at most \(C_s\|p\|_{[0,1]}\).
At least one part of \(q\) has supremum at least \(\|q\|_{[0,1]}/2\).
By (3) a fixed finite grid of mesh sufficiently small depending only on \(s\) samples at least half the supremum of each part.
Thus \(Z_j\le z\) implies, for some \(i\in\{1,2\}\) and grid point \(t'\),
\[
        |f_i(y+jv+w(t'))|
                \le C_s z\,|f_i(y+(j+1)v+w(t'))|,
\]
where the value on the right before multiplication by \(C_s z\) is nonzero.
Each part has strictly fewer terms and its translation length is at most \(\delta\).
By Haar invariance and induction with threshold \(2C_s z\), for \(s>2\) we obtain
\[
           \Pr_y(Z_j\le z)\le C_s\delta\, z^{1/(s-2)}
                                    \qquad (0<z\le z_s)                \tag{8}
\]
for a sufficiently small fixed \(z_s<1/8\).
For \(s=2\) no such small \(Z_j\) occur since both parts have constant nonzero modulus.

The indices with \(z_s<Z_j\le1/8\) contribute \(O_s(\varepsilon^{1/(s-1)})\) in sum by their bounded count and (7).
For smaller ratios, sum (7) in expectation over \(j<T\) on the ranges \(z/2<Z_j\le z\), \(z=z_s 2^{-l}\), \(l\ge0\).
For \(s>2\) their total is bounded by
\[
           C_s T\delta\,\varepsilon^{1/(s-1)}
                         \sum_z z^{1/(s-2)-1/(s-1)}
                 \le C'_s\varepsilon^{1/(s-1)}
\]
by (8).
This proves \(\mathbb E_y\sum_{j<T}|E_j|\le C_s\varepsilon^{1/(s-1)}\).
Haar invariance for each \(j,t\) makes the left side \(T\) times the probability in (1), proving the estimate.

### Large second differences and sharpness

For sufficiently large \(t\), \(B>t\) forces \(|f(y+v)|\) or \(|f(y-v)|\) to exceed \(c t^{1/4}|f(y)|\) for an absolute \(c>0\), by the definitions.
Applying (1) with \(v,-v\) gives the second line of (2), using the first line at one for bounded intermediate \(t\).

On the circle take \(f(y)=(1-e^{2\pi i y})^{s-1}\), \(v>0\) smaller than \(1/(10s)\).
Here \(\delta=(s-1)v\).
On \(0<y<c v\varepsilon^{1/(s-1)}\) with \(c>0\) sufficiently small the ratio of the two linear factors in modulus is strictly less than \(\varepsilon^{1/(s-1)}\), by the elementary sine bounds near zero.
This gives the matching lower bound in (1).

## Current assessment

[Selected decision](#decision-reviewed-relative-translations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:45 |
| status | open |
| reason | The induction, sublevel savings on small intervals, discrete counting and sharpness await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A sharp small-value estimate relative to a short translation and a tail estimate for first and second differences. |
| argument | [Argument](#argument) | Count coarse jumps at integer steps, cover finer jumps by intervals on a continuous path and separate the frequencies into two shorter lists when the whole path has a large ratio. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) for nullity of the zero set and the case of translation length bounded below. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Bounded number of monotonicity intervals on the lifted path in the proof of (4). |

### Decision reviewed-relative-translations

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:49 |
| status | proved |
| reason | I accept the proof. Counting only integer steps preserves translation invariance, and the second direction permits induction on the shorter lists even when a whole interval passes the ratio test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A sharp small-value estimate relative to a short translation and a tail estimate for first and second differences. |
| argument | [Argument](#argument) | Count coarse jumps at integer steps, cover finer jumps by intervals on a continuous path and separate the frequencies into two shorter lists when the whole path has a large ratio. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) for nullity of the zero set and the case of translation length bounded below. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Bounded number of monotonicity intervals on the lifted path in the proof of (4). |
| review | [R1764](../audits/reviews/Yin_R_A1764_v1.md#finding) | Independent inspection of both estimates, the discrete and continuous arguments, the example and the interval attribution. |
