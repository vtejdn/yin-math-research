---
author: Yin
---

# Removing variable coordinate exceptions from a family of approximate eigenvectors

<a id="statement"></a>
## A common subspace for many spectral regions

Write \(\mathbb C^F\) for the coordinate subspace on a set of sites \(F\subset[n]\).
Let \(X\) be a complex \(n\)-square matrix, fix \(S\subset[n]\), and suppose
\[
             \|X|_{\mathbb C^{S^c}}\|\le n^B
\]
for fixed \(B\ge1\).
For some integer \(1\le m\le n\), and \(c>0\), suppose for every \(J\subset S^c\), \(1\le l\le m,\ l\le|J|\le4l\), that
\[
         \|\pi_{F^c} XZ\|_{\rm HS}^2\ge c l\, u_l(Z;J)^2,\qquad
                           F=S\cup J .                                 \tag{1}
\]
Here \(Z\) is any matrix of vectors supported on \(F\), \(u_l\) is the \(l\)-th largest row norm on \(J\), and \(\pi_{F^c}\) is coordinate restriction.

Consider any family of triples \((z,v,\epsilon)\) with \(|z|\le R,\ v\in\mathbb C^n,\ \epsilon\ge0\).
Suppose there is a single \(J\subset S^c\) of size at most \(m\) and a single subspace \(V\) of dimension at most \(d\) for which every triple satisfies
\[
             \|(X-zI)v\|\le\epsilon,\qquad
               \operatorname{dist}(v,\mathbb C^{S\cup J}+V)\le\epsilon. \tag{2}
\]
Then there is a single \(V'\) of dimension at most \(3(1+|J|)^{\log_4 3}d\) such that
\[
               \operatorname{dist}(v,\mathbb C^S+V')
                            \le e^{C(\log n)^2}\epsilon                \tag{3}
\]
for every triple, for \(n\ge2\) and \(C\) depending only on \(B,c,R\).
There is no bound on \(\|v\|\) or the entries of \(X\) in columns on \(S\).

Thus if there are at most \((\log n)^A\) families for fixed \(A\), with the same \(X,S,m,c\) but possibly different \(J,V\), each with \(d\le n^{1/10}\), one can take a single common \(V'\) of dimension \(o(n)\) in (3) by adding their subspaces.
The loss of precision in (3) is negligible on scales \(e^{-t}\) with \(t\ge n/(\log n)^A\).
The estimate is for the [planar convergence problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="inverse"></a>
## Using the exterior rows before reducing the exceptions

For \(J\ne\varnothing\) take \(l=\lceil |J|/4\rceil\) in (1).
As a map from \(\mathbb C^F\) to \(\mathbb C^{F^c}\), set
\[
               H=X_{F^c,F},\qquad P=H^\dagger,\qquad
                       Q=\pi_{\ker H},
\]
where the dagger is the Moore–Penrose inverse and \(Q\) is orthogonal projection.
Zero-extend their output vectors to \(\mathbb C^n\).
Apply (1) with columns \([P,\ aQ]\), \(a>0\).
Since \(HP\) is an orthogonal projection, the left side is at most \(n\).
There is a fixed \(J'\subset J\) of size less than \(l\) such that
\[
                \|P_i\|\le\sqrt{n/(cl)},\qquad Q_i=0
                                            \quad (i\in J\setminus J'), \tag{4}
\]
where subscripts denote rows.
Indeed take \(a\) large enough that every nonzero row of \(aQ\) on \(J\) exceeds this threshold.
Include in \(J'\) the rows of the concatenation exceeding the threshold.
This handles even arbitrarily large inverse norms.

Let \(V_0=\pi_{F^c} V\), viewed as a subspace on \(F^c\), and put
\[
                   W=V_0+X_{F^c,F^c}V_0 .
\]
For every triple (2) gives
\[
             \operatorname{dist}(H v_F,W)
                                \le (1+n^B+R)\epsilon .
\]
This follows on restricting the residual to \(F^c\) and using \(\operatorname{dist}(v_{F^c},V_0)\le\epsilon\).
On \(F\) one has \(v_F=P H v_F+Q v_F\).
By (4) one can now use \(J'\) in place of \(J\) and the subspace \(V_0+P W\), extending by zero, in place of \(V\).
In (2) the tolerance for each triple need only be multiplied by
\[
                     1+n(1+n^B+R)/\sqrt c .
\]
Indeed the norm of the restricted inverse on \(J\setminus J'\) is bounded by its Hilbert–Schmidt norm there, at most \(n/\sqrt c\).
No conditioning of the inverse on the remaining sites is needed.

The dimension has increased by at most a factor of three and \(|J'|\le |J|/4\).
Iterate until the set is empty, in at most \(1+\log_4 |J|\) steps for nonempty \(J\).
This proves (3), also immediately true if \(J\) starts empty.
Since \(\log_4 3+1/10<1\), the assertion about many families follows.

<a id="random"></a>
## The common set for a complex Wigner sum

In the [independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc), let \(X=\sum c_j W_j\), with fixed complex coefficients and \(\sum |c_j|^2=1\).
Use \(m=\lfloor\theta n\rfloor\) for any sufficiently small fixed \(\theta>0\).
With probability one eventually, (1) and the norm hypothesis hold with \(B=3\) and some fixed \(c>0\), for a set \(S\) of size at most \(2m\) containing the sites where \(|X_{ii}|>1\).
It can also contain **any** prescribed initial set of size at most \(m/2\) which already contains all sites with any \(|W_{j,ii}|>1\) or \(|X_{ii}|>1\).
One may choose that initial set on the full sample.

Indeed use the [common exterior estimate (2)](Yin_C_F0399_v1.md#proof) with \(Y_j=c_j Z\).
The row norm in that estimate equals the row norm in (1).
The first term in its left side vanishes for the indicated supports.
For the initial set assertion, in the proof there the simultaneous estimates on supports up to \(6m\) hold with exponentially small failure before the enlargement.
The contradiction at the first crossing of \(m\) added sites uses only those estimates, inclusion of the large diagonal sites and the size bound \(m/2\) on the initial set.
In particular the total size there is at most \(m/2+5m\).
It works on the same event for all such initial sets.
The size of the required diagonal set is \(o(n)\) almost surely by (D-trunc) and concentration, using \(|X_{ii}|^2\le\sum_j |W_{j,ii}|^2\).
The zero-diagonal part has norm at most \(n^2\) eventually almost surely by its expected squared Hilbert–Schmidt norm \(n-1\), Markov and summability.
This proves the required bound on the complement of \(S\).

## Current assessment

[Selected decision](#decision-exceptions-reviewed)

## Assessment history

### Decision exceptions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:01 |
| status | open |
| reason | Applying the exterior inequality to both the inverse and its kernel projection reduces the varying exceptions while preserving one common set. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variable coordinate exceptions](#statement) | A uniform error and dimension estimate, also over many different families. |
| argument | [Reduction by a factor of four](#inverse) | Full argument including arbitrarily large lifts on the common axes. |
| support | [Application to Wigner sums](#random) | The exterior estimate with a possibly data-dependent initial set. |
| dependency | [Planar convergence problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application to the affine case. |
| dependency | [Independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Input assumptions and scale conventions. |
| dependency | [Common exterior estimate (2)](Yin_C_F0399_v1.md#proof) | Simultaneous exterior test and its construction on all small supports. |

### Decision exceptions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:04 |
| status | proved |
| reason | The exterior bound controls the same inverse rows and forces the kernel projection to vanish there. Independent inspection also confirms that the initial set may use the sample. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variable coordinate exceptions](#statement) | A uniform error and dimension estimate, also over many different families. |
| argument | [Reduction by a factor of four](#inverse) | Full argument including arbitrarily large lifts on the common axes. |
| support | [Application to Wigner sums](#random) | The exterior estimate with a possibly data-dependent initial set. |
| dependency | [Planar convergence problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application to the affine case. |
| dependency | [Independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Input assumptions and scale conventions. |
| dependency | [Common exterior estimate (2)](Yin_C_F0399_v1.md#proof) | Simultaneous exterior test and its construction on all small supports. |
| review | [Independent review](../audits/reviews/Yin_R_F0438_v1.md#finding) | All deterministic estimates and the Wigner application, with the enlargement allowed to depend on the initial set. |
