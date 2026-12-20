---
author: Yin
---

# Comparing two sampled bases without a bound on their condition numbers

Let a pair of rows be sampled together, and take independent copies of that pair to form two square matrices.
Assume every linear map to two dimensions gives nearly the same line on the paired rows in mean, uniformly over the map.
Except for failure to be bases after row exchanges, the two matrices then have nearly the same interpolation operator up to diagonal weights.
No choice of coordinates with well-conditioned sampled bases is required.

## Statement

### A probability estimate

Fix \(m\ge1\) and a joint probability law of two rows \(v,w\) in \(\mathbb C^m\).
For \(a\in\mathbb C^2\) take the line projection \(\Pi(a)=aa^*/\|a\|^2\) on columns, with \(\Pi(0)=0\).
Use the number
\[
        h=\sup_{L:\mathbb C^m\to\mathbb C^2}
                   \mathbb E\|\Pi(Lv)-\Pi(Lw)\|
\]
where the maps are complex linear on the row space.
Sample \(m\) independent pairs \((v_i,w_i)\) and form \(V,W\) with these rows.
Let \(E\) be the event that **every** square matrix formed by taking \(v_i\) or \(w_i\) in row \(i\) is invertible.
For \(0<\epsilon<1\), with probability at most \(C_m h\epsilon^{-2m}\) the event \(E\) holds yet there are no invertible complex diagonal matrices \(D_1,D_2\) with
\[
                       \|D_1 V W^{-1} D_2-I\|<\epsilon .          \tag{1}
\]
The norm is the operator norm.
If each marginal gives mass at most \(\delta\) to each proper linear subspace, the probability of \(E^c\) is at most \(m2^m\delta\).
All constants indexed by \(m\) are independent of the sampling law.

## Argument

For any prescribed choices of rows from the pairs, sequential sampling gives a conditional probability at most \(\delta\) of falling in the span of earlier rows at each stage under the last hypothesis.
A union bound proves the assertion on \(E^c\).
We will estimate failures on \(E\) without conditioning on \(E\).
For \(m=1\) the two nonzero rows can be matched exactly by a scalar on \(E\).
Take \(m\ge2\).

### Two switched rows

Write \(d_I\) for the determinant using \(v_i\) on \(I\) and \(w_i\) off \(I\).
For distinct indices \(i,k\) outside \(I\) write \(Ii=I\cup\{i\}\), and similarly for two additions.
For \(0<t\le1/2\) we claim that
\[
   \Pr\left(E,\quad
          \left|\frac{d_{Ii}d_{Ik}}{d_I d_{Iik}}-1\right|>t\right)
                       \le 120 h t^{-2}.                           \tag{2}
\]
Fix all other pairs.
The \(m-2\) rows they supply to these determinants are independent on \(E\), in the sense of linear algebra.
When dependent there is nothing to bound.
Otherwise quotient by their span, choosing linear coordinates in the two-dimensional quotient.
The four determinants are the same nonzero factor times the corresponding two-row determinants there, by a change of basis and expansion along the fixed rows.
Write \(a,b\) for the images of \(v_i,w_i\), and \(c,d\) for those of \(v_k,w_k\).
On \(E\) these are nonzero.

For nonzero vectors put
\[
           D(x,y)=\|\Pi(x)-\Pi(y)\|
                 =\frac{|\det(x,y)|}{\|x\|\,\|y\|}.
\]
The identity follows in orthonormal coordinates beginning with the direction of \(x\).
Expansion of
\(\det(a,d)\det(b,c)-\det(b,d)\det(a,c)\)
gives \(-\det(a,b)\det(c,d)\).
Thus the absolute difference in (2) is
\[
                \frac{D(a,b)D(c,d)}{D(a,c)D(b,d)} .               \tag{3}
\]
Put \(r=D(a,b), s=D(c,d)\).
An event counted in (2) requires \(r,s>0\).

First bound the part where \(r\le s\).
If \(s\ge2r\), then \(D(a,c)+D(b,d)\ge s-r\ge s/2\), so the larger term is at least \(s/4\).
The product of these distances is less than \(rs/t\).
If \(s<2r\), the same product is less than \(2r^2/t\).
In both cases
\[
                  \min(D(a,c),D(b,d))\le 4r/t.
\]

Suppose \(D(a,c)\le4r/t\).
In unitary coordinates beginning with the direction of \(a\), apply the further linear map \(T=\operatorname{diag}(r,1)\).
Suppress the initial unitary in the notation for \(T\).
The determinant formula for the new distance gives
\[
 D(Tc,Td)=
   \frac{rs}{\sqrt{r^2+(1-r^2)D(a,c)^2}
                  \sqrt{r^2+(1-r^2)D(a,d)^2}}
    \ \ge\ \frac{rs}{(r+4r/t)(r+4r/t+s)}
    \ \ge\ t^2/30 .
\]
Here \(D(a,d)\le D(a,c)+s\) and \(r\le s\).
If \(D(b,d)\le4r/t\), use the direction of \(b\) instead, with \(c,d\) interchanged.

For either choice, conditional on the fixed other pairs and the pair \(i\), this linear test of pair \(k\) is deterministic.
The quotient coordinates and rotations can for instance be chosen by orthogonalization in fixed coordinate order, using the first nonzero remaining vector at each step.
The event in question is contained in the event of a projection difference at least \(t^2/30\) for one of the two tests.
We bound the latter probabilities **without** conditioning on the ordering \(r\le s\), the nonzero images or \(E\).
Each is at most \(30 h/t^2\) by independence and Markov's inequality, since the composition with the quotient is an allowed map.
If the first pair has a zero image or \(r=0\), it cannot contribute on this part of the event.
For \(s<r\) reverse the roles of the pairs and condition on pair \(k\) instead.
Summing the four bounds proves (2).

