---
author: Yin
---
# Independent review of absolute precision with one moving entry

## Finding

At 2027-01-02T05:48 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A3030_v1.md#statement) and [argument](../../claims/Yin_C_A3030_v1.md#argument) of C3030 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the specified inputs without development discussion or prior review conclusions about C3030.
Both assertions follow under the stated hypotheses, with a common \(a_0>0\) in (2) for the infinite targets.
The review checks the applications of the fixed upstream results below and all new deductions in C3030.
It does not independently reprove those upstream results or establish completion of A0006 v2.

### Input matrices and changes of variables

Taking \(g(j)=j\) in [C3024 (2)](../../claims/Yin_C_A3024_v1.md#a-single-entry) gives unbounded finite losses, since \(\mathrm t\log^-(M_j^*M_j)\ge -2\mathcal P(M_j)\).
The moving conjugate counts as one label, so the upper norm bound is uniform.
For the second summand [C1114 (1)](../../claims/Yin_C_A1114_v1.md#statement) supplies the required tail with torsion orders dividing two.
Under the rank failure, [C1396 (1)](../../claims/Yin_C_A1396_v1.md#statement) applies with central order one and \(\gamma=10^{-10}<10^{-9}\), with finite generation or finite presentation as appropriate.
The [free tree estimate](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) bounds the added Laplacian below by \(4-2\sqrt3\) for the free marking, while both trivial labels remove it exactly.

An involution average or [C3021](../../claims/Yin_C_A3021_v1.md#two-endpoint-masses) supplies a fixed rational expression with bounded inverse gates and both endpoint masses positive.
In the unrestricted torsion-free case the finite support of a rank witness suffices by right cosets.
Thus [C3029 (4)](../../claims/Yin_C_A3029_v1.md#integer-realization) applies to each of the \(h\) copies with uniform constants.
The [pair groups and shifts](../../claims/Yin_C_A3020_v1.md#putting-the-table-on-conjugates) use a marking of fixed length, with cyclic retractions for the joins and a free pair \(s,x\) admitting the indicated HNN extension.
As in [C3024](../../claims/Yin_C_A3024_v1.md#choosing-one-label-and-keeping-every-evaluation-invertible), no word test is needed for the embeddings.
The amalgams and HNN extension introduce no torsion orders, and torsion at an infinite cyclic shift lies in the base.
Products preserve both restrictions.
The embeddings preserve the summed regular trace by right cosets.

The [multiplication equations](../../claims/Yin_C_A3017_v1.md#a-single-entry) for inverse occurrences have pivot \(-y\), giving the asserted linear form with ordinary integer moving coefficients.
In the Gram expansion the quadratic term is \(B_1^*B_1\) and conjugation by \(d_0\) converts the adjoint cross term to forward occurrences.
Eliminating the auxiliary equations compares the squared norm forms in both directions by fixed factors, also after adding \(v\) times the squared input norm.
The same bounds on the variable change and its inverse work at \(v=0\).
Integrating the rescaled lower counts costs at most the matrix trace of the identity times the logarithm of the comparison factor, as in [C3029](../../claims/Yin_C_A3029_v1.md#the-two-auxiliary-groups-and-the-quadratic-form).
Identity blocks add zero, so (4) retains the factor two and the parameter \(\sqrt v\) uniformly without a lower bound for \(Y\).

### Absolute errors and the order of choices

For \(r\ge m\) the distinct shifts used in a cross term remain distinct modulo \(r\).
The estimate [C3024 (6)](../../claims/Yin_C_A3024_v1.md#one-occurrence-without-a-rational-projection) applies with \(r\) copies, and the original coefficients commute with the new factor.
Since \(S_0\ge T\) and \(S_0\ge K D_q I_D\), injectivity gives dense range of \(S_0^{1/2}\) and the form on that range extends with norm at most \(\delta=C_0/K\).
Its right translation invariance survives the extension.
For \(\delta<1/2\), the middle factor is invertible and its full log has absolute value at most \(-D\log(1-\delta)\le2D\delta\).
[C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives (6) by multiplication of bounded injective factors even when the ordinary determinant vanishes.

Write \(L=1-z^2+z^2t/K\) and \(U=\min(1,1-z^2+t)\).
For \(0\le t\le K\), one has \(-\log L\le 2z^2\) on \(z\le1/2\) and \(U/(4K)\le L\le U\) otherwise.
The latter comparison gives \(-\log U=\log^-(1-z^2+t)\) as the main loss.
Tonelli's theorem applies to these nonnegative losses and the sums in (4), with \(v=1-z^2\).
The errors in (7) use spectral mass \(D\) for \(T\) and the unnormalized restriction for \(\sigma_r\), giving exactly the bound \(2D\tau(q^2)+(D\log(4K)+C_1)\|\sigma_r\|\).
No subtraction of divergent integrals is needed.
After \(D,C_0,C_1\) are fixed one can choose \(K\), then increase \(r\), since \(\|\sigma_r\|\le4\tau(q^2)\to0\) while \(\sigma_r(\{0\})=\theta_1\theta_0^{r-1}>0\).

The final inverse pivots come only from the fixed expression for \(f\) in the separate factor.
Their finite log contributions and the row scalings are independent of every marking.
The [copy and sum equations](../../claims/Yin_C_A3017_v1.md#a-single-entry) add identity pivots and keep the two variables in \(w_0-yz_0\) distinct, with at most two copy equations and one use per copy.
Scalar blocks \(2\) add \(\log 2\) each within the same sparsity bound.
This fixes a nonnegative \(C_*\) and the entire formal template before any targets are chosen.
For each finite target a boundedly invertible \(Y\) makes the integrated loss finite and can make \(2h\theta_0^2\sigma_r(\{0\})\Phi_0(Y)\) arbitrarily large.
[C3029 (5)](../../claims/Yin_C_A3029_v1.md#filling-an-interval-up-to-bounded-error) therefore covers \(C_*-t_e\) after doubling, including zero.
Truncation of the summable series costs less than the remaining \(\varepsilon/3\).

### Infinite targets and the single finitely presented list

At the further marking, (2) for \(Y\) implies \(\Phi_0(Y)=\infty\) by integration.
The atom at zero and the exact boundary event give \(b_0=\infty\).
In [C3029 (7)](../../claims/Yin_C_A3029_v1.md#the-two-auxiliary-groups-and-the-quadratic-form) both incident edges at zero vanish on this event.
The normalized column \((1,y',z',y'z')^{\mathsf T}/2\) is an isometry intertwining \(Y\) with the isolated block, since the letters commute for \(0\in I_1\).
Its spectral contribution has weight \(\theta_0^2\).
Each solved graph retains dimension by its coordinate left inverse, so [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) transfers the count through the auxiliary systems.
Injectivity excludes zero at every step.
The mixed form vanishes when either argument lies in the one-eigenspace of \(q\), retaining another factor \(\theta_1\theta_0^{r-1}\).
The Gram step and fixed threshold dilations give a final threshold at most \(C e^{-2t}\le e^{-t}\) for all sufficiently large \(t\), uniformly at these indices.

The finite presentation assertion pairs every index of the boundedly invertible sequence with every \(h\)-tuple of finite subsets and adds the one further marking, without testing logarithms.
The complement of each finite subset in the nonnegative integers is decidable for the [coordinate law of C248 v2](../../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths).
The shift, lamp and product relations and the pair presentations are uniformly enumerable.
For source applicability I checked [Chi14, arXiv:1107.1489v4, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3), §§2.1–2.2, Definition 2.1 and Theorem 2.2.
I accept the theorem at its statement without auditing its proof.
The enumeration meets its recursive presentation hypothesis and the embedding preserves the set of nontrivial torsion orders.
Right cosets preserve the regular laws and inverse bounds.
This yields the target-independent list under the stronger presentation hypotheses, without prescribing its order.
I found no missing source input in the inspected applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3030 v1 statement](../../claims/Yin_C_A3030_v1.md#statement) | Both group settings, arbitrary target sequences, uniform precision, sparsity, tail and the separate finite presentation assertion. |
| [Finding](#finding) | [C3030 v1 argument](../../claims/Yin_C_A3030_v1.md#argument) | Entire proof including the upstream applications, both error estimates, auxiliary equations, subset choices, spectral transfers and recursive embedding. |
