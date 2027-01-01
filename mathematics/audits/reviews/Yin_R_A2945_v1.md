---
author: Yin
---

# Independent review of the tree extension preserving the singular law

## Finding

At 2027-01-01T20:43 UTC an isolated agent who had no part in developing the proof reviewed the full statement and argument of C2955 v1 for Yin.
The agent received the fixed mathematics, the A0006 v2 contract and the cited mathematical inputs, without development discussions, defenses, assessments or earlier review findings.
The proof establishes all three assertions and the signed-position variant, including singular and nonnormal inputs.
No mathematical gap was found.

### Coefficient spaces

The free letters exclude reduced cycles, and the orientation toward an end gives each child exactly one parent.
With \(v=r+1,\ d=r-1,\ e=v-1\), averaging the \(d\) child rows inverts the copying map and has norm at most \(d^{-1/p}\).
The other term in \(D\) sums disjoint sets of \(e\) children, so \(\|LS\|\le d^{-1/p}e^{1-1/p}\), including \(1/d\) at \(p=1\).
This bound and the bound with \(d,e\) exchanged are largest at \(p_0\).
For \(p_0=m/n<2\) the strict inequalities reduce to \(d^n>e^{m-n}\) and \(e^n>d^{m-n}\), which hold eventually since \(n>m-n\) and \(d/e\to1\).
Thus the two geometric inverses have bounds \(1/\alpha,1/\beta\) on the whole interval.
The left inverse for \(D^*\) acts first when undoing \(D^*D\), and the independent cyclic inverse costs at most \(1/(J-2)\).
The row and column sums give the same bound \(b\) for \(T\) and \(T^*\) by summing the weighted Hölder estimates over all individual indices.
For either perturbation the final inverse has norm at most \(1/((J-2)\alpha\beta-b)<1\).
Strict lower approximations to the positive constants suffice to choose \(J\).
All series agree on coefficients across exponents, since the partial sums agree on finite inputs and evaluation at each coordinate is continuous.
For compositions this agreement extends by finite truncation on the intersection of the spaces.

### Spectral decomposition and integral restrictions

The two parts of \(D^*\) on Hilbert space have respective norm ratio \(\sqrt e\) and upper bound \(\sqrt d\), giving \(DD^*\ge\lambda I\).
Polar decomposition therefore assigns summed trace \(r\) to the support of \(D^*D\), leaving trace \(v-r=1\) on its kernel.
Both projections reduce the two summands of \(H\) and their adjoints.
The kernel block is a nonzero amplification of \(T\) with trace multiplier one.
On the other block the positive term has lower bound \((J-2)\lambda>b+1\), so geometric inversion survives either perturbation and the least singular value exceeds one.
The \(r\) products in each of \(v\) positions per row or column give the bound \(rv(J+2)+b\).
This proves the law, nullity and invertibility assertions and bounds the extra log integral in \([0,rk\log B]\), including when \(T=0\) or \(\mathcal P(T)=-\infty\).
Independence of \(k\) concerns the degree and operator norm bounds, while the summed trace correction scales with \(k\).

With the two prescribed cyclic values zero, the equations at \(1,2,\ldots\) and \(0,-1,\ldots\) determine disjoint sets of values and exhaust the equations, using only integer operations.
In the rooted forest the parent terms are the fields at the unique preceding vertices.
At each step at least one child is available and no other parent assigns it a value.
The two successive equations give \(CDf=z\) and \(D^*z+T_0f=y\).
Every coordinate uses finitely many earlier coordinates at strictly smaller depth, also for \(T^*\), so the construction works over every abelian group.
For a finite column set \(S\) of \(H\) and its touched rows \(U\), the section \(R\) of \(H^*\) gives \((H^*)_{S,U}R_{U,S}=I_S\).
Transposing gives an integral left inverse for \(H_{U,S}\), and interchanging orientations proves the other case.

### Fixed positions and source scope

The four-regular tree estimate applies to the free factor on its own orbits.
Each vertex contributes three parent weights \(1/\sqrt3\) and one child weight \(\sqrt3\), giving \(\|W\|\le2\sqrt3\).
Parity fixes the root and reverses \(W\), hence \(2\tau\log\Lambda=\tau\log(16-W^2)\ge\log4\).
The direct product gives \(|T'|=|T|\otimes\Lambda\) in the corresponding factor order.
The bounded logarithm on \([1/2,8]\) contributes exactly \(\mu_T((0,\infty))\tau\log\Lambda\) on the positive part, with no subtraction of infinite integrals.
Swapping the two lists of four labels implements a negative occurrence and identical pairs fill empty positions.
The padded list can use \(8kb\) positions per row or column for the input part, while the actual bound after removing padding is \(8b\).

The local arguments in C2865 and C1483 supply the required estimates directly.
The normalized zero atom in C2865 is consistent with the summed kernel trace after multiplication by \(r+v\).
The source locators there and in C1483 identify the corresponding attributions to BGVM20, §3.1, p. 10, and Kes59, Theorem 3, p. 347.
I found no missing source input for this proof and did not independently audit those original papers.
The [injective comparison](../../claims/Yin_C_A2764_v1.md#left-inverses) allows a different inverse at each \(p<2\), and the [earlier signed slots](../../claims/Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots) use a cyclic multiplier with no positive lower bound.
These comparisons supply context only.
This finding covers neither a subsequent cubic construction nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2955 v1 statement](../../claims/Yin_C_A2955_v1.md#statement) | All quantifiers, both orientations, trace and degree bounds, and the variant with fixed signs and positions. |
| [Finding](#finding) | [C2955 v1 argument](../../claims/Yin_C_A2955_v1.md#argument) | Entire proof including the coefficient inverses, reducing projections, integral sections, finite restrictions and product law. |
| [Finding](#finding) | [C2865 v1 incidence estimates](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) | Forest, child counts, Hilbert gap and kernel trace with column count \(v\). |
| [Finding](#finding) | [C2865 v1 lifting](../../claims/Yin_C_A2865_v1.md#lifting-by-signed-copies) | Rooted equations (6) underlying the new recursion. |
| [Finding](#finding) | [C1483 v1 free tree estimate](../../claims/Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) | The four-regular tree quadratic form estimate only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, logarithm and scope of the lower-bound questions. |
