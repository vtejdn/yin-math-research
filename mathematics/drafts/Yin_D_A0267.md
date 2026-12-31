---
author: Yin
---

# Comparing marks by the minimum on a common finite list

For A0006 v2 on S49, the delay test in D266 asks whether new relations can already change a regular observation by order \(1/j\) when the first relation has length of order \(2^j/\sqrt j\).
We test the actual lift, including the case of changes in a quotient while large subgroups stay unchanged.
C2273 assumes a domain for the amenable marking.
C1811 and C1812 give regular couplings in rank for abelian and virtually abelian markings.
The probability of a shared minimum is the intersection over union probability of C422 (9).
Here the same event can be used as the initial projection for a unitary between the two regular representations inside a group von Neumann algebra.

Take marked groups \(G_i\to Q_i\), \(i=0,1\), homomorphisms, and a common nonempty finite list \(F\) of positions \(f_i\) distinct on each side.
Choose lifts \(v_f^i\in G_i\).
Require equality of the tables of equalities among \(f_i^{-1}g_i\) for \(f,g\in F\).
Identify those finite sets in a common index set containing each \(Q_i\), otherwise disjoint.
For each paired letter \(s_i\) retain any subset of matched edges \(s_i f_i=g_i\) in the quotients.
Their labels \((v_g^i)^{-1}s_i v_f^i\) are in the projection kernels.
Assume the two lists of those labels for all retained edges generate isomorphic subgroups with the labels corresponding.
Use the amalgamated product of \(G_i\) over that subgroup.
The two actions by left multiplication on \(Q_i\) extended by the identity off the respective copies give one action because the common subgroup fixes everything.
Adjoin independent circle coordinates on the index set, by a restricted free abelian lamp group.
In particular the auxiliary group remains torsion-free for torsion-free inputs.

Write \(p_f\) for the event that the identity is the minimum among the uniform coordinates at \(f_i^{-1}F_i\), common to the two actions.
The projections \(v_f^i p_f(v_f^i)^{-1}\) partition one for each \(i\), since they test the minimum at \(f_i\) in \(F_i\).
Hence
\[
                        U=\sum_f v_f^1 p_f(v_f^0)^{-1}
\]
is unitary.
If \(s_i\) is a letter and \(f\to g\) is retained, the operators \(s_1 U\) and \(U s_0\) agree on the projection \(v_f^0 p_f p_g(v_f^0)^{-1}\).
This uses equality of the labels and their commutation with the lamps.
The projection trace is \(1/|F_0\cup s_0^{-1}F_0|\) in quotient notation.
Thus the rank distance costs at most one minus the number of retained sources divided by this union size.
For two markings agreeing through radius \(4r\) on word equalities to the identity, take the actual groups as quotients and any \(F\) inside the \(r\)-ball with the same representatives on both sides.
Retain all letter edges, so the cost is exactly bounded by the symmetric difference over union.
Averaging over the possible radii gives \(O(\log |B_r|/r)\).
One can instead take the best finite Følner set, giving rank convergence near every amenable marking with no domain hypothesis.

C1812 transfers this to rational expressions with relative inverses and to changes at vertices of arbitrary graph products.
In particular the uniform distance between singular distributions is small for every bounded format.
For \(F_N(z)=|N^{-1}\sum_{a<N}z^a|^2\) of D266, the variation as a function of \(|1-z|\) is bounded independently of \(N\) by the sine quotient.
The difference of observations is bounded by an absolute multiple of the rank distance for every \(N\), without paying a factor \(N\) for the power.
This constrains the actual group models in D266 even on observations far beyond the matched length.
