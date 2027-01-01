---
author: Yin
---
# Independent review of the normal square criterion in C2878

## Finding

At 2027-01-01T05:24 UTC an isolated agent who had no part in developing the proof reviewed the full statement and argument of C2878 v1 for Yin.
The agent received the A0006 v2 contract, the introduction and mathematics of C2878 v1 and the statement and argument of C2873 v1, without development discussions, assessments or prior findings on the proof.
The argument establishes the stated amenability implication using positivity alone and both logarithmic conclusions under the stated additional assumptions.

### Quotient and signed graph

Right cosets of \(K\) give copies of its regular operator with the same law at the identity.
For a fixed translation \(s\) and a section representative \(t\), writing \(st=t'z^d\) gives \(stz^l=t'z^{d+l}\) even when conjugation inverts \(z\).
The normalized interval vectors thus have squared translation error at most \(2|d|/(2N+1)\).
This proves the quotient form inequality on finite vectors and gives the same relative boundary estimate above each interior point of a quotient Følner set.

In the nonamenable quotient a repeated neighbor would give commutation with \(u\), or \(v^2\) or \(vuv\) in \(\langle u\rangle\), up to inversion of \(v\).
These give virtually abelian groups, so each of the four entries has magnitude one after rescaling.
For \(M\) on the compressed space, the diagonal of \((2I+M)(2I-M)(2I+M)\) is \(8-2\cdot4=0\) in the absence of triangles.
Positivity gives \(M^2=4I\) there, and expanding the middle projection gives (1).
At \(v^2\) cancellation requires \(\alpha=-1\) and a word with an odd number of \(u\)'s.
One occurrence makes the group cyclic.
With three occurrences and \(\epsilon=\delta\) one gets either the central relation \((uv)^3=v^3\) or \((uv^{-1})^3=v\).
In the first case killing \(v^3\) leaves three conjugate involutions or identities with product one, hence a finite abelian normal subgroup of index at most three.
The second case gives commutation.
For opposite signs \(w=v^\epsilon\) has \(w^4=1\) and \(w^2=u_0u_1u_0\).
Thus conjugation by \(w\) preserves the two-involution subgroup, which has index at most two.
Each case contradicts nonamenability.

### Triangles and the central parameter

Cycling the three moves absorbs the final coset ambiguity.
One \(u\) gives a cyclic group, two give \(u v^j u=v^{\pm1}\), and three with mixed signs give \(ucu=c^2\).
The last two force a normal cyclic subgroup of index at most two.
For either remaining order-three generator the path test works for both signs since geodesics have no chords and each edge has weight at least \(1/3\).
For \(C=UV\) this gives \(\|PRP\|\ge5/6\), contradicting the upper bound \(2/3\) when \(\alpha\beta=1\).
For \(\alpha\beta=-1\), the kernel of \(PR\) inside \(\operatorname{ran}R\) has trace at least \(1/6\).
For a nonzero \(f\) in this intersection the compression \(3RPR\) has zero quadratic form, so positivity forces \(X_0f=0\), giving \((\alpha U-I)Cf=0\).
Since \(C^2f=-f-Cf\), summing the three squared moduli gives the impossible nonzero summable invariant function.

For \(C=V\) the same path test excludes \(\beta=1\).
The nonzero power \(b^3=z^j\) excludes inversion of \(z\), so the central Fourier transform of C2873 applies.
The normalized fields still permute coordinates up to phases.
Consequently failure of the uniform angle bound would yield almost invariant probability vectors by taking squared moduli and then Følner sets by level sets.
The resulting uniform lower bound for \(P_\theta R_\theta P_\theta\) on \(\operatorname{ran}P_\theta\) gives strong continuity of \(Q_\theta\) by the uniformly convergent Neumann series in C2873.
At zero the closed range of \(RP\) has projection trace \(1/3\), so \(\operatorname{ran}(I-Q_0)=\operatorname{ran}(I-R)+\operatorname{ran}P\) and \(\tau_\Lambda(Q_0)=1/2-1/3\).
For either sign of \(j\) the scalar term divided by \(|\sin(j\theta/3)|\) tends to zero and the two operator limits have opposite signs.
Thus \(Q_0(V-V^{-1})Q_0=0\).
On \(\operatorname{ran}Q_0\), \((V-I)(V-V^{-1})=3V^2\), giving the preimage \(w+3f\) of \(3f\) under \(R\) in \(\ker(I+\alpha UV)\).
The angle bound gives injectivity there, so polar decomposition forces the eigenprojection trace \(1/6\) and order six for \(uv\).
With \(D_0=u\) and \(C=uv\) in the final group calculation of C2873, \((D_0C)^3=v^3=1\).
The relations at indices zero and three give \(v_1=v_2v_0=v_0v_2\) in that calculation, verifying the abelian subgroup of index at most six.

### Logarithm and sources

The cited passages of C2873 supply the claimed interfaces.
For amenable \(K\), injectivity and positivity make every finite principal compression positive definite, so integrality gives determinant at least one.
Lower truncation preserves this logarithmic inequality under moment convergence, and decreasing the cutoff gives the required probability-trace bound.
Equal absolute exponents at most two imply normality of the square subgroup.
For unequal absolute exponents the ratio character is well defined by infinite order and multiplicative by matching intermediate powers.
A prime valuation nonzero on \(|j/i|\) gives height zero on \(a\) and nonzero height on \(b\), so the lowest term is a single signed unit.
The mixed derivative in C2873 is nonnegative by trace cyclicity, and the circle comparison followed by the decreasing regularization limit gives \(2\mathcal P(X)\ge0\).
This use needs no two-term cyclic integral.
I found no missing source input in the inspected argument.
This review covers the cited applications of C2873, without a separate audit of its other results or references, and supplies no completion finding for the general matrix questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2878 v1 statement](../../claims/Yin_C_A2878_v1.md#statement) | All hypotheses, signs, generator interchanges, amenability and logarithmic assertions. |
| [Finding](#finding) | [C2878 v1 argument](../../claims/Yin_C_A2878_v1.md#argument) | Entire proof including the graph alternatives, central fibers and exponent cases. |
| [Finding](#finding) | [C2873 v1 statement](../../claims/Yin_C_A2873_v1.md#statement) | Trace convention, generator assumptions and infinite abelianization implication. |
| [Finding](#finding) | [C2873 v1 argument](../../claims/Yin_C_A2873_v1.md#argument) | Character and Følner comparisons, order-three path bound, central transform, angle estimate, trace and quotient calculation as used in C2878. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scalar normalization and limits of the restricted conclusions. |
