---
author: Yin
---

# Ordered spectral comparison and the loss in the clipped logarithm

## Finding

At 2026-12-24T14:27 UTC I completed an independent check for Yin of the full statement and argument of [C1685 v1 through its initial decision](../../claims/Yin_C_A1685_v1.md#decision-initial).
I worked in an isolated agent context outside proof development, with the fixed proposal, its mathematical prerequisites at the invoked scope and the applicable rules.
I received no development discussion, defense or earlier review of this proposal.
I find (2), the continuous functional comparison and (3) valid, including the real form.

### The remaining corner

Put \(E=\mathbf1_{[t_j,T]}(H)\).
The right support of \(QE\) is \(E-(E\wedge(I-Q))\) and its left support is at most \(Q\).
Equality of their traces gives the required lower bound \(j+1-(j-1)=2\) for the meet, even if the image of \(QE\) is not closed.
Conjugation by \(U^*\) takes the meet into the last \(m=N-j+1\ge2\) coordinates and preserves summed trace there.
On this subspace \(U^*h_j(H)U\) acts identically, so the positive contraction in the corner has a \(1\)-eigenspace of summed trace at least two.

I checked the column construction in [C1684 v1](../../claims/Yin_C_A1684_v1.md#argument) at \(\beta=\sigma=1\) over the group including all earlier letters.
At each mixing step the fresh letter annihilates both cross traces and the weight \(1/(k-r)\) transfers exactly \((y-x)/k\) to the untouched coordinate.
Equal diagonal traces then force every surviving scalar replacement in the centered cyclic word to be off diagonal, so the neighboring fresh letters cannot cancel.
The remaining centered entries alternate with nonempty reduced words, with passage to von Neumann entries valid by separate trace \(L^2\) continuity.
For odd lengths greater than one, cycling reduces two adjacent equal centered factors to a scalar and a centered term.
Thus the free pair consisting of the corner spectral projection and the complement of the test column projection has total normalized trace at least \(1+1/m\).
I checked [C1342 (6)](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) here, including the orthogonality of the initial-letter spaces in [C1330](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion), also covered by [R1295](Yin_R_A1295_v1.md#free-projections-and-affiliated-order).
The error in the Euclidean norm estimate is bounded by \(\sqrt{1-b}\) there, giving the compression bound \(c=(\sqrt{1+1/m}-1)^2>0\).
In C1684's notation \(B\ge cI\) and \(\|(v^*z)^{-1}\|\le1/c\), so both overlap compressions have lower bound \(c^2\) on their respective ranges.
The complementary blocks have the same bound since \((I-Q)q\) and \((I-q)Q\) in that argument have squared norm at most \(1-c^2\).
This verifies both sides of the polar completion in the reduced algebra, including the case \(m=2\).

Since \(Q\le R\), the operator \((I-Q)h_j(H)(I-Q)\) is supported under \(R\) without any commutation requirement between \(Q\) and \(H\).
The new column therefore joins the unchanged earlier columns inside \(R\).
This also covers coincident thresholds and \(t_j-\eta\le0\), with the cutoff vanishing at zero in the equality case.
Each corner needs \(m(m+1)/2\) new letters.
The indicated conjugates in \(\mathbb F_2\) separate successive nonzero powers of \(b_0\) by nonzero powers of \(a_0\) after reduction.
The right-coset decomposition consequently transports the construction, including spectral projections, by regular amplification.
All cutoff functions and inverse square roots admit real polynomial approximation on the relevant spectra, so the real form is preserved throughout.

### Spectral order and quantiles

For \(s\ge0\) the strict upper tail of \(H_0\) selects the entire initial segment where \(t_j-\eta>s\), possibly empty.
If nonempty, its last index gives the inclusion by (2).
On a partition \(0=x_0<\cdots<x_l=T\), weighting \(\mathbf1_{(x_{i-1},T]}\) by \(f(x_i)-f(x_{i-1})\) and adding \(f(0)\) gives uniform error at most the modulus of continuity at the mesh.
Applying the resulting inequality to \(f(t)=-e^{-2t}\) gives the correct direction since \(e^{-H_X}=\max(|X|,e^{-T}I)\), including on the kernel.

Write \(F(s)=\tau\mathbf1_{[s,T]}(H_X)\).
As the threshold increases to \(s\), the projections decrease to \(\mathbf1_{[s,T]}(H_X)\), so the finite normal trace gives left continuity of \(F\).
Thus \(d_j\ge s\) exactly when \(j\le nF(s)\), also at atoms and the endpoints.
Integrating \(\lfloor nF(s)\rfloor/n\) loses at most \(T/n\) from \(\int_0^T F(s)\,ds=I_T(X)\).
The shift drops \(d_1/n\), and lowering positive parts costs at most \(\eta\) in the mean.
At block \(j\) the summed trace is at least \(nk(j+1)/n=(j+1)k\ge jk+1\) whenever \(d_{j+1}>0\).
There are at most \((n-1)k\) listed coordinates, so even \(k=1\) leaves the required spare coordinate.
For \(n=1\) or unitary \(X\) the list is empty and \(Z=I\).
For \(X=0\) the first \(n-1\) values of \(d'_j\) are \((T-\eta)_+\) and the last is zero, consistent with both bounds.

### Source scope

The cited column argument supplies the needed input directly, independently of any stable rank theorem.
I found no missing substantive source or unresolved mathematical premise in this use.
The [initial C1684 decision](../../claims/Yin_C_A1684_v1.md#decision-initial) records an open proposal, so adoption must select the applicable proved support for that dependency.
This finding covers C1685 and the indicated prerequisite uses only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1685 v1 statement](../../claims/Yin_C_A1685_v1.md#statement) | All hypotheses and conclusions (1)–(3), continuous monotone comparison and both real forms. |
| [Finding](#finding) | [C1685 v1 argument](../../claims/Yin_C_A1685_v1.md#argument) | Whole proof, including corner induction, two-generator realization, upper steps, quantiles and endpoint cases. |
| [Finding](#finding) | [C1684 v1 statement](../../claims/Yin_C_A1684_v1.md#statement) | First column in the support for every remaining size with both parameters equal to one. |
| [Finding](#finding) | [C1684 v1 argument](../../claims/Yin_C_A1684_v1.md#argument) | Trace equalization, freeness, compression and real polar completion at the invoked parameters. |
| [Finding](#finding) | [C1342 v1 free projection bound](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) | Inequality (6) for the two projections with total normalized trace at least \(1+1/m\). |
