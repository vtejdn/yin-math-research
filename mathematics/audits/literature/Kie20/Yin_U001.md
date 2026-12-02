---
author: Yin
---

# Subgroup inclusion does not supply an affiliated intersection theorem

<a id="kie20-u001"></a>
## Original and the precise ring convention

Use the [retained arXiv v3](readme.md#arxiv-v3), Section 4.1, printed/PDF pp. 22--24.
The primary statement and its proof were read in the original; this is a bounded source and applicability inspection, not a full-paper proof audit.

Definition 4.1 on p. 23 uses matrices over \(\mathbb ZG\), for a torsion-free group \(G\).
Its Atiyah conjecture means integer von Neumann dimensions for the kernels of all such matrices.
The paragraph following it explicitly distinguishes possible other coefficient rings from the paper's convention.
Definition 4.4 is the ordinary [fixed-ambient division-closure definition](../Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures).
Theorem 4.5 then uses
\[
                  D_{\mathbb Z}(G)
                    =\operatorname{Div}_{U(G)}(\mathbb ZG).
\]
The subscript here is a local clarification: the source writes simply \(D(G)\).
It states that the integral-coefficient Atiyah assertion is equivalent to this ring being a skew field.
The source explicitly notes that Linnell's earlier notation instead used \(\mathbb CG\).
This inspection does not replace \(D_{\mathbb Z}(G)\) by the complex closure without a separate argument.

<a id="proposition-46"></a>
## Proposition 4.6 and its proof

Assume \(G\) is torsion-free and satisfies the source's Atiyah conjecture.
Proposition 4.6 on p. 24 states:

- Every automorphism of \(G\) extends to an automorphism of \(D_{\mathbb Z}(G)\).
- For each subgroup \(K\le G\), the canonical inclusion \(\mathbb ZK\hookrightarrow\mathbb ZG\) extends to an embedding \(D_{\mathbb Z}(K)\hookrightarrow D_{\mathbb Z}(G)\).

The short proof extends a group automorphism through the regular Hilbert space, the group von Neumann algebra and its Ore localization.
For subgroup inclusion, it invokes the canonical von Neumann inclusion, which preserves non-zero-divisors, and hence the actual affiliated inclusion.
The division closures inherit these maps.
The exact statement and those proof steps were inspected; the general affiliated-Ore foundations are accepted external inputs.
No new proof audit of the full Linnell theorem is claimed.

The following Proposition 4.7 has a different hypothesis: a genuine normal kernel with finitely generated abelian quotient.
It describes an Ore localization of a twisted group ring.
It is not a statement for an arbitrary nonnormal cyclic subgroup of the congruence vertex.
Only that hypothesis and distinction were inspected.

<a id="complex-coefficients-and-intersection-limit"></a>
## Complex coefficients and the missing equality

Proposition 4.6 does not state
\[
                  D_{\mathbb Z}(G)\cap U(K)=D_{\mathbb Z}(K),
\]
nor its complex-coefficient analogue.
An inclusion into an intersection does not identify all elements of that intersection.
The proof paragraph supplies no additional descent argument for arbitrary affiliated elements supported in \(K\).

For complex coefficients, the subgroup inclusion actually used in this repository is independently justified in [C373 v3](../../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Under the canonical \(U(K)\hookrightarrow U(G)\), the intersection of the ambient complex division closure with \(U(K)\) is inverse-closed and contains \(\mathbb CK\); minimality therefore places \(D_{\mathbb C}(K)\) in it.
This proves the needed embedding but leaves the reverse inclusion unproved.
It does not rely on treating the integral \(D_{\mathbb Z}\) in Kie20 as an equal ring.

For the scaling HNN probe, with \(D=D_{\mathbb C}(V)\) and \(F=\mathbb C(b)\), this proposition consequently does not establish
\[
                            D\cap tDt^{-1}=F
\]
or \(D\cap U(\langle b\rangle)=F\).
The distinction between the division closure of an edge algebra inside \(D\) and its intersection with every affiliated edge function is essential.
FSP26's published graph-of-division-rings corollary remains an accepted input at its [recorded complex-coefficient scope](../FSP26/Yin_U001.md#source-and-accepted-input); this source check does not strengthen it to canonical rank equality.

A bounded supplementary search for subgroup-intersection statements, using the exact division-closure and affiliated-intersection expressions, did not verify a general theorem applicable to this congruence vertex.
No result from that supplementary search is used as a mathematical input here.
This is a limit of the present inspection, not a claim that no stronger theorem exists.
