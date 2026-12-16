---
author: Yin
---

# Independent review of the determinant after two projections

## Finding

At 2026-12-16T02:01 UTC I independently checked the [F0505 v1 candidate](../../claims/Yin_C_F0505_v1.md#decision-complement-candidate) dated 2026-12-16T01:59 UTC for Yin.
I was an isolated Codex reviewer with no role in developing the proof.
I formed the initial findings from the statement, argument, necessary mathematical inputs, Task and applicable rules before consulting the prior assessment and review evidence for the inputs.
I received no strategy notes, development dialogue or proposer defenses.
The argument proves the inverse assertion, (1), (2), the singular value comparison and (3) under the stated hypotheses.
The plane tests remain hypotheses and the conclusion controls a sum.
This review establishes no probabilistic assertion or Task completion.

### Complement and prescribed columns

Elimination gives \(\det M=\det H\det L\), so \(L\) is invertible.
The inclusion \(LV\subseteq W\) gives \(L^*J\subseteq V^\perp\) of dimension \(d-a\), hence \(\dim X=N-d\).
For \(w\in W^\perp\) the decomposition \(L^{-1}w=v+x\) gives \(Lx=w-Lv\perp J\).
Thus \(Cw=x\in X\) and \(TCw=w\) because \(\pi_{W^\perp}K=0\).
This proves bijectivity and the inverse formula.

In the stated orthogonal splittings, expanding along the first column block and then the middle row block leaves exactly \(T\).
The two removed factors have absolute determinants \(\operatorname{vol}(L|_V)\) and \(\operatorname{vol}(L^*|_J)\).
Eliminating \(H\) in each prescribed minor and rotating the rows of \(W\) gives
\[
 |\Delta_I|=|\det H|\operatorname{vol}(L|_V)|\det Q_{:,I}|,
 \qquad Q=J^*LV_0
\]
with orthonormal basis columns for \(J\).
In the multilinear expansion of \(\det(QQ^*)\), repeated column choices vanish and the permutations of each set \(I\) contribute \(|\det Q_{:,I}|^2\).
Since \(V_0V_0^*\) fixes \(L^*J\), this Gram determinant is \(\operatorname{vol}(L^*|_J)^2\).
This verifies (1) also for \(k=0\), \(a=0\) or \(a=d\), including \(d=0\).

### Uniform area bound

All factors used to select columns and rows in \(\Delta_I\) are constant in \(z\).
For entry degree at most \(D_0\), each determinant therefore has degree at most \(D_0(k+d)\) in the fixed list.
The varying orthogonal splittings enter only the pointwise identity.
By the finite exceptional set property in F0423, field invertibility gives numerical invertibility almost everywhere on every sheet.
The containments also amount to vanishing entries of fixed projections of \(PV\) and \(K\), so almost everywhere vanishing forces field identities.
Equation (1) therefore rules out an identically zero family of minors.

Apply F0423 (1) with this degree allowance and choose \(b_0\) to be the log of its common normalization before choosing the compact set or measurable sheet.
It may depend on the matrix data.
The logarithm of the Euclidean norm exceeds the log maximum by at most \(\tfrac12\log\binom{N-a}{d-a}\), which costs at most this amount times the area of \(E\).
This gives (2) with no coefficient bound and also shows measurability of the absolute determinant of \(T\) off the exceptional set.

### Singular values and the joint volume

Restriction and orthogonal projection can only decrease each descending singular value of \(L^{-1}\), giving \(c_i\le\ell_i\) through \(N-d\).
In the graph construction \(G^*R=I\) and \(R^*R=(I+KK^*)^{-1}\), so the singular values of \(RK\) are \(t/\sqrt{1+t^2}\) for singular values \(t\) of \(K\).
This proves \(\|A\|\le m\).
On \(\mathcal G\), \(A^{-1}=L^{-1}[I,P]-[0,I]\).
Truncating \(L^{-1}\) to rank \(i-1\) in this expression gives an approximation with error at most \(m/s_i(L)+1\), yielding the stated positive log bound.
These identities use neither the affine dependence nor the polynomial norm bound of the application in F0448.

For \(\delta=e^{-\ell_j+u_j}<1/2\), the alternative \(\ell_j\le u_j\) is impossible and projection of the test plane onto \(V\) has minimum stretch at least \(\sqrt{1-\delta^2}\).
In particular \(j-p\le a\).
For each unit vector \(y\) in the original test plane, \(\|A\pi_Vy\|\le\|RLy\|+m\operatorname{dist}(y,V)\le(1+m)\delta\).
Normalizing the projection and using the minimum over planes of the maximum stretch gives the claimed lower bound for \(\alpha_{j-p}\).
For \(\delta\ge1/2\) the lower bound is nonpositive even for the zero extension.
The planes for different \(j\) need no compatibility.

For \(w\in W^\perp\), \(Gw=(w,0)\) and \(G^*AV=LV\subseteq W\), so the two selected orthonormal lists are mutually orthogonal.
The first images span a subspace \(U\subseteq V\).
Factoring their volume out leaves the volume of the remaining images projected onto \(U^\perp\).
Further projection onto \(V^\perp\) contracts that volume and yields precisely the selected \(Cw\), since \(A^{-1}Gw=L^{-1}w\) for these \(w\).
Thus the selected product is a lower bound even with fewer than \(h-p\) or \(h\) expanding directions.
The exterior norm for the actual list length is the product of that many largest singular values of \(A^{-1}\).
Taking positive logs permits padding up to \(2h-p\le N\), including an empty list, so
\[
 \sum_{i=1}^{h-p}\alpha_i+\sum_{i=1}^{h}c_i
 \le \sum_{i=1}^{2h-p}\ell_i+(2h-p)\log(1+m).
\]
Subtracting the lower bounds cancels \(\ell_{p+1},\ldots,\ell_h\), and the remaining tail has at most \(h-p\) terms bounded by \(\ell_{h+1}\).
The error is at most
\[
 (2h-p)\log(1+m)+(h-p)\log(2+2m)
 \le 3h\log(4+4\|P\|).
\]
This proves (3), including \(p=0\), \(p=h\), and equality in either size restriction.

### Source scope

I checked the area estimate against the [adopted argument](../../claims/Yin_C_F0423_v1.md#decision-branches-reviewed) and used the [existing independent finding](Yin_R_F0427_v1.md#finding) at its recorded scope for the field and area inputs.
I did not repeat its external source inspections.
I checked the graph identities directly and the elementary determinant and singular value calculations above.
I found no missing substantive source input.
Axis A supplies the motivation only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0505_v1.md#statement) | Full inverse, determinant, area and singular value assertions, including all size restrictions and alternatives. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_F0505_v1.md#volume) | Complete proof of the inverse, (1) and (2), including the fixed family and sheet quantifiers. |
| [Finding](#finding) | [Joint volume](../../claims/Yin_C_F0505_v1.md#packing) | Singular value comparison, graph bounds, projection of each plane, exterior power and subtraction in (3). |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0423_v1.md#statement) | Formula (1) for finite nonempty families on measurable sheets with common normalization. |
| [Finding](#finding) | [Field](../../claims/Yin_C_F0423_v1.md#curve) | Exceptional sets of nonzero field elements across all sheets. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0423_v1.md#basis) | Degree allowance and coefficient normalization before sheet and region choices. |
| [Finding](#finding) | [Area argument](../../claims/Yin_C_F0423_v1.md#propagation) | Integral control uniform in family size and measurable selections. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0448_v1.md#proof) | Pointwise graph normalization and inverse only, with the actual norm of \(P\). |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Context for the deterministic comparison only. |
