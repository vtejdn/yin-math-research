---
author: Yin
---

# Finite lists at paired cyclic poles and the necessary unpaired row

## Finding

At 2026-12-29T22:44 UTC I independently checked the full statement and argument of [C2473 through its initial decision](../../claims/Yin_C_A2473_v1.md#decision-initial), Git blob `cfaffb90d49a231fb6c1664c8269c8c1e29ef725`.
I was the reviewing agent in a separate context and took no part in developing the proof.
I read the fixed proposal first and then checked the cited arguments and their necessary inputs at the uses below.
I received no development discussion, defense or earlier finding on this proposal.
The finite list exclusion and both consequences follow under the stated hypotheses.

The ordinary case of C2283 applies to the affiliated units since \(0<|\lambda|\ne1\).
Its closure and formal lift apply because the two power subgroups intersect trivially and generate a noncyclic torsion-free group, and distinct conjugates of \(H\) meet trivially.
The principal parts use the same generator after conjugation.
At each phase, testing against the annihilator of the two second vectors forces the resulting first vector into the intersection of the lines on \(H,xH\), hence to zero.
At unpaired phases the separate nonzero second vectors force the corresponding first vectors onto their respective lines.
At paired phases in \(\Gamma\), the construction of C2305 works for every first vector \(t_\xi\), including zero.
Indeed, for \(q_\xi=k_\xi p_\xi\), the choices \(L e_1=t_\xi\) and \(F e_x=k_\xi^{-1}t_\xi\) give the same residues for \(L A\) and \(C x k(g)\) when \(k(\xi)=k_\xi c'(\xi)/a'(\xi)\).
Off \(\Gamma\) the corresponding first vectors vanish.
Cosetwise Laurent division therefore gives \(Lu\in Ra\) and \(C\gamma(h)\in R\).
The nonzero rows at the retained roots give \(b-a(v+F)\in Rc\) and \(\lambda d-c(u+L)\in Ra\), with the order of factors in (2).
These finite interpolations require no finite generating set for \(G\).

In the notation of C2473, regular expressions belong to \([W]\) and small ones to \(z[W]\).
I checked (5) using \(I=\lambda z P W\), \(J=\lambda z W Q\) and \(D=J P=z I Q=z P J\).
For \(u=0\) the first expression for \(D\) gives (6) directly.
Otherwise \(I C=(W A X_1+W E M)e\) is regular, so the two expressions for \(D A\) give \(uU-zUu\in z[W]\).
The interpolated multiplier at \(z=0\) is the indicator of \(u(s)\ne0\) on the roots of \(a\), independent of \(t\).
After division by \(a(s)\) the remainder at zero vanishes, so the coefficient of \(a(t)\) in the lift is divisible by \(z\).
This suffices since \(aU=\lambda z b W A\) while \(U a=I\) is only regular.

For \(v\ne0\), \(J C\in z[W]\) and the two expressions for \(D B\) give \(Vv-zvV\in[W]\).
On the selected right roots \(v(t)-zv(s)\) is invertible at zero, and \(cV=d W B,\ Vc=J\) control both division terms.
Thus \(V r\in[W]\), while \(v(1-r)\) is divisible by \(c\), giving \(D B(1-r)\in z[W]\).
The identity \(a D B r=z b V r\) and \(D B c=D\) give the two small terms in (7).
For \(D E\) the factor \(z\) comes from (5) if \(u=0\) and from \(z I(Q E)\) otherwise.
Consequently the next \(B\) component modulo \(z[W]\) is \(\delta u B_n v r\).
The left \(g\) and right \(h\) actions commute, so the annihilator modulo \(a(s),c(t)\) gives (8) at every fixed shift needed.

For \(v=u=0\), (9) makes \(D B\) regular and \(J C=D B-J A X\) then makes \(D C\) small.
At the next step (9) is small as well.
For \(v=0,\ u\ne0\), the second formula for \(D\) makes \(V_n=D E\) regular before the first formula is used on \(E M\).
In particular \(J E M=V_n-J A X_1\) requires no relation on \(Q E\).
Since \(a I E=\lambda z b W E\) and \(Lu\in Ra\), both \(a V_n M\) and \(L V_n M\) are small.
Equation (11) thus iterates on \(V_n M\) by the map \(Y\mapsto\delta u Y M\).
With scalar entries of \(M\), the annihilating polynomial on the finite-dimensional complex space of rows modulo \(a\) leaves only multiples of \(a V_n M\), even for singular \(M\).
Equation (11) transfers the resulting difference to \(V_{n+1}\), and (9) transfers it to \(B_{n+2}\), explaining both shifts in \(t^2p(t)\).

For the descent, the integral basis in C2281 (9) can use arbitrary coset representatives here.
The construction by successive quotients in [C2262 (5)](../../claims/Yin_C_A2262_v1.md#an-integral-module-for-adjoining-a-cyclic-inverse) uses malnormality and finite support, so the permutation actions and integral lifts apply to countable \(G\) without the length estimates.
The regular recurrence keeps the whole vector in the level of one sufficiently late vector.
In C2268 (8) each dilated shift cancels the scale of the preceding power of \(z\).
Subtracting the map at zero supplies one more factor of \(z\) in the remainder, and the constant map acts on \(f(\mathcal S)\mathcal W\) at the shifted index.
This uses only regularity and (8) of C2473, also for the extra columns.
On each level the one-step permutation bound and the fixed finite supports already obtained above it give an exponential rate independent of the difference order \(k\).
The finitely many translations for fixed \(k\) change only the prefactor in \(C_k C_0^n\alpha^{kn}\).
The original words use \(2n\) fixed factors followed by one fixed entry, with integral inverse operations even inside \(E\).
Including the shift coefficients therefore costs \(2n+O_k(1)\) powers of a common denominator in the multiplication matrices.
Both the linear growth rate of the degree bound and the exponential rate for recovering coefficients on the specialization disks are independent of \(k\).
All embeddings have \(|\sigma(\delta)|\le\alpha<1\), so for large fixed \(k\) the integer norm forces eventual vanishing uniformly in the coordinates.
The nonzero leading coefficient gives finite support for the next level, and the difference polynomials are nested by divisibility.
Multiplication by \(a\) on the right and evaluation give a scalar recurrence for \(Z_n\).
At any sufficiently late index this gives a nonzero polynomial on the unit \(PQ\), whose finite nonempty set of minimal polynomial roots cannot be invariant under scaling by \(\lambda\).

Relation (4) would give the forbidden list with the scalar shift matrix and its specified last column.
If the product had no nonzero unpaired row, choosing all paired phases would give \(u=v=0\) and the single entry \(C\) would suffice.
Reversing the pair for conjugate moduli below one interchanges the distinguished cosets and preserves proportionality, with the list conditions applied in the reversed order.
When \(u\) or \(v\) is nonzero the argument gives no general construction of a list from the pole data.
The general scaling question for conjugate directions and the determinant bounds of A0006 remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2473_v1.md#statement) | All admissible paired phase sets, finite list exclusion in the indicated orientation, (4) and the required nonzero unpaired product row. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2473_v1.md#argument) | Equations (2)–(11), all multiplier cases, extra columns, iterated differences, integral descent and contradiction. |
| [Finding](#finding) | [C2283](../../claims/Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, closure, lift and paired and unpaired principal parts for conjugate directions. |
| [Finding](#finding) | [C2305](../../claims/Yin_C_A2305_v1.md#decision-reviewed-conjugate-inverse-counts) | Three-input construction (3)–(5) and support restrictions for the enlarged choice of paired phases in a countable group. |
| [Finding](#finding) | [C2268](../../claims/Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Regular differences (7)–(8), specialization and descent with additional fixed columns, and the polynomial obstruction. |
| [Finding](#finding) | [C2281](../../claims/Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Formal integral basis (9), finite levels and permutation actions on the quotients without any length assumption. |
