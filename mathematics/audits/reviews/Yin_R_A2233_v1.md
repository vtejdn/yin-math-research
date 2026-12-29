---
author: Yin
---

# Independent review of distant commutations and short products of powers

## Finding

At 2026-12-29T06:20 UTC I independently reviewed the full statement and argument in the [initial decision of C2266 v1](../../claims/Yin_C_A2266_v1.md#decision-initial) for Yin.
I worked in an isolated agent context, took no part in development and received the fixed proposal and its declared inputs without development discussion or prior findings.
The proof establishes all three assertions and the uniform bounds for \(R=2L\).

**Freeness on the interval.**
The formula for \(t^iv^{-i}\) follows by moving \(v\) past the successive factors \(a^{-1}\), and its last factor cancels in the conjugation of \(a_i\).
In the induced graph on \(0,\ldots,j\), the link of \(j\) lies in \(0,\ldots,j-L\) since the complementary distance is at least \(M-J=2R+2\).
The retractions and splitting in C586 apply to these cyclic vertex groups.
For \(|S'|<L\), the inductive intersection bound excludes every nonidentity element of \(H_j(S')\) from the amalgamated link subgroup.
Every nonzero power of \(a_j\) also lies outside that subgroup in the link times the new cyclic factor.
Thus C377's amalgam normal form excludes a reduced alternating product containing such a power from \(A_{<j}\).
When \(j\) is present the new subgroup is \(\langle H_j(S'),a_j\rangle\), with the listed generators obtained by simultaneous conjugation by \(a_j\).
Its intersection with \(A_{<j}\) is exactly \(H_j(S')\).
When \(j\) is absent and \(|S|<L\), the conjugate subgroup has trivial intersection with \(A_{<j}\).
At size \(L\) with \(j\) absent, conjugation alone gives freeness.
For the strict bound, \(K_{j+1}\) lies below each of the last \(L-1\) indices removed, so a missing index kills the intersection and a full list exhausts \(S\).
If there are fewer indices, \(K_{j+1}\) is trivial.
This includes \(L=2\), when only one removal is needed.

**Arbitrary powers.**
After cyclic reduction and merging end powers of the same generator, a mixed word has an even number of runs, hence at most \(2L\) runs and at most \(L\) powers of \(a\).
Height handles nonzero total \(t\)-exponent, and a pure nonzero \(a\)-power gives a single factor.
Cutting at a gap of length at least \(M/L\) leaves a span at most \(J\), including the singleton case.
The common translation is conjugation by a power of \(t\).
The exceptional site is at least \(R+1\) from the retained interval in either direction and occurs exactly once in \(W\), so prescribing \(\phi(W)=z\) respects every edge.
Centrality of \(v^M\) gives the formula with \(W^q\) also for negative \(q\).
Within each constant-\(q\) run, distinct successive heights imply distinct successive residues, and interval freeness gives a nonidentity factor.
Changes of \(q\) separate those factors by nonzero powers of the isolated generator, even if the residues agree across a change.
Each original factor costs at most \(2J+3\) syllables including both powers of \(z\), independently of the exponents.

**Truncation and the final group.**
In C588's algebra with one variable per site, \((1+X_i)^d=1+dX_i\) for every integer \(d\).
Reduction never increases the syllable count, and the top term for the resulting nonempty reduced word survives because no shuffle creates a square and the product of exponents is nonzero over \(\mathbb Q\).
This detects the translated product in the primed coordinate and every nonedge commutator of length four in the unprimed coordinate, since \(k\ge4\).
Equal sites and edges already commute, giving both directions for every integer shift.
The shift preserves the joint kernel by equivariance and permutation of the coordinates, so detection after conjugation suffices in the quotient.
The degree filtration bounds the nilpotency class by \(k\), and the first nonzero term survives nonzero powers.
Thus the site-generated image is finitely generated and torsion-free, and any torsion in the extension would lie there by height.
The shift has \(M\)-th power equal to the identity, so the preimage of \(M\mathbb Z\) is the stated direct product of index \(M\).
The pair generates because \(ta=v\), and finite enumeration of the shuffle classes and rational multiplication give a uniform word test.
For \(L\in D\) the commutator is freely nontrivial in the basis \(a,v\), with length at most \(2+2(4L+1)\) after substitution.
For \(R=2L\) the \(L+1\) optional distances affect neither \(M=(4L+2)L\) nor \(k=(2J+3)L\).

**Sources and limits.**
The cited sections identify the graph and amalgam normal forms in AM15 and DW13 and the reduced coefficient argument related to Wad15.
I checked those recorded interfaces and the specialization of C588's local calculation.
I found no missing source input at that scope.
I did not re-audit the external works, the other assertions of the cited Claims or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2266_v1.md#statement) | All parameters, commutations, short products, relation bound, structural and effective conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2266_v1.md#argument) | Whole proof from interval freeness through period separation and the equivariant nilpotent quotient. |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-vertex-group) | Reduced graph words, induced subgroups and splitting at a cyclic vertex. |
| [Finding](#finding) | [C377](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal form applied to the intersection with the earlier vertices. |
| [Finding](#finding) | [C588](../../claims/Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product) | Finite rational truncation, shuffle classes and reduced coefficients for cyclic sites. |
