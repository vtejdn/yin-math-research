---
author: Yin
---

# A fixed compression from dense tests of two analytic columns

<a id="statement"></a>
## The same subspace on a smaller disk

Use a disk \(D\) of positive finite radius and its concentric subdisks \(D_u\) of radius multiplied by \(u\).
Take \(0<\alpha<\infty\), \(0<\xi\le10^{-5}\alpha\) and fixed \(0<\eta<1/10\), \(\delta,\chi>0\) with \(\delta+2\chi<1\).
Let \(P(z)\) be a holomorphic \(n\)-by-two matrix on \(D\) with
\[
                             \sup_D\|P\|\le e^{\xi n}.
\]
Let \(V_0\subset[n]\), and let \(\Omega\subset D\) have relative area at least \(0.999\).
On \(\Omega\) use rows
\[
                  t_i=P_i(z) C(z)\quad(i\in V_0),\qquad
                   \|C(z)\|,\|C(z)^{-1}\|\le e^{\xi n},                 \tag{1}
\]
where \(P_i\) denotes row \(i\) and \(C(z)\) is a measurable invertible two-by-two matrix.
All norms on coordinate vectors are Euclidean.
Write \(v\wedge w=v_1w_2-v_2w_1\).
Suppose that at some \(z_0\in D_{1/16}\cap\Omega\) there are disjoint \(I_1,I_2\subset V_0\) of sizes at least \(\eta n\) with
\[
                    |t_i(z_0)\wedge t_k(z_0)|\ge e^{-\xi n}
                                  \quad(i\in I_1,\ k\in I_2).          \tag{2}
\]

