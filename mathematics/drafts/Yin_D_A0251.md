---
author: Yin
---

# Small squared norm with integral ranks and all prime congruences

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md).
The swap construction in [C2655](../claims/Yin_C_A2655_v1.md#statement) tests generators of squared norm two but allows a half rank.
[C2208](../claims/Yin_C_A2208_v1.md#statement) gives global integer ranks in a normalized trace while requiring a large squared norm for all integral elements outside the unitary group part.
How small can the squared norm of one centered selfadjoint integral matrix be in a counterexample to logarithmic finiteness with all those arithmetic and rank tests?
Use **normalized** trace within the one amplifying matrix algebra, summed again over external matrix coordinates.

## A construction at squared norm eight

Start with the diffuse positive integral scalar \(B\) from C1114, with divergent logarithm.
Use two independent infinite cyclic phases in a direct product and take \(X\) as a diagonal matrix of order two.
The first diagonal entry is \((z+z^{-1})B\).
For the second choose a sum of independent pairs of inverse infinite cyclic letters so that the summed second moment is \(2^q\), with \(q\) sufficiently large.
The summed law is atomless, all odd moments vanish, and the logarithm is minus infinity.

Put \(m\) much larger than \(q\), and take a cycle on \(N\) vertices where \(N\) is a large power of two.
Give all but one edge weight \(1\), and the exceptional edge weight \(1+2^m X\), symmetrically in both directions.
Tensor this selfadjoint matrix with \(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\), whose square is \(2I\), and call the result \(Y\).
Its order is \(4N\).
The normalized second moment is
\[
           4+\frac{2^{2m+q+1}}{N}.
\]
Take \(N=2^{2m+q-1}\), giving second moment eight.
All odd moments vanish.
The cycle determinant at zero is, up to sign, \(2^{2m}X^2\) after scalarization because \(4\mid N\).
Thus the logarithm diverges.
For every fixed scalar spectral parameter the characteristic polynomial in the exceptional weight is not identically zero, since its linear coefficient comes from the two directed full cycles only.
This proves an atomless law and hence integer ranks on the entire polynomial ring.

At every odd prime the group has no torsion of that order and the normalizing denominator is a power of two.
At two, the baseline has moments \(2^{j/2}\) times ordinary cycle return counts at even \(j\), with second moment four and fourth moment \(24\).
It should give divisibility by \(2^{1+v_2(j)}\) at all even orders except possibly \(j=8\), where \(j/2=4\) already suffices.
The quadratic change in the defect carries the factor \(2^{j/2}\), since \(2^{2m+q-1}=N\).
The number of paths with two distinguished occurrences of the exceptional edge is divisible by \(j/2\) by rotation of marked positions.
All higher even powers of the defect are divisible enough by \(2^m\) for the normalized moments.
The arguments of C2208 then give all simultaneous determinant series and power trace tests.
The remaining issue is to lower this eight and determine the exact boundary.

## The lower obstruction

For a centered selfadjoint matrix with all power trace tests the second moment must be an even integer.
At second moment two with integer ranks on the generated ring, either the generator is scalar or its law has no atoms.
In the latter case the weighted incidence count of the integral entries allows at most one independent cycle per component on average.
A tree component gives atoms and is excluded.
A loop coming from a single involution uses one unit of degree, unlike a pair of inverse labels.
One must analyze the remaining components allowing both ordinary and such half-cost loops.
A component with at most two of these loops and no ordinary cycle uses only a dihedral subgroup after a gauge, so it has the determinant sign via finite approximations.
Thus squared norm four is the first plausible value.

## Reaching four with a variable unitary on the auxiliary space

I can replace the exceptional edge and its variance cost by a product of normalized integer matrices.
Take an integral \(k\)-square matrix \(B\) on any group.
Express it as a sum of signed group permutations divided out by a common factor, or use one color for each signed occurrence and duplicate it with cancellation on all the other rows.
Choose \(M=2^s\) strictly larger than \(2\|B\|_{\ell^1}\) and write \(D\) for the block diagonal of the \(M\) signed group permutations with sum \(2B\).
Taking the Walsh matrix \(W\) in the \(M\)-space, the projection \(P\) onto the uniform coordinate times the original space gives
\[
                        P D P=2B/M
\]
on its range.
Set \(Q=D^* P D\).
Let \(z\) be an independent infinite cyclic generator, used as a Haar phase.
The unitary
\[
                          U=(P+z(I-P))(I-2Q)
\]
has no constant eigenvalue on the complement of the two projections.
The usual two-reflection product would give a flat eigenvalue there.
At zero angle \(I-U\) detects the compression of \(Q\) to \(P\), which is \(4B^*B/M^2\).
On each two-dimensional block with compression parameter \(c\in(0,1)\),
\[
                         \det(I-U)=2c(1+z)
\]
up to checking the sign and ordering directly.
The signs give the same average if this is \(1-z\).
For \(c=0\) the two one-dimensional pieces give a constant eigenvalue one on \(P\) and a Haar phase on the matching part of \(Q\).
Outside these blocks the eigenvalue is \(z\).
Thus the averaged operator is diffuse when \(B\) is injective.
For injective divergent \(B\) it gives an infinite negative logarithm.
The variable \(z\) can instead be evaluated at a scalar in the calculation, using the trace on \(G\times\mathbb Z\).

The unitary is a product of \(4s\) normalized two by two Hadamard layers, interspersed with group permutations and signs, since each reflection about a uniform coordinate uses the Walsh matrix twice.
Place the factors as the edge weights on a cycle of length \(N\) divisible by four and a power of two, padding by pairs of inverse layers to a length much larger than \(s\).
Multiply each weight by \(\sqrt2\), absorbing permutations into neighboring layers.
This is a selfadjoint matrix \(Y\) over the integral group ring with four signed terms per row and per column.
Its normalized second moment is four.
Conjugation on the vertices puts all monodromy in a single edge.
The spectral law is \(\sqrt2(\zeta+\bar\zeta)\) for uniform choice of an \(N\)-th root \(\zeta\) of an eigenphase of \(U\).
A zero occurs only above the phase one, so this gives the exact logarithmic transfer to the original input.
In the injective case the law has no atoms.

For each even power \(n\), the zero-winding part of the normalized moment is \(2^{n/2}\binom{n}{n/2}\), divisible by \(2^{1+v_2(n)}\).
All winding terms have a factor \(2^{n/2}\), and the trace on the fixed auxiliary space and the \(4s\) genuine layers in \(U^j\) use at most \(\log_2(kM)+2s|j|\) denominator bits when \(k\) is a power of two.
Here \(|j|\le n/N\).
Take \(N\) large enough for the same divisibility.
For the counterexample take \(k=1\) and the C1114 group, where the odd primes cause no difficulty for the trace congruences.
This is a sharp first norm in this normalized selfadjoint test.
For the arithmetic version of a general transfer one can first pad \(k\) to a power of two.

A further question is whether the ring can be made the **whole** integral part of the commutative von Neumann algebra of \(Y\), as in C2208.
The spectral parametrization and evaluation at the free interior edges may recover all coefficients.
The measure also varies with \(N\), converging to the arcsine law scaled by \(\sqrt2\) with all moments through degree \(N-1\) exactly the limiting ones.

## Exact phase law and the integral part of the abelian algebra

The two-dimensional determinant is \(2c(1-z)\).
There is a cleaner calculation without choosing two-dimensional fibers.
For every \(j\ge1\) only the constant term in \(z\) contributes to \(\operatorname{Tr}U^j\).
It gives exactly \(\operatorname{Tr}_P(I-2C)^j\), with \(C=4B^*B/M^2\).
Consequently the unitary law in the summed trace is Haar with mass \(kM-k\) plus the integral of the Poisson probability measures at \(1-2c\) against the summed law of \(C\).
At \(c=0\) the Poisson measure is the point mass at one.
All \(c<1\).
Thus the unitary law has atom mass precisely \(\nu(B)\), absolutely continuous part equivalent to circle measure, and
\[
             \mathcal P(I-U)=2\mathcal P(B)+\operatorname{rk}(B)\log(8/M^2).
\]
For \(Y\) on the length \(N\) clock the nullity is \(2\nu(B)\), since the two roots \(i,-i\) occur above phase one.
The remaining product of the unscaled absolute values over the roots above one is \(N^2/4\) by differentiating \(x^N-1\) at \(i,-i\).
The full formula with omissions is
\[
      \mathcal P(Y)=\tfrac12(NkM-2\nu(B))\log2
                  +2\mathcal P(I-U)+2\nu(B)\log(N/2).
\]
This transfers both questions on the torsion-free class, including the uniform question since \(M,N\) are chosen from the order and coefficient sum.
With a target \(B\) already violating the question, all the output labels can be kept infinite by independent gauge letters on the clock vertices.

To realize the whole integral part as a polynomial ring, take a second block of the same order consisting of copies of
\[
                 Y_0=tD+t^{-1}D^*,\qquad
                 D=\operatorname{diag}(w,1)
                         \begin{pmatrix}1&1\\1&-1\end{pmatrix},
\]
on an independent \(\mathbb Z^2\).
Its law is arcsine on \([-2\sqrt2,2\sqrt2]\) because \(tD/\sqrt2\) is a Haar unitary.
The monic integer polynomials \(P_j\) with \(P_0=2,\ P_1=x,\ P_{j+1}=xP_j-2P_{j-1}\) yield
\[
                    P_j(Y_0)=t^jD^j+t^{-j}(D^*)^j.
\]
Together with the constant they are complete by the symmetric circle parametrization.
The \((1,1)\) coefficient at \(t^j w^j\) in \(P_j(Y_0)\) is one, from the path remaining at the first state.
Thus finite integral Fourier support of a bounded measurable function on this block forces a finite integral polynomial.
The first block's spectral measure at injective inputs is also equivalent to this arcsine law.
The additional factor two in the total order is harmless in the winding moment calculation.
This gives the integral-part assertion, all tensor and permutation versions as in C2208, and global normalized rank tests in the cases admitting them.

For the lower threshold use the finite graph of any selfadjoint integral matrix.
An atomless law excludes every component that, after tree changes of coordinates, is supported on a finite subgroup.
In a component with \(r\) vertices there are at least \(2r-2\) coefficient squares on a tree, and at least two more because a lone leftover identity or involution does not suffice.
At mean two every component therefore has just one extra independent edge or an inverse pair at a diagonal, or two self-inverse labels.
In any case its support after a gauge generates a cyclic or dihedral group.
These groups give the determinant sign for all integral polynomials by finite quotients.
This makes four sharp for the stated normalized matrix problem.

## No enlargement for the main two tests

Set the phase to the constant \(-1\) if an atomless law is not required.
Write \(m_0=kM,\ r=\operatorname{rk}B,\ \nu=k-r\).
Then \(U=(2P-I)(I-2Q)\) and
\[
           (I-U)/2=P Q+(I-P)(I-Q).
\]
Its product with its adjoint is \(C\oplus (I-P)(I-Q)(I-P)\).
The second law equals the law of \(C\) plus \(m_0-2k\) copies of the point one by passing between the two Gram products of \((I-P)Q\).
Thus the nullity of \(I-U\) is \(2\nu\) and its omitted logarithm is
\[
                (m_0-2\nu)\log 2+2\mathcal P(B)+2r\log(2/M).
\]
The same cycle formula uses \(2\nu\) in place of \(\nu\) at phase one.
This proves an equivalence even over one fixed group.
The independent infinite cyclic phase is useful for the counterexample with all the normalized arithmetic and rank tests.

## A test on one fixed torsion-free group

For rational \(\alpha,\beta>0\) with \(\alpha+\beta<1\), require agreement to degree \(\lfloor D^\alpha\rfloor\) and a dominated arcsine fraction \(1-D^{-\beta}\).
For padded order \(k\) choose powers of two \(M,N\) at rates slightly above \(\beta,\alpha\) relative to a new scale \(2^t\) so \(D=2NkM\le2^t\) eventually.
Then the construction above gives the desired tests with \(\mathcal P_\tau=\tfrac12\log2+(2\mathcal P(B)+k\log(8/M^2))/(NkM)\).

For uniform bounds embed in \(V_0\) of C2590.
It contains all finitely presented torsion-free groups via C561.
Thus even individual finiteness of this test there implies complex strong Atiyah for finitely presented torsion-free groups by C1396 at \(k=1\).
Selection in C2541 then gives the full lower bound on \(V_0\) from a bound on these tests there.
Use C2590 (2) only on all matrices, since substitutions need not preserve injectivity or any of the other tests.
For individual finiteness on the entire torsion-free class, use varying two-generator groups, then C1114 and the same selection.

Take C1222 on its single finitely presented group.
If its negative normalized logarithms grow as a positive power, this still holds after taking \(M,N\) both comparable to a sufficiently small positive power of \(k\).
One embedding of the fixed enlarged group suffices for all sizes and all labels.
The resulting laws over \(V_0\) have vanishing total variation error, growing exact moment ranges and even continuous strictly positive densities relative to the arcsine law by (4) of C2656, since the finite inputs are boundedly invertible.
Their normalized logarithms are finite and still tend to minus infinity at a power rate.

## The trade between moment order and mass

Take \(D=2^h\) and \(N=2^{\lfloor \alpha h\rfloor+1}\) for a rational \(0<\alpha<1\).
Then \(M=D/(2kN)\), so the discrepant mass \(1/(2M)\le 2k D^{\alpha-1}\).
We can replace \(D^{1-\alpha-\beta}\) by any prescribed computable integer function \(a(D)\to\infty\) by waiting until \(a(D)\ge 10\pi k\).
On each successive sector of length \(2\pi/N\), the difference from uniform probability in conditional distribution functions is at most \(1/(2M)\).
This gives a coupling in angle and hence in the output with error \(2\sqrt2\pi/(MN)<10/(MN)=20k/D\).

Take \(M>4d\) for the calculation.
For all real \(\psi\), setting \(E=2\sqrt2\cos\psi\) replaces \(\log(2c)\) in the mixture integral by \(\log|1-(1-2c)e^{iN\psi}|\).
This follows by evaluating the root product at \(e^{\pm i\psi}\).
It gives simultaneous global minima at all \(E\) from \(N\)-th roots of unity and no other minima.
There is never an atom.
Off those points the integral is finite, including for the divergent example on the group with torsion.
In the growing torsion-free family every member has analytic density relative to the reference law and realizes the same finite loss on a growing grid.
