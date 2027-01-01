---
author: Yin
---

# Divisibility transfer and three rational models for C2902

## Finding

At 2027-01-01T10:16 UTC, an isolated agent for Yin independently checked the full statement and argument of C2902 v1.
The reviewer had no part in proof development and received the fixed claim, the A0006 v2 contract and the mathematical sections of C2901 v1 and C2531 v1, without prior assessments, reviews or development discussion.
The argument establishes the transfer, the changes of the positive matrix and all three examples at their stated scopes.
I found no mathematical gap.

### Transfer and iteration

The index \(i\ge J\) meets the threshold \(i>\max(M,3)\) of C2531 with \(q=1\).
C2901 supplies finite-column injectivity of \(N\) over \(G\), injectivity of \(X\) and the exchanges in (4).
In particular \(P^mNP^m=P^mQ^mN=X^{2m}N\).
The polynomial actions commute because \(PX=XP\) and right multiplication commutes with left multiplication.
If a power of the commutator kills \(H\), the conjugation series terminates and the constant norm forces every coefficient of positive degree to vanish.
Every term defining \(H\) commutes with \(P\).

Factoring \(F(u,s,t)-F(u,s,s)\) by \(s-t\) gives the stated commutator remainder.
The kernel of \(H\) reduces both selfadjoint operators \(P,X\), so its projection \(\pi\) commutes with \(X\) and the selfadjoint \(g\).
In the summed regular trace the commutator pairs to zero with \(\pi g\), and cyclicity gives
\[
  0=\mathrm t(\pi g^2D\pi)=\mathrm t(\pi gDg\pi).
\]
Faithfulness yields \(D^{1/2}g\pi=0\).
For a finite vector \(v\) in the kernel of \(H\), \(gv\) is finite even though \(\pi\) need not preserve finite support.
Injectivity of \(D\) and then of \(g\) gives \(v=0\).
The Gram products preserve kernels and \(YNY\) is a product of finite-column injections commuting with \(X\).

Moving \(P^m\) past each right multiplier of \(D\) adds \(md\) to the incoming valuation through \(P^m=c^{-m}X_{i-1}^m\), up to fixed coefficient losses.
Both outside factors in \((YP^m)N(P^mY)\) therefore have rate at least \(r+d\) per \(m\).
Dividing by \(2m\), or by \(2m+1\) after multiplication by \(X\), gives (2) also after left multiplication by \(V^*\).
The next \(P\) is \(X/c\), so the output has the required commutation for another step.
For a fixed interval a single denominator clears the last output and integrality of \(X\) clears all its powers.
The nonzero integer coefficient bound then gives \(\ell d\le\log_p\|X\|\le\log_p(1+K^2)\).
All choices can be kept fixed across denominator primes.

### Changes of matrix

Commuting the right factor of \(ADB\) past \(P^m\) preserves the bound under finite sums.
The ideal is closed under adjoints since \(P,D\) are selfadjoint.
It contains the filtered \(H\) for any eligible input in it, and the absolute square of any commuting finite-column injection in it works with \(F=1\).
For (3), a nonzero finite vector over \(H_j\) has strictly positive quadratic form for \(C_j^*DC_j\) by the two finite-column injections.
Compression leaves that form unchanged, and right cosets give injectivity over \(G\).
The common-kernel condition on the adjoints then gives strict positivity of the summed form on nonzero finite vectors.
In \(\widetilde D P^m\) use \(C_j^*P^m=P_j^mC_j^*\), move \(P_j^m\) inside \(E_j\) on the right, and use \(C_jP_j^m=P^mC_j\) to obtain the claimed rate identity.

### Single links

The trace and determinant of \(U\) give \(U\ge4/3\).
Expanding the sum of squares in the construction of \(J\) gives \(2U^2-SU+8=U^2-1\).
Each doubling cancels the cross terms in both adjoint products because the new summand commutes with the previous blocks and their adjoints.
The same construction applies to the low part of the free-group example, where \(5/2=1+1+(1/2)^2+(1/2)^2\).
All repetitions are finite and use rational coefficients.
Block multiplication gives the two stated squares of the successor, zero trace of \(T_w\), and skew upper corner \(2J\), invertible since \(U^2-1\ge7/9\).
The larger root of \(u^2-Su+9=0\) varies on an interval independently of \(a\), proving algebraic independence on the first \(y\) block alone.

