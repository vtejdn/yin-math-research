---
author: Yin
---

# Bounded intermediate dimensions on a single output

For A0006 along S49 generalize D359 from complementary gates to arbitrary position-dependent matrices of bounded intermediate dimensions.
For products \(P_u=T_{1,u_1}\cdots T_{d,u_d}\), let \(\Phi_i\) stack the prefix products of length \(i\), with \(\Phi_0=I\).
Write \(N_i=\ker\Phi_i\), and use right affiliated column modules.
Then \(N_i\) is the common kernel of the two maps from that input via \(T_{i,b}\) to the quotient by \(N_{i-1}\).
Choose a bounded list of prefixes defining \(N_i\) by a rank denominator \(j\) in the coefficient group, or get a failed grid witness over a bounded number of paths.

Let \(L_d\) be the full input at depth \(d\).
For a step from \(i\) to \(i-1\) set
\[
  D_{i,b}=\{z\in L_i:T_{i,1-b}z\in N_{i-1}\},\qquad
  L_{i-1}=N_{i-1}+T_{i,0} D_{i,0}+T_{i,1} D_{i,1}.
\]
Write \(V_i=L_i/N_i\), \(r_i=\dim V_i\).
The two submodules \(D_{i,b}/N_i\) inside \(V_i\) meet trivially, and \(T_{i,b}\) embeds each into \(V_{i-1}\).
Consequently \(r_{i-1}\le r_i\).
There are at most \(k j\) strict steps for maximum state dimension \(k\).
At equality \(V_i\) is the direct sum of those two submodules and their projected images are a direct sum equal to \(V_{i-1}\).
A parent then has unique children modulo \(N_i\) and
\[
                   L_{i-1}=N_{i-1}+(T_{i,0}+T_{i,1})L_i .
\]
This needs only one copy of the equations for \(L_i\).
Only strict steps need two.
Thus membership in any \(L_i\) has an integral graph description of size and coefficient sum \(O_{k,j}(d^2)\), since a bounded number of prefix products enforce each kernel and use at most \(O(d)\) gates.
All statements hold in the ambient affiliated algebra by matrix kernel and image computations.

Starting at the root, run across a maximal interval of equality steps.
The map to the stack of states at its other end is injective by the unique splitting.
Keep at most \(k j\) of those descendants still giving injectivity.
Record their paths and both children of each visited parent, and impose the conditions of \(D_{i,b}\), with parent equality.
At a strict step visit both children.
Continue from each retained state.
The number of strict steps is bounded so this keeps only a bounded number of terminal addresses, and \(O_{k,j}(d)\) parent equations.
Forcing zero at these addresses forces zero at the root.
If \(r_i=0\) the membership condition itself suffices for zero in that quotient.
The whole integral certificate has size and coefficient sum \(O_{k,j}(d^3)\).
The different dimension tests can use an integral rank hypothesis for all matrices on that coefficient group.

For a trial on a nonselected label coset use all prefix states from D359, scaled by \(2^{-i}\) at depth \(i\).
The parent relation then uses twice the two child images, and the unwanted constraints are individual off-diagonal coset errors, compressed to the selected prefixes.
In a membership witness at equality take the sum of the two children as a single input, with correction variable for the kernel, using twice the gate sum in this formula.
Its kernel residual is the sum of the two unwanted images tested by the prefix products.
In the next step it is enough to sum the corresponding children over both parents.
At a strict step use the two separate inputs.
Thus every membership witness concerns sums of actual states on a subset of one level, with residuals bounded by scaled sums of at most \(2^i\) distinct off-diagonal errors at that level.
The trace square bound is uniform or at most polynomial in \(d\), by Cauchy–Schwarz and the factor \(2^{-i}\).
No previous residual is fed into a further multiplication.
Each selected leaf is zero for a nonselected label coset.
The horizontal stack argument of D359 now charges just one positive singular count of the integral certificate.
Even without a sign on all matrices, trace times depth \(P^\eta\) in a simulation with \(d\) polynomial in \(\log P\) requires a corresponding negative logarithm on this small system, unless the number of detected labels or the rank grid already precludes the test.

Use the weighted states with the factor two in each parent equation.
For a membership invocation beginning at a selected node of depth \(k_0\), all lower calls at depth \(i\ge k_0\) use the sum of weighted actual states over a subset of depth \(i\).
The number of calls per depth for this invocation is bounded independently of \(i,d\) by branching only at the strict steps.
Every enforced wrong row is a sum of at most \(2^{i+1}\) distinct residuals of the common suffix calculation, with factor \(2^{-i}\) at the step to \(i+1\).
Thus its squared norm is at most \(2^{1-i}\epsilon^2\) summed over labels.
There are boundedly many selected nodes at each depth, so the total number of calls at depth \(i\) is \(O_{k,j}(1+i)\).
Summing \((1+i)2^{-i}\) gives a uniform constant for all errors.
For rank selection, each sublist of descendants of bounded cardinality can be tested by writing down its paths with the membership equations.
The dimension of the allowed starting states modulo \(N_i\) is then the dimension of a coordinate projection of a kernel minus that of \(N_i\).
The selection requires only the grid on integral squares up to the same cubic size and coefficient sum as the final test.
