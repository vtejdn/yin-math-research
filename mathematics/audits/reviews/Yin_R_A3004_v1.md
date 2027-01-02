---
author: Yin
---

# Uniform translates in the integral enlargement of C3010

## Finding

At 2027-01-02T03:08 UTC a separate agent for Yin independently checked the full statement and argument of C3010 v1 against the two torsion-free questions of A0006 v2.
The reviewer had no part in developing the proof and received the fixed mathematical inputs listed below for an initial isolated review, without earlier findings, assessments, development discussion or author defenses.
The argument establishes (1)–(6) and the stated reduction with \(b\) bounding \(\|B\|_{\ell^1}\) as defined in the contract.
The opening phrase about the coefficient sum should specify this convention explicitly.

### Coefficient budget

Each of the \(r^2\) blocks costs at most \(\|B\|_{\ell^1}+krM_0\) before adding \(cI\), whose cost is \(rkc\).
This gives (1), and the triangle inequality gives \(\|B\|\le b\) when choosing \(M_0\) in the reduction.
Both uses require the sum of absolute values.

The alternative reading as the absolute value of a signed sum would make the coefficient estimate false.
For example, let \(t\) generate \(\mathbb Z\), let \(H=((-1)^{u\cdot v})_{u,v\in\mathbb F_2^4}\), and take \(B=(t-t^2)H\).
Here \(HH^*=16I\) by character orthogonality, so \(M_0=8\) suffices, and every entry has signed sum zero.
With \(k=16\) the coefficient norm is \(512\).
The terms containing \(t\) or \(t^2\) are disjoint from the scalar terms in each block, and only the diagonal scalar terms combine with \(cI\).
Thus \(\|Y\|_{\ell^1}=r^2(512+2k(r-1)M_0)=r^2(256r+256)\), exceeding the proposed bound with \(b=1\) under that reading.

### Simultaneous control of the translates

Moving powers of \(a\) to the right records a height for each syllable from \(G\) or \(\langle z\rangle\).
The intervening nonzero powers of \(a\) at changes of height and the alternating types at equal height prove the asserted free product normal form, including trivial \(G\).
For \(g=w a^p\ne e\) the two ends of \(w\ne e\) each exclude at most one index, since both \(j\) and \(j+p\) are injective in \(j\).
When \(w=e\), \(p\ne0\) separates the two syllables of each term.
After removing the common right unitary \(a^p\), restriction to each right coset of the kernel gives the same left regular estimate.
Among the retained words the initial factors are pairwise distinct and so are the terminal factors.
These two orthogonal families may overlap each other without affecting the two separate bounds \(\sqrt r\) on the sums in the proof.
The discarded terms cost at most two in norm, and \(2\sqrt r+2\le3\sqrt r\) for \(r\ge4\).
At most four ordered coincidences involve one discarded and one retained word, and at most two more involve distinct discarded indices.
Together with the \(r\) diagonal pairs this proves (6) for the same \(z_j\) for every \(g\ne e\).

### Trace and spectral calculations

The isometry \(V\) identifies the \(P\) corner with the original \(k\) coordinates in summed trace, and right cosets of \(G\) preserve their spectral laws.
The singular value measure of \(Y\) is the measure of \(|B|\) dilated by \(r\), plus an atom of mass \((r-1)k\) at \(c\).
Since \(r\|B\|\le c/r\), the norm is \(c\).
The zero mass remains \(\nu\), so only \(k-\nu\) contributes the shift \(\log r\), also for \(B=0\) or an infinite negative logarithmic integral.
Cyclic reduction excludes new torsion for torsion-free \(G\), and adjoining \(a,z\) requires no new relations.

For either Gram orientation the high part stays at \(c^2\) and the low part after regularization is at most \(r^2M_0^2+1\le 2c^2/r^2\).
The continuous function \(x+(1-x/c^2)^{2n}\) is strictly positive on \([0,c^2]\) for each finite \(n\), as needed for C3009.
The normalized trace of \(P_i\) is \(1/r\).
For distinct translates the middle factor \(V_i^*V_j=D(s_i s_j^{-1})I_k\) gives the product norm estimate, and cyclicity contributes precisely \(1/r\) times the group trace of \(D^*D\) to the overlap.
This proves (2).

### Hyperplane and loss

