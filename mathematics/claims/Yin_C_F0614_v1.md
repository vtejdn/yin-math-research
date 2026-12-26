---
author: Yin
---

# Moore–Penrose evaluation on every dimension for fixed finite-variance Wigner laws

<a id="statement"></a>
## A fixed rational realization

Use the [fixed independent Hermitian Wigner model](Yin_C_F0604_v1.md#statement), including all finite-variance centered diagonal laws and all upper laws with mean zero and variance one.
Use an arbitrary coupling across sizes and fix compatible affine blocks \(D,C,B,Q\) with \(D,Q\) square of orders \(m,q\ge1\).
In a finite von Neumann algebra with a faithful normal tracial state take freely independent standard semicirculars \(s\) and assume \(Q(s)\) injective.
Write
\[
 R_N=D(W^{(N)})-C(W^{(N)})Q(W^{(N)})^\dagger B(W^{(N)}),\qquad
 R=D(s)-C(s)Q(s)^{-1}B(s),\qquad
 M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix}.
\]
The finite inverse uses the Moore–Penrose convention at this denominator of this realization.
The free inverse is affiliated.
The conclusion concerns the [rational evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

Use normalized channel traces for free logarithmic determinants \(\ell\).
Let \(\mu\) be the Brown probability of \(R\) and \(\nu_N\) the empirical probability of \(R_N\), assigning weight \(1/(mN)\) to each eigenvalue with algebraic multiplicity.
Then almost surely on a single event through all sizes,
\[
 \begin{split}
 U_{\nu_N}(z)=\frac{\log|\det(R_N-zI)|}{mN}
        &\longrightarrow U_\mu(z)=\ell(R-zI)
                   &&\text{for almost every }z
                       \text{ and in every finite }L^v_{\rm loc},\quad v\ge1,\\
           \int f\,d\nu_N&\longrightarrow\int f\,d\mu
                   &&\text{for all continuous }f
                        \text{ with }|f(y)|\le C_f(1+\log^+|y|)^r,
                        \quad 0<r<\infty .
 \end{split}                                                            \tag{1}
\]
In particular the weak limit and the weak limit of the mean empirical probabilities both hold.
Also \(\|R_N\|\le N^{C_0}\) eventually for a deterministic \(C_0\).
These claims include singular odd sizes and impose no atomless component.
They concern one fixed realization and one coupling at a time.
They give no general positive moment assertion for the local norm errors.

More precisely let \(k\) be the [odd minimum](Yin_C_F0612_v1.md#statement) for \(Q\).
For a fixed \(z\) with \(M_z\) nonshrunk, on even sizes the limit of \(U_{\nu_N}(z)\) is almost surely \(U_\mu(z)\), finite.
On odd sizes the same holds if some admissible odd tuple \(Y\) with \(\dim\ker Q(Y)=k\) has Moore–Penrose output avoiding \(z\).
In this case, almost surely eventually along odd sizes, writing \(W\) for the first \(n=N-1\) sites at the ambient normalization,
\[
       \left|\log|\det(R_N-zI)|
       -\big(\log|\det M_z(W)|-\log|\det Q(W)|\big)\right|
                                    \le C_z\log N .                     \tag{2}
\]
If there is no such tuple, the finite logarithm on odd sizes is \(-\infty\) almost surely eventually.
When \(M_z\) has a shrunk subspace the extended limit is \(-\infty\) through all sizes almost surely.
All the exceptional levels outside the first case with a witness lie in a finite set and are testable at finite sizes as described below.
These are separate assertions for fixed levels, with no uniform pointwise event claimed.

<a id="argument"></a>
## An identity for positive singular products

The [affiliated Schur identity](Yin_C_F0394_v1.md#proof) gives finite \(\ell(Q(s))\), a Brown probability with finite positive log moment, and
\[
               m U_\mu(z)=(m+q)\ell(M_z(s))-q\,\ell(Q(s)).             \tag{3}
\]
A shrunk subspace for \(Q\) would contradict its free injectivity.
Apply the [exact nullity and positive singular law](Yin_C_F0610_v1.md#statement) to \(Q\).
Its actual nullity is \(k\) eventually on odd sizes and zero eventually on even sizes.
Equation (3) and the [ordinary fixed-law theorem](Yin_C_F0385_v17.md#statement) give the even assertion at a fixed nonshrunk level.

Use the two [affine matrices and border identity](Yin_C_F0599_v1.md#border)
\[
   A_E=\begin{pmatrix}Q^*&0&E\\-I&Q&0\\0&-I&Q^*\end{pmatrix},
   \qquad
   H_E(z)=\begin{pmatrix}
        Q^*&0&0&E\\0&D-z&C&0\\-I&B&Q&0\\0&0&-I&Q^*
   \end{pmatrix}.
\]
Here \(E\) now denotes a border of size \(qN\).
For any square matrix \(T\) put \(d_+(T)=\prod_{s_i(T)>0}s_i(T)\).
The following identities hold for every finite substitution, writing \(R_N\) for its Moore–Penrose output and \(k'\) for the actual nullity of \(Q\),
\[
 \begin{split}
 \dim\ker A_0&=k',\\
 \dim\ker H_0(z)&=k'+\dim\ker(R_N-z),\\
 |\det(R_N-z)|&=\frac{d_+(H_0(z))}{d_+(A_0)}
                        \quad\text{if }z\notin\operatorname{spec}R_N .
 \end{split}                                                          \tag{4}
\]
Indeed both unbordered matrices kill \(\ker Q^*\) in their last column group and their adjoints kill \(\ker Q\) in the first row group.
Let \(E\) be an isometry from \(\ker Q^*\) onto \(\ker Q\), extended by zero on the perpendicular space.
Each bordered matrix is the orthogonal sum in suitable input and output bases of this isometry and the restriction of the unbordered matrix between the corresponding orthogonal complements.
Hence its nullity is the original nullity minus \(k'\), and if invertible its determinant modulus is the original positive singular product.
The cited border calculation gives \(\det A_E\ne0\) and identifies the Schur complement of \(A_E\) in \(H_E(z)\) with \(R_N-z\).
Eliminating \(A_E\) preserves the nullity and gives \(\det H_E(z)=\det A_E\,\det(R_N-z)\).
This proves (4), also when \(k'=0\).

<a id="exceptional"></a>
## Exceptional levels

Suppose \(M_z\) has no shrunk subspace.
Then \(A_0,H_0(z)\) have none either, by simultaneous invertible even substitutions on the diagonal blocks \(Q^*, Q, M_z\).
Indeed the ordinary theorem gives such substitutions at all sufficiently large even sizes since the same sample can be used for both \(Q,M_z\).
The minimum nullity of \(A_0\) on admissible odd tuples is \(k\) by (4).
The minimum for \(H_0(z)\) is at least \(k\), with equality exactly when there is a witness as in the statement, again by (4).
These are the fixed-law algebraic spaces for all three pencils, so the [finite test](Yin_C_F0612_v1.md#statement) applies to each of them.
If there is no witness, the almost sure eventual attainment of \(k\) for \(Q\) forces \(\det(R_N-z)=0\) eventually on odd sizes.

If \(M_z\) has a shrunk subspace, a domain of dimension \(a\) whose joint image has dimension below \(a\) gives rank loss at least \(N\) after tensoring with the site space.
Deleting the first column group and the last row group of \(H_0(z)\) leaves \(M_z\) with zero padding.
Hence \(\dim\ker H_0(z)\ge N\).
Since \(k'\le q\) almost surely eventually, (4) gives the finite logarithm \(-\infty\) eventually.
The free logarithm is \(-\infty\) by (3) and the ordinary theorem.

To locate all exceptions choose any regular even substitution for \(Q\) and any minimum odd substitution for \(Q\).
Outside the two finite output spectra, the first makes \(M_z\) regular and the second gives the witness.
At the finitely many remaining levels, existence of a shrunk subspace is a finite test of subspace inclusions over the coefficient field with complex unknowns, equivalently real polynomial equalities and inequalities.
For example one may use orthogonal projections with prescribed integer traces and require every coefficient to map one range into the other.
For the remaining nonshrunk levels compare the two minimum nullities just identified.
All tests here use exact parameters, with the [finite witness construction](Yin_C_F0612_v1.md#argument) allowing a terminating search for the auxiliary regular even substitutions.

<a id="comparison"></a>
## Comparing the full sample with its even prefix

Now let \(M_z\) be nonshrunk and take a witness for this level.
Apply the exact nullity and positive singular law to \(P=A_0,H_0(z)\).
Their actual odd nullities are both \(k\) almost surely eventually, so (4) applies and \(R_N\) avoids \(z\).
For \(P\) of order \(p\),
\[
             \log d_+(P(W^{(N)}))=\log|\det P(W)|+O(\log N).           \tag{5}
\]
For this, the [prefix result at the original normalization](Yin_C_F0604_v1.md#statement) bounds the inverse norm of \(P(W)\) by a power of \(N\) eventually.
The full pseudoinverse has the same type of bound.
The matrices themselves have polynomial norm almost surely eventually since the expected squared Frobenius norm of each input is \(O(N)\), and a threshold \(N^2\) for the norm gives a summable failure bound.
This also gives the claimed polynomial bound on \(R_N\).

Pad \(P(W)\) by \(p\) zeros.
Its difference from the full evaluation has rank at most \(2p\), so the counts above each singular threshold differ by at most \(2p\) by restricting to the kernel of the difference in the singular minimax principle.
All nonzero values on both sides are eventually in \([N^{-C},N^C]\).
Integrate the count difference against \(dt/t\) over that interval and account for the difference of ranks times the log of its lower endpoint.
This proves (5).
Subtract the two comparisons (5) using (4).
The two diagonal copies of \(Q(W)^*\) cancel in the prefix determinants by triangularity, giving (2).
Dividing by \(mN\) and using the prefix limits for \(M_z,Q\) with \(n/N\to1\) gives \(U_\mu(z)\) by (3).

<a id="plane"></a>
## Passing to the plane and to logarithmic tests

Fubini on integer disks gives almost sure convergence at almost every level on one event.
The finite maps are measurable on rank strata and the free logarithms are measurable by truncation.
The [centered potential argument](Yin_C_F0394_v3.md#proof) then gives every finite local power and weak convergence.
Indeed the kernels \(\log|z-y|-\log^+|y|\) are bounded uniformly in \(y\) in every finite disk \(L^v\).
Convergence in area measure to a finite almost everywhere function first bounds the subtracted constants.
A larger power now gives convergence in the required norm, after which the distributional Laplacian and the probability mass of the limit give weak convergence.
Bounded convergence gives the weak mean assertion.

For \(Q^\dagger\) every positive power of the positive singular logarithms has bounded normalized sum on this event after intersecting with the events of the positive singular law.
Indeed use the negative logarithm on the nonzero singular values of \(Q\), with zero contribution at the kernel.
For affine blocks the same bound follows from the [sample power estimate](Yin_C_F0393_v1.md#paths) on each input.
The [singular sum and product inequalities](Yin_C_F0187_v32.md#triangular) give the bound for \(R_N\), using zero padding for rectangular factors and counting each doubled index at most twice.
The exterior-power argument in the centered potential proof bounds the sums of the largest positive eigenvalue logarithms by the corresponding singular sums.
Integrating the excess above each threshold gives the same inequality for every power at least one.
A countable choice of larger integer powers therefore gives uniform integrability of every finite power and the corresponding finite free integrals by weak convergence and truncation.
This proves (1) simultaneously for the stated tests.

## Current assessment

[Selected decision](#decision-all-sizes-reviewed)

## Assessment history

### Decision all-sizes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:10 |
| status | open |
| reason | The two unbordered positive singular products, the finite-level classification and the all-size conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moore–Penrose limit](#statement) | All-size limits for fixed laws, ordinary potentials, logarithmic tests, fixed levels and quantitative comparison. |
| argument | [Positive singular products](#argument) | Whole proof, starting with the exact identities for arbitrary finite substitutions. |
| support | [Exceptions](#exceptional) | Finite levels and minimum rank tests on odd sizes. |
| support | [Prefix](#comparison) | Logarithmic cost on the positive singular values and bound on the output norm. |
| support | [Planar limit](#plane) | Fubini, centered powers, continuous tests and weak mean limit. |
| dependency | [prefix result at the original normalization](Yin_C_F0604_v1.md#statement) | Input convention, determinant and inverse estimates on the even prefix. |
| support | [rational evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question about Moore–Penrose spectra on singular samples. |
| dependency | [finite test](Yin_C_F0612_v1.md#statement) | Admissible substitution spaces and minimum odd nullity for the three pencils. |
| dependency | [affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Free inverse and logarithms with channel weights. |
| dependency | [exact nullity and positive singular law](Yin_C_F0610_v1.md#statement) | Actual odd minimum nullity, polynomial bound and all logarithmic singular moments at fixed laws. |
| dependency | [ordinary fixed-law theorem](Yin_C_F0385_v17.md#statement) | Even invertibility and logarithms, including the free rank test. |
| dependency | [affine matrices and border identity](Yin_C_F0599_v1.md#border) | Affine matrices, cubic inverse formula and Schur complement for an isometric border. |
| dependency | [finite witness construction](Yin_C_F0612_v1.md#argument) | Terminating search for the auxiliary even size. |
| dependency | [centered potential argument](Yin_C_F0394_v3.md#proof) | Local powers and weak convergence, followed by eigenvalue comparison via exterior powers. |
| dependency | [sample power estimate](Yin_C_F0393_v1.md#paths) | Positive singular powers on each input. |
| dependency | [singular sum and product inequalities](Yin_C_F0187_v32.md#triangular) | Transfer to all blocks and to the final output. |

### Decision all-sizes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:17 |
| status | proved |
| reason | The independent review verifies the isometric border on both orthogonal complements, the minimum rank test at each level, the polynomial cost of a single added site and the normalized logarithmic limits. The conclusion includes odd singular sizes without any moment assumption beyond those of the fixed model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moore–Penrose limit](#statement) | All-size limits for fixed laws, ordinary potentials, logarithmic tests, fixed levels and quantitative comparison. |
| argument | [Positive singular products](#argument) | Whole proof, starting with the exact identities for arbitrary finite substitutions. |
| support | [Exceptions](#exceptional) | Finite levels and minimum rank tests on odd sizes. |
| support | [Prefix](#comparison) | Logarithmic cost on the positive singular values and bound on the output norm. |
| support | [Planar limit](#plane) | Fubini, centered powers, continuous tests and weak mean limit. |
| dependency | [prefix result at the original normalization](Yin_C_F0604_v1.md#statement) | Input convention, determinant and inverse estimates on the even prefix. |
| support | [rational evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question about Moore–Penrose spectra on singular samples. |
| dependency | [finite test](Yin_C_F0612_v1.md#statement) | Admissible substitution spaces and minimum odd nullity for the three pencils. |
| dependency | [affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Free inverse and logarithms with channel weights. |
| dependency | [exact nullity and positive singular law](Yin_C_F0610_v1.md#statement) | Actual odd minimum nullity, polynomial bound and all logarithmic singular moments at fixed laws. |
| dependency | [ordinary fixed-law theorem](Yin_C_F0385_v17.md#statement) | Even invertibility and logarithms, including the free rank test. |
| dependency | [affine matrices and border identity](Yin_C_F0599_v1.md#border) | Affine matrices, cubic inverse formula and Schur complement for an isometric border. |
| dependency | [finite witness construction](Yin_C_F0612_v1.md#argument) | Terminating search for the auxiliary even size. |
| dependency | [centered potential argument](Yin_C_F0394_v3.md#proof) | Local powers and weak convergence, followed by eigenvalue comparison via exterior powers. |
| dependency | [sample power estimate](Yin_C_F0393_v1.md#paths) | Positive singular powers on each input. |
| dependency | [singular sum and product inequalities](Yin_C_F0187_v32.md#triangular) | Transfer to all blocks and to the final output. |
| review | [Independent review](../audits/reviews/Yin_R_F0619_v1.md#finding) | Independent review of the all-size Moore–Penrose Brown theorem for a fixed affine realization at fixed laws. |