In the abelian models \(B\) commutes with \(P\) and the off-diagonal predecessor has zero trace and square \(1-cP\) after repetition.
On the mixed part \(1/2\le h\le7/8\), so \((h-1)^2-h<0\), and both Gram products of the skew corner have mixed entry \(1-h^2\).
This detects \(M_y-M_z\) even for \(z=y^{-1}\).
In that case unequal eigenvalues on the mixed part give \((s+b)(t+b)=36b\), while equal ones are killed by \(s-t\).
On both diagonal types \(F(P,X,X)=4P(U^2-9)\), nonsingular away from \(w=-1\), which suffices for finite columns.
For independent labels the two larger-root projections have nonzero product near \(y=z=\mathrm i\), where both trace parameters vary with nonzero derivative.
Varying them separately for fixed \(a\) and then varying \(a^2\) forces any annihilating polynomial to vanish identically.
The two coordinate compressions remove exactly the offending mixed blocks.

In the nonabelian model the same successor calculations hold on right cosets of each \(\langle x,w\rangle\).
In both independent-label models the diagonal coefficients of \(P\) contain \(x,y,z\).
The gap between \(P\le1\) and \(P\ge25/9\) separates the low and high parts throughout its centralizer.
The new predecessor has zero trace and square \(1-cP\) since \(RR^*=R^*R=1-b/4\) on the low part.
On the low part \(N_-^*N_-=(1-b/4)(2-z-z^{-1})\) is injective on finite columns since translation by \(z\) has infinite orbits.
It vanishes under the group map killing \(z\), and the splitting propagates this vanishing to the low part of the whole ideal.
Commutation with \(X\) there gives commutation with \(U+9U^{-1}\).
At each fixed \(x\) power, distinct free generators cannot have conjugate nonzero powers by abelianization.
For a single generator only its own subgroup is exceptional by reduced words.
On all other double cosets the displayed Laurent multiplier has zero kernel on finite support.
Thus no low \(y\) column maps to low \(z\), and the low \(y\)-to-\(y\) block is supported where killing \(z\) acts identically, forcing it to vanish.
Coefficient restriction after coordinate inclusion leaves \(2(1-b/4)\) on the low part and \(c^2P_{\rm high}^2\) on the high part, giving the required commuting injection.

### Sources and limits

The two fixed upstream arguments supply the cited interfaces, with C2531 (3) used only to compare the examples with the late integral augmentation requirement.
Indeed augmentation would give \(X=0\) there, whereas the examples have \(a=1\) and \(2U-1>0\) at augmentation.
I found no missing substantive source for the local deductions.
I treated the upstream results as given and did not audit their earlier dependencies.
These rational links do not establish that a transfer is available along a genuine integral string or settle the determinant bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2902 statement](../../claims/Yin_C_A2902_v1.md#statement) | All hypotheses, transfer conclusions, allowed changes and three single-link assertions. |
| [Finding](#finding) | [C2902 argument](../../claims/Yin_C_A2902_v1.md#argument) | Entire proof including the kernel trace, rates, restrictions, constructions and ideal obstruction. |
| [Finding](#finding) | [C2901 statement](../../claims/Yin_C_A2901_v1.md#statement) | Infinite integral string, index threshold and normalization. |
| [Finding](#finding) | [C2901 argument](../../claims/Yin_C_A2901_v1.md#argument) | Applicability of the kernel facts, exchanges in (4) and coefficient rates. |
| [Finding](#finding) | [C2531 statement](../../claims/Yin_C_A2531_v1.md#statement) | Late augmentation in (3) and matching threshold for finite-column injectivity. |
| [Finding](#finding) | [C2531 argument](../../claims/Yin_C_A2531_v1.md#argument) | Scope of the image argument and the Gram exchanges used upstream. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no Task completion finding. |
