---
author: Yin
---

# Twisted transports and tests of pairs of orbits

For A0006 v2 on S42, D274 identifies sites along edges of a graph of groups.
A cycle of identifications can act on its site group by a nontrivial automorphism.
Use the finite word criterion C2694 on a larger product of relations to allow the twists.

Let \(P\) act on a countable graph by automorphisms, with site groups \(A_v\) and transport isomorphisms \(\alpha(p,v):A_v\to A_{pv}\) composing as the action.
Choose representatives \(v_i\) with stabilizers \(H_i\).
In a finite test use only finitely many orbits.
Choose quotient maps \(P\to Q_i=P/N_i\) with the following properties.

* The image of \(H_i\) is amenable, and its transport on \(A_{v_i}\) factors through this image.
* Distinct tested sites in an orbit stay distinct in \(Q_i/\overline H_i\).
* For any two orbits \(i,j\), including equal orbits, the tested edges and tested nonedges on distinct sites have disjoint sets of double cosets in \(Q_{ij}=P/(N_iN_j)\).
  The coset is that of \(a^{-1}b\) for the ordered pair \(a v_i,b v_j\), modulo the images of \(H_i,H_j\).
* All these groups \(Q_i,Q_{ij}\), as well as \(P\) and the site groups, satisfy the finite list hypothesis C2586 (1) with repetitions in the same class.

The quotients can depend on the test.
They may all be \(P\) for amenable stabilizers.
For a fixed choice \(N_i\le H_i\) the last two separation conditions on sites and pairs are automatic by normality, since \(N_iN_j\) is invisible in the original double cosets.
In particular arbitrary actions by shifts factoring through those quotients should be allowed, with no amenability of the original stabilizers.

Keep the faithful shift on \(B_P\), and add the Bernoulli factors of the quotients acted upon by projection.
At a tested site choose a lift in \(Q_i\) using the least independent label on the translate of a Følner set of the image of \(H_i\), as in C2585.
The lift moves equivariantly with high probability on the fixed finite test.
If the site is \(a v_i\), the lift has form \(\overline a\overline h\) and we identify the original site with its type group by the inverse of \(\alpha(a h,v_i)\), independent of the chosen representative \(h\) by the factorization.
Thus at the end of a word the same transported group element is seen as at the moment of reading its letter.

Use the type and a random finite name at this lift for equality.
For pairs of types compare the names of the projected lifts in \(Q_{ij}\), recording in addition on the first side the names of its right translates by all finitely many possible differences on tested edges of the given types.
If no accidental name collisions occur, the finite graph of resulting colors realizes all required incidences in both directions.
No equivariance of the colors outside the finite test is needed.
The word model on the Bernoulli space of the finite graph product of the actual type groups works as in C2694.

This addresses gluing when each component of the graph of types in D274 has at most one independent cycle, including HNN twists at a single site.
For higher rank, try approximations by replacing a free stabilizer with amenable quotients and retaining all tested incidences.
If the twist action factors through an amenable quotient and the stabilizer is a free factor, this is particularly plausible.

One can also replace \(A_{v_i}\) by another group \(D_i\) in the same class at each finite test.
Use a homomorphism \(f_i:A_{v_i}\to D_i\), injective on any prescribed finite subset, intertwining the stabilizer action with an action \(\beta_i\) of \(\overline H_i\).
For a site \(v=a v_i\) and a lift \(\bar a\bar h\) represent \(b\in A_v\) by
\[
           \beta_i(\bar h)^{-1} f_i\big(\alpha(a,v_i)^{-1} b\big).
\]
Changing \(a\) to \(ak\) changes \(\bar h\) to \(\bar k^{-1}\bar h\), preserving this expression.
For every tested nonidentity lamp word choose a nonempty reduced form before choosing the quotients.
Require that its individual nonidentity syllables survive, first transported back to the representatives.
A reduced form remains reduced after the induced graph embedding and the individual homomorphisms.
Identity words remain identities by the graph product presentation.
This allows twist actions on finitely generated residually finite groups to use characteristic finite quotients, even if the whole automorphism image is nonamenable.
