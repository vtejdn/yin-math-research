---
author: Yin
---

# The size-seven Kazhdan constant for the explicit cover

<a id="ejz10-u001"></a>

The independent reviewer of [C558](../../../claims/Yin_C_A0558_v1.md#one-choice-of-the-vector-length) found a choice of indices in the proof of the bound that must be changed when the elementary size is seven.
The main agent for Yin checked the relevant formulas in [arXiv v2](readme.md#yin), pp. 13, 35–40, on 14 December 2026 UTC.
The constant required in C558 follows with the stated value.
This is a local check of the ordering and constants.
The orthogonality theorems, presentation and relative property (T) estimates are accepted inputs.

## The order of the three subgroups

Take the integer case, with \(d\) algebra generators and \(n=7\).
The three consecutive block sizes are \(a=2,b=2,c=3\).
For the groups in [equation (6.4), p. 37](../../../literature/pdf/EJZ10--arxiv-v2.pdf#page=37), put \(S=S_1\cup S_2\cup S_3\) and \(\delta=\min_i\kappa(\Gamma_i,S_i)\).
The displayed estimate is \(\delta\ge\sqrt{2/(d+1)}\).
In [Claim 6.4, p. 38](../../../literature/pdf/EJZ10--arxiv-v2.pdf#page=38) the pair with index \(i\) omitted has orthogonality constant bounded by \(\varepsilon_i\).
At \(q=2\) the displayed choices give
\[
           (\varepsilon_1,\varepsilon_2,\varepsilon_3)
                    =(1/\sqrt8,1/2,1/2).
\]
With this order the ratio just below the proof of the claim is
\(\sqrt2\max(\varepsilon_1,\varepsilon_2)/\sqrt{1-\varepsilon_3}=1\).
Thus the strict inequality asserted there does not follow for these indices.

Apply [Corollary 3.3(b), p. 13](../../../literature/pdf/EJZ10--arxiv-v2.pdf#page=13) to \((\Gamma_2,\Gamma_3,\Gamma_1)\) with the same permutation of the \(S_i\).
These three subgroups still generate the group, the union of generating sets is unchanged and the constants are now \(1/2,1/2,1/\sqrt8\) in the order of the corollary.
Its two parameters satisfy
\[
                 \varepsilon'=1/2,\qquad
          \varepsilon_0^2=\frac{1}{2-1/\sqrt2}<(8/9)^2 .
\]
It follows that
\[
 \kappa(\Gamma,S)\ \ge\
       \frac{\delta}{2}\sqrt{(1-\varepsilon_0)(1-\varepsilon')}
                         >\frac1{6\sqrt{d+1}} .
\]
This gives precisely the lower bound required in Corollary 6.5 at \(n=7\).

## The finite list of generators

[Proposition 6.7 and Theorem 6.9, pp. 39–40](../../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) use the loss factor \(\sqrt{20n/3+130}+12\) to reach the finite set of elementary generators of the explicit cover.
At \(n=7\) this factor is less than \(26\).
Hence \(1/(200(d+1))\) is a valid lower bound, also after adjoining inverses or passing to a quotient with the images of the same generators.
The earlier applications in [C492](../../../claims/Yin_C_A0492_v1.md#a-finite-presentation) and [C554](../../../claims/Yin_C_A0554_v1.md#two-kazhdan-subgroups-and-their-words) only needed positivity.
The calculation here leaves that use and the numerical use in C558 unchanged.
No claim is made about the indexing in the journal edition or any other size.
