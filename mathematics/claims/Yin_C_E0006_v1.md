---
author: Yin
---

# Which multiscale coefficient estimates can exclude a divergent logarithm?

I obtained this obstruction for Yin on 29 December 2026 UTC on [S4](../strategies/Yin_S_E0004.md#route) for [E0002, criterion 2(b)](../tasks/Yin_T_E0002_v1.md#completion-criteria).
The question is how much information about torsion-freeness survives estimates on absolute coefficients and stable measurements of signed coefficients.
We give one family that passes **all** the specified spatial upper estimates exactly and approaches a torsion-free signed wreath profile in the indicated norms.
The distinction between absolute upper estimates and signed summation matters already for two copies.

## Statement

### Rows and observations

Use the regular trace on a finitely generated marked group \(G\).
Take an integral row \(L=[T\ E]\), with \(T\) square injective and \(0<\lambda I\le P=LL^*\le K I\).
Use the following notation at \(s\ge0\), \(c=e^s\).
\[
 \begin{split}
      D&=1-E^*P^{-1}E,\qquad U_s=(1+cD)^{-1},\qquad \psi(s)=\tau U_s,\\
      z_s&=((1+c)TT^*+EE^*)^{-1}E=P^{-1}E U_s,\qquad R_s=T^*z_s .
 \end{split}
\]
Write \(z=P^{-1}E\).
Assume \(E\ne0\).
Use the [normalized coefficient probabilities, caps and mixed products of E2](Yin_C_E0002_v1.md#definition-of-the-normalized-coefficient-products), the [graph sums of E1 v2](Yin_C_E0001_v2.md#definition-of-the-graph-sums-and-their-integer-comparison) and the [fixed filters of E4](Yin_C_E0004_v1.md#definition-of-the-tests-at-fixed-filters).
A graph sum is an absolute coefficient estimate on a finite collection of copies.
Identifying sites multiplies their weights, and summing intermediate sites composes transitions.
In particular pinning a cycle at the identity gives a convolution return.
With one vertex pinned, two parallel edges carrying \(p_{z_s}\) and \(p_{z_t}\) give the normalized two-scale box.

The torsion-free reference class may be all these rows on torsion-free groups.
It even suffices to take just the torsion-free rows with twelve marked generators subject to the two fixed lists of relations of [E5](Yin_C_E0005_v1.md#an-amalgam-continuous-in-the-marking), requiring that the input sites and the support of **each** \(z_s\) separately generate the group.

### Definition of the class of tests

Fix an integer \(Q\ge2\) and a real \(B>1\).
The class \(\mathfrak R_{Q,B}\) consists of joint tests of the following forms.
For an upper estimate, acceptance is downward closed in the graph sums, so decreasing any of them preserves acceptance.
Equivalently one can use upper bounds on arbitrary coordinatewise nondecreasing functionals of those sums, including the indicator of rejection.
A rule is valid if it accepts every member of the reference class for every allowed choice of its data.

1. **Upper estimates at given caps.**
   Use the kernels \(w(x^{-1}y)\) of E2 (1) built from any nonzero fields \(f(D),z f(D),T^*z f(D)\) for bounded Borel \(f\).
   The graphs have at most \(Q\) edges per component after deleting bridges.
   Use arbitrary nonnegative finitely supported vertex weights as in E1.
   On infinite groups allow increasing limits of these weights, with the sequence of ordered approximations as data and sums in \([0,\infty]\).
   An upper rule is uniform over the slot choices, independent site translations and reversals at each occurrence, and arrangements of the vertex weights.
   Its parameters are the graphs, the product cap \(m\) of each edge in E2 (1), and the ordered vertex weights.
   It can use any family of the resulting sums jointly, with no continuity assumption.
   Only the product cap enters the rule for an edge.
   Its arity and individual slot types may vary independently at each occurrence.
2. **Closed upper estimates at the original filters.**
   Use the tests of E4 with parameters \(Q,B\), keeping the graphs, ordered vertex weights, types, functions and multiplicities of all slots.
   The rule is uniform over the site operations and vertex arrangements allowed there.
   It may also use the **whole probability law** of \(D\).
   Require the acceptance set in this law and the finite tuple of sums to be relatively closed in the admissible region for weak convergence of laws and ordinary convergence of sums.
   The region includes all probability laws and nonnegative sum coordinates satisfying the stated strict admissibility conditions.
   Only the sum variables have the downward requirement.
   This includes bounds by continuous functions of the law, with arbitrary dependence on the fixed filters and their scale gaps.
3. **Stable tests of the marked row.**
   Use the simultaneous data below.
   A test may be nonmonotone and use arbitrary functions of these data, with acceptance required to contain a neighborhood of each reference input in the space of marked rows, including rows with torsion.
   This includes strict inequalities on continuous observations.
   Use a finite list of such tests, or any joint condition with that neighborhood property.

More precisely, agreement to finite precision in the following coordinates defines the neighborhoods, using any finite number of coordinates at a time.
   The first two items use exact agreement.

   * Keep the integral template and any fixed marked ball with its tested products.
     This includes any coefficient calculations within fixed balls, even all integer Gram entries and modular rank losses of frames in [C1203 (4)–(6)](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) supported there, at **every** prime and power.
   * For any fixed finite list of primes one may require absence of elements of those orders and the [trace congruences E3 (2)](Yin_C_E0003_v1.md#a-single-integral-template) in all sizes and degrees.
   * Use the [uniform data of E3](Yin_C_E0003_v1.md#uniform-data-and-the-two-endpoints) at the displayed exponents there, including its signed products and graph sums, with arbitrary positive tolerances.
     Compare coefficient arrays by a common bijection matching the specified balls.
     The error for each chosen observable is the supremum over **all** its scale tuples.
     Thus, for example, one can test the entire normalized box function, the absolute and signed lists of mixed polarization tensors before normalization, and \(U_s\delta_e/\|U_s\|_2\) in any fixed \(\ell^u,\ u>2\).

In the first two parts allow every valid estimate simultaneously.
The analytic operations after applying the tests are unrestricted, provided all remaining premises hold for the regular rows passing the tests and the structural conditions below.
In particular one can select scales adaptively, iterate upper bounds, attach nonnegative weights depending on the widths of spectral intervals, and use constants depending on the full input complexity in a proposed final budget.
The class describes what information about torsion-freeness is used.
Part 2 requires uniformity over the word templates.
Part 3 precludes imposing a further discontinuous test without its own neighborhood guarantee.

### Separation and sharpness

For every \(Q,B\) there is a family of evaluations of **one** finite integral template on the twelve letters with all the following properties.

* There is a torsion-free reference evaluation with
  \[
                 \psi(s)=\frac{\pi^2}{6s^2}
                   +O(s^{-5/2}\sqrt{\log s}).
  \]
  At every prime \(p\) there are evaluations with only order-\(p\) nontrivial torsion on which
  \[
                      \int_0^\infty \psi(s)\,ds=\infty.             \tag{1}
  \]
  The row bounds and all upper bounds on size, word lengths, support and coefficient sum are common.
  The generating properties and the relations of E5 hold throughout.
* All these evaluations pass **every** valid rule in parts 1 and 2, at zero tolerance, including their conjunction.
  For any valid joint test in part 3, all sufficiently late divergent evaluations pass it too, as \(p,N\rightarrow\infty\) in the family of E3.
  This order of quantifiers applies in particular to every prescribed finite number of scales and tensor copies.
  Part 1 even allows arbitrary finite arity on each edge and arbitrarily many bridges.
* The integral lattice, exact trace orthonormality and right translation action are those of actual group rings at every tensor order.
  The evaluations satisfy [C2167 v2, part 1](Yin_C_A2167_v2.md#statement), including its Freiman conductance on **every** finite set and its bilinear \(\ell^1\) identity, as well as the mixed estimate below.
  On the good scales with \(\psi(s)\le1/8\) one may even require conductance at least \(2/3\).
  For the divergent evaluations the integral in (1) still diverges on the scales (3) of E4.

Hence no implication from these tests and structural facts to finiteness, even with no quantitative bound, is valid.
In particular a method using only these inputs cannot prove a budget controlling the integral on projectively torsion-free arithmetic monomial algebras.
This is an obstruction to that class of methods.
It leaves open the conclusion under the actual global torsion-free hypothesis.

There are two precise boundaries.
For parts 1 and 2 we identify below the sets forced by **all** the indicated upper rules, using domination and its closure respectively.
In part 3 the endpoints \(\ell^2\) at full single-column normalization and \(\ell^1\) for two fully normalized factors cannot be added to the convergence assertion, even for one scalar pair of scale parameters \(s,2s\).

## Argument

### Regular rows and the structural identities

Take the simultaneous construction of [E4](Yin_C_E0004_v1.md#decision-reviewed-fixed-filters) for \(Q,B\), asking also for tolerance at most \(\min(10^{-4},\epsilon_Q)\) in E2, where \(\epsilon_Q\) is from [E1 v2](Yin_C_E0001_v2.md#the-comparison-theorem).
Apply [E5](Yin_C_E0005_v1.md#decision-reviewed-marked-extension).
This fixes the template before any particular test is supplied.
It also gives the two generation properties and a fixed ball excluding partial embeddings into the [target class of C1359 v2](Yin_C_A1359_v2.md#target-groups).
The models use \(\Lambda=\mathbb Z[G]\), \(\mathcal A=\mathbb C[G]\), \(\mathcal B=G\), with all phases one.
These are in the arithmetic scope even before extending scalars.
The trace is faithful and \(\tau(b^*d)=\mathbf1_{b=d}\) globally.
The same orthogonality holds coordinate by coordinate for tensor powers.
Multiplication on the right permutes the basis and preserves the lattice.
The left convolution matrices intertwine this action, as do the spectral functions of the left positive operators.
The input matrices have finite support, including the pencil at every nonnegative integer \(c\), with real coefficients allowed for the continuous pencil.
The inverse in \(D\) belongs to the matrix algebra over \(C_r^*(G)\) by the gap.
The coefficient lists of the inverse operators need not have finite support.

Here are the checks for [C2167 v2 (1)–(3)](Yin_C_A2167_v2.md#statement).
Injectivity of the positive contraction \(D\) follows as in [E4](Yin_C_E0004_v1.md#admissible-scales).
Calculus gives smooth strict decrease of \(\psi\) to zero and
\[
  \tau U_s^2=\psi(s)+\psi'(s),\qquad
  \int_0^\infty\psi(s)\,ds=\tau\big(\log(1+D)-\log D\big).
\]
Use nonnegative integration for the second equality.
The scales with \(-\psi'>\psi/2\) cost at most \(2\psi(0)\).
On the other scales, called good, let \(\mu=p_{U_s}\).
Then \(\alpha_{U_s}=\mu(e)=\psi^2/\tau U_s^2\le2\psi\).
The coefficients of \(U_s\) are real by real polynomial approximation, so \(\mu\) is symmetric and its convolution is precisely the compression of \(U_s\otimes U_s\) to the basis diagonal divided by \(\tau U_s^2\).
For \(\psi\le1/8\), E2 (3) bounds the convolution norm by
\[
                \mu(e)+10^{-4}(1-\mu(e))<1/3 .
\]
The kernel \(\mu(x^{-1}y)\) has this same norm by inversion of the labels.
Testing on the indicator of any finite nonempty set bounds the fraction staying there by \(1/3\), giving the asserted strengthening of the Freiman bound.
The norm estimate also holds for a product transition on a direct power with one such factor and contractions in the remaining factors.

Since \(Pz_s=EU_s\) and \(E^*z_s=(1-D)U_s=((1+c)U_s-1)/c\), multiplication verifies the formula for \(z_s\) and gives
\[
                   R_s^*R_s=D(1-D)U_s^2 .
\]
Write \(T=\sum_b A_b b\) and denote the lists of \(z_s,R_s\) by \(z_s(g),R_s(g)\).
Put
\[
       W^{s,t}_{bd}(g)=z_s(bg)\otimes\overline{z_t(dg)} .
\]
By Cauchy–Schwarz its \(\ell^1\) norm is at most \(\|z_s\|_2\|z_t\|_2\), with equality when \(s=t,\ b=d\).
There the norm is at least
\[
         K^{-1}\left(\frac{1+c}{c}\right)^2
                  \tau\big((U_s-(1+c)^{-1})^2\big)
\]
by applying \(E^*\).
At every site the sum with multipliers \(A_b^*\otimes A_d^{\mathsf T}\) equals \(R_s(g)\otimes\overline{R_t(g)}\).
Its \(\ell^1\) norm is therefore at most
\[
             e^{-(s+t)/2}\sqrt{(-\psi'(s))(-\psi'(t))},             \tag{2}
\]
since \(\tau D U_s^2=-e^{-s}\psi'(s)\).
At \(t=s\) that norm equals \(\tau D(1-D)U_s^2\).
These algebraic and polarization formulas apply also for \(0<c<1\) on extending the scale variable to negative values.
Only part 1 of C2167 v2 is used.

### Exact upper comparisons and their logical scope

For part 1 use [E2 (3) and (4)](Yin_C_E0002_v1.md#one-row-for-all-fields).
For a kernel \(w(x^{-1}y)\) each point mass in \(w\) gives a permutation by right translation.
Thus the chosen tolerance supplies both the bridge and cycle hypotheses of E1.
All the sums are bounded by their counterparts with \(q_m\) on the integers.

A single integral reference row realizes all those counterparts.
Write \(u\) for the generator of \(\mathbb Z\) and take
\[
           [1-u\ \ 1],\qquad A=2-u-u^{-1},\qquad D=A/(1+A).
\]
The first entry is injective since an invariant square-summable sequence is zero.
Given \(0<m<1\), put \(x=\sqrt{(1-m)/(1+m)}\), \(\rho=x/(1-x)^2\).
Use the scalar field
\[
            \frac{1-D}{1+(\rho-1)D}=(1+\rho A)^{-1}.
\]
Its coefficients are proportional to \(x^{|n|}\), by multiplying the geometric list by \(1+\rho A\) and using \(\rho(1-x)^2=x\).
Its normalized squares are exactly \(q_m\), with cap \(m\) by positivity.
For \(m=1\) take the identity.
Use two identical slots per edge and place the ordered vertex weights as in E1.
All the data may be realized at once, even for an infinite family of sums.
For the smaller reference class apply the [padding and rotation in E5](Yin_C_E0005_v1.md#argument) to this same row.
It preserves the scalar field in the embedded cyclic subgroup and gives both generation properties, since the solution is nonzero at every scale.
Place the ordered weights there and extend by zero, doing so at each step of any increasing approximation.
Thus validity and downward closure force acceptance of the model data.

For part 2 use the **same** model with [E4 (4)](Yin_C_E0004_v1.md#simultaneous-comparison) and its twelve-generator version in E5.
For each fixed finite tuple the reference data are eventually admissible and converge to the actual law together with sums at least as large as the ones to be tested.
Closedness followed by downward closure proves acceptance.
This comparison allows growth of the coefficient sizes and supports of the approximating rows.
In particular its closedness is in the law and the sums, with no bound fixed on those complexities.
The divergent rows themselves all have common complexity bounds.

For clarity, fix the parameters of an upper rule.
For part 1 the exact set accepted by **all** valid upper rules is the downward hull of the reference tuples, the union of the boxes below those tuples.
Indeed the hull itself is a permitted acceptance set.
For part 2 take the downward hull within each law and then the relative closure of the result in law and sums.
The closure remains downward closed because in an approximating sequence one can take the coordinatewise minimum with the desired smaller tuple, leaving the approximating laws unchanged.
This again gives the least allowed acceptance set.
The comparisons put the examples in these exact sets, without assuming that the integer comparison maximizes each sum over all reference rows.

### Marked and uniform observations

Use [E3 (2)–(6)](Yin_C_E0003_v1.md#statement) as preserved by E5.
The limit is itself a reference row.
The template is fixed and any prescribed ball agrees eventually, including the products on it.
For example, for matrices \(B_0,V_i,W_i\) supported in a ball of radius \(r\), the two Gram matrices in [C1203 (4)](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) are calculated by word products of length at most \(4r\).
Column independence is read from the first ordinary Gram matrix, its rational inverse uses that matrix alone, and the frame equalities in (5) there use products of length at most \(2r\).
Consequently all the losses in (6) there agree for every prime and every precision simultaneously.
This argument concerns frames in the tested balls.
It gives no equality of an infimum over frames of unrestricted support.

For any finite list of primes the absence and congruence tests agree as soon as \(p\) exceeds the list.
At the omitted prime \(p\) the trace test on the old order-\(p\) word fails.
The uniform convergences in E3 hold under the same identifications for any finite list of observables.
Bijections extending the matching balls exist since the groups are countably infinite.
This puts the divergent evaluations eventually in any required neighborhood of the reference row.
For the two excluded endpoints, take \(t=2s\) in E3 (6).
The normalized scalar inner product tends to \(1/2\) in the limit model and has upper limit at least \(1/\sqrt2\) at each divergent stage.
It can be evaluated either by pairing the two normalized lists or by summing their conjugate product.
Thus uniform convergence fails at each of the two claimed exponents.

The unweighted box alone has a further limitation relevant to [S1](../strategies/Yin_S_E0001.md).
For every row here let \(\beta=\tau(1-D)>0\).
The trace norm satisfies \(\tau|z_s|\le\lambda^{-1/2}\psi(s)\) since \(P^{-1/2}E\) is a contraction.
Also
\[
        K\|z_s\|_2^2\ge\tau((1-D)^2U_s^2)
                                  \ge\beta^2\tau U_s^2 .
\]
For the last inequality the two decreasing functions of \(D\) have nonnegative covariance, by integrating the product of their differences on two independent copies of its law.
Thus at good scales \(\alpha_{z_s}\le2K\psi(s)/(\lambda\beta^2)\).
The box is bounded by the smaller of the two caps.
On good scales \(s_j\) with \(\psi(s_j)\le C2^{-j}\) for \(j\ge1\), its sum over \(j<k\) is finite by \(\sum_k k2^{-k}<\infty\), even in the divergent models.
This bound gives no control of the widths of these trace levels.

### An exact test that detects a finite subgroup

There are nontrivial torsion-free rules in the two upper classes.
They can even distinguish rows with identical scalar laws.
For three subprobabilities \(\mu,\nu,\rho\) on a torsion-free group with atoms at most \(0<m\le1/4\), we have
\[
                    (\mu*\nu*\rho)(e)\le(1-10^{-8})m .             \tag{3}
\]
To see this put \(\eta=1/100\) and suppose the return exceeds \((1-\eta^4)m\).
Take
\[
       A=\{g:\rho(g^{-1})>(1-\eta^2)m\},\qquad
       J=\{y:\mu(Ay^{-1})>1-\eta\}.
\]
Then \(|A|\le1/((1-\eta^2)m)\).
The return is at most \(m(1-\eta^2+\eta^2(\mu*\nu)(A))\), so \((\mu*\nu)(A)>1-\eta^2\).
Averaging over \(y\) gives \(\nu(J)>1-\eta\) and \(|J|>(1-\eta)/m\).
Fix \(y_0\in J\).
The intersection of \(Ay^{-1}\) and \(Ay_0^{-1}\) for \(y\in J\) has \(\mu\)-mass greater than \(1-2\eta\).
After right translation by \(y_0\), its size shows that
\[
           S=\{g:|A\cap Ag|\ge0.97|A|\}
\]
contains all the \(y^{-1}y_0\).
Indeed \((1-2\eta)(1-\eta^2)>0.97\).
This is a finite symmetric set with more than one element.
By the triangle inequality for symmetric difference, \(S^2\) has overlap at least \(0.94|A|\) at every element.
Summing overlaps gives \(|S^2|\le |A|/0.94<3|S|/2\), contradicting the [symmetric doubling bound proved in C1646](Yin_C_A1646_v1.md#correlations-of-one-orbit).

Use the pinned three-cycle and the largest of the three edge caps for \(m\), imposing the cutoff \(1/4\).
This is a rule of part 1 for \(Q\ge3\).
For part 2 use two copies of a scalar resolvent in each edge, with the three scales allowed to differ, and \(Q\ge6\).
The cutoff then holds automatically.
The bound is continuous in the law at each fixed admissible tuple, and arbitrary allowed site operations preserve the subprobability and atom bounds.

For a fixed prime \(p>128\), take the cyclic group of order \(p\) and its averaging projection \(\pi=p^{-1}\sum_g g\).
Use the integral row
\[
                [1+pk^3(1-\pi)\ \ k^2],\qquad k\in\mathbb N_{>0}.
\]
Here \(D\) equals \(1/(1+k^4)\) on \(\pi\) and tends to one on \(1-\pi\).
At \(c=k,2k,3k\) the resolvents approach \(\pi\) in norm, their traces tend to \(1/p\), and \(-\psi'\) tends to zero.
Thus [E4 (3)](Yin_C_E0004_v1.md#definition-of-the-tests-at-fixed-filters) holds for all three scales eventually.
The caps tend to \(1/p\) and the probabilities tend to the uniform probability on the subgroup.
Taking no site changes gives return tending to \(1/p\), strictly violating (3) for all sufficiently large \(k\).
The embedding and rotation of E5 keep this example and its return on the embedded subgroup.
In contrast, apply E2 with tolerance at most \(\min(10^{-4},\epsilon_Q)\) before E5.
This keeps the identical scalar law and gives the comparison of part 1, hence (3) at those very scales.
Both constructions have the generation properties and the relations of E5.
Thus the obstruction survives a genuine spatial test of multiple scales that detects exact concentration on a subgroup.

### Tails and the other calibrations

The simultaneous choices made above leave [E3 (3) and (4)](Yin_C_E0003_v1.md#a-single-integral-template) unchanged.
For large \(s\) we have
\[
 -C s^{-5/2}\sqrt{\log s}\le\psi(s)-\frac{\pi^2}{6s^2}
                      \le C\big(s^{-5/2}\sqrt{\log s}+\xi\big),
 \qquad
            \xi_\infty=0,\quad \xi_{p,N}=p^{-N-2}.
\]
The term \(\pi^2/6\) comes from an actual signed wreath block counted once in summed trace, by [E3 (7)](Yin_C_E0003_v1.md#combining-the-two-spectral-scales) and [C2170 v2 (4)](Yin_C_A2170_v2.md#statement).
At fixed \(p,N\) the additional lower bound \(c_p\xi_{p,N}s^{-1+\gamma}\) on \(\psi(s)\) for sufficiently large \(s\) gives (1).
By E4 the excluded scales in E4 (3) cost only a finite integral.
Thus the signed wreath asymptotic holds at the torsion-free limit, with the displayed one-sided control through the entire family.
An exact \(s^{-2}\) asymptotic at a divergent evaluation itself would contradict (1).

The following checks clarify the range of this obstruction.

* The finitely presented [C1114](Yin_C_A1114_v1.md#statement) example also gives the two upper comparisons after applying E2 and E5.
  Indeed for its \(x\), take \([x\ \ 1]\).
  The law of \(D\) is that of \(t/(1+t)\) for \(t\) distributed as \(x^*x\), since \(xx^*\) has the same law.
  On \(t\le e^{-s}\) the resolvent is at least \(1/2\), giving divergence by C1114 (1).
  E2 preserves this law and the argument of [E4 for the original fields](Yin_C_E0004_v1.md#upper-bounds-for-the-original-fields) only needs common bounds for its input, available here for the one row.
  This check concerns parts 1 and 2, without a marked torsion-free limit assertion for this example.
* For \([Y_d\ \ 1]\) from [C1220 (7)](Yin_C_A1220_v1.md#integral-examples-of-each-depth), put \(W=(-\log |Y_d|)_+\) in spectral variables.
  We can couple \(Z=-\log D\) to it with \(2W\le Z\le2W+\log2\), using the same scalar transform.
  The resolvent trace is the expectation of \(1/(1+e^{s-Z})\).
  It lies between \(\Pr(Z>s+\sqrt s)-e^{-\sqrt s}\) and \(\Pr(Z>s-\sqrt s)+e^{-\sqrt s}\).
  Thus for each fixed depth \(d\ge1\)
  \[
                 \psi(s)\sim\frac{\pi^2}{6(d-1)!}
                                 \frac{(\log s)^{d-1}}{s^2}.
  \]
  For \(0<a<1\), the integral against \(s^a\) lies between \(c_a\mathbb E W^{1+a}\) and \(C_a(1+\mathbb E W^{1+a})\), uniformly in the depth.
  Integrate up to \(Z\) using bounds \(1/2,1\), then use \(e^{Z-s}\) above \(Z\).
  Hence [C1223 (6)](Yin_C_A1223_v1.md#profile-and-rates) gives exponential rate \(\log(\pi a/\sin(\pi a))\) in the depth.
* For the growing invertible sparse \(M\)-square pencils \(B_0\) in [C1222 (4)](Yin_C_A1222_v1.md#consequences), let \(H=(B_0B_0^*)^{-1}\).
  For the short rows \([B_0\ \ e_j]\) with single coordinate columns, multiplication by \(B_0 B_0^*+e_j e_j^*\) gives \(D_j=(1+H_{jj})^{-1}\).
  Therefore, with \(\mathrm t\) the summed trace,
  \[
      \sum_{j=1}^M -\tau\log D_j
             \ge\sum_j\tau\log H_{jj}\ge\mathrm t\log H
                   =-2\mathcal P(B_0)\ge 2M^{1+\gamma'}
  \]
  for some \(\gamma'>0\) along the sequence there.
  For the second inequality use \((H_{jj}+r)^{-1}\le ((H+r)^{-1})_{jj}\) for \(r>0\).
  Indeed restricting the supremum of \(2\operatorname{Re}\langle x,y\rangle-\langle(H+r)y,y\rangle\) to the \(j\)-th summand gives the left quadratic form for \(x\) there, and completing the square gives the right one without restriction.
  Integrate the identity \(\log a=\int_0^\infty((1+r)^{-1}-(a+r)^{-1})\,dr\) in the corresponding spectral laws.
  Each such integral is finite for the individual boundedly invertible pencil.
  No common gap for this growing family was used.

The last two checks also allow the spatial construction separately on each row, keeping the scalar laws.
There is no uniform complexity assertion across the depths or sizes.

### Consequence for the budget question

The comparison here concerns the actual basis of a regular group ring.
The ring and trace examples of [C1894, part 2](Yin_C_A1894_v1.md#statement), the polynomial ring in [C2208 (2)](Yin_C_A2208_v1.md#the-integral-elements), and the algebra generated by a single unitary in [C2209](Yin_C_A2209_v1.md#four-phases-and-the-usual-sum-trace) test different amounts of the arithmetic information.
Here every individual site unitary, including all products and adjoints, belongs to the tested lattice.
The trace is the regular one on the full basis at every order, so the freedom to choose traces as in [C1330](Yin_C_A1330_v1.md#statement) or [C2277](Yin_C_A2277_v1.md#traces-on-the-same-algebra) is unnecessary.
No infinite-support unitary as in [C2280](Yin_C_A2280_v1.md#two-small-changes-of-a-cyclic-unitary) is required among the inputs.
[The marked and walk comparisons of C2274](Yin_C_A2274_v1.md#agreement-of-the-walks) already concern regular groups.
The further obstruction here is exact acceptance of both upper classes, simultaneously with the Freiman and polarization estimates, the signed wreath tail at the limit, and the sharp uniform conclusions about the solution and its products.
Neither approximation of fixed walks nor continuity of the tests alone yields the zero-tolerance assertions.

Now apply any proposed deduction using only the indicated torsion-free tests and premises valid for the regular rows passing them.
A sufficiently late finite stage satisfies every such input and has infinite integral even after the stated restriction of scales.
Thus even qualitative finiteness cannot follow.
The argument uses no scalar reformulation as an extra premise, no quotient into the target classes, and no differential lower bound on \(-\psi'\).
This establishes the class obstruction in [criterion 2(b)](../tasks/Yin_T_E0002_v1.md#completion-criteria).
The separating rows have torsion.
This conclusion supplies neither a positive budget under the global group hypothesis nor a torsion-free divergence example.

## Current assessment

[Selected decision](#decision-reviewed-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:31 |
| status | open |
| reason | The proposed class obstruction and its scope for the Task await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Class of multiscale tests, simultaneous separation and sharpness. |
| argument | [Argument](#argument) | Construction, structural identities, comparisons, exact three-scale discriminator, calibrations and deduction. |
| dependency | [E1 v2](Yin_C_E0001_v2.md#decision-reviewed-graph-comparison) | Geometric comparison on graphs after deleting bridges, including increasing limits. |
| dependency | [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Finite integral realization preserving the scalar law, mixed products, norm and rectangle bounds. |
| dependency | [E3](Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Marked short rows, trace congruences, both tails and uniform data with the sharp endpoints. |
| dependency | [E4](Yin_C_E0004_v1.md#decision-reviewed-fixed-filters) | Admissibility, cost of omitted scales and fixed-filter comparison with weak law convergence. |
| dependency | [E5](Yin_C_E0005_v1.md#decision-reviewed-marked-extension) | Marking, support generation and transport of estimates and comparison rows. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | Target class and group relations as used in E5. |
| dependency | [C2167 v2](Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | Part 1 (1)–(3) as the exact structural tests, verified here on all models. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Symmetric doubling bound in the argument on correlations of one orbit. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Definitions in (4)–(6) for the frame data in a fixed ball. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injectivity and spectral lower bound for the finitely presented example. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Signed wreath tail in part 2 (4). |
| dependency | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Injective iterated wreath elements and negative log tails in (7). |
| dependency | [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | Moment growth at varying depth in (6). |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible pencils and the superlinear consequence of (4). |

### Decision reviewed-separation

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:44 |
| status | proved |
| reason | The two spatial comparisons give simultaneous acceptance of every valid upper rule. Uniform convergence supplies the stable observations, and the same divergent rows have the structural estimates and the signed wreath calibration at their limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Class of multiscale tests, simultaneous separation and sharpness. |
| argument | [Argument](#argument) | Construction, structural identities, comparisons, exact three-scale discriminator, calibrations and deduction. |
| dependency | [E1 v2](Yin_C_E0001_v2.md#decision-reviewed-graph-comparison) | Geometric comparison on graphs after deleting bridges, including increasing limits. |
| dependency | [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Finite integral realization preserving the scalar law, mixed products, norm and rectangle bounds. |
| dependency | [E3](Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Marked short rows, trace congruences, both tails and uniform data with the sharp endpoints. |
| dependency | [E4](Yin_C_E0004_v1.md#decision-reviewed-fixed-filters) | Admissibility, cost of omitted scales and fixed-filter comparison with weak law convergence. |
| dependency | [E5](Yin_C_E0005_v1.md#decision-reviewed-marked-extension) | Marking, support generation and transport of estimates and comparison rows. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | Target class and group relations as used in E5. |
| dependency | [C2167 v2](Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | Part 1 (1)–(3) as the exact structural tests, verified here on all models. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Symmetric doubling bound in the argument on correlations of one orbit. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Definitions in (4)–(6) for the frame data in a fixed ball. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injectivity and spectral lower bound for the finitely presented example. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Signed wreath tail in part 2 (4). |
| dependency | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Injective iterated wreath elements and negative log tails in (7). |
| dependency | [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | Moment growth at varying depth in (6). |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible pencils and the superlinear consequence of (4). |
| review | [R6](../audits/reviews/Yin_R_E0006_v1.md#finding) | Independent full-chain review of the statement, argument, exact scope of the dependencies and deduction for E0002. |
