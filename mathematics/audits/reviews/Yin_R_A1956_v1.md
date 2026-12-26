---
author: Yin
---

# Independent review of the inverse norms recovering the negative logarithmic integral

## Finding

At 2026-12-26T18:32 UTC I found the full [statement](../../claims/Yin_C_A1989_v1.md#statement) and [argument](../../claims/Yin_C_A1989_v1.md#argument) of [C1989 v1](../../claims/Yin_C_A1989_v1.md#decision-initial) correct, including both choices of the starting row and the case \(L=\infty\).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my finding from the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the two direct mathematical inputs, without development dialogue, drafts or prior findings on C1989.
I then checked the selected decisions and review coverage of the two inputs.

### The first invertible Gram matrix

In a reduced word in the entries of \(W\), cancellation between opposite signs would require equal suffixes or equal prefixes in \(t,u\).
Either equality would force adjacent inverse entries.
Combining adjacent \(v\)'s of the same sign cannot remove the intervening nontrivial words at sign changes.
Thus each set of \(rn\) entries gives free generators, free also from \(G\).
Passing from their free product with \(G\) to \(\Gamma\) gives orthogonal copies of the regular action on right cosets, preserving the lower bounds and the group trace.

For \(r>m\nu\) I applied [C397 (2)–(3)](../../claims/Yin_C_A0397_v1.md#statement) with coefficient group \(G\), \(rn\) letters, \(n\) inputs and \(n+r\) outputs.
For \(Z=Y\) or \(Y^m\) the constant coefficient is the column with blocks \(Z,0\), and the free coefficients have one matrix unit each in the bottom block.
On the separate copies of any nonzero scalar space \(V\), one nonzero coordinate functional gives all \(r\) bottom directions.
The top rank is at least \(\dim V-m\nu\) since the two positive powers have the same kernel of trace \(m\nu\).
The strict criterion therefore applies to bounded coefficients.
For fixed \(m\), iterating (3) on a putative approximate kernel gives \(Y^m x_1\to0\) and \(W_r x_1\to0\), hence \(x_1\to0\) and then all components tend to zero.
This step needs no bound uniform in \(m\).
For \(r<m\nu\), restricting \(W_r\) to \(\ker Y\) leaves kernel trace at least \(m\nu-r\).
This proves (4) without deciding the equality case, including the possibility of a first index zero.
Both prescriptions consequently give \(m\nu+1+i\le r_i\le m\nu+2+i\le N\) once the equivalence of lower norms at zero is checked below.

### Quantiles and polynomial factors

The function \(h(t)=\mu_A((0,e^{-t}))\) decreases to zero and is right continuous by continuity of measure from below as the argument decreases to \(t\).
Thus \(h(b(v))\le v\) and \(b(v)>t\) exactly when \(v<h(t)\).
Integration of the nonnegative indicators gives \(\int_0^k b=L\) even when this integral diverges.
The open cut in \(h\) excludes a possible atom at the threshold.
The corresponding cut of \(Y\) including zero has trace \(m\nu+m h(t)\).
For \(t<b((i+2)/m)\), \(t\ge0\), this exceeds \(r_i\), so a unit vector in the cut killed by \(W_{r_i}\) exists by the same rank bound.
Its exact iterates give output norm at most \(e^{-2mt}\) on input norm at least one.
Taking the supremum in \(t\) proves the lower estimate, with the zero quantile covered by \(\log^+\).

At the upper cut \(s_0=e^{-b(v_i)}>0\) the projection \(\pi\) belongs to \(M_n(\mathcal N(G))\) and its trace \(d\) satisfies \(r_i-1-d\ge\delta\).
In [C773 (3)](../../claims/Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) the noncancelling parts have orthogonal ranges within each row and squared lower bound \(r_i-1\).
The cancelling part restricted to \(\pi\) has norm at most \(\sqrt d\), since compression between distinct inverse initial letters vanishes and the diagonal contributions sum to at most \(\sum_j\tau_G(\pi_{jj})I\).
Rationalizing the difference of square roots gives the required \(\delta/(2\sqrt N)\).
On \(1-\pi\), backward substitution sums at most \(m\) inverse powers of norm at most \(s_0^{-2m}\).
Subtracting the contribution of this part to the first free rows costs at most \(\sqrt{Nn}\,m s_0^{-2m}\epsilon\).
With \(x=2n\ge2\) the resulting bound on the first low component is at most \(4x^5s_0^{-2m}\epsilon\).
Forward substitution on the contraction adds at most \(m\epsilon\) per component, so the tuple costs at most \(m(x^7+2x)s_0^{-2m}\epsilon\le x^9s_0^{-2m}\epsilon\).

### Short labels and summation

Solving (6) exactly gives \(z_{lj}=t^{-l}u^{-j}(x_1)_j\) and \(a_{l1}=\sum_j u^{j-1}v z_{lj}\), which recovers the selected rows after left multiplication by \(t^l u\).
The exact lift preserves the output norm and cannot decrease the input norm.
Each stage in (6) inverts a difference of the identity and a shift vanishing at power \(N\).
The maps between stages select \(c_{jj}\) or apply \(v\) coordinatewise, both of norm at most one.
For fixed original inputs the respective errors are bounded by \(N,2N^2,3N^3\) times \(\widetilde\epsilon\), whose sum costs at most \(6x^6\widetilde\epsilon\le x^9\widetilde\epsilon\).
The same estimate bounds the exact auxiliary tuple by \(x^9\|x_1\|\).
For \(\sigma_r>0\) the full input norm is thus at most
\[
 \left((1+x^9)^2/\sigma_r+x^9\right)\widetilde\epsilon
 \le x^{22}\widetilde\epsilon/\min(1,\sigma_r).
\]
The exact lift covers \(\sigma_r=0\) as well, proving \(r_*=r_0'\).
The two logarithmic losses total at most \(31\log x\).

The common dimension is \(mn+(9n^2+9n)/2\le10n^2\), with equality at \(n=m=1\).
The original columns have the \(Y\) contribution and at most one extra occurrence, and the added columns have at most three occurrences.
The row estimates follow from the same \(D^2\) bound for \(Y\) and the fact that each auxiliary equation has at most three terms.
Taking Grams squares the bound \(D^2+3\), doubles the label length bound from two to four and adds a positive row Gram at each increment.

The square in the Gram doubles the positive logarithm of the reciprocal lower norm.
After division by \(4m^2\) the leading coefficient per quantile is \(1/m\) and the total error is at most \(31k\log(2n)/(2m)\), within (2).
The lower samples dominate the integral from \(3/m\) onward since \(b=0\) beyond \(k\).
The disjoint intervals ending at \(v_i\) have length \((1-\delta)/m\) and bound the upper sum by \(L/(1-\delta)\).
Monotone convergence on the lower side also proves divergence when \(L=\infty\).

### The single inverse and scope of the reduction

The diagonal amplifications preserve the row and column sums and the inverse norms.
The superdiagonal adds at most one per row and column to a matrix of size \(n b_m^n\).
In the inverse block from \(j\) to \(i\le j\), moving \(s^{l-i}\) past \(K_l^{-1}\) places that inverse at site \(l-i\) on matrix factor \(l\).
Right cosets of the finite product of these sites give copies of its tensor product representation.
Tensoring near maximizers proves the exact product norm after removing the final unitary.
Increasing positive \(D_i\) have decreasing inverse norms, so all factors larger than one form a prefix.
Allowing the empty prefix handles the case of no such factors.
Compression to a block and the upper bound by \(n\) times the largest block norm now give (1), including \(n=1\).
Torsion-freeness passes through the free product by reduced normal forms, then through the base by coordinates and through the extension by projection to \(\mathbb Z\).

The positive logarithmic part lies in \([0,k\log\max(1,D)]\), as the trace has mass \(k\) and \(\|A\|\le D\).
Thus a uniform quadratic bound with coefficient \(C_{k,D}\) gives \(\mathcal P_G(A)\ge-C_{k,D}/4\).
Conversely a lower bound \(-B\) bounds \(L\) by \(B+k\log\max(1,D)\), and \(\log(2mk)/m\le\log(2k)+1\) controls the remaining terms uniformly.
The same reasoning applies to a single input and to the list, including \(A=0\) with \(L=0\).
These equivalences leave the existence of the bounds in A0006 unresolved and require no algorithm for bounded invertibility.

The selected [C397 review](Yin_R_A0339_v1.md#review-bindings) covers the strict bounded criterion and the selected [C773 review](Yin_R_A0725_v1.md#review-bindings) covers the projection estimate and chain.
Only the projection estimate is used quantitatively from C773.
Its chain supplies the construction adapted in (3), with no dependence on its determinant limit or triangular determinant identities.
I found no missing source input in the argument reviewed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1989 v1 initial inputs](../../claims/Yin_C_A1989_v1.md#decision-initial) | Fixed proposal and its two direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1989_v1.md#statement) | Both constructions, coefficients, labels, dimensions, starting rows, (1)–(2) and the two equivalences for every discrete group. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1989_v1.md#argument) | All of (3)–(7), polynomial estimates, the tensor product calculation, constants and limiting cases. |
| [Finding](#finding) | [C397 v1](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Strict coefficient rank for the bounded pencils with top block \(Y\) or \(Y^m\) when \(r>m\nu\). |
| [Finding](#finding) | [C773 v1](../../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) | Equation (3) on the spectral projection and the one-ended chain adapted to simultaneous growth of length and multiplicity. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, coefficient budget and comparison of individual and uniform quantifiers only. |
