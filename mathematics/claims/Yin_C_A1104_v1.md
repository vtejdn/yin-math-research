---
author: Yin
---

# No zero product of two linear forms for a unitary action in dimension five

In [C1102](Yin_C_A1102_v1.md#statement) the length bound for alternating chains leaves one possible pair in dimension five.
If the pair exists, exchange of the tensor positions has a negative eigenspace after compression.
The positive extremal eigenspace controls which cuts of the first factor are possible.
I used this second constraint on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
In the closest case the two estimates on one second moment differ by \(1/24\).

## Statement

Let \(Q\) be any discrete group for which the division closure \(D\) of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) is a division ring.
Let \(V\) have a unitary action of \(Q\) and dimension at most five.
Use the [twisted polynomial algebra](Yin_C_A1102_v1.md#statement)
\[
        S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D
\]
with coefficients on the right, where \(g v=\rho(g)(v)g\) for \(g\in Q\), \(v\in V\).
If \(F,G\) are nonzero homogeneous elements of degree one, then
\[
                               F G\ne0 .                            \tag{1}
\]
The same conclusion holds for an invariant filtration with successive quotients of dimension at most five acting unitarily times scalar characters, under the two extension hypotheses of C1102 for \(D\).
For coefficients in \(\mathbb C Q\) those two extra hypotheses are unnecessary.

In particular, for any extension \(N\lhd L\) with \(L/N=Q\) suppose \(\mathbb C\otimes_{\mathbb Z}N_{\rm ab}\) admits such a finite filtration.
For \(I=\ker(\mathbb C L\rightarrow\mathbb C Q)\), one has
\[
             x,y\in I\setminus I^2 \quad\Longrightarrow\quad
                                  xy\notin I^3 .                    \tag{2}
\]
Neither splitting nor soficity is assumed.
The conclusion is restricted to two degree-one inputs.
Higher degrees and the general five-variable domain and rank questions of [C430](Yin_C_A0430_v1.md#statement) remain open here.

## Argument

### Both extremal eigenspaces

Use [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) throughout.
It settles dimensions below five.
Suppose \(\dim V=5\) and \(FG=0\).
Let \(M=\mathcal N(Q)\) with group trace \(\tau\) and summed matrix trace \(\mathrm t\).
Use the twist \(\Phi=\Phi_V\), extended entrywise.
Thus \(\Phi(F)G\) belongs to the alternating tensors.
Write \(J\) for the exchange of positions in \(V^{\otimes2}\), and consider the right \(D\)-space
\[
        \mathcal H=\{H\in V\otimes_{\mathbb C} D:
                              J\Phi(F)H=\Phi(F)H\}.
\]
It is the kernel over \(D\) of the matrix
\[
              B=\tfrac12(1-J)\Phi(F):
             V\otimes D\longrightarrow\bigwedge^2 V\otimes D .
\]
A basis matrix of \(\mathcal H\) also generates the kernel on affiliated columns, in every tracial extension used below, by the same elimination over \(D\).

Use \(M\) and its finite iterated tracial ultrapowers as in C1102.
For a nonzero projection \(p\) let \(q\) be the initial projection of \(\Phi(p)F\), and set
\[
       h=\tau(p),\qquad w=\tau(q)=u_F(p),\qquad
       c=c_F=\inf_{p\ne0} w/h .
\]
By C1102, \(c\ge1/2\).
For an invertible \(a\in pMp\), with the ambient algebra understood, take the polar part \(f\) of \(\Phi(a)F\), put \(P=P(a)=ff^*\), and form
\[
          A=\Phi(f)^*J\Phi(f),\qquad
          \tau(x T(P))=\mathrm t(\Phi(x)P)\quad(x\in M).
\]
In the corner of \(\Phi(q)\) of trace \(5w\) the contraction \(A\) is selfadjoint and satisfies
\[
           \mathrm t A=w,\qquad
           \mathrm t(A^2)=\tau(T(P)^2)                              \tag{3}
\]
by [C1102 (4)](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions).
The eigenvalue \(-1\) has mass at least \(u_G(q)\ge w/5\).

For every nonzero \(H\in\mathcal H\) the eigenvalue \(+1\) has mass at least \(u_H(q)\ge w/5\).
Indeed \(\Phi(\Phi(a)F)H=\Phi_{V^{\otimes2}}(a)\Phi(F)H\) is symmetric and has rank \(u_H(q)\) since \(\Phi(\Phi(a)F)\) has initial projection \(\Phi(q)\).
Applying \(\Phi(f)^*\) on its image is isometric and gives the claimed eigenspace.
The last inequality uses [C1102 (3)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).
For \(p=1\), the two mass bounds improve to \(1\) and \(\dim_D\mathcal H\) respectively, using \(G\) and the whole basis matrix, whose columns remain independent.

If the masses are at least \(xw,yw\), respectively in order \(-1,+1\), then for \(x+y<5\),
\[
         \tau(T(P)^2)/w\ge
             x+y+\frac{(1+x-y)^2}{5-x-y}.                           \tag{4}
\]
Remove the two specified masses from the scalar spectral measure in (3) and apply Cauchy–Schwarz to the remainder.
This needs no splitting of projections of prescribed trace.

When \(\mathcal H\ne0\) take \(x=y=1/5\) in (4).
By [C1102 (6)](Yin_C_A1102_v1.md#varying-the-left-multiplier),
\[
          \frac25+\frac5{23}
            \le\inf_a\frac{\tau(T(P(a))^2)}w
            \le c+5(1-ch/w).
\]
Taking \(w/h\rightarrow c\) gives \(c\ge 2/5+5/23>1/2\).
Thus if \(\dim_D\mathcal H\ge2\), the choice \(x=1,y=2\) on the full projection gives a lower bound of \(3\) for the second moment, whereas [C1102 (7)](Yin_C_A1102_v1.md#varying-the-left-multiplier) gives an infimum at most \(1+4(1-c)<3\).
It remains to consider \(\dim_D\mathcal H=0,1\).

### Cutting the exterior product

Put \(E=\Phi(1-q)\) and restrict \(B\) to \(E\).
Since \(F(1-q)=\Phi(1-p)F(1-q)\), tensor composition and the alternating projection give
\[
           B E=\Phi_{\bigwedge^2 V}(1-p)B E .
\]
Thus the restricted rank is at most \(10(1-h)\).
When \(\mathcal H=0\) it is \(5(1-w)\).
When \(\mathcal H=HD\) for a nonzero column \(H\), the part of its kernel on \(E\) has dimension \(1-u_H(q)\).
Indeed the image of \(H\) is the entire kernel and its projection onto \(1-E\) has rank \(u_H(q)\).
It follows that
\[
 \begin{array}{ll}
     5(1-w)\le10(1-h), &\mathcal H=0,\\[1mm]
     5(1-w)-1+w/5\le10(1-h), &\dim_D\mathcal H=1 .
 \end{array}                                                        \tag{5}
\]
These bounds hold for every projection in every algebra in the infimum.
Combining them with \(c\ge1/2\) and \(w\ge5h-4\) gives \(u_F(p)\ge l(\tau p)\) with
\[
       l(t)=
       \begin{cases}
           \max\{t/2,2t-1\} &\mathcal H=0,\\
           \max\{t/2,(25t-15)/12,5t-4\} &\dim_D\mathcal H=1 .
       \end{cases}                                                  \tag{6}
\]

### The second moment on the full projection

The [scaling argument of C1102 (8)–(12)](Yin_C_A1102_v1.md#varying-the-left-multiplier) for \(p=1\) gives
\[
       \inf_{a\in M^\times}\tau(T(P(a))^2)\le\int_0^1 l'(t)^2\,dt . \tag{7}
\]
We give the precise use with these new functions.
Both are continuous increasing piecewise linear functions with endpoints \(0,1\).
The uniform cut of C1102 (8) follows with either \(l\) by the same further ultrapower, since (6) holds there as well and the trace of the projection passes to the limit.
For \(f_0\) the polar part of \(F\), \(H_a=\frac12\log(a^*a)\) and \(B(a)=\frac12\tau\log(f_0^*\Phi(a^*a)f_0)\), integrating those cuts gives C1102 (9).
Writing \(l(x)=\int_0^x l'(s)\,ds\) and applying Cauchy–Schwarz to the decreasing quantile of \(H_a\), one obtains
\[
        B(a)\ge-\|l'\|_2\|H_a\|_2-2\eta\|H_a\|-C_\eta
\]
for each \(\eta>0\), uniformly in \(a\).
Using \(a_0=1,\ a_{i+1}=\exp(-\lambda T(P(a_i)))a_i\), the unchanged upper and length estimates of C1102 (12) imply for \(X_n=n^{-1}\sum_{i<n}\tau(T(P(a_i))^2)\)
\[
      X_n\le \|l'\|_2\sqrt{X_n}+10\eta+25\lambda+C_\eta/(n\lambda).
\]
Since \(0\le X_n\le25\), taking limit points first in \(n\), then as \(\eta,\lambda\downarrow0\), proves (7).

For \(\mathcal H=0\) the slopes in (6) are \(1/2,2\) with break \(2/3\).
Thus the upper bound in (7) is \(3/2\), whereas (4) with \(x=1,y=0\) gives \(2\) for every \(a\).
For \(\dim_D\mathcal H=1\) the breakpoints are \(15/19,33/35\).
This time the upper bound is
\[
         \frac14\frac{15}{19}
         +\left(\frac{25}{12}\right)^2
                  \left(\frac{33}{35}-\frac{15}{19}\right)
         +25\frac{2}{35}
          =\frac{55}{24}<\frac73 ,
\]
where the last number is the lower bound in (4) with \(x=y=1\).
Both alternatives are impossible, proving (1).

### Filtered actions and group extensions

Apply [the last occupied block argument of C1102](Yin_C_A1102_v1.md#filtered-actions-and-group-ring-coefficients).
For a zero product the two last blocks must agree, and the top product there is a unitary product after applying the scalar character twist to the first column.
The hypotheses over \(D\) are extension of the polynomial action and automorphisms of \(D\) induced by the scalar twists.
On group coefficients these operations already exist.
The top product cannot vanish by (1).

For (2), take the nonzero linear classes of \(x,y\) by [C425 (9)–(10)](Yin_C_A0425_v1.md#alternation-along-an-actual-zero-product).
Their product is the degree-two part of \(xy\) obtained in each coset by the truncated map \(n\mapsto 1+\bar n+\bar n^2/2\).
Every member of \(I^3\) has zero degree-two part, since in each triple product all three factors start in degree at least one, conjugation preserves degree and a section factor has only nonnegative degrees.
The filtered assertion excludes this vanishing.

## Current assessment

[Selected decision](#decision-reviewed-exterior-cut)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:02 |
| status | open |
| reason | The two extremal eigenspaces and the exterior product cuts await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | No pair in five dimensions, filtered extensions and the degree-two test for a group quotient. |
| argument | [Argument](#argument) | Both masses, all cuts, the second moment with the two modified bounds, filtered actions and nonsplit application. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, chain result up to dimension four, comparison (3), exchange moments, corner and full scaling estimates and filtered actions. |
| dependency | [C425](Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | First-order identification and degree-two expansion with the action retained. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope of the unresolved graded polynomial question. |

### Decision reviewed-exterior-cut

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:08 |
| status | proved |
| reason | The positive exchange eigenspace and the cut of the exterior product rule out the remaining pair in dimension five. The independent finding confirms both strict gaps, the filtered cases and the nonsplit consequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | No pair in five dimensions, filtered extensions and the degree-two test for a group quotient. |
| argument | [Argument](#argument) | Both masses, all cuts, the second moment with the two modified bounds, filtered actions and nonsplit application. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, chain result up to dimension four, comparison (3), exchange moments, corner and full scaling estimates and filtered actions. |
| dependency | [C425](Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | First-order identification and degree-two expansion with the action retained. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope of the unresolved graded polynomial question. |
| review | [R1061](../audits/reviews/Yin_R_A1061_v1.md#finding) | All cases of the statement and proof, including both spectral masses, the two envelopes, the second moment computations and each recorded input. |
