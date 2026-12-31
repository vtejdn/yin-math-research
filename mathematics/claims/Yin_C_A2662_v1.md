---
author: Yin
---

# Comparing approximate transports without a factor for the number of subspaces

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an internal unitary common to all positions could absorb the infinite order of a group element while transporting spectral subspaces.
Here the two prescribed permutations are a cycle and a neighboring transposition.
We allow errors and arbitrary noncommuting internal unitaries.
A conjugacy calculation compares all fixed moments, and for functions of a single word it compares singular counts even at exponentially small scales.

## Statement

Let \(G\) be torsion-free with left group von Neumann algebra \(M\) and group trace \(\tau\).
Fix \(s,t\in G\) and \(d\ge5\).
For \(s,t\) use the permutations \(\sigma_s=(1\,2\,\cdots\,d)\), \(\sigma_t=(1\,2)\), respectively, treating their letters formally in words.
Let \(P_s,P_t\) be the permutation matrices.
Take partial isometries \(v_a\in M\), \(1\le a\le d\), with
\[
  v_a^*v_{a'}=\delta_{aa'}p,\qquad
  \tau(p)>0,\qquad q=\sum_a v_a v_a^*,\qquad b=\tau(q).
\]
For \(i=s,t\) take \(U_i\) unitary in \(pMp\) with
\[
                  \|i v_a-v_{\sigma_i(a)}U_i\|\le\epsilon
                      \qquad(1\le a\le d),\quad 0<\epsilon<1/4.       \tag{1}
\]
Use operator norm.
For every word \(w\) of length \(l\) including inverses, compare the traces of its two values
\[
              V_w=P_w\otimes U_w,\qquad U_w,
              \qquad P_w=w(P_s,P_t),\quad U_w=w(U_s,U_t).
\]
Use normalized matrix trace and the corner trace \(\tau_p=\tau/\tau(p)\), writing \(\operatorname{tr}\) for the corresponding probability traces on either side.
Use the weight \(b\) for the size of the whole family of transported spaces.

### Word estimates

There is an absolute constant \(C\) such that for every integer \(R\ge1\),
\[
 \begin{split}
 b|\operatorname{tr}(V_w)-\operatorname{tr}(U_w)|
    &\le C\big(b R\epsilon+\sqrt{b/R}+b l/R\big)\\
    &\text{and independently is at most }
            C\big(b^{2/3}\epsilon^{1/3}+l b^{4/3}\epsilon^{2/3}\big).
 \end{split}                                                          \tag{2}
\]
Thus for every fixed rectangular word matrix the two singular laws multiplied by \(b\) differ by a quantity tending weakly to zero as \(\epsilon\downarrow0\), uniformly in \(d\) and the internal unitaries.
Use sums over the rows or columns of this further matrix as appropriate, taking the singular law on the input side.

If \(U_s U_t U_s^*U_t^*=\omega p\) is scalar then
\[
                                b\le12\sqrt2\,\epsilon .               \tag{3}
\]

### Uniformity at spectral cuts

For every arc \(I\) of the circle with arbitrary endpoint choices, including singletons,
\[
 b\left|\operatorname{tr}\mathbf1_I(V_w)
              -\operatorname{tr}\mathbf1_I(U_w)\right|
           \le C\epsilon^{1/3}\big(l+\log(e/\epsilon)\big).            \tag{4}
\]
If \(k=w(s,t)\ne1\), either weighted measure on the left also differs from \(\tau(q\mathbf1_I(k))\) by at most that bound.

Let \(Y\) be any complex rectangular Laurent matrix polynomial in one variable with \(n\ge1\) columns and exponents between \(-m\) and \(m\), \(m\ge0\).
For every \(u\ge0\) the masses on \([0,u]\) of the singular laws of \(Y(V_w),Y(U_w)\), each multiplied by \(b\), differ by at most
\[
                    C n(1+mn)\epsilon^{1/3}
                                       \big(l+\log(e/\epsilon)\big).    \tag{5}
\]
This includes the zero atom and holds also for \((0,u]\), increasing \(C\) if necessary.
In particular the weighted truncated negative logarithms omitting zero,
\[
                     b\int_0^T \mu_{|Y|}((0,e^{-v}])\,dv ,
\]
differ by at most \(T\) times (5).
For \(\epsilon=e^{-T}\) the error tends to zero even with \(l,m,n\) polynomially bounded in \(T\).
The estimate is independent of the coefficients.
The conclusion at such cuts for arbitrary noncommutative word matrices does not follow from the fixed moments in (2).