On the direct sum of the low ranges the absolute sum of off-diagonal inner products is at most \(\gamma\sum_i\|x_i\|^2\), by \(2uv\le u^2+v^2\).
Projection onto the constant columns therefore retains at least \((1-\gamma)/m\) of the squared norm there.
Taking adjoints of \(Q_0D_0\) gives the same lower fraction for \(I-D_0\) on the zero-sum subspace.
The high part of each unregularized Gram gives (3).

In C3009 (1) the actual overlap parameter is at most \(\gamma\), the minimum and maximum traces are bounded respectively below by \(r^{-2}\) and above by \((1+6/r)r^{-2}\), and \(\epsilon=2/r^2\) works.
Each substitution weakens the corresponding bound in the required direction.
This gives (4) for all allowed sizes, including \(d=1\) and \(d=\infty\).
As \(m=o(\sqrt r)\), both \(\gamma\) and \(s\epsilon\) tend uniformly to zero, and \(rE_d=O(m/r)\).
No common positive lower bound over all precisions is used.

### Quantifiers and examples

For fixed \(m\) and tolerance, the choice of \(r\) at \(s=m\) works for every input.
At budget \(b\), the common choice of \(M_0\) gives size \(rk\) and budget \(r^2b+2kr^3M_0\).
Taking a finite maximum over exact smaller budgets and adding \(k\log r+(r-1)k\log c\) transfers an explicit bound back to \(B\).
For fixed \(G\) the enlarged group is always \(G*F(a,z)\).
For one formal template its formal coefficient norm bounds all specializations, so the same \(r,M_0\) give one enlarged template with two additional markings.
The converse restrictions and the individual finiteness equivalence follow from inclusion of the enlarged tests in the torsion-free class and (1).
This transfers qualitative template bounds without inferring an explicit rate from qualitative finiteness.

C1114 supplies an unconditional integral scalar of infinite loss, which remains so by (1).
For C1222 choose its finitely presented torsion-free option and a nonzero profile.
The row and column sums give norm at most three, and the loss per coordinate is at least \(k^\theta\) along unbounded sizes.
The choice \(\log k\le r<2\log k\) gives \(k^\theta/r\gg\log c\) with ratio tending to infinity, and \(m=\lfloor r^{1/4}\rfloor\) eventually satisfies the translation condition.
Each corner is boundedly invertible separately at each size, which proves (5) on one group.
The sizes vary, leaving both torsion-free questions open at their stated generality.

### Source scope

The cited C2009, C693 and C1025 passages support the indicated methods or elementary group facts, with the uniform estimate proved locally.
Only the regularizing polynomial of C2951 (4) is needed, independently of its later translation assumptions.
C3009 (1), C1114 and C1222 supply the stated inputs at the scopes below.
I found no missing source for a substantive step in this argument.
This review checks applicability of the supplied upstream results, without recertifying their full proofs or external dependencies, and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3010 statement](../../claims/Yin_C_A3010_v1.md#statement) | All conclusions with the A0006 absolute coefficient budget, including the distinction from a signed sum. |
| [Finding](#finding) | [C3010 argument](../../claims/Yin_C_A3010_v1.md#argument) | Entire proof, uniformity in all translates, both orientations, error scale, reduction and examples. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, coefficient norm and original torsion-free quantifiers for the reduction. |
| [Finding](#finding) | [C3009](../../claims/Yin_C_A3009_v1.md#loss-for-weights-of-bounded-dimension) | Hypotheses, normalization and both bounds of (1) for finite sizes and infinity. |
| [Finding](#finding) | [C2009](../../claims/Yin_C_A2009_v1.md#direct-products-and-the-remaining-obstruction) | Separate estimates by orthogonal outputs and inputs for a finite set. |
| [Finding](#finding) | [C693](../../claims/Yin_C_A0693_v1.md#subgroups-of-a-free-product) | Reduced word calculation for conjugate factors. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#rank-preserving-automorphisms-before-identifying-their-field) | Free product presentation and preservation of torsion-freeness. |
| [Finding](#finding) | [C2951](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) | Finite-precision regularization in (4). |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional integral scalar with divergent logarithm. |
| [Finding](#finding) | [C1222 pencils](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) | Fixed finitely presented torsion-free group, row and column budgets, invertibility in (2)–(3). |
| [Finding](#finding) | [C1222 consequences](../../claims/Yin_C_A1222_v1.md#consequences) | Power loss per coordinate along unbounded sizes from (4). |