### From adjacent ratios to principal minors

On \(E\) set \(A=VW^{-1}\).
Right multiplication by \(W^{-1}\) turns the unswitched rows into coordinate rows.
Expansion along them gives \(\det A[I]=d_I/d_\emptyset\), where \(A[I]\) denotes the principal matrix on \(I\) and the empty minor is one.
In particular the diagonal entries \(A_{ii}\) are nonzero.
Let
\[
                R=\operatorname{diag}(A_{ii})^{-1}A,\qquad
                N=R-I,\qquad u_I=\det R[I].
\]
The factors from the diagonal cancel in the ratios of (2).
Suppose all these ratios differ from one by at most \(t\).
Then
\[
      u_\emptyset=u_{\{i\}}=1,\qquad
      u_{Iik}=\frac{u_{Ii}u_{Ik}}{u_I(1+e_{Iik})},
                           \qquad |e_{Iik}|\le t .
\]
By induction on cardinality, choosing one such recursion for each set, every \(u_I\) is a product of finitely many factors \(1+e\) and their inverses, of total length bounded in terms of \(m\).
Each factor is bounded by two and differs from one by at most \(2t\).
Consequently \(\max_I |u_I-1|\le C_m t\).
For nonempty \(J\),
\[
         |\det N[J]|=
           \left|\sum_{I\subseteq J}
                            (-1)^{|J|-|I|} u_I\right|
                 \le C'_m t ,                                      \tag{4}
\]
by expansion against the subtracted identity and cancellation of the constant terms.

### Scaling the error

Give the directed edge \(i\to k\) weight \(|N_{ik}|\).
Let \(\rho\) be the largest geometric mean of the weights around a simple directed cycle, including loops, and set it to zero if there is no positive cycle.
For every \(b>0\) with \(b\ge\rho\) there is a positive diagonal \(D\) with
\[
                         |(DND^{-1})_{ik}|\le b.                   \tag{5}
\]
This is [Fiedler–Pták scaling](../audits/literature/Ser13/readme.md#yin).
For a direct proof take \(D_{kk}\) to be the maximum product of the edge weights divided individually by \(b\) along paths ending at \(k\), allowing the empty path with product one.
Deleting a cycle cannot decrease the product, since all scaled cycle products are at most one by decomposition into simple cycles.
The maximum is thus finite and attained.
Appending the edge \(i\to k\) gives \(D_{kk}\ge D_{ii}|N_{ik}|/b\).

If \(\rho>0\), take \(b=\rho\) in (5).
The matrix \(DND^{-1}/\rho\) has all entry moduli at most one and at least one simple cycle product of modulus one.
On the compact set of matrices with these properties the largest modulus of a nonempty principal minor has a positive minimum \(c_m\).
Indeed, in any such matrix take a shortest cycle of nonzero entries.
No further nonzero directed edge joins its vertices, since such an edge together with a part of that cycle gives a shorter cycle, including the case of a loop.
The principal minor on its vertices therefore has a single nonzero term.
Compactness proves the assertion.

If \(\rho\ge\epsilon/(2m)\), we obtain some \(J\ne\emptyset\) with
\[
                    |\det N[J]|\ge c_m \rho^{|J|}
                                   \ge c_m(\epsilon/(2m))^m .
\]
Choose \(t=a_m\epsilon^m\) with \(0<a_m\le1/2\) small enough to contradict this bound in (4).
We then have \(\rho<\epsilon/(2m)\), also when \(\rho=0\).
Using \(b=\epsilon/(2m)\) in (5) gives \(\|DND^{-1}\|\le\epsilon/2\) by the entry bound.
Thus (1) holds with
\(D_1=D\operatorname{diag}(A_{ii})^{-1},\ D_2=D^{-1}\).
The failure event on \(E\) is contained in the union of the exceptions in (2), a bounded number depending only on \(m\).
This gives the stated estimate.
Existence in (1) is measurable, since the strict bound permits restriction to a countable dense set of diagonal entries.

## Current assessment

[Selected decision](#decision-reviewed-interpolation-estimate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:13 |
| status | open |
| reason | Test whether arbitrary ill-conditioning of interpolation bases can be absorbed in diagonal weights when the lines of all two-coordinate tests match on average. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative failure bound on invertible mixed bases and a separate estimate for singular row choices from nonconcentration. |
| argument | [Argument](#argument) | The two-row quotient, four independent conditioning bounds, principal minors from row exchange ratios, and scaling by cycle products controlled by principal minors. |
| support | [Ser13](../audits/literature/Ser13/readme.md#yin) | Fiedler–Pták diagonal scaling. The needed form is proved by path products. |

### Decision reviewed-interpolation-estimate

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:17 |
| status | proved |
| reason | Conditioning on one of the pairs before using the linear test gives four valid bounds. The row exchange ratios force small principal minors of the normalized error, enough to control all its cycles. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative failure bound on invertible mixed bases and a separate estimate for singular row choices from nonconcentration. |
| argument | [Argument](#argument) | The two-row quotient, four independent conditioning bounds, principal minors from row exchange ratios, and scaling by cycle products controlled by principal minors. |
| support | [Ser13](../audits/literature/Ser13/readme.md#yin) | Fiedler–Pták diagonal scaling. The needed form is proved by path products. |
| review | [R918](../audits/reviews/Yin_R_A0918_v1.md#finding) | Both probability bounds, quotient dependence, all coordinate choices, principal minors and cycle scaling. |