## Argument

### Conjugation and Fourier coefficients

The inverse letters in (1) satisfy the same estimates by multiplying by the inverse unitaries.
Telescoping gives the bound \(l\epsilon\) for a word on any single initial position.
If two words with different permutations represent the same group element, then the sum of their lengths times \(\epsilon\) is at least \(\sqrt2\).
Indeed at a position where the permutations differ the ideal outputs have orthogonal ranges and common initial projection \(p\).

Write \(\sigma=\sigma_w,\ k=w(s,t),\ u=\tau_p(U_w)\).
For a conjugating word \(h\) write \(k_h,\sigma_h\) for the conjugates by its values, using \(hwh^{-1}\).
The internal unitary of this word still has trace \(u\).
Set \(e_{ab}=v_a v_b^*\) and for any permutation \(\pi\) put \(E(\pi)=\sum_a e_{a,\pi(a)}\).
Then
\[
 \left|\frac{\tau(k_h E(\pi))}{b}-
         \frac{\#\{a:\pi(a)=\sigma_h(a)\}}d\,u\right|
                       \le (2|h|+l)\epsilon.                         \tag{6}
\]
Indeed each trace \(\tau(v_{\pi(a)}^* k_h v_a)\) is computed in the \(p\)-corner with factor \(\tau(p)\), and \(d\tau(p)=b\).

If the \(k_h\) are distinct, Bessel's inequality in \(L^2(M,\tau)\) gives
\[
 \sum_h |\tau(k_h E(\pi))|^2\le b,\qquad
 \sum_h |\tau(k_h E(\pi_h))|^2\le d^2 b                              \tag{7}
\]
for a fixed \(\pi\) and for arbitrary \(\pi_h\), respectively.
The first uses \(\|E(\pi)\|_2^2=b\).
For the second use Cauchy–Schwarz on the \(d\) summands, enlarge the sum of squares to all \(d^2\) matrix units and apply Bessel to each, with squared norm \(\tau(p)=b/d\).

The left side of (2) is \(b(1-|\operatorname{Fix}\sigma|/d)|u|\).
Assume \(\sigma\ne1\).
It suffices to treat \(R\ge64,\ R\epsilon<10^{-4}\) and \(l\le R/32\), since otherwise the first estimate follows by the bound \(b\) with an absolute constant.

### At most \(R\) positions

Suppose \(d\le R\).
We claim \(k\) has infinite conjugacy class in \(H=\langle s,t\rangle\).
Otherwise it commutes with every conjugate of itself, since the finite conjugacy subgroup is abelian in a torsion-free group by [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
In particular \(k\) commutes with every conjugate of \([k,z]=kzk^{-1}z^{-1}\) for \(z\in H\), since this last element is a product of two elements in that subgroup.

Choose a transposition \(\eta\) for which \([\sigma,\eta]\ne1\), by interchanging a moved point with a point different from it and its image.
The support of this commutator has size at most four.
Move this support by a permutation \(\rho\) to include a point moved by \(\sigma\) and exclude its image.
This is possible since \(d\ge5\), and takes at most four transpositions by exchanging points of the two set differences.
Now \(\rho[\sigma,\eta]\rho^{-1}\) cannot commute with \(\sigma\), since its support is not invariant under \(\sigma\).

Each transposition costs at most \(5d\) letters in the cycle and neighboring swap.
Indeed a transposition along the linear list of positions is a run of successive adjacent transpositions to one end of the chosen segment and back, without repeating the last one.
Write each swap as a conjugate of the first by the appropriate cycle power.
Successive exponents differ by one and the initial and final powers have absolute value at most \(d\) in all, since the initial position can be reached by a shortest signed cycle power and the consecutive exponents can continue without reduction modulo \(d\).
There are at most \(2d\) swaps and \(2d\) internal cycle steps.
Thus the word for \([w,\rho[w,\eta]\rho^{-1}]\) after substitution of representatives has length at most \(6l+100d\).
Its permutation is nontrivial, and the length times \(\epsilon\) is less than one.
It cannot represent the identity.
This proves the claim without requiring that the prescribed permutations define an action of \(H\).

The infinite conjugacy orbit with edges for conjugation by the two generators and their inverses is connected and locally finite.
Take a shortest path from \(k\) out to distance \(R\).
If at least half the positions are fixed by \(\sigma\), apply (6) to the \(R+1\) distinct elements on the path with \(\pi=1\).
The overlap is at least \(1/2\) throughout.
By the first estimate in (7),
\[
                       b|u|\le C(bR\epsilon+\sqrt{b/R}).              \tag{8}
\]

Suppose more than half the positions move.
Take centers on the path at distances \(0,22d,44d,\ldots\) up to \(R\).
The balls of radius \(10d\) about these centers are disjoint.
There are at least \(R/(22d)\) centers.
At each center the permutation from its path word moves more than half the positions.
Select at least \(d/6\) points such that their pairs consisting of the point and its image are mutually disjoint.
Indeed greedily selecting a directed edge of a nonconstant cycle discards at most three edges including itself.
Conjugate the center permutation by products of two disjoint transpositions among the selected points.
These results are distinct for distinct products, since each product fixes all the images, and the new map on the selected points is the old map precomposed by the inverse product.
The conjugating length added is at most \(10d\), so distinct resulting permutations give distinct elements by the single-position error test.
For \(d\ge48\) there are at least \(c_0 d^4\) such choices by choosing four distinct points and pairing them, with an absolute \(c_0>0\).
For smaller \(d\) the center alone suffices with a smaller \(c_0\).
Altogether we have at least \(c_1 R d^3\) distinct elements with \(|h|\le R+10d\).
Take \(\pi_h=\sigma_h\) in (6) and use the second estimate of (7).
This proves (8) again, since \(d/\sqrt{R d^3}\le1/\sqrt R\).

### More than \(R\) positions

If \(d>R\), the permutation \(\sigma\) differs from a cycle power on at most \(2l\) positions.
Indeed moving the cycle powers to one side leaves at most \(l\) transpositions.
If this power is the identity the trace difference costs at most \(2bl/d\).

Otherwise consider the first \(\lfloor R/2\rfloor\) adjacent swaps and discard all whose pairs meet an exceptional position.
This removes at most \(4l\) swaps.
Each surviving pair is sent by \(\sigma\) to its distinct translate under the nonidentity cycle power.
The support of the commutator of the swap and \(\sigma\) is the union of those two pairs, whether or not they intersect.
A support of size at most four occurs at most four times, since it must contain the initial point of the swap.
Thus conjugation by these swaps produces at least \(c_2 R\) different permutations for an absolute \(c_2>0\).
Each conjugator costs at most \(R+1\) letters by shifting the first swap.
The resulting group elements are distinct by the error test.
Each conjugated permutation still agrees with \(\sigma\) on at least \(d-4\) positions.
Use the first estimate in (7) with \(\pi=\sigma\) in (6) to obtain (8).

This proves the first bound of (2).
Take \(R=\lceil b^{-1/3}\epsilon^{-2/3}\rceil\) for the second.
For a fixed matrix, every fixed Gram moment expands into finitely many of the word comparisons and the spectra are in a fixed compact interval by unitarity.
The continuous test assertion follows by polynomial approximation on the squared singular spectrum and the common bound on total mass.

### A scalar commutator

Let \(g=sts^{-1}t^{-1}\).
Its permutation is a three-cycle, so \(g\ne1\) by \(4\epsilon<1\).
Thus \(g^3\) has Haar spectral measure on the circle by torsion-freeness and its traces on nonzero powers.
The cube acts in the proposed transport as the identity permutation with internal scalar \(\omega^3\).
Hence \(\|(g^3-\omega^3)v_a\|\le12\epsilon\) for every \(a\).
For the spectral projection \(p_0\) of \(g^3\) where \(|z-\omega^3|\le b\), the trace is \(2\arcsin(b/2)/\pi\le b/2\).
Sum over the orthogonal initial cuts \(v_a v_a^*\) for the restriction of \(g^3-\omega^3\) to \(q\).
This gives
\[
           144\epsilon^2 b\ge\|(g^3-\omega^3)q\|_2^2
                 \ge b^2 \tau(q(1-p_0)q)\ge b^3/2 ,
\]
proving (3).

### From words to arcs

If \(k=1\) and \(l\epsilon<1\) then \(\sigma=1\) by the single-position test.
Thus the two laws in (4) agree exactly.
For \(l\epsilon\ge1\) use the trivial bound for (4).

Suppose \(k\ne1\).
Use the positive reference measure \(\nu(I)=\tau(q\mathbf1_I(k))\) of mass \(b\).
It is dominated by Haar measure since \(q\) is a projection and \(k\) has infinite order.
For either spectral measure \(\mu\) multiplied by \(b\) we have
\[
       |\widehat\mu(j)-\widehat\nu(j)|
                    \le C\big(\epsilon^{1/3}+j l\epsilon^{2/3}\big)
                                \qquad(j\ge1).                       \tag{9}
\]
Indeed for \(V_w\) use (6) on \(w^j\) with trivial conjugator and identity permutation for the comparison, giving the bound \(b j l\epsilon\).
For \(U_w\) add the second estimate of (2) for the same word.

For completeness let \(D\) be the supremum of \(|\mu(I)-\nu(I)|\) over arcs with any endpoint conventions, allowing singletons and their complements.
We show for each \(M_0\ge1\) that
\[
                D\le C\left(\frac1{M_0}
                  +\sum_{j=1}^{M_0}
                      \frac{|\widehat\mu(j)-\widehat\nu(j)|}{j}\right).
                                                                         \tag{10}
\]
With respect to Haar probability take the density
\[
            \frac1{M_0+1}\left|\sum_{j=0}^{M_0} e^{ij\theta}\right|^2 .
\]
It integrates to one and has Fourier coefficients of modulus at most one supported on \([-M_0,M_0]\).
By the geometric sum and \(|1-e^{i\theta}|\ge 2|\theta|/\pi\) for \(|\theta|\le\pi\), the mass outside distance \(\delta=C_0/M_0\) from zero is at most \(1/4\) for a sufficiently large absolute \(C_0\).
Enlarge an arc at both ends by \(\delta\), taking the whole circle if needed, and translate by this random angle.
For shifts of distance at most \(\delta\) the translated closed enlargement contains the original arc and adds at most \(C/M_0\) in reference mass.
For larger shifts use the bound \(-D\) on the difference of masses.
Since the supremum of the signed difference is \(D\) by complements, the supremum of mean differences so obtained is at least \(D/2-C/M_0\).
On the other hand each such mean is bounded in absolute value by a constant times the sum in (10), by integrating the finite Fourier series against the arc and using the \(1/j\) bound on the arc coefficients.
The constant term cancels, proving (10).

Set \(M_0=\lfloor\epsilon^{-1/3}\rfloor\).
Equations (9)–(10) give the asserted bound relative to \(\nu\), and hence (4).

For a threshold \(u\), take the Hermitian Laurent matrix
\[
                 Y(z)^*Y(z)-u^2 I_n,\qquad |z|=1 .
\]
If it vanishes identically the count is constant.
Otherwise choose a nonzero minor of largest order.
Its exponents are between \(-2mn\) and \(2mn\), so there are at most \(4mn\) zero points.
Off them the rank is constant, and on each complementary arc the inertia is constant by continuity of eigenvalues.
The number of singular values at most \(u\) is therefore constant on each of at most \(1+8mn\) arcs and singleton sets, with values from zero to \(n\).
Integrate this count against the two circular measures using functional calculus.
Equation (4) gives (5), and subtraction at zero gives the punctured estimate.
Integration on \(0\le v\le T\) proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-approximate-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:32 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension-independent word comparison, scalar commutator obstruction, spectral comparison for a single word, all Laurent matrix cuts and the truncated logarithmic cost. |
| argument | [Argument](#argument) | Bessel on conjugate words, packing in the conjugacy orbit, the two ranges for the size, the Haar arc bound, a finite Fourier estimate and counting by one maximal minor. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite conjugacy subgroup is abelian on every torsion-free group. |

### Decision reviewed-approximate-transport

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:42 |
| status | proved |
| reason | R2644 verifies all the estimates including the two orbit ranges, dimension independence and all endpoint conventions. I checked the requested attribution of (10) against Graham (18) after review. The calculation does not invoke that source as an input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension-independent word comparison, scalar commutator obstruction, spectral comparison for a single word, all Laurent matrix cuts and the truncated logarithmic cost. |
| argument | [Argument](#argument) | Bessel on conjugate words, packing in the conjugacy orbit, the two ranges for the size, the Haar arc bound, a finite Fourier estimate and counting by one maximal minor. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite conjugacy subgroup is abelian on every torsion-free group. |
| support | [Graham (18)](../audits/literature/Gra20b/readme.md#yin) | Erdős–Turán inequality for circle probabilities, including the reduction of (10) to the classical case. The proof here is direct. |
| review | [R2644](../audits/reviews/Yin_R_A2644_v1.md#finding) | Independent full review of the statement, argument and finite conjugacy step. The reviewer identified the standard discrepancy inequality for attribution. |
