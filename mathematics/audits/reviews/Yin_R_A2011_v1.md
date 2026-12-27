---
author: Yin
---

# Finite determination of support sizes for matrix orbits

## Finding

At 2026-12-27T07:08 UTC I independently checked the full statement and argument of [C2044 v1, initial decision](../../claims/Yin_C_A2044_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no role in developing the proof.
I formed my mathematical judgment from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs before checking the decision tables.
I received no proof discussion, defense or earlier verdict on this claim.

**The argument proves (1)–(4) with the stated constants.**
The support criterion applies even to singular complex matrices and arbitrary rectangular multipliers.
The logarithmic conclusions use the additional hypotheses in the statement.
They give a sufficient condition for the lower bound in the Task and leave open the existence of suitable multipliers for general integral matrices.

### The two alternatives in the induction

For \(b=0\) the time zero condition forces \(A=0\).
A zero output at any later time gives a zero tail, representable by an empty list.
For the separated case in (6), the interval from \(n-u\) through \(n\) lies entirely in the observed segment.
A common descendant after \(i\le u\) steps forces the initial labels to have distance at most \(2i\), even with inverse letters needed to retrace a path.
Consequently different components cannot cancel each other.
A path within one component between two ancestors can be taken to use at most \(b-1\) edges, bounding the distance between their descendants by \(2u(b-1)+2u=R\).
The two distant outputs therefore certify two parts that each survive to the end and hence at every earlier step.
Disjointness gives the bound \(b-1\) for each part throughout the required interval.
The later of their two starting times is at most \(n\) in the original sequence.
Taking the least common multiple of the periods costs at most \(u^2\), and the shifts on each refined residue are nonnegative.
The sum uses at most \(2u\) terms and a direct sum of invertible systems of dimension at most \(2u\).
All these quantities fit (6).

In the bounded diameter case the two relative supports each admit at most \(2^V\) choices and the relative step at most \(V\), so \(H\) suffices.
For a word of steps, consecutive row constraints restrict a linear domain in a space of dimension at most \(kb\).
Prepending steps can only restrict the possible inputs, and appending steps cannot increase image dimension.
Some actual row reaches a nonzero endpoint for every word in the nonempty interval.
If no repeated pair has the rank equality, the \(H^{f_j}+1\) blocks force a repeated pair whose entire intervening word, including both blocks, has rank at most \(d-j-1\).
Thus the \(f_d\) steps would have rank zero.

For a pair with equality, the image of the combined word lies in the second copy's output space \(E\) and has its full dimension.
The path between endpoints consequently maps a subspace of the first copy's identical \(E\) onto \(E\).
Finite dimension forces that domain to be all of \(E\) and the map to be invertible.
Every row at time \(t\) after translation belongs to \(E\), so each repetition satisfies all intermediate constraints.
The left translations compose in the order giving \(T_0w=z^{-1}wX^p\), whence \(xz^j T_0^j(x^{-1}Y_t)=Y_tX^{pj}\).
After the extra \(r\) steps the fixed relative support lies in \(x_t^{-1}x_{t+r}P_{t+r}\).
Writing \(xz^j=(xzx^{-1})^j x\) gives the claimed order of factors.
Cayley–Hamilton bounds the span of the powers of \(T_0\) by \(\dim E\le d\), and multiplication by \(T_0\) on this span is invertible.
All rows use the same powers, with their initial data entering only the linear functionals.
This proves the dimension bound independently of \(l\), and the binomial expansion on generalized eigenspaces gives nonzero exponential bases.

### Recovering the original bound

If two distinct pairs meet at \(0\le j<j+c<B\), multiplying the later label by the inverse of the earlier one on the right gives \(g_i^c=g_l^c\).
Distinct pairs with equal directions never meet.
Every residue modulo \(c\) thus loses at least one direction, retains an invertible system by taking \(T^c\), and has at least \(\lfloor B^a/c\rfloor\ge B^{a-1}\) initial observations.
The case of zero directions has no terms.

Otherwise at most \(L^2\) of the first \(B\) positions have a collision.
If every intervening or end interval had length below \(J\), the total would be at most \(L^2+(L^2+1)(J-1)<B\).
On \(J\) consecutive clean positions every product of one scalar entry from each of \(b+1\) different terms vanishes.
The tensor system has dimension at most \(L^{b+1}=J\) and its characteristic polynomial has nonzero constant coefficient.
Its recurrence propagates the zeros in both directions.
At any time, \(b+1\) nonzero matrices would give a nonzero such product by choosing entries at that time.
This yields the required bound even after collecting later collisions.
The last required index on a progression is at most \(t+pB^L-1<N(k,s,b)\).

### Determinant and sources

The second alternative of [C2043](../../claims/Yin_C_A2043_v1.md#statement) applies on \(t+pj\), using the positive exponents there and the fixed right label sets in (2).
It uses the recovered bound \(b\) on collected labels, independent of \(L\).
I checked the argument of C2043 at this use and its selected decision, which records independent coverage of both alternatives and the estimates.
I did not inspect the separate prior review tables or re-audit the transitive sources.
The stable kernel and radius conclusions follow with injective \(A\).
Equality of the first two kernels gives the singular logarithm comparison, and injectivity of \(X\) gives \(h=k\), hence \(kb-h=k(b-1)\).

For integral powers \(a\ge0\), \(q\ge1\), the new multiplier \(AX^a\) and \(X^q\) are injective in (4), and the latter has at most \(s^q\) labels.
I accept the logarithmic potential in Theorem 2.7 on pp. 7–8 and the [power formula](../literature/HS07/Yin_U002.md#powers-and-reciprocals) among Propositions 2.14–2.16 on pp. 15–18 at the statement and applicability depth recorded in HS07 U002.
The bounded operators satisfy the positive logarithm condition.
Injectivity removes any distinction between full and omitted singular logarithms, and multiplying the Brown probability and logarithm by \(k\) preserves the power formula.
Thus \(\mathcal P_G(X^q)=q\mathcal P_G(X)\) even in the extended sense, and \(\log\max(1,\|X^q\|)\le q\log\max(1,\|X\|)\) cancels the factor \(q\).
I found no missing substantive source input and did not recheck the original external proofs.

C2040 supplies the triangular \(X\) and its power expansion only.
The new \(A\) is injective since \(g-h\) vanishes on a Haar null diagonal of the torus, and \(X\) has invertible diagonal entries.
The upper right entries of \(AX\) and \(XA\) are \(g\) and \(g+1\).
The identity \(AX^n=\operatorname{diag}(g^n,h^n)A\) gives at most four labels, while the \(n\) off-diagonal monomials of \(X^n\) have degree \(n-1\) and are distinct from the two diagonal labels for \(n\ge1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2044_v1.md#statement) | All quantifiers, (1)–(4), the bounded expansion, kernel and radius conclusions, and limits of the determinant criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2044_v1.md#argument) | Full induction, constrained row maps, constants (5)–(9), collisions, recurrence, logarithmic applications and example. |
| [Finding](#finding) | [C2043 v1](../../claims/Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | Second alternative with the original collected bound, stabilization, radial domination and logarithm estimates for stable kernel or injectivity. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Logarithmic potential at zero and Brown pushforward by positive integer powers with summed trace for (4). |
| [Finding](#finding) | [C2040 example](../../claims/Yin_C_A2040_v1.md#a-multiplier-that-hides-linearly-many-terms) | Support for the triangular example and the count for the unweighted powers. The new noncommuting multiplier was checked directly. |
