---
author: Yin
---

# Independent review of the Gaussian tests for an inverse without transpose symmetry

## Finding

At 2026-12-26T17:43 UTC I reviewed the complete statement and argument of [Yin_C_F0640_v1](../../claims/Yin_C_F0640_v1.md#statement), dated 2026-12-26T17:33, as an isolated agent working for Yin.
I took no part in development and received the fixed candidate, its listed inputs and the indicated Task context without development discussions, author defenses or prior findings.

**Verdict.** The proof establishes both implications for every final **orthogonal** projection in the [declared scope](../../claims/Yin_C_F0640_v1.md#decision-gaussian-candidate), including projections selected after all the draws.
I found no missing mathematical step in this scope.
The probability estimate concerns failure of the implication at a given matrix and level.
It gives neither the probability of passing the tests nor a Brown measure convergence result.

### Why orthogonality matters

The statement as reviewed says “all projections” where the decision specifies orthogonal projections.
I recommend making the adjective explicit there because the broader reading is false.
Take \(A=\Pi_0=I\), \(\tau=1\) and \(d\ge 2(r+3)+2\).
Choose two real orthonormal vectors \(x,z\) orthogonal to the real and imaginary parts of \(g,f_0,p_1,\ldots,p_{r+1}\).
Then \(\Pi=x(x+t z)^{\mathsf T}\), for real \(t\), is idempotent and kills every tested vector since \(T(f,h)\) belongs to the span of \(f,g\).
The singular cutoff holds, but \(\|Z\|=1+t^2\) is unrestricted.
In the declared scope, contraction and \(\Pi\Pi_0=\Pi\) both hold.

### Simultaneous control at arbitrarily small scale

Write \(\gamma=g_1\) and \(b=n/(\log n)^4\).
As in the candidate, \(\lesssim\) permits a factor \(e^{O(\gamma)}\).
Condition on the data before the last draws, including the family, \(R\) and the positive scale \(a\).
For a unit direction the Gaussian coordinate has density bounded by \(n/\pi\), and coordinates on orthonormal directions are independent.
The norm cutoff costs less than any inverse power by the scalar tails and \(d\le cn\), even after summing over all the draws.
Use the small ball probabilities before intersecting with this cutoff.

For \(s_h(PR)>ae^\gamma\) a passing probe needs \(h\) small coordinates.
The logarithm of the union bound is at most
\[
 c_1 n\log n+\log L+h\log n-2h\gamma,
\]
which is at most \(-h\gamma\) eventually.
If \(d<h\) this exceptional case is empty.
For each remaining \(P\) fix the truncation \(PR=R_0+R_1\) before the draws.
On the right support of \(R_0\) the net and subset bound has logarithm at most
\[
 c_1 n\log n+2h\log(1+4n e^\gamma)+L\log 2
             +\tfrac L2\log(4n)-L\gamma=-(1+o(1))L\gamma .
\]
The net error in a pairing is at most \(e^{-\gamma}/2\).
These two estimates allow every witness subset and every eligible choice of a single \(P\) from its witnesses.

Fix such a choice after the draws.
For each passing \(j\), even if \(P_j\ne P\),
\[
 \Pi R_0 q_j=\Pi P_jR q_j-\Pi R_1q_j,\qquad
 \|\Pi R_0q_j\|\le a(1+ne^\gamma).
\]
If \(\Pi R_0\ne0\), its leading right singular vector belongs to \(\operatorname{ran}R_0^*\).
The simultaneous net estimate detects that vector in the passing subset, giving \(\|\Pi R_0\|\le ae^{3\gamma}\).
Adding the tail gives (4), also for zero truncation.
Every error here is proportional to \(a\), and the proof never conditions on a successful list of projections.

### Scalar bounds and the first singular direction

For \(N=1\) contraction suffices directly.
Assume henceforth \(N>1\).
The two successive scalar tests for each bilinear pairing in (5) cost at most \(2n^{-23}\) per nonzero matrix.
The fresh transpose pairing uses a conjugated unit direction.
Polarization of the symmetric form on \(x+y,x-y\) for unit \(x,y\) gives the required diagonal coefficient since \(\|x+y\|^2+\|x-y\|^2=4\).
After conditioning on the other coordinates, the two root disks together cost at most \(4n^{-23}\), even for a repeated root.
Zero \(B\) or \(C\) requires no corresponding lower bound.

For \(m=\min(d,r+1)\), the square matrix of the first \(m\) probes on the chosen right directions has inverse norm at most \(n^{12}\) except with probability at most \(m^2 n^{-23}\).
Indeed a smaller least stretch than \(n^{-12}\) forces a column within \(\sqrt m\,n^{-12}\) of the others' span.
Matching a unit input uses coefficients of total absolute value at most \(\sqrt m\,n^{12}\).
The unmatched part contributes at most \((1+\sqrt m\,n^{13})e^{3b}\le e^{4b}\) after projection, and vanishes if \(m=d\).
Adding the rank-one term to a rank-\(r\) approximation of \(\Pi_0 A\) verifies the cutoff for the modified matrix.
Both choices precede the probes, and matching proves (6) for every subsequent \(\Pi\).

For \(\|C\|<e^{-\gamma}N\) the two diagonal coefficients relative to \(|u'|\) are at most \(n^{26}e^{-\gamma}=o(1)\).
Adding the norm inequalities gives \(\|\Pi Af_0\|+\|\Pi v\|\le 4n^{24}H\) eventually.
Testing \(p_j\) against \(f_0\) and applying (6) then bounds \(\|Z\|\) for both signs.

In the other regime \(|u|\ge n^{-24}e^{-\gamma}N\).
Subtracting the multiple of \(\Pi(w+\tau v)\) from the \(h_0\) test leaves \(2\tau(h_0^{\mathsf T}Bg)\Pi v\), giving (7) when \(\|B\|\ge1\).
Otherwise \(\alpha\le nN\) suffices.
Since \(g^{\mathsf T}A=v^{\mathsf T}\), the \(p_j,g\) tests give exactly the sign in (8).
For the plus sign \(2\Pi v=\Pi(w+v)-2\Pi Bg\) gives \(\alpha\lesssim D\), hence \(\alpha^2/|u|\lesssim1\) by (7).
For the minus sign the compressed correction is symmetric of rank at most one, so \(s_2(Z)\le e^{5b}\) and \(\|Z-Z^{\mathsf T}\|\le2e^{5b}\).

### The alternating plane determinant

Direct expansion gives \(U(q)=2uCq-(vv^{\mathsf T}+ww^{\mathsf T})q\).
Since \((Bg)^{\mathsf T}q=-g^{\mathsf T}Bq\), the residual term after \(2uRq\) has the stated plus sign.
Its projected norm is at most \(2n^2HD\) by (2).
The scale \((1+2n^2)HD/|u|\) is fixed before the last draws, so (4) gives (9) without the additive error of (6).

Write \(\Pi C\Pi^{\mathsf T}=K+W\) with \(W=\Pi R\Pi^{\mathsf T}\).
Since \(\Pi Cg=\Pi v+\Pi(w-v)/2\), the \(g,g\) test gives \(\|\Pi Cg\|\lesssim1+\alpha\).
Thus the rank-one term \(K=(\Pi Cg)(\Pi Cg)^{\mathsf T}/u\) satisfies
\[
 \|K\|\|W\|\lesssim \frac{1+\alpha}{N}
               \left(\frac D N+\frac{\alpha D}N\right)\lesssim1
\]
by (7), \(D\le N\) and \(\alpha\le nN\).
For any two unit columns the column map has norm at most \(\sqrt2\), so the symmetric determinant is bounded by \(8\|K\|\|W\|+4\|W\|^2\).
No linear independence of the columns is required.
The skew determinant adds separately in dimension two and has modulus at most \(4e^{10b}\).
This proves (3) since \(\gamma=o(b)\).
The summed failure probabilities are \(O(n^{-12})\) uniformly in the initial data.

### Sources and limits

I checked the cited Gaussian and determinant arguments at the interfaces below.
In particular the coefficient argument for \(K_1\) works for arbitrary \(Z\) independently of the block realization used elsewhere in that result.
Writing a nonzero admissible skew matrix as \(t(xy^{\mathsf T}-yx^{\mathsf T})\) in an orthonormal image frame gives \(|t|\le1\).
The linear coefficient in the determinant is bounded by \(\|Z-Z^{\mathsf T}\|\) and the quadratic coefficient is the plane determinant, so \(K_1(Z)\le3K_*(Z)\).
I found no unresolved source requirement for these steps.
The compatibility example and the earlier filtered comparison supply context only.
This review covers neither their wider results nor completion of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0640_v1.md#statement) | Both signs, the conditional need for (2), and simultaneous orthogonal projections under the declared sampling order. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0640_v1.md#argument) | Whole proof, including (4) at arbitrary positive scale and the probability estimates. |
| [Finding](#finding) | [Bilinear tests](../../claims/Yin_C_F0640_v1.md#first) | Scalar lower bounds, matching, both size regimes and (7)–(8). |
| [Finding](#finding) | [Second direction](../../claims/Yin_C_F0640_v1.md#plane) | Sign of the residual, (9) and the determinant estimate. |
| [Finding](#finding) | [Gaussian projection](../../claims/Yin_C_F0633_v1.md#sketch) | Matching in (9) for an adaptive output projection, with the modified cutoff and failure rate checked here. |
| [Finding](#finding) | [Column distances](../../claims/Yin_C_F0624_v1.md#pencil) | Square circular Gaussian inverse bound at variance \(1/n\). |
| [Finding](#finding) | [Rank-two skew maximum](../../claims/Yin_C_F0544_v1.md#statement) | Formula (2) and the coefficient bound \(K_1\le3K_*\) for arbitrary \(Z\). |
| [Finding](#finding) | [Compatible case](../../claims/Yin_C_F0638_v1.md#statement) | Role of the kernel compatibility hypothesis in (1) only. |
| [Finding](#finding) | [Filtered comparison](../../claims/Yin_C_F0632_v1.md#transfer) | Source of the comparison idea only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the pseudoinverse question relative to the conditional matrix estimate. |
