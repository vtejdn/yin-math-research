---
author: Yin
---

# Finite equations with observations on only part of the sites

## Finding

At 2026-12-16T01:06 UTC an isolated Codex reviewer for Yin checked the full [F0493 v1 candidate](../../claims/Yin_C_F0493_v1.md#decision-partial-candidate) dated 2026-12-16T01:03 UTC.
The reviewer took no part in proof development and formed the initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules without earlier review conclusions, strategy notes, development dialogue or proposer defenses.
The reviewer then checked the motivations, compared the relevant input reviews and verified the clarification about projecting the unobserved equations.

The construction proves (1), the kernel and recovery assertions and (2) simultaneously for all the stated subspaces and weights.
It supplies deterministic equations for a fixed pencil and \(\rho\).
This review makes no probabilistic inference or Task completion decision.

### Boundary and translates

At one regular sheet strict expansion excludes every shrunk subspace of the original tuple, including the whole space by fullness.
The fixed-law test with independent Gaussian matrices and planar upper laws gives an invertible evaluation at some finite size, also for singular drift.
Its determinant is consequently nonzero over \(F\), and taking \(q\) copies preserves invertibility.
Right multiplication on \(h\) row components is injective both over \(\mathbb C\) and over \(k=\mathbb C(z)\), with outputs in copies of \(Q\) for components in \(R(Q)\).
This proves the nonnegative boundary and the rank upper bound in (6).
The horizontal coefficient matrix has full row rank, giving finite-dimensional preimages for finite \(Q\).
Scaling commutes with the actions, and preservation of intersections with inclusion for sums gives the direction of (3).

Clearing the action denominators leaves \(s(m-d+1)\) independent inputs for an output space of dimension \(s(m+1)\) for \(m\ge d\).
The denominator needed to include a prescribed list cancels out of this count.
Hence the integer maximum exists, and enlargement preserves it once attained.
Adjacent translates overlap on \(z^i U_*b\), enough for constant boundary of the sums.
For (4) the stronger inclusion of \(z^i U'b\) in each intersection permits the minimum dimension test after scaling back.
Each strict addition costs at most \(h_*\) dimensions and lowers the boundary by at least one.
For (5) there are \(m+1\) polynomial coefficients and at most \(t\dim U_*\) scalar constraints.
Transcendence of \(z\) makes a nonzero solution invertible in \(F\), as needed to scale back.

### Two different ranks

The translates of a \(k\)-basis in \(Q_*\) are complex linearly independent through any finite degree.
Clearing denominators gives the matching upper growth rate.
The right inverse of the horizontal matrix writes each \(r\in R(Q_m)\) as \(\sum_j(rC_j)H_j\), including \(j=0\).
Thus translates of a fixed finite list span a space containing the input.
In coordinates adapted to \(R_\infty\) only \(\dim_k R_\infty\) coordinates survive, each with a fixed denominator and numerator degree at most \(m+O(1)\).
Since the complex dimensions differ by the constant \(b_*\), (6) follows.

Specialization preserves the two ranks and inclusions after finitely many exclusions.
The power basis change separates the sheets and a fixed nonzero noise entry stays nonzero on all of them after further finite exclusions.
The \(q\) row blocks become columns acted on by \(A_j^{\mathsf T}\).
In the equality case of amplification the input and target are the same space of all matrices with rows in one prescribed subspace.
The joint transpose noise image is full, also for \(q=1\), so noise alone spans this target.
The trace row becomes \(I_q\), forcing that row subspace to be full whenever the target contains it.

For several sheets both projection and restriction to its kernel preserve the coefficient inclusions.
The two nonnegative dimension differences add to zero, so each vanishes.
Noise therefore spans the projected target and contains the kernel part by induction.
These facts give the rank over \(k\), while a full single projection of the target gives a nonzero \(p\)-row minor over \(F\).
This allows correlations between the sheets.
The increasing union of the \(N_m\) spans \(Q_\infty\) over \(k\), so a basis can be selected from one \(N_{m_0}\).
Since \(z^i R(Q_{m_0})\subseteq R(Q_{m_0+i})\), its translates give at least \(r(m-m_0+1)\) independent rows for (8).

### Duality and weights

Complex linear duals give (1) in the indicated order, with \(u(b)=1\).
For one pencil an observation with coefficients \(\alpha_{di}\) on vectors \(y_d\) is obtained by taking \(x_i=\sum_d\alpha_{di}y_d\).
The kernel \(K=N_m^\circ\) is the annihilator of the noise span.
By the full \(F\)-span in (8), evaluation in \(K_F\) forces the original column to vanish.
A left inverse of \(\pi_{V_0}Y\) over \(F\) gives one for \(Y\) by composition, and the compact lifted sets bound both after removing poles.

For \(W=E^\circ\), the annihilator of the combined image equals \(R(W)\) because \(R(W)\subseteq R(Q_m)\).
Subtracting dimensions gives \(a(E)=\partial W-b_*\), and the rank of restriction to \(S_m\) is the codimension of \(S_m\cap W\) in \(S_m\).
Thus (4) excludes any noise kernel line in \(V_1\), and (5) gives \(\dim DK=\dim K\) once \(t\ge c_0\) and \(m\) is sufficiently large.
Deleting \(K\) preserves outgoing noise.
Projecting the entire receiving equation removes exactly \(\dim K\) dimensions from the combined image for \(U=E_0\oplus K\), since that image contains \(DK\).
This gives \(d_0\ge a(U)\) even if some incoming noise is projected away.

Indeed for \(F=k,\ q=g=1,\ A_0=z,\ A_1=1\), one can take \(U_*=\mathbb C,\ Q_*=\operatorname{span}\{1,z\}\).
Every nonzero finite row space has boundary at least one since it cannot be \(z\)-invariant, and consecutive powers attain one.
Here \(B_1\) is onto, \(\dim K=1\), and \(E_0=V_0,\ E_1=0\) gives \(d_0=-1\).

For the general pair the joint noise map on \(E_0\) is injective, so \(e_0/g\le d_1+e_1\).
Also \(e_1\le h_*d_1\) by (4), giving \(d_1>0\) for every nonzero pair and \(e_0\le g(h_*+1)d_1\).
The constants \(h_*,b_*,c_0\) precede the choice of \(t\), which precedes \(m\).
For \(\dim U\le t\), (5) applies to \(U\) and gives \(d_0\ge0\).
Otherwise \(e_0>t-c_0\) implies \(\rho d_1>b_*\), sufficient even for \(d_0=-b_*\).
This includes \(b_*=0\), either input zero and both endpoints of the weight interval.

### Source scope

The cited project inputs suffice.
I checked the Gaussian specialization against the [fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) and compared its [review](Yin_R_F0395_v2.md#finding) and the [evaluation review](Yin_R_F0492_v1.md#finding) at that interface.
I compared the transpose and equality arguments with the [expansion review](Yin_R_F0428_v1.md#finding) and used the [source check for F0423](Yin_R_F0427_v1.md#finding) for Hun74, V.6.15(i), pp. 287–288, applicable since the extension is finite in characteristic zero.
I did not re-audit the fixed-law proof or the original primitive element proof.
The finite list of multiples and the adaptive observation supply motivation only.
I found no outstanding source issue for this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Partial observation](../../claims/Yin_C_F0493_v1.md#statement) | All hypotheses and quantifiers, (1), recovery, uniformity, (2) and the clarified projection of the full equation. |
| [Finding](#finding) | [Finite row spaces](../../claims/Yin_C_F0493_v1.md#minimum) | Full argument starting with the invertible test, submodularity and uniform bound on minima. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_F0493_v1.md#saturation) | Minimum dimension and polynomial constraints for (4) and (5). |
| [Finding](#finding) | [Noise span](../../claims/Yin_C_F0493_v1.md#noise) | Growth, specialization, equality on sheets, both field ranks and (8). |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0493_v1.md#dual) | Dual maps, annihilators, projections, order of choices and strict gain. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Full coefficient image and strict growth for proper nonzero subspaces. |
| [Finding](#finding) | [Triangular arrays](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application only. |
| [Finding](#finding) | [Finite multiples](../../ledger/Yin_L_F0080_v14.md#tests) | Motivation for a common system only. |
| [Finding](#finding) | [Adaptive observations](../../claims/Yin_C_F0490_v1.md#density) | Coordinate interpolation as motivation only. |
| [Finding](#finding) | [Observation convention](../../claims/Yin_C_F0490_v1.md#statement) | Coefficient grouping for a single pencil only. |
| [Finding](#finding) | [Evaluation test](../../claims/Yin_C_F0488_v1.md#observable) | One fixed invertible evaluation over the extension. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Existence at one size for one fixed specialized tuple. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_F0423_v1.md#curve) | Regular evaluations, finite exclusions and compact lifts. |
| [Finding](#finding) | [Transpose](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose expansion and full noise images. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Dimension inequality and equality spaces for the transposed action on columns. |
