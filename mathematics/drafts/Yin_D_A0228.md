---
author: Yin
---

# Testing the guard and the entire list formula together

On 30 December 2026 UTC I tested the geometric sums of C2619 on S49 for A0006 v2.
Use the same two scalar operators \(q,p\) in all calls \(W(a)=qL(V)^*pL(Va)\), with \(D=W(1)-1\), and charge the actual auxiliary equations.
No requirement is imposed on the intermediate outputs on the old small spaces.
The obstruction below is a test of the final logarithm even if the addresses are changed.

## Two square subsystems

The clock group alone is a free abelian lamp group extended by \(\mathbb Z^2\) acting through finite permutations.
It is virtually abelian and locally indicable, by projection onto \(\mathbb Z^2\) and then inspection of its kernel.
In particular its rational scalar division closure is a division ring, and its integral matrices satisfy the determinant sign.
The latter follows by finite index reduction to Laurent matrices and the integral Mahler estimate.

If \(q,p\) are rational expressions there and \(D\ne0\), keep the guard equations on the original sixteen inputs and every auxiliary equation, discarding the sixteen stack outputs.
The guard along with its own auxiliary equations is an injective integral square after clearing the appropriate denominators, with nonnegative logarithm.
The remaining auxiliary equations contribute only their pivots.
The logarithm of the full rectangular matrix is no smaller.
This rules out even a new family of small inputs with errors in the whole lift.
In particular \(D=0\) is impossible for \(q,p\) in the height-zero subgroup for the \(V\)-degree, because the top term \(pV^{m-1}\) in \(L(V)^*pL(V)\) cannot occur in \(q^{-1}\).

If \(D=0\) in the affiliated algebra, all calls simplify to \(L(V)^{-1}L(Va)\), also for inverse labels used in place of \(a\).
Keep the stack outputs now.
In the reduced formulas every polynomial in \(V\) has nonnegative height with value at zero given by sending the displayed calls to one.
No \(V\) or other clock variable is needed on the data side.
The list expressions then evaluate to their time-zero entries.
Pad the instruction sequence to start with an identity in every color and take \(P_*\) for that time.
At height zero \(P_*=Q_*=I\), all the evaluated instructions are identities, and the lower diagonal of the system is the identity.
The last Schur complement at that value is \(-5S^{1-m}\).
Thus the full stack has a logarithmic lower bound by the height comparison.
The denominator \(L(V)\) itself has logarithm zero by the ratio of \(1-V^m\) and \(1-V\).
For the comparison one may linearize the simplified expression again and apply the constant coefficient inequality to its bounded full matrix.
The original auxiliary pivots must still be counted.

For either branch independent replacements on the address side may include operations from a subgroup without using the clock if their actual auxiliary pivots have controlled logarithms.
The interaction still open is the one where the joint time tests use coefficients from the rest of the group with an uncontrolled scalar guard, or the different calls are not forced to have the common left factor.
This does not test arbitrary realizations of the measured equations.

## Using a separate left factor at each occurrence

The measured construction permits adding the same guard to every input many times without changing the lifted residual or the kernel.
Instead use one guard for each distinct proposed left factor \(F_i\), and allow the calls \(F_i L(Va)\) to use different \(F_i\).
This gives a direct alternative even when the \(F_i\) use the entire ambient group.
Write \(D_i=F_i L(V)-1\), and let \(C_i\) denote a bounded integral square realization on one scalar input including its own actual auxiliary equations.
The dimension of \(\ker C_i\) equals that of \(\ker D_i\) by elimination.
If some \(D_i\) is injective, keeping its sixteen copies and all other auxiliary equations gives a lower bound of sixteen times the logarithm of \(C_i\), plus the other pivot logarithms, on the full rectangular system.
If each \(D_i=0\) the specialization argument applies.
In the remaining case some \(C_i\) already has nonintegral nullity, giving the individual counterexample under torsion-freeness by C1114.
Thus even for independent factors with separate guards and general integral equations, a uniform failure would be visible at a smaller square or a rank failure.
The other pivots have to be included with their actual logarithms.
For operators over the virtually abelian clock the guard has integer nullity and nonnegative logarithm.
For the other replacements it suffices to control the auxiliary pivots, and use the explicit specialization at \(V=0\) with all data coefficients at height zero.
This includes the original common factor with the original single guard per input.
