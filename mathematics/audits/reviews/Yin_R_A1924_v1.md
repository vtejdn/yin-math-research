---
author: Yin
---

# A decrease of slope at one character and the finite central quotient

## Finding

At 2026-12-26T13:17 UTC I independently reviewed for Yin the entire statement and argument of [C1957 v1](../../claims/Yin_C_A1957_v1.md#decision-initial), unfiltered Git blob d4cbb24366f5c369c52d2a9898c6ad41506828e5.
I worked in a separate agent context and had no role in developing the proof.
I formed my judgment from the fixed mathematics and its direct inputs, without drafts, proposer discussion, author defenses or previous findings on C1957.
I then checked the selected decision of C1955 and the coverage of [R1922](Yin_R_A1922_v1.md#finding), including its bindings for the profile and the finite lists.
I also checked the scopes of [R1037](Yin_R_A1037_v1.md#finding) and [R1040](Yin_R_A1040_v1.md#finding) for the two supporting passages.
I used C1955 at the stated interface without repeating its upstream proofs.

**The proof establishes the full statement.**
The uniform choice is the order of the central relation for a given column bound.
The spectral assumptions remain conditions on the individual matrix.
This gives no general resolution of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### The first scale and the disappearing mass

Bounded integral cocycle values give finite Fourier expansions for each fixed left or right translation.
The right translations at \(a\) generate the commutant by right multiplication in the tracial representation.
Both differentiated translation terms vanish between \(Q\) and \(P\) since \(QA=AP=0\).
Thus \(B=QYP\) lies in the fiber matrix algebra even though the same need not hold for \(Y\).
In the angular conventions of C1080 and C1083, the angular increment is \(2\pi u\) and the present derivative is \(2\pi\) times the angular derivative.
The scale here is \(|u|\) with Haar element \(du\).

For the graph of \(X_{a+u}/(\lambda u)\), a weak limit of bounded pairs satisfies \(Ax=0\) and \(Qy=Bx/\lambda\).
For each fixed \(w\), inputs \(x+uw\) give limiting second coordinate \((Yx+Aw)/\lambda\).
These fill a dense subset of the allowed coordinates because \(\overline{\operatorname{ran} A}=(1-Q)\mathcal H^m\).
Consequently the limsup distance estimate holds even for nonclosed range.
Weak lower semicontinuity on nearest points gives the reverse estimate, and convergence of the residual norms gives strong convergence.
Minimizing over the free vertical component yields \(P(I+B^*B/\lambda^2)^{-1}P\) in the upper left block.
Products of the scalar resolvents at distinct positive parameters reduce to linear combinations and coincident parameters follow by uniform approximation.
With constants this determines the measure on the compactification, including the missing mass \(r(a)\) at infinity.

The limiting mass at zero is \(n-r(a)-\operatorname{rk}_a B\), since the input outside \(P\) went to infinity.
The positive finite part agrees with the full-input \(\sigma_a\) restricted to \((0,\infty)\).
Along points of agreement of \(r\) and \(f\), the closed singleton bound therefore gives
\(\Delta_a=f(a)-r(a)-\operatorname{rk}_a B\ge0\).
For a finite set of centers and one sequence realizing \(L\), the exceptional sets after \(t=a+s_i x\) have null union over all \(a,i\).
For almost every nonzero \(x\) the actual zero mass tends to \(n-f(a)\).
Subtracting this from the open interval bound in the relative topology of \([0,\infty]\) leaves at least \(\Delta_a+\sigma_a((0,1/|x|))\) in the lower limit.
Disjointness for each fixed \(R\) and Fatou's lemma bound the sum of the integrals over \((-R,R)\) by \(L\).
Each \(2R\Delta_a\) must stay bounded, so \(\Delta_a=0\).
Monotone convergence and the length \(2/v\) of the set \(0<|x|<1/v\) yield (2) for every finite subsum, with no endpoint atom loss.

### The sign and the comparison of measures

For \(V(0)=U|V(0)|\), take \(\eta=U g_s(|V(0)|)d\) with \(g_s(v)=v^{-1}\) for \(v>s\) and zero otherwise.
Then \(V(0)^*\eta\) is exactly the component above \(s\).
After projecting away \(V(u)^*\eta\), the two terms linear in the perturbation against \(p_0d\) involve \(2V(0)-V(s)-V(-s)\), of norm \(O(s^2)\).
The cross term between \(p_0d\) and \(e\) vanishes by the orthogonality of the zero and \((0,s]\) spectral subspaces.
The remaining squares are bounded by \(4\|e\|^2+O(s^2)\|\eta\|^2\).
Using \(2\|d\|\|\eta\|\le\|d\|^2+\|\eta\|^2\) now gives (5) with constants independent of \(s\).

The analytic divided difference has lower row \(QX_{a+u}/u\) off zero.
Its addition preserves the kernel there, while at zero the new kernel is \(P\mathcal H^n\cap\ker B\), of dimension \(n-f(a)\) by (2).
The bound \(r\le f\) at both neighboring points gives the lower bound \(2f(a)-f(a+s)-f(a-s)\) for the symmetric difference.
Its linear coefficient is \(f'_-(a)-f'_+(a)>0\).
Absorbing the \(O(s^2)\) term gives (3)'s first estimate for the fixed vector measure \(\xi_a\).
If \(r(a)=f(a)\), the same argument applies to \(X_{a+u}\) itself.

Under (4), \(\|Bv\|^2\le 2\|QYv\|^2+2C_a^2\|Av\|^2\).
The common kernel of \(Z_a^*Z_a\) and \(A^*A+B^*B\) is \(P\mathcal H^n\cap\ker B\).
Hence inverse order after adding \(s^2 I\) survives subtraction of the identical kernel projection from both scaled resolvents.
On \((1-P)\mathcal H^n\) only \(A^*A\) contributes and on \(P\mathcal H^n\) only \(B^*B\) contributes.
The bound \(\min(1,s^2/v^2)\le 2s^2/(s^2+v^2)\) for \(v>0\) gives the displayed comparison in C1957.
After division by \(s\), the term for \(B\) tends to zero by the integrable majorant \(1/(2\sqrt c\,v)\) from (2).
The other resolvent is at most \(\max(1,c^{-1})\min(1,s^2/v^2)\).
This transfers the linear lower bound to \(\mu_a\) using only fixed vector readings on the left.
Closed range gives (4) and an \(O(s^2)\) bound for that integral, also when \(A=0\), contradicting the transfer.

### The second estimate and the uniform order

For either applicable measure, a finite inverse second moment would bound the first integral of (3) by \(O(s^2)\), so \(J(s)\to\infty\).
The choice \(t=c_1/(2J(s))\) therefore falls within the lower bound for small \(s\).
Splitting at \(s\) gives \(c_1t\le F(s)+t^2J(s)\) for either ordering of \(s,t\), hence \(F(s)J(s)\ge c_1^2/4\).
Dominated convergence gives \(s^2J(s)\to0\), forcing \(F(s)/s^2\to\infty\).
If \(F(s)\le Ks\), extend the bound using finiteness of the measure and sum the dyadic contributions \(2^{1-l}K/s\) to \(J(s)\).
Thus \(F(s)\) is bounded below by a positive multiple of \(s\) in this case, and without the upper bound the limsup of \(F(s)/s\) is infinite.

In C1955 the cap \(k=N\) for a positive integer column bound leaves the profile unchanged since \(r\le n\) and agreement is dense.
For \(D=1\) the finite list thus gives one common denominator for the **locations** of all possible slope changes.
Adjacent pieces with different integral slopes and integral intercepts meet at rational points and the seam is on every grid.
The cyclic sum of the slope jumps is zero, so a nonconstant periodic profile has a negative jump.
In the quotient the section identifies the Hilbert space with \(q\) copies of \(\ell^2(G)\) after the central Fourier transform.
The identity vector has weight \(1/q\) in each copy for spectral readings, and the phases are precisely those at \(j/q\).
Closed range on the finite direct sum implies closed range on each copy.
Alternatively, nonnegativity bounds each positive mass by \(q b_{X^{(q)}}(s)\), and \(L=0\) yields \(r=f\) everywhere.
Either test contradicts a negative jump by the corresponding single-fiber result.
The constant profile has integral value by C1955, and averaging gives the group rank.
For \(X=1-h\), the positive mass is asymptotic to \(s/\pi\) and the rank drops at zero despite closed range in every such quotient.
For \(X=(1-h)^k\) with \(k>1\) the mass is asymptotic to \(s^{1/k}/\pi\), so (1) fails.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1957 v1 statement](../../claims/Yin_C_A1957_v1.md#statement) | All assumptions, both quotient tests and their uniformity, first-order rank and inverse moments, nonclosed range, (3) and its consequences, and comparison under (4). |
| [Finding](#finding) | [C1957 v1 argument](../../claims/Yin_C_A1957_v1.md#argument) | Whole proof, including the scaled measures, disjoint intervals, (5), the augmented kernel at zero, inverse order, two scales and finite Fourier averaging. |
| [Finding](#finding) | [C1955 v1](../../claims/Yin_C_A1955_v1.md#decision-reviewed-local-positive-spectrum) | Continuous profile under the same lower limit, pointwise domination, equality when the limit inferior is zero, capped lists, rational affine breakpoints and integrality for constant profiles. |
| [Finding](#finding) | [C1080 v1](../../claims/Yin_C_A1080_v1.md#the-circle-and-the-first-variation) | Support for the section coordinates and compressed derivative, checked directly with the bounded cocycle and period-one parameter. |
| [Finding](#finding) | [C1083 v1](../../claims/Yin_C_A1083_v1.md#spectral-data-and-the-kernel-projection) | Support for the first-order graph and (5) there, rederived at scale \(\lvert u\rvert\) in C1957 without any higher-order algebraic assumption. |
