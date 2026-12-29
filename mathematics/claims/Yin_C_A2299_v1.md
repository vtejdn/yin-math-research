---
author: Yin
---

# Two scalar parameters give norm approximation in the dyadic recursion

I obtained this consequence of the partial sums in C2297 on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route), [S3](../strategies/Yin_S_A0003.md#route), [S10](../strategies/Yin_S_A0010.md#route) and [S13](../strategies/Yin_S_A0013.md#route).
It tests how the uniform rank gap in C2296 depends on the choice of error for [torsion-free A0006](../tasks/Yin_T_A0006_v2.md#contract) and the related rank problems.
The parameters can tend to a rational pair.
The expression and the implementing unitary stay fixed.

## Statement

Use the left regular trace \(\tau\) summed on matrix diagonals, \(\|S\|_2^2=\tau(S^*S)\), and \(R_K(G)\) for the actual star-regular closure of \(KG\) in the affiliated algebra.
For a two by two unitary \(U\), scalar \(0\le X\le1/2\) and scalar projection \(e\), put
\[
           B(U,X,e)=U(X\oplus X)U^*-(X^2\oplus e/2).
\]
Scalar means size one over the indicated algebra.
Take \(d=2^{-19}\).

There is a finitely generated amenable group with torsion on which the following properties hold.
One can fix \(U,e\) over \(R_{\mathbb Q}(G)\) with \(\tau(e)=d\), and a single expression \(T(r,v)\) with rational coefficients and two scalar slots using arithmetic, blocks, adjoints and relative inverses on fixed group labels.
It has the following behavior.

1. For a sequence of positive **rational** pairs tending to \((0,1/2)\),
   \[
       0\le T(r,v)\le1/2,\qquad
       \|T(r,v)-X\|\longrightarrow0,\qquad
                       \|B(U,T(r,v),e)\|\longrightarrow0              \tag{1}
   \]
   for one \(X\) supported on \(e\) with \(B(U,X,e)=0\).
   The law of \(X\) on this corner with normalized trace is
   \[
                  \sum_{j\ge0}2^{-j-1}\delta_{\lambda_j},
                   \qquad \lambda_j=2^{-2^j}.                       \tag{2}
   \]
   The outputs \(T(r,v)\) in (1) have support \(e\) and finite omitted-zero logarithm.
   Those logarithms tend to \(-\infty\).

2. The same norm convergence holds along the real analytic arc
   \[
            r\downarrow0,\qquad v=\sum_{n\ge0}\lambda_{n(n+1)}r^{2n}.
                                                                        \tag{3}
   \]
   On the arc \(0<r<1\) every output has rank distance exactly \(d\) from \(X\) and omitted-zero logarithm \(-\infty\).

3. Both rank errors \(\operatorname{rk}(T-X)\) and \(\operatorname{rk}B(U,T,e)\) are bounded below by a common positive constant throughout the family, even allowing arbitrary complex scalar slots.
   This last conclusion uses the amenable determinant bound.

For each of the following rows the indicated assertion is **equivalent** to a positive lower bound for \(\|B(U,Y,f)\|_2\) for each fixed \(G,U\) in that row, where \(U\) is over \(R_{\mathbb C}(G)\).
Take \(0\le Y\le1/2\) and projections \(f\) of trace at least \(d\), even in arbitrary trace preserving finite tracial extensions.

| Assertion | Groups |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | The universal finitely presented torsion-free group of C1093 |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | Finitely generated torsion-free amenable groups |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Finitely generated torsion-free groups |

Equivalently it suffices to exclude (1) with (2) in the indicated groups, using just rational pairs and fixed rational regular \(U,e\).
Under failure the construction gives parts 1 and 2, and part 3 whenever \(G\) satisfies \(D(G)\), the nonnegative omitted-zero logarithm bound for square integral matrices.
No such bound on arbitrary torsion-free groups is assumed.

## Argument

### Reading a coefficient on each interval

Take a lamp group with a rational regular half projection as in [C2296](Yin_C_A2296_v1.md#a-shift-and-a-flip-on-a-fixed-corner).
For the unconditional example take the group of order two.
For the three failure cases take the respective torsion-free lamp groups there, recursively presented in the first row and amenable in the second.
Use five systems of independent streams as in [C2297](Yin_C_A2297_v1.md#testing-a-length-against-a-threshold).
The first is a separate direct factor.
Join the last four as in that construction, including the finite permutations of pairs used below.
Adjoin independent array groups of C2197.
The group is finitely generated and retains torsion-freeness, amenability and recursive presentability in the respective cases of C2297.
In the first row embed into the stated universal group as in C2296.
All calculations in the subgroup, including relative inverses and norms, are preserved by coset decomposition.

Write \(F_n,E_k,I_i,J_w,Z_l\) for the five respective families of events with a marker at level zero, then the indicated number of zero bits, then a marker.
All indices are nonnegative.
Each such event of length index \(m\) has trace \(2^{-4-m}\), including the spare corner of trace \(1/4\).
The projections testing any of the prescribed predicates below on up to three indices are rational regular.
Indeed the argument of C2297 applies to three indices by using all three shifts of [C2197 (5)](Yin_C_A2197_v1.md#two-independent-readings).
The powers are diagonal on the respective partitions, with the independent array action in a separate factor.
All predicates used here are decidable.

Use the lengths and coefficients
\[
              M_n=n(n+1),\qquad k_n=n(n-1),\qquad
                     a_n=\lambda_{M_n},\qquad h=r^2 .
\]
Thus \(k_0=0\) and \(k_n=M_{n-1}\) for \(n\ge1\).
On \(P_n=F_n E_{k_n}\) compute
\[
             x_n=h^{-n}\left(v-\sum_{i<n}a_i h^i\right),\qquad
                 y_n=\frac{(1-h)x_n}{1+r x_n^2}.                    \tag{4}
\]
More precisely a single expression returns the diagonal operator of the \(y_n\) on these events, zero elsewhere.
For the partial sum in (4) repeat [C2297 (6)](Yin_C_A2297_v1.md#the-partial-sums) with \(M_i\) in place of its triangular number \(N_i\) and \(k_n\) in place of its \(K_n\).
The threshold is \(j\ge M_i\), the period under the second \(t^2\) is \(2^{M_i}\), and \(k_n\ge M_{n-r'}\) at each step \(1\le r'\le n\).
Those are all the length requirements in that identity.
On \(F_n\) the return in the first system with weight \(h\) per step carries \(h^{n+1}\).
Compose with the adjoint of the unweighted return, divide by \(h\), then take the relative inverse to read \(h^{-n}\).
These diagonal calculations in the affiliated algebra are valid even if the \(x_n\) are unbounded.
We evaluate (4) for \(0<r<1\) and real \(v\).

### Separating the returns for the powers

Partition the intended support as follows.
For \(n\ge0,\ 0\le i\le n,\ b=0,1\), put
\[
             l=2i+b,\quad j=M_n+l,\qquad
                       Q_j=P_n I_i J_{n-i} Z_l .
\]
This covers each \(j\ge0\) once since \(M_{n+1}-M_n=2n+2\).
The disjoint projections have
\[
                \tau(Q_j)=2^{-20-n-k_n-n-l}=d\,2^{-j-1}.
\]
For each parity \(b\) their sum \(q_b\) is rational regular, using the tests \(k=k_n\), \(i+w=n\) and \(l=2i+b\).
Thus \(e=q_0+q_1\) has trace \(d\).

Use \(t^4\) of the last system, fixing all bit events in the first four systems.
On a sector \(P_n I_i J_{n-i}\) there is exactly **one** length \(l\) in a given \(q_b\).
The return of \(q_b\) there is the return of \(Z_l\), of length \(2^l\) by C2297.
Using the entire support as the stop could allow an earlier hit at a different length.
For each parity apply (5) of C2297 with the weight from (4) on the first two systems, and compose with the adjoint of the unweighted return to that same stop.
For the evaluations used below \(0<y_n\le1/2\), so the return computation applies on every contributing sector.
On adding the two results we have one fixed expression
\[
                       T(r,v)=\sum_{j=M_n+l}y_n^{2^l} Q_j .         \tag{5}
\]
In this and subsequent sums over \(j\), \(n,l\) denote the unique indices with \(0\le l\le2n+1\).
Define \(X=\sum_j\lambda_j Q_j\).
This gives (2).

### The fixed unitary

Put \(p=Q_0,\ c=e-p\).
We build rational regular partial isometries \(L_0,L_1\) with initial projection \(c\), orthogonal final projections summing to \(e\), and
\[
            L_0 Q_j L_0^*+L_1 Q_j L_1^*=Q_{j-1}\qquad(j\ge1).       \tag{6}
\]
Here is the action of the required permutations.

In one system let \(W=A\gamma\) as in C2296, interchanging levels zero and one before shifting.
It fixes the marker at zero, takes level one to level \(-1\), and takes levels \(m\ge2\) to \(m-1\).
On an event with positive length index, it thus reduces that index by one and leaves a prescribed zero at level \(-1\).
One can flip this output bit to one instead by interchanging its two streams.
The two images partition the event of reduced index.

For two distinct systems among the last four there is a permutation transferring one zero from the first to the second.
Use \(W\) in the source and \(W^{-1}\) in the destination, followed by a swap of the output pair at level \(-1\) of the source with the output pair at level one of the destination.
The swap preserves the order of the two streams of each pair.
If the source index is positive, the two indices change from \((u,w)\) to \((u-1,w+1)\), with no extra prescribed bits, since the incoming bit at level one of the destination is exactly the removed zero.
All other systems are fixed on their bits.

The following three disjoint cases specify \(L_0\) on \(Q_j\) with \(j\ge1\).
Use the same moves followed by the flip of the one bit left at level \(-1\) for \(L_1\).

* If \(l=2i+1\), reduce the \(Z\) index by \(W\) in that system.
* If \(l=2i>0\), transfer one zero from \(I\) to \(J\), then reduce the \(Z\) index by \(W\).
* If \(l=0\) and \(n>0\), transfer \(n-1\) zeros from \(J\) to \(I\), one from \(J\) to \(Z\), then \(2n-2\) from \(E\) to \(Z\).
  Finally reduce the \(F\) index by \(W\).
  The new five indices are \(n-1,k_{n-1},n-1,0,2n-1\) as required, also at \(n=1\).

Each case uses a rational regular domain projection by the tests above.
Powers depending on \(n\) in the last case are available on \(F_n\) by the marked return in the first factor with the required transfer element in the independent joined factor.
Read power \(n\), remove one copy and square for \(2n-2\) when needed.
The products are applied before shifting the first factor.
Thus there are just three rational regular pieces for each \(L_s\).
On the bit events the two resulting maps for a fixed \(j\) have complementary images in \(Q_{j-1}\), distinguished by the one bit specified at a negative level.
Different \(j\)'s have orthogonal images.
This proves (6) and the partial isometry assertions.

For the other row we need a rational regular partial isometry from \(p\) onto \(c\).
Work in the \(e\) corner and put \(q=e-L_0 L_0^*=L_1 L_1^*\).
Set \(Y=(e-L_0^*)^\dagger p\).
The kernel of \(e-L_0\) is contained in \(c\) by equality of norms, so \(Y=p+L_0^*Y\).
The two summands have orthogonal ranges, whence \(Y^*qY=p\).
Consequently \(V=L_1^*Y\) has \(V^*V=p\), and \(VV^*=c\) by inclusion and equality of traces.
This calculation makes \(V\) bounded even though the inverse need only be affiliated.
Take
\[
                    U=\begin{pmatrix}L_0&L_1\\ p&V\end{pmatrix}
                                             +(1-e)I_2 .
\]
The support identities give unitarity.
On the upper output (6) changes \(\lambda_j\) to the value on \(Q_{j-1}\) of \(X^2\), and on the lower output \(p\) contributes \(1/2\) on each of the two complementary ranges.
The cross terms vanish by \(cXp=0\), proving \(B(U,X,e)=0\).

### Two choices of parameters

Along (3) we have
\[
           a_n\le x_n=\sum_{i\ge n} a_i h^{i-n}<a_n/(1-h).
\]
Thus \(0<y_n<a_n\le1/2\) and \(y_n\to a_n\) uniformly as \(r\downarrow0\), directly from (4).
For every integer \(m\ge1\), raising to the power \(m\) is 1-Lipschitz on \([0,1/2]\) by \(m2^{1-m}\le1\).
Since \(a_n^{2^l}=\lambda_j\), this proves norm convergence with a strict difference on every \(Q_j\).
The logarithm diverges by the lower bound \(2^j\log 2\) for the negative logarithm on \(Q_j\).

For rational pairs take \(s\ge1,\ \delta=a_s,\ r=\delta^3,\ h=r^2\) and
\[
                       v=\sum_{i<s}a_i h^i+2\delta h^s .
\]
Then \(\delta\le1/16\) and the pairs tend to \((0,1/2)\).
For \(n<s\) the coefficients in the tail starting at \(n\), including the final \(2\delta\), are at most \(a_n\).
This follows from \(a_s\le a_{s-1}^4\).
Thus the same bounds as on (3) apply in that range.
At \(n=s\) we have \(x_s=2\delta\).
For \(n>s\),
\[
         (\delta/2)h^{s-n}\le x_n
           =h^{s-n}\left(\delta-\sum_{s<i<n}a_i h^{i-s}\right)
                                  \le\delta h^{s-n},
\]
using \(h/(1-h)<1/2\).
Consequently \(0<y_n\le 1/(r x_n)\le 2\delta^2\) for \(n>s\).
These estimates give \(0<y_n\le1/2\) throughout and uniform convergence to the list \(a_n\) as \(s\to\infty\).
Again (5) gives norm convergence, and \(\|B(U,T,e)\|\le2\|T-X\|\) in both cases.

For a fixed rational pair in this sequence, \(-\log y_n=O_s(1+n)\) by the displayed bounds and (4).
The negative logarithmic integral in (5) is
\[
                    \frac d2 \sum_{n\ge0} (2n+2)2^{-M_n}(-\log y_n).
\]
It is finite for that pair and tends to infinity by testing finite subsums, since \(2^{-M_n}(-\log a_n)=\log 2\).
Part 3 is precisely the two uniform rank bounds of [C2296](Yin_C_A2296_v1.md#requiring-a-finite-expression-for-the-other-operator).
It concerns the fixed expression even at other parameter values, using relative inverses throughout.
The complexity of the rational numbers in (1) is unrestricted.

### The positive lower bound at a fixed unitary

If a row assertion holds then every nonzero scalar entry of \(U\) has rank one, as in [C2296](Yin_C_A2296_v1.md#two-immediate-rank-bounds).
Suppose the errors in tracial 2-norm are at most \(\epsilon\downarrow0\), with \(\epsilon>0\), and set \(P=\mathbf1_{[1/2-\sqrt\epsilon,1/2]}(Y)\).
Then \(2\tau(P)\ge d-\epsilon\).
Indeed the projection onto the lower \(f\) coordinate has trace at least \(d\) and on it the target equals \(1/2\).
The squared norm of its part outside \(U(P\oplus P)U^*\), measured by the squared tracial 2-norm of the product with the complementary projection, is at most \(\epsilon^2/\epsilon\) by spectral calculus.

For either first row entry \(A\), right multiplication of the error by \(U\) gives \(\|AY-Y^2 A\|_2\le\epsilon\).
Hence
\[
             \|AP\|_2\le4\big(\epsilon+\sqrt\epsilon\big)
\]
by restricting to \(P\) and using \(1/2-Y^2\ge1/4\).
Choose a nonzero such entry.
It is fixed and its trace distribution is preserved, so some \(b>0\) satisfies \(\tau\mathbf1_{[0,b)}(|A|)<d/4\).
Then \(\|AP\|_2^2\ge b^2(\tau(P)-d/4)\), a contradiction.
This proves the lower bound.
The rational sequence constructed under failure has vanishing operator norm error and hence vanishing tracial 2-norm error, proving both converses.

## Current assessment

[Selected decision](#decision-reviewed-two-parameters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:35 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two modes of norm approximation, rank separation, logarithms and the three fixed-unitary equivalences. |
| argument | [Argument](#argument) | Coefficient extraction, separate period tests, partial isometries, norm and trace estimates. |
| dependency | [C2297](Yin_C_A2297_v1.md#decision-reviewed-analytic-curve) | Joint permutation actions, thresholds, returns and the calculation of partial sums. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Choice of lamp groups, embedding, level permutations, scalar rank implication and both uniform rank gaps. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The three-coordinate array group for simultaneous tests on lengths. |

### Decision reviewed-two-parameters

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:39 |
| status | proved |
| reason | The parity tests select one return length on each sector. The three index changes in (6) leave exactly one bit for the two complementary ranges, including the first change of block. The norm estimates cover the whole infinite tail and the fixed nonzero entry gives the converse in each row. I agree with R2267, using the displayed formula for \(B\) also on affiliated entries for the rank bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two modes of norm approximation, rank separation, logarithms and the three fixed-unitary equivalences. |
| argument | [Argument](#argument) | Coefficient extraction, separate period tests, partial isometries, norm and trace estimates. |
| dependency | [C2297](Yin_C_A2297_v1.md#decision-reviewed-analytic-curve) | Joint permutation actions, thresholds, returns and the calculation of partial sums. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Choice of lamp groups, embedding, level permutations, scalar rank implication and both uniform rank gaps. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The three-coordinate array group for simultaneous tests on lengths. |
| review | [R2267](../audits/reviews/Yin_R_A2267_v1.md#finding) | Independent inspection of both parameter choices, the expression, the fixed unitary, the three equivalences and input applications. |
