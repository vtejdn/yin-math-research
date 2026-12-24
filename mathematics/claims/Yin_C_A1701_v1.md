---
author: Yin
---

# Uniform determinants from two coordinates with a common bound on the row condition number

It suffices to control the determinant on two specified coordinates of a kernel of dimension two.
All the input equations may have row Gram matrices arbitrarily close to the identity after a dyadic rescaling.
The extra coordinate allows an induction on matrix size to produce the common lower spectral bound needed before rescaling.
The estimate uses only one fixed finitely presented torsion-free group.

I obtained the induction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The [single coordinate in C1697](Yin_C_A1697_v1.md#statement) allowed the output gap to approach zero at fixed size and coefficient sum.

## Statement

Fix a finitely presented torsion-free group \(U\) containing all such groups, as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Fix any positive rational \(\delta\) and computable positive integer function \(\sigma(h)\to\infty\) with \(\sigma(h)=o(h)\).
Use the group trace summed on matrix diagonals, denoted \(\mathrm t\).
Use \(\mathcal P\) for the integral of the logarithm on the positive singular values in this trace.

For \(h\ge1,\ q=2^h\) take just the systems
\[
  L\in M_{m,m+2}(\mathbb ZU),\quad m\ge2\text{ a power of two},
  \qquad
   (1-2^{-\sigma(h)})q^2 I\le LL^*\le q^2 I,\qquad
          \#\{(i,j,g):L_{ij,g}\ne0\}\le q^\delta .                  \tag{1}
\]
Here the triples are the occupied group coefficients.
Let \(D\) denote the last two by two principal block of the kernel projection and test only injective \(D\).
Equivalently the first \(m\) columns of \(L\) give an injective square matrix.
The whole kernel projection has trace two.

The following are equivalent.

1. For integral square matrices on torsion-free groups, \(\mathcal P\) is bounded below at every bounded size and total absolute coefficient sum.
2. There are finite integers \(F(h)\ge0\) such that at every \(h\), for all tests (1),
   \[
                            -\mathrm t\log D\le F(h).                \tag{2}
   \]

The same equivalence holds for computable bounds.
It suffices in (2) to impose the bound for all \(h\) above any fixed starting point.
For the qualitative assertion, condition 1 is also equivalent to lower bounds on each fixed integral word matrix over all torsion-free markings.
In particular the test leaves open only the indicated bounds on two coordinates, with no independent rank or marked continuity hypothesis.

## Argument

### Necessity

Write \(L=[T\ \ E]\) with \(T\) square.
[C1699 (1)](Yin_C_A1699_v1.md#statement) proves the kernel assertions and gives
\[
              -\tfrac12\mathrm t\log D
                    \le m\log q-\mathcal P_U(T).
\]
Indeed \(T\) is injective with norm at most \(q\), and the inequality follows by integration of \(N_{D^{1/2}}(s)\le N_T(qs)\) against \(ds/s\) from zero to one.
Here \(N_X\) counts singular values in \([0,s]\) in summed trace.
By [C1700](Yin_C_A1700_v1.md#statement), \(\|T\|_{\ell^1}\le q^{1+\delta}\).
Also \(m\le q^\delta\) since all rows are nonzero.
Thus condition 1 suffices, effectively with any computable integer upper bound on the loss in condition 1.

### One lower size gives a common gap

Suppose (2) holds.
Construct a nonnegative integer bound \(B(k,l)\) for \(-\mathcal P_U(T)\) for every injective integral \(k\)-square matrix \(T\) on \(U\) with \(\|T\|_{\ell^1}\le l,\ l\ge1\).
Set \(B(0,l)=0\).
Let \(m\) be the least power of two at least \(\max(2,k)\) and put
\[
 A=(T/l)\oplus I_{m-k},\qquad
 M=2(k-1)l+B(k-1,l^2),\qquad s=2^{-4(1+M)} .
\]
Then \(A\) is an injective contraction and
\[
                              N_A(s)\le 3/2.                        \tag{3}
\]
For \(k=1\) the count is at most one.
For \(k\ge2\) take the first \(k-1\) rows \(T_0\) of \(T\).
The matrix \(J=T_0 T_0^*\) is injective since \(T^*\) is injective by finite trace and \(T_0^*\) is its restriction.
It has coefficient sum at most \(l^2\).
By induction
\[
      -\mathrm t\log(J/l^2)
        \le 2(k-1)\log l+B(k-1,l^2)\le M.
\]
Thus \(N_{J/l^2}(s^2)\le M/(2\log(1/s))\le1/2\).
The spectral space of \(TT^*/l^2\) at most \(s^2\) intersects the first \(k-1\) coordinates in dimension at least its dimension minus one.
On that intersection the form of \(J/l^2\) is at most \(s^2\) times the squared norm.
Its trace dimension is at most \(N_{J/l^2}(s^2)\) by comparison with the strictly higher space.
This proves (3) by polar decomposition and \(s<1\).

Take the two columns \(E\) of C1699 over two new free generators.
By (3) and [C1699 (2)](Yin_C_A1699_v1.md#statement) with \(\eta=1/2\),
\[
 K_0=[A\ \ E],\qquad
     K_0 K_0^*\ge\lambda I,\qquad
              \lambda=\frac{s^2}{36m^2}.
\]
Indeed \(\sqrt{1+1/(2m)}-1\ge1/(6m)\).
Hence \(K=mlK_0\) is integral with \(KK^*\ge\lambda I\) and
\[
              \|K\|_{\ell^1}\le ml(1+m-k)+2m^2l\le4m^2l
\]
by the dyadic word count in C1699.
The free product of \(U\) and the two-generator free group is again finitely presented and torsion-free by adjoining generators without relations and using cyclic reduction.
It embeds into \(U\), preserving the trace and gaps by the right coset decomposition.
Apply [C1700 (2)](Yin_C_A1700_v1.md#statement) with \(r=4m^2l\) and this \(\lambda\).
Take the first \(N\ge1\) passing its rational search with \(h\) above the specified starting point, using the least admissible \(d\) there.
The resulting \(L\) satisfies (1) with \(h\) depending only on the numerical inputs, and it has the kernel of \(K_0\).

### Closing the induction

By C1699 for \(K_0\) the last block \(D\) is injective and
\(N_A(\sqrt\lambda\,v)\le N_{D^{1/2}}(v)\) for \(0<v<1\).
Consequently
\[
 \begin{split}
   k\log l-\mathcal P_U(T)
       &=\int_0^1 N_A(u)\,\frac{du}{u}\\
       &\le m\log(1/\sqrt\lambda)-\tfrac12\mathrm t\log D\\
       &\le m\big(6m+4(1+M)\big)+F(h).
 \end{split}
\]
The first term in the upper bound covers \(\sqrt\lambda\le u\le1\) by total mass, and the remaining interval uses the last block.
The last line defines \(B(k,l)\), a finite recursion in \(k\) with all needed values of \(h\) determined before consulting \(F(h)\) at that stage.

By [C1397, part 3](Yin_C_A1397_v1.md#statement), failure of A0004 would give an injective integral matrix on \(U\) of logarithmic determinant \(-\infty\), excluded by this recursion.
Under A0004 the equality of infima there gives the bound \(-\max_{1\le k\le n} B(k,l)\) for every size at most \(n\) and coefficient sum at most \(l\) over all torsion-free groups, including singular matrices.
This proves sufficiency and the asserted effective transfer.

Finally a fixed word matrix has bounded size and coefficient sum under every marking.
Conversely at bounded sizes and coefficient sums one can replace each signed occurrence of a group element by a separate formal letter.
There are only finitely many resulting templates up to the enumeration of the letters.
Passing to the generated subgroup preserves the integral, so bounds on each template imply the qualitative uniform assertion.

## Current assessment

[Selected decision](#decision-reviewed-two-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:33 |
| status | open |
| reason | The dimension induction, common numerical inputs, effective transfer and unrestricted torsion-free conclusion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of uniform lower bounds to one bound per dyadic scale on injective principal blocks of size two for sparse integral systems with nearly orthogonal rows on one group, including effective transfer. |
| argument | [Argument](#argument) | Use the determinant bound one size below for a strict two-column spectral margin, precondition without changing the kernel and integrate the resulting spectral comparison. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Failure alternative and equality of infima in part 3. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Normalized spectral comparison, free columns and gap, dyadic occurrences and passage to overgroups. |
| dependency | [C1700](Yin_C_A1700_v1.md#decision-initial) | Uniform effective dyadic normalization of the rows and coefficient bound. |

### Decision reviewed-two-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:36 |
| status | proved |
| reason | I accept the proof after verifying the induction on the singular count, the common gap for the two added columns, the numerical recursion and the transfer including singular inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of uniform lower bounds to one bound per dyadic scale on injective principal blocks of size two for sparse integral systems with nearly orthogonal rows on one group, including effective transfer. |
| argument | [Argument](#argument) | Use the determinant bound one size below for a strict two-column spectral margin, precondition without changing the kernel and integrate the resulting spectral comparison. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Failure alternative and equality of infima in part 3. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Normalized spectral comparison, free columns and gap, dyadic occurrences and passage to overgroups. |
| dependency | [C1700](Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) | Uniform effective dyadic normalization of the rows and coefficient bound. |
| review | [R1661](../audits/reviews/Yin_R_A1661_v1.md#finding) | Full equivalence, restriction to sufficiently high scales, computable transfers, all cited interfaces and the comparison with C1697. |
