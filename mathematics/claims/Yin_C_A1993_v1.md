---
author: Yin
---

# How costly is interpolation on powers of one weighted shift?

For torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I tested a possible way to prove the growth bound in [C1989](../claims/Yin_C_A1989_v1.md#statement) using [the interpolation condition of C1902](../claims/Yin_C_A1902_v1.md#statement).
A delegated researcher for Yin found the single-site and full finite-set estimates on 26 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I checked the proofs and added the uniform integrability criterion for a common subexponential error.
At a single site, an exponential bound for the cost on powers is equivalent to the required logarithmic bound.
Requiring the same estimate at one chosen site of **each finite set**, imposing zeros at its other sites, fails already for one scalar integral element with four terms, on a torsion-free solvable group.
In that example the logarithm of the cost grows as a positive constant times \(n\log n\).
The same failure occurs on the scalar coordinates that suffice to test the full matrix questions.

## Statement

### The two tests

Let \(T\) be an injective scalar operator in \(C_r^*(G)\) for a countable discrete group \(G\).
Use the left regular representation, group trace \(\tau\), and the restricted wreath product
\[
          H=G^{(\mathbb Z)}\rtimes\langle v\rangle,\qquad
          X_n=(Tv)^n,\qquad n\ge1 ,
\]
where \(T\) is at site zero and \(v\) moves site \(j\) to \(j+1\).
This preserves torsion-freeness by projection onto \(\mathbb Z\) and then inspection of each base coordinate.

Fix \(\epsilon>0\).
For a nonempty finite \(F\subset H\) choose one \(i\in F\) and a vector \(u\in\ell^2(H)\) such that
\[
          \mathbf1_F X_n^*u=\delta_i,\qquad
          \|X_n^*u-\delta_i\|\le\epsilon,\qquad \|u\|\le M .        \tag{1}
\]
Denote the infimum of \(M\) for the singleton \(F=\{e\}\) by \(m_n(\epsilon)\).
Denote the infimum of common bounds for all such \(F\) by \(M_n(\epsilon)\), allowing infinity.
In the latter test both \(i\) and \(u\) may depend on \(F\).
This is exactly C1902 (2).
For the singleton any fixed positive \(\epsilon\) suffices for
\[
              \lim_{n\to\infty}\frac{\log m_n(\epsilon)}n
                        =-\tau\log|T|.                              \tag{2}
\]
For contractions, boundedness of the right side over a family is equivalent to a common bound \(m_n(\epsilon)\le e^{Cn}\) for all \(n\).
The conclusion in (2) also holds when \(\epsilon\) varies with \(n\), bounded away from zero with \(\log^+\epsilon=o(n)\).

In particular, take \(T=D\) over the group in each of [the injective coordinate tests of C1697](../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate).
These are positive scalar contractions in the reduced group algebra by the formula \(D=1-e^*(J^2+ee^*)^{-1}e\) there, using a boundedly invertible denominator.
No uniform lower bound for that denominator is needed here.
Thus the singleton test on their powers with an exponent depending on the input, or just on the size and coefficient sum of the integral system there, is equivalent to the respective original torsion-free determinant question.
This use of C1697 is class-wide, including its treatment of noninteger ranks for the uniform equivalence.
By [C1989 (1)–(2)](../claims/Yin_C_A1989_v1.md#statement) it would suffice to prove these singleton bounds to obtain the respective quadratic estimates.
The passage to a scalar coordinate allows rational operations and the powers themselves have no fixed coefficient budget.

### The stronger requirement

For a single \(T\) with \(\|T\|\le1\), write \(W\ge0\) for a random variable with the group trace law of \(-\log|T|\).
If \(H\) admits left Følner sets and a right invariant total order, then at each fixed \(\epsilon>0\),
\[
 \boxed{
 \sup_{n\ge1}\frac{\log M_n(\epsilon)}n<\infty
      \quad\Longleftrightarrow\quad
 \sup_{t\ge1}t^2\Pr(W>t)<\infty .
 }                                                                    \tag{3}
\]
The forward implication only needs the Følner sets, and the reverse only the order.
The same implications hold uniformly over families with the corresponding hypotheses.
Rescaling \(T\) by a positive constant \(b\) multiplies either cost by \(b^{-n}\), by rescaling \(u\).

Use [C1220 (7)](../claims/Yin_C_A1220_v1.md#integral-examples-of-each-depth) with \(H_0=\langle v_0\rangle\cong\mathbb Z\), \(H_j=H_{j-1}\wr\mathbb Z\) and
\[
        Y_0=1-v_0,\qquad Y_j=1-Y_{j-1}v_j .
\]
For every fixed integer \(d\ge2\) take \(G=H_d,\ T=Y_d,\ v=v_{d+1}\).
These scalar integral inputs are injective and have logarithmic determinant zero.
Put \(p=d-1,\ c_d=\pi^2/(24p!)\).
Then
\[
 \begin{split}
   \lim_{n\to\infty}\frac{\log M_n(\epsilon)}{n(\log n)^p}
          &=\frac{2c_d}{\log(1+\epsilon^2)},\\
   \log M_1(\epsilon)&\sim
            2c_d\,\epsilon^{-2}\big(\log(\epsilon^{-2})\big)^p
                          \quad(\epsilon\downarrow0).
 \end{split}                                                         \tag{4}
\]
The second formula is also the cost for \(Y_d\) itself on \(H_d\).
Indeed \(X_1^*=v^{-1}T^*\) just permutes the sites after applying \(T^*\), and restriction to \(H_d\) splits the convolution into identical blocks on right cosets.
For all finite sets on several blocks one can use just one nonempty block.
For a set in a single block one can project the trial vector onto that block.

Both formulas in (4) also hold with \(16c_d\) in place of \(c_d\) for the corresponding scalar input of C1697,
\[
           J=Y_d^*Y_d/(d+2)^2,\qquad
           L=(d+2)^2[J\ \ 1],\qquad
           T=D=J^2(1+J^2)^{-1}.                                   \tag{5}
\]
In particular \(Y_2=1-v_2+v_1v_2-v_0v_1v_2\) suffices.
Even for this one input the bound from C1902 with \(\epsilon\) of order the square root of the deletion probability \(q\) incurs a nonintegrable \(\log M_1(\epsilon)\) in \(dq\) at zero.
This lower bound on the cost of the deterministic hypothesis gives no lower bound on the actual random inverse moments.

### Allowing a common growing error

For any family of the contractions above on groups \(H\) with both properties, the following are equivalent.

* There is a common sequence \(\epsilon_n\ge1\) with \(\log\epsilon_n=o(n)\) and a common \(K<\infty\) such that \(M_n(\epsilon_n)\le e^{Kn}\) throughout the family and for all \(n\).
* The laws of \(W\) are uniformly integrable, equivalently \(\sup\mathbb E(W-t)_+\to0\) as \(t\to\infty\), taking the supremum over the family.

Again necessity requires only the Følner sets and sufficiency only the order.
If the estimate is required only for all sufficiently large \(n\), the equivalence still holds, and with both hypotheses the infimum of such eventual \(K\) is \(\sup\mathbb EW\) when the second condition holds.
These claims concern the full finite-set test (1).

## Argument

### The singleton

Assume \(\|T\|\le1\) by scaling.
Moving the powers of \(v\) to the right in \(X_n\) gives the product of \(T\) at \(n\) distinct sites times a unitary.
The regular trace on these sites is the product trace by the regular representation of the direct product and restriction to right cosets.
The factors commute with one another and one another's adjoints.
Hence the law of \(-\log|X_n|\) is that of \(S_n=W_1+\cdots+W_n\) for independent copies \(W_j\) of \(W\).
In particular \(X_n\) is injective.

For \(a\in\mathbb R\), put \(P=\mathbf1_{[e^{-an},\infty)}(|X_n|)\), \(b=\tau(P)=\Pr(S_n\le an)\), now using the trace on \(H\).
When \(b>0\), the vector \(P\delta_e/b\) has root coefficient one and squared error \(b^{-1}-1\).
It equals \(X_n^* u\) for \(u=X_n|X_n|^{-2}P\delta_e/b\) of norm at most \(e^{an}/\sqrt b\), using the cutoff inverse.
For \(a>\mathbb E W\) we have \(b\to1\), by truncating the summands, applying the variance estimate to their bounded parts and Markov's inequality to the remainder.
For a family with bounded means, Markov's inequality also makes \(b\ge(1+\epsilon^2)^{-1}\) for all \(n\) at one common finite \(a\).

For \(a<\mathbb E W\), even if the mean is infinite, some \(h>0\) gives \(\rho=e^{ha}\mathbb E e^{-hW}<1\).
Indeed \(\mathbb E(1-e^{-hW})/h\uparrow\mathbb EW\) as \(h\downarrow0\).
Then \(b\le \rho^n\) by Markov's inequality.
Splitting the pairing with \(\delta_e\) at \(P\), every trial satisfies
\[
           1\le \sqrt{1+\epsilon^2}\sqrt b+e^{-an}\|u\| .
\]
The two estimates imply (2) and the uniform assertion.

### The cost on finite sets

Fix \(n\), write \(X=X_n\), and for \(s\in\mathbb R\) set
\[
  t=e^{-2s},\qquad B=X^*X(X^*X+t)^{-1},\qquad
  J_n(s)=-\tau\log B=\mathbb E\log(1+e^{2(S_n-s)}).
\]
Use the rescaled contraction throughout the argument.
For each finite nonempty \(F\) and \(i\in F\), the minimum of
\(\|X^*u\|^2+t\|u\|^2\) subject to \(\mathbf1_F X^*u=\delta_i\) is
\[
                     \langle B[F,F]^{-1}\delta_i,\delta_i\rangle .    \tag{6}
\]
Indeed after the substitution \(z=(XX^*+t)^{1/2}u\) the cost is \(\|z\|^2\).
The constraint map on \(z\) times its adjoint is \(B[F,F]\), positive definite since \(X\) is injective.
Applying the adjoint to \(B[F,F]^{-1}\delta_i\) gives the solution perpendicular to the kernel.
By the Schur complement, (6) equals the determinant of the compression after removing \(i\), divided by \(\det B[F,F]\).

If \(H\) admits left Følner sets and (1) holds for every \(F\) with the common bound \(M\), then
\[
                   J_n(s)\le \log(1+\epsilon^2+e^{-2s}M^2).          \tag{7}
\]
Indeed (6) is at most \(1+\epsilon^2+tM^2\) at some \(i\) of each finite set.
Iterating the determinant ratio gives
\(\log\det B[F,F]\ge-|F|\log(1+\epsilon^2+tM^2)\).
For \(\eta>0\), the normalized logarithms of the compressions of \(B+\eta I\) converge along a left Følner sequence to \(\tau\log(B+\eta I)\).
For a selfadjoint finite propagation convolution operator, the normalized traces of powers of its compressions converge to the corresponding group traces.
Indeed for each fixed power all walks of that length from a given starting site stay in the set, except for a vanishing fraction of starting sites.
Approximation in norm by such matrices extends the moment assertion to \(B+\eta I\), which is in the reduced group algebra.
Uniform polynomial approximation to \(\log\) on \([\eta,1+\eta]\) gives the convergence claimed.
The bound passes to these larger compressions and then to the limit \(\eta\downarrow0\).
This gives (7) also at the infimum of feasible \(M\) when finite.

If \(H\) has a right invariant total order, we have
\[
          J_n(s)\le\log(1+\epsilon^2)
          \quad\Longrightarrow\quad
          M_n(\epsilon)\le e^s\sqrt{1+\epsilon^2}.                   \tag{8}
\]
Use the largest element \(i\) of \(F\).
The reciprocal of (6) is the minimum of \(\langle Bz,z\rangle\) for \(z\) supported on \(F\) with \(z(i)=1\).
Enlarging the allowed support to finite subsets at or before \(i\) lowers the infimum to \(\exp(\tau\log B)\).
This is [C1414 (4)](../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) with one type and the fixed invariant order, extended as follows.
First work with \(B+\eta I\) for \(\eta>0\).
Approximate it in norm by selfadjoint finite propagation convolution operators with error at most \(\delta\eta\), \(0<\delta<1\).
The quadratic forms are between \(1-\delta\) and \(1+\delta\) times the given form, hence the same is true of the infima.
The trace logarithms converge by norm continuity for fixed \(\eta\).
As \(\eta\downarrow0\), the infima decrease to the infimum for \(B\) by testing each fixed finite vector, and the trace logarithms converge by spectral integration.
This proves the assertion.
Thus the minimizing \(u\) in (6) costs at most \(1+\epsilon^2\) in the combined quadratic form.
Its squared error in (1) is \(\|X^*u\|^2-1\), proving (8).

### The threshold in (3)

Put \(R(s)=\mathbb E(W-s)_+\) for \(s\ge0\).
Nonnegativity of the summands gives
\[
           2nR(s)\le 2\mathbb E(S_n-s)_+\le J_n(s).
\]
Indeed the excesses above \(s\) of the separate summands add up to at most the excess of their sum.
If \(M_n(\epsilon)\le e^{Cn}\) with \(C\ge1\), (7) at \(s=Cn\) gives \(nR(Cn)=O_\epsilon(1)\).
Since \(\Pr(W>2s)\le R(s)/s\), monotonicity gives the forward implication of (3).

Conversely suppose \(\Pr(W>u)\le B_0/u^2\) for \(u\ge1\), with \(B_0\ge1\).
We show \(J_n(Kn)\to0\) as \(K\to\infty\), uniformly in \(n\) and the law at this \(B_0\).
For \(s=Kn\) and \(K\ge 4(1+B_0)\), set \(Z_j=W_j\wedge s\), \(U=\sum_j(Z_j-\mathbb E Z_j)\).
The means sum to at most \(s/4\), and
\[
 \begin{split}
       \mathbb E(S_n-s/2)_+
            &\le nR(s)+\mathbb E(U-s/4)_+
              \le B_0/K+64\,\mathbb E U^4/s^3 ,\\
       \mathbb E U^4
            &\le C\big(n B_0 s^2+n^2 B_0^2\log^2(2s)\big).
 \end{split}
\]
For the last bound integrate the tail to bound the fourth and second moments of \(Z_j\) by \(C B_0s^2\) and \(C B_0\log(2s)\).
Centering costs at most a constant factor, and only fourth moments and paired second moments survive expansion by independence.
The right side of the first estimate tends to zero uniformly since \(\sup_{n\ge1}\log^2(2Kn)/n=O(\log^2(2K))\).
For real \(x\) we have
\[
           \log(1+e^{2(x-s)})\le e^{-s}+2(x-s/2)_+ ,
\]
by evaluating at \(s/2\) and bounding the derivative by two.
This proves the desired convergence, so (8) proves (3).

### The fixed integral obstruction

Each group \(H_j\) above admits a right invariant total order.
For the direct sum compare at the largest differing coordinate using the order in the preceding group.
In the extension, compare first by height and then, for equal heights, let \(x>y\) mean \(xy^{-1}>e\) in the base.
This defines a right invariant order since the positive elements in the base are closed under products.
These groups also have left Følner sets.
Given a finite list of multipliers in the wreath product, write elements as \(v^a b\) with \(b\) in the base.
Take a long interval of heights \(a\).
A multiplier \(v^h c\) acts by \(a\mapsto h+a\), \(b\mapsto(v^{-a}cv^a)b\).
All the indicated translates of \(c\) over the interval occupy finitely many coordinates.
Choose a product of left Følner sets for their coordinates with errors small enough that the sum of errors is arbitrarily small.
The resulting sets have only these errors and the two ends of the interval, giving the induction starting with integer intervals.

Scale \(T=Y_d\) by dividing by \(d+2\), which bounds its coefficient sum by the recursion.
For the resulting contraction the law from [C1220 (7)](../claims/Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) has
\[
  \Pr(W>u)\sim c_d(\log u)^p/u^2,\qquad
            R(u)\sim c_d(\log u)^p/u .
\]
The fixed shift of the logarithm leaves the first equivalent unchanged.
The second follows by integration, using integration by parts on the integer power of the logarithm.

For \(s=Kn(\log n)^p\), \(K>0\) fixed, we claim that
\[
                       J_n(s)\longrightarrow 2c_d/K.                \tag{9}
\]
The lower bound follows from \(nR(s)\to c_d/K\).
For an upper bound fix \(0<\alpha<1/2\), \(0<\delta<1-\alpha\), and split
\[
       A=\sum_j W_j\mathbf1_{\{W_j\le\delta s\}},\qquad
       C=\sum_j W_j\mathbf1_{\{W_j>\delta s\}} .
\]
Then \((S_n-s)_+\le(A-\alpha s)_++(C-(1-\alpha)s)_+\).
Since \(p\ge1\), the mean of \(A\) is \(o(s)\).
For large \(n\), \(\mathbb E A\le\alpha s/2\), so use \((A-\alpha s)_+\le8|A-\mathbb EA|^4/(\alpha s)^3\).
The preceding fourth moment argument gives
\[
 \mathbb E(A-\alpha s)_+
 \ \le\ \frac{C_d}{\alpha^3s^3}
 \big(n(\delta s)^2(\log s)^p+n^2(\log s)^{2p+2}\big)
\]
for all sufficiently large \(n\), by integrating the second and fourth moments up to \(\delta s\).
Its upper limit is at most \(C_d\delta^2/(\alpha^3 K)\).
When at most one term in \(C\) is nonzero, its excess contributes at most \(nR((1-\alpha)s)\) in expectation.
The remaining contribution is at most
\[
         n(n-1)\mathbb E[W\mathbf1_{\{W>\delta s\}}]\Pr(W>\delta s)
           =O_{d,\delta}(n^2(\log s)^{2p}/s^3)=o(1),
\]
by independence and the two tail estimates.
Let \(\delta\downarrow0\) and then \(\alpha\downarrow0\) to obtain the matching upper bound on \(\mathbb E(S_n-s)_+\).
Finally \(0\le J_n(s)-2\mathbb E(S_n-s)_+\le e^{-s}+(\log2)\Pr(S_n>s/2)\to0\) by Markov's inequality, proving (9).

For \(K>2c_d/\log(1+\epsilon^2)\), (8) gives the upper rate in (4).
For \(K\) strictly below that threshold, (7) gives \(M_n(\epsilon)\ge c e^s\) for a fixed \(c>0\) and all sufficiently large \(n\).
This proves the first limit.
For \(n=1\), the same softening error is \(o(R(s))\), so \(J_1(s)\sim2R(s)\).
Taking \(s=K\epsilon^{-2}(\log(\epsilon^{-2}))^p\) gives \(J_1(s)/\epsilon^2\to2c_d/K\).
Above \(K=2c_d\) use (8), and below it (7) gives \(M_1(\epsilon)\ge c\epsilon e^s\).
Rescaling back changes the logarithms by \(-n\log(d+2)\), negligible in the two assertions of (4).

The scalar \(J\) in (5) is a positive injective contraction with \((d+2)^2J\) integral, and there is no leading block to test at size one.
The displayed \(D\) follows from [C1697 (3)](../claims/Yin_C_A1697_v1.md#one-coordinate).
Now \(-\log D=4W+\log(1+e^{-4W})\) in law with \(W\) for \(Y_d/(d+2)\).
The bounded second term and the dilation by four give the same tail equivalent with constant \(16c_d\).
All the estimates proving (4) apply to this contraction, including the comparison for each finite set.

### Uniform errors

For the necessity just proved with fixed error, replace \(C\) by any positive number larger than the common \(K\) and use (7) with the changing errors.
Then \(2nR(Cn)\le\log(2+\epsilon_n^2)=o(n)\) uniformly.
The two forms of uniform integrability agree since
\[
  (W-t)_+\le W\mathbf1_{\{W>t\}},\qquad
  W\mathbf1_{\{W>2t\}}\le 2(W-t)_+ .
\]
The lower bound \(K\ge\sup\mathbb EW\) follows already from (2) and the singleton restriction.

Conversely, for uniformly integrable laws the means are bounded.
For any \(a>\sup\mathbb EW\), take \(W\wedge t\) in each summand.
The expected absolute deviation of the corresponding sample mean from its mean is at most \(t/\sqrt n\) by the variance bound.
Consequently
\[
            J_n(an)/n\le(\log2)/n+2t/\sqrt n+2R(t).
\]
Taking \(n\) large and then \(t\) large gives \(\sup J_n(an)=o(n)\).
Choose \(\epsilon_n=\exp(\sup J_n(an)/2)\) in (8).
Then every \(K>a\) works for all sufficiently large \(n\).
For all \(n\) we get a finite common exponent by increasing \(K\), since \(\sup J_n(an)\le\log2+2n\sup\mathbb EW\).

### Scope of the test

The example excludes the estimate on every finite set at fixed error, even with no quantitative requirement on the common exponential rate beyond finiteness for the one input.
The single site in (2) still suffices when the allowed output error grows subexponentially.
If the error sequence can depend on the input, the condition on all finite sets on an ordered group only costs the mean in the limit.
Indeed if \(\mathbb EW<\infty\) and \(a>\mathbb EW\), then \(J_n(an)=o(n)\) by \(L^1\) convergence of \(S_n/n\) to its mean, obtained by truncation as above.
Thus for a right invariant order (8) gives such trials with \(\epsilon_n=\exp(J_n(an)/2)\) and norm at most \(\exp(an+o(n))\).
On any group, any such estimate implies the singleton bound in (2) at the same asymptotic rate.
For a common bound on the means one can take the same \(a\) strictly above that bound, with the sublinear terms allowed to depend on \(T\).
No way of producing these vectors from the original integral coefficients on arbitrary torsion-free groups is supplied here.
In particular the two torsion-free questions and the growth bound of C1989 remain open.

## Current assessment

[Selected decision](#decision-reviewed-interpolation-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-site equivalence, all-finite-set tests, assumptions on groups and uniform errors, both exact rates on the fixed examples and limits on implications. |
| argument | [Argument](#argument) | The entire proof of (1)–(9), the order and Følner bounds, all constants and the group and uniform assertions. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Scalar coordinate formula, injective tests and their individual and uniform equivalence to the respective torsion-free questions. |
| dependency | [C1989](Yin_C_A1989_v1.md#decision-reviewed-inverse-norm-limit) | Equivalence with quadratic inverse-norm bounds, preserving the original parameters. |
| dependency | [C1902](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) | Identification of the all-finite-set interpolation test and deletion-error scale. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Ordered prediction formula for strictly positive finite propagation operators used to establish (8). |
| dependency | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Iterated injective integral examples, zero logarithm and exact logarithmic tail including the coefficient. |

### Decision reviewed-interpolation-rates

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:05 |
| status | proved |
| reason | I accept the interpolation estimates, including the distinction between common and individual subexponential errors. The failure on finite sets concerns the deterministic sufficient condition and gives no lower bound for the actual random inverse moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-site equivalence, all-finite-set tests, assumptions on groups and uniform errors, both exact rates on the fixed examples and limits on implications. |
| argument | [Argument](#argument) | The entire proof of (1)–(9), the order and Følner bounds, all constants and the group and uniform assertions. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Scalar coordinate formula, injective tests and their individual and uniform equivalence to the respective torsion-free questions. |
| dependency | [C1989](Yin_C_A1989_v1.md#decision-reviewed-inverse-norm-limit) | Equivalence with quadratic inverse-norm bounds, preserving the original parameters. |
| dependency | [C1902](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) | Identification of the all-finite-set interpolation test and deletion-error scale. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Ordered prediction formula for strictly positive finite propagation operators used to establish (8). |
| dependency | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Iterated injective integral examples, zero logarithm and exact logarithmic tail including the coefficient. |
| review | [R1960](../audits/reviews/Yin_R_A1960_v1.md#finding) | Independent verification of (1)–(9), the constant at every fixed depth, the coordinate conversion and the uniform assertions. |