Use a common pool \(U\subset V_0\) of at most \(n^\delta\) sites.
Call \(i\to l\) admissible if there are constants \(a_{ilp}\) of modulus at most \(n^B\), for a fixed \(B\ge1\), such that
\[
            \left|t_i\wedge\left(t_l-\sum_{p\in U}a_{ilp}t_p\right)\right|
                                         \le e^{-\alpha n/4}           \tag{3}
\]
on at least \(0.99\) of the area of \(\Omega\).
Suppose for every \(I,J\subset V_0\) of sizes at least \(\eta n\) there are at least \(n^{2-\chi}\) admissible ordered pairs in \(I\times J\).
This is the form of a conclusion in the [simultaneous change test](Yin_C_F0430_v1.md#statement).

Then for large \(n\) there is a fixed complex subspace \(L\subset\mathbb C^n\) containing every coordinate axis outside \(V_0\), with
\[
 \begin{split}
       \dim L&\le n-|V_0|+3\eta n+O_\eta(n^{\delta+2\chi}),\\
       \sup_{D_{1/4}}\|(1-\pi_L)P(z)\|&\le e^{-\alpha n/10},            \tag{4}
 \end{split}
\]
where \(\pi_L\) is orthogonal projection.
No common lower bound for the determinants in (2) on the smaller disk is assumed.

<a id="panels"></a>
## Selecting the two row sets

Here is a sufficient condition for (2).
Suppose at \(z_0\) at least \(0.9n\) rows in \(V_0\) have norms between fixed \(c>0\) and \(C<\infty\) and among those rows at most \(0.01n\) have \(|t_i\wedge u|<c\) for each unit \(u\).
Then one can take both sets of size at least \(n/5\), with a fixed positive lower bound in (2).

Indeed associate to each of these rows the orthogonal projection in \(\mathbb C^2\) onto its line, viewing the row as a coordinate vector.
Use the eight real coordinates of the projection.
The Euclidean distance between two projection arrays is \(\sqrt2\) times the absolute wedge of the two normalized vectors, by the trace identity for the squared Hilbert–Schmidt distance.
Take a cubical grid of fixed side \(h>0\) small enough that \(\sqrt8 h C<c\).
Every cell contains at most \(0.01n\) of the projections, by using the normalized direction of any one of them.
Translate each grid coordinate independently and uniformly by up to \(h\).
The fraction lost within distance \(h/1000\) of any grid hyperplane in its corresponding coordinate has expectation at most \(16/1000\) of all \(n\) sites.
Fix a translation losing at most \(0.02n\).
Group whole remaining cells until the first group reaches \(n/5\), putting all others in the second group.
These groups have the required sizes, and projections across groups have distance at least \(2h/1000\).
The norm lower bounds give (2) at large \(n\).

<a id="proof"></a>
## Uniform numerator estimates and a covering by pairs

For every admissible edge fix its coefficients in (3).
Normalize the disk to the unit disk by an affine map.
The scalar holomorphic function
\[
              b_{il}=P_i\wedge\left(P_l-\sum_{p\in U}a_{ilp}P_p\right)
\]
has log modulus at most \(3\xi n\) for large \(n\).
On at least \(0.98\) of the unit disk this improves to \(-\alpha n/4+2\xi n\), by the determinant factor in (1).
Each disk of radius \(1/2\) centered in \(D_{1/2}\) has at most \(0.08\) of its area outside this good set.
The area submean inequality for log modulus therefore yields
\[
                              \sup_{D_{1/2}}|b_{il}|\le e^{-\alpha n/5}. \tag{5}
\]
The conclusion includes an identically vanishing numerator.

For each \(I_s\) with \(s=1,2\), fewer than \(\eta n\) sites in \(V_0\) have less than \(n^{1-\chi}\) incoming admissible pairs from \(I_s\).
Otherwise using these sites as \(J\) gives fewer than \(n^{2-\chi}\) admissible pairs.
Outside the two exceptional sets each site has at least \(n^{2-2\chi}\) ordered pairs of incoming anchors \((i,k)\in I_1\times I_2\).
While at least \(\eta n\) of these sites remain, some such pair covers at least \(\eta n^{1-2\chi}\) remaining sites by averaging.
Assign all its remaining common sites to that pair and remove them.
This makes disjoint groups, at most \(\eta^{-1} n^{2\chi}\) in number, leaving fewer than \(3\eta n\) sites of \(V_0\) unassigned.

<a id="division"></a>
## Removing different denominators on the same disk

For a group \(J_0\) assigned to \((i,k)\) take the span in \(\mathbb C^{J_0}\) of the columns
\[
             (a_{ilp})_{l\in J_0},\quad (a_{klp})_{l\in J_0}
                                                    \quad(p\in U).
\]
For any unit vector \(v\) perpendicular to this span put \(w=\sum_{l\in J_0}\bar v_l P_l\).
Both \(P_i\wedge w\) and \(P_k\wedge w\) are bounded by \(\sqrt n e^{-\alpha n/5}\) on \(D_{1/2}\) by (5).
The two-by-two determinant formula with \(d_{ik}=P_i\wedge P_k\) gives
\[
                 \sup_{D_{1/2}}\|d_{ik} w\|
                  \le 2e^{\xi n}\sqrt n e^{-\alpha n/5}
                  \le e^{-\alpha n/6}.                                \tag{6}
\]
At \(z_0\) we have \(|d_{ik}|\ge e^{-3\xi n}\) by (1) and (2).
On the whole disk its log modulus is at most \(2\xi n\).
By submean at \(z_0\) the nonnegative deficit \(2\xi n-\log|d_{ik}|\) averages at most \(5\xi n\) on the disk of radius \(3/4\) centered there.
This contains every disk of radius \(1/4\) centered in \(D_{1/4}\).
The deficit averages at most \(45\xi n\) on each of these latter disks.
Apply submean to the log modulus of each component of \(w\) on the latter disk, using (6) and subtracting \(\log|d_{ik}|\) almost everywhere.
It gives a bound \(-\alpha n/6+45\xi n\) on the log modulus at the center.
Identically zero components satisfy the same bound.

Take \(L\) to be the direct sum of the group spans and all unused coordinate axes.
The dimension bound follows by counting columns.
The last component estimates hold for every such \(v\) with constants independent of the group.
Duality bounds the norm of each of the two projected columns within each group, and summing squared norms over groups proves (4) with room for the polynomial factors.
This use of submean after projection avoids intersecting a growing number of sets on which different denominators have good pointwise bounds.

## Current assessment

[Selected decision](#decision-columns-reviewed)

## Assessment history

### Decision columns-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:44 |
| status | open |
| reason | Two row sets supply common anchors for many sites. The submean inequality applied after projection removes the group denominators with the same bounds on a single disk. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two analytic columns](#statement) | One small subspace independent of the parameter, with quantitative approximation. |
| argument | [Numerator bounds and groups](#proof) | Proof of the main estimate starting with submean and averaging. |
| support | [Selecting the rows](#panels) | Sufficient condition for two large separated sets. |
| support | [Eliminating denominators](#division) | Uniform bound on the smaller disk by projection and a second submean estimate. |
| dependency | [Simultaneous change test](Yin_C_F0430_v1.md#statement) | Intended form of the dense tests. The analytic assertion assumes their incidence directly. |

### Decision columns-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:47 |
| status | proved |
| reason | The numerator bound is uniform before division and a second submean estimate acts on the projected columns. Independent inspection verifies the analytic bounds and the two-set selection argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two analytic columns](#statement) | One small subspace independent of the parameter, with quantitative approximation. |
| argument | [Numerator bounds and groups](#proof) | Proof of the main estimate starting with submean and averaging. |
| support | [Selecting the rows](#panels) | Sufficient condition for two large separated sets. |
| support | [Eliminating denominators](#division) | Uniform bound on the smaller disk by projection and a second submean estimate. |
| support | [Simultaneous change test](Yin_C_F0430_v1.md#statement) | Intended form of the dense tests. The analytic assertion assumes their incidence directly. |
| review | [Independent review](../audits/reviews/Yin_R_F0435_v1.md#finding) | Deterministic estimates given the stated incidence, without any random-model assumption. |
