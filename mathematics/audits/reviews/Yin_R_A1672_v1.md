---
author: Yin
---

# Growth of nonzero coefficient words and periodic cycle returns

## Finding

At 2026-12-24T16:41 UTC I independently checked the full statement and argument submitted with the [initial decision](../../claims/Yin_C_A1712_v1.md#decision-initial) of 24 December 2026.
I was a separate reviewing agent with no role in developing the proof.
I received the fixed proposal and applicable rules in isolation, without prior findings, development discussions or defenses.
The proof establishes all the stated conclusions.

On a nonzero irreducible quotient, the trivial common kernel gives left extension and the spanning images give right extension.
The orbit spans of a nonzero rational image vector start in dimension one and cannot stabilize before dimension \(d\).
Thus the bridge length is at most \(d-1\), and fixed prefix and suffix lengths recover both words regardless of bridge length.
In the strictly increasing case, (2) with \(l=2d-1\) at least doubles the count at each increment \(3d-2\), starting with \(a_{2d-1}\ge 2d\).
The resulting length \(m(3d-2)-(d-1)\) is at most \(m(3n-2)\).
Monotonicity is needed only on the quotient, where every surviving word also survives upstairs.

Equality gives a single cycle because each vertex has both degrees one and each bridge gives a directed walk.
Equality at length zero leaves just one possible word at every length.
For \(k\ge1\), if a length \(k\) product \(D_u\) acts nontrivially on \(V_j\), its unique length \(k\) continuation must be \(w_j\).
Each such product therefore isolates at most one summand in a linear relation, and successive left extensions detect every nonzero vector.
This proves directness even with repeated letters.
Each target has only one possible incoming space, so spanning of the images gives surjectivity and cyclicity forces equal dimensions.

The starting position and the times, labels and destinations of the block changes recover the whole path and word.
The displayed sum therefore bounds all nonzero terms, including terms that cancel.
Bounding each summand inside the sum by \((qn)^{n-1}(k+1)^{n-1}\) gives the claimed \(B_k\), also for \(n=1\) and \(k=0\).
This covers zero diagonal families and gives the single finite comparison since \(2^m\) eventually exceeds the polynomial threshold.
The proposed basis enumeration tests only finitely many exact rational conditions at each basis.

For the map \(\Phi\) in (1), expansion gives \(\Phi^k(I)=\sum_{|w|=k}M_w^*M_w\).
The Jordan bound on its trace controls both the integral word count and each product norm.
It passes to the powers of a return by taking a fixed diagonal quotient and restriction at lengths \(mp\).
Rationality gives full lattices on the flag quotients and cycle spaces, and a return preserves the resulting lattice.
Propagation of an invariant subspace proves rational irreducibility of the return.
The determinant bound and separability then give unit spectral moduli and diagonalizability, so the integral powers range over a finite set and invertibility gives finite order.

Conversely, returns from different starting spaces are conjugate by the transitions.
Bounded uninterrupted products and at most \(n-1\) changes give a uniform term bound.
The sum of squared product norms is bounded by the square of the sum of term norms up to a fixed basis constant.
Positivity bounds \(\|\Phi^k\|\) by \(2\|\Phi^k(I)\|\) in operator norm by splitting a contraction into its two self-adjoint parts.
The polynomial trace bound thus forces spectral radius at most one.

The proposal includes no separate examples or cited mathematical dependencies.
The finite-order step proves the relevant case of the root-of-unity criterion for algebraic integers directly.
Identification of a precise source for attribution to Kronecker remains outside this isolated input set.
This finding covers the coefficient matrices alone and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1712_v1.md#statement) | All three equivalent conditions, growth gap at every specified length, finite test and integral spectral radius equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1712_v1.md#argument) | Entire proof including the bridge estimate, cycle and direct sum construction, path count, basis search, quotient lattices and both norm implications. |
