---
author: Yin
---

# Cyclic difference equations with a spectral gap and reduction of the scaling relation

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Consider the scale \(1/64\) and two left fractions with denominators \(1-g\) and \(1-h\).
The test below requires failure of a division ring embedding in characteristic two even when \(g,h\) do not commute and no quasimorphism detects either label.
With rational numerators the field can be taken to be \(\mathbb F_2\).
With complex numerators a finite extension may be needed.

The key is a closure property of sums of cyclic fractions.
With a spectral gap the leading coefficients of a common solution initially lie in a Hilbert space on cosets.
The individual difference equations force these vectors to have finite support.
We can then remove the poles one order at a time.

## Statement

### Closure under solving a system of cyclic differences

Use regular left convolution on a countable discrete group \(G\), with group trace \(\tau\) and affiliated algebra \(U\).
A cyclic fraction here is a term
\[
                        b(1-\beta k)^{-r},\qquad
           b\in\mathbb C G,\quad |\beta|=1,\quad
                       r\ge1,\quad |k|=\infty ,                     \tag{1}
\]
where \(|k|\) denotes group order and the exponent is integral.
The inverse exists by the Haar spectral measure.
Take distinct cyclic subgroups \(\langle k_j\rangle\) with pairwise trivial intersection.
For each one allow a finite set of phases and prescribe a positive integer order bound for each phase.
Let \(V\) be the space of finite sums of (1) with these generators, phases and order bounds, plus group-ring elements.
All numerators have finite support.
Any finite list of cyclic fractions can be put in such a space, by choosing a common power within each class of commensurate cyclic subgroups, allowing inversion of the generators and using the finite geometric sum.

For a finite nonempty list put
\[
      A_i=(1-\alpha_i g_i)^{p_i},\qquad |\alpha_i|=1,\quad
         |g_i|=\infty,\quad p_i\ge1 \ \text{integral}.
\]
Suppose there is a spectral gap
\[
                          H=\sum_i A_i^* A_i\ \ge\ c I,\qquad c>0.    \tag{2}
\]
In particular this holds if \(\langle g_i:i\rangle\) is nonamenable.
Then
\[
              Z\in U,\quad A_i Z\in V\text{ for every }i
                             \quad\Longrightarrow\quad Z\in V.       \tag{3}
\]
The same conclusion holds entrywise with scalar diagonal differences.
In particular no new right cyclic subgroups, phases or higher orders are needed in the solution.
There is no assumption on distortion of the cyclic subgroups in \(G\).

### The scaling test over a residue field

Now take \(G\) torsion-free, \(g,h\ne1\), and
\[
        a=(1-g)^u,\quad c=(1-h)^v,\quad
        P=a^{-1}b,\qquad Q=c^{-1}d,\qquad
        0\ne b,d\in\mathbb CG,\quad u,v\ge1 \ \text{integral}.
\]
Suppose in \(U\) that
\[
                             P Q=\lambda Q P,\qquad
                                \lambda\in\mathbb C^\times .        \tag{4}
\]
No injectivity of \(b,d\) is assumed.
Choose any prime \(p\) for which \(\mathbb Z[\lambda]\to\mathbb F_p\) can send \(\lambda\) to zero.
For an algebraic multiplier these are the primes dividing the constant term of its primitive integral minimal polynomial, by Gauss's lemma.
For a transcendental multiplier every prime works and we can also use the target \(\mathbb Q\).
Write \(k_0\) for the chosen target.
One can interchange \(P,Q\) and use \(\lambda^{-1}\) throughout.

For a finite extension \(k/k_0\) there exist nonzero \(b',d'\) in \(kG\) supported inside the respective supports of \(b,d\) and a nonzero \(w\in k[\langle g,h\rangle]\) such that
\[
                              w b'\, c^{-1}d'=0 .                    \tag{5}
\]
Here (5) means a zero sum of ordinary cyclic fractions, by collecting on actual cosets and cancelling group-ring terms.
In particular it holds in any ring receiving \(kG\) in which every \(1-h^m\), \(m\ge1\), is invertible.
If \(\langle g,h\rangle\) is nonamenable we take \(w=1\).
If \(b,d\) are rational and \(\lambda=s/t\) with \(s,t\) coprime nonzero integers and \(p\mid s\), we may take \(k=k_0=\mathbb F_p\) and use the actual reductions after independent rescalings of \(b,d\) to primitive integral coefficients.

Consequently the following restrictions hold.

* The group ring \(kG\) cannot embed in a division ring.
* Put \(K=\operatorname{Comm}_G(\langle h\rangle)\), the subgroup of labels conjugating this infinite cyclic subgroup to a commensurate one.
  Suppose any \(x,y\) in the support of \(d\) with \(xy^{-1}\in K\) have \(xy^{-1}\in\langle h\rangle\).
  Then \(kG\) has **ordinary nonzero zero divisors**.
  This condition is automatic if \(K=\langle h\rangle\).
  For \(w=1\) the corresponding condition on \(b\), using \(x^{-1}y\), also suffices.

For the scale \(1/64\) one switches the fractions, so the cyclic subgroup in the second test is that of \(g\) and the support test uses \(b\).
For a nonzero Laurent polynomial denominator in each generator whose nonzero roots are roots of unity, first rewrite it using a power of \(1-g^M\) or \(1-h^N\) as in [C2248](Yin_C_A2248_v1.md#the-comparison).
The assertions concern the rewritten data.
For rational Laurent polynomials the rewriting can be over \(\mathbb Q\).
These tests impose necessary conditions on a construction and give no unconditional answer for all torsion-free groups.

## Argument

### Recovering a continuous vector on the cosets

We first check (2) in the stated nonamenable case.
The regular representation restricts to copies of that of the generated subgroup.
If (2) fails there are unit vectors in its regular representation on which all \(A_i\) tend to zero.
Spectral calculus for each unitary, or the power mean inequality, gives the same for \(1-\alpha_i g_i\).
The squared absolute values of the vectors are probability densities asymptotically invariant in \(\ell^1\) under every \(g_i\), by Cauchy--Schwarz.
Integrate the sizes of their positive superlevel sets and the sums of sizes of the symmetric differences with their left translates by the \(g_i\).
The first integral is one and the second tends to zero.
Thus finite nonempty level sets give the Følner condition, contrary to nonamenability.

Let \(X_i=A_i Z\in V\).
By (2) the unique possible value is
\[
                          Z=H^{-1}\sum_i A_i^* X_i.                 \tag{6}
\]
Here \(H^{-1}\) is an operator norm limit of group-ring elements, by polynomial approximation on a compact positive interval.
For \(k=k_j\) choose representatives \(x\) of the cosets \(x\langle k\rangle\).
Identify the Fourier coefficients of an \(L^2\) element \(B\) with the vector over those cosets
\[
                    B(z)=\left(\sum_n B_{x k^n} z^n\right)_x ,
                          \qquad |z|=1 ,
\]
using Haar measure and square norm.
Right multiplication by a bounded function \(f(k)\) multiplies the vector by \(f(z)\).
Left translation by \(s\) acts by a unitary \(\pi_z(s)\) sending the coordinate vector at \(x\) to \(z^l\) times that at \(y\) when \(s x=y k^l\).
These are representations, strongly continuous in \(z\) by finite approximation of vectors.

For a group-ring element \(B\), \(\|\pi_z(B)\|\le\|B\|\) at every \(z\).
Indeed test a finite vector times an indicator of a small arc in the circle decomposition.
Failure at one point would give failure on an arc by continuity.
In particular every operator norm limit of group-ring elements gives a continuous coset vector, uniformly approximable in vector norm by finite group-ring vectors.
This follows by applying the represented operators to the constant coordinate of the identity, with the representative of its coset chosen to be the identity.
The result agrees almost everywhere with the \(L^2\) vector.
This argument applies to all left coefficients in (6) after expanding the \(X_i\).

### Separating the top order

We detail the part of the [projection argument of C2248](Yin_C_A2248_v1.md#testing-the-remaining-poles-in-operators) needed here.
Suppose a sum of the form (1) with these operator norm limits as left coefficients, plus a bounded term, vanishes in \(U\).
Combine identical triples of generator, phase and order.
If \(R\) is the largest order present, the coefficient vector at \(z=\beta^{-1}\) of each order \(R\) term is zero.

In fact test one such term on \(p=\mathbf1_{(\epsilon,2\epsilon]}(|1-\beta k|)\).
Multiply all \(L^2\) norms by \(\epsilon^{R-1/2}\).
If the vector value is nonzero, the scaled norm on \(p\) stays bounded below by a positive constant for small \(\epsilon\), by continuity and \(\tau(p)\asymp\epsilon\).
Restrict further to
\[
           P=p\wedge\bigwedge_{l}\big(1-q_l\big),\qquad
           q_l=\mathbf1_{[0,\delta\epsilon]}(|1-\beta_l k_l|),
\]
where \(l\) runs through terms with other generators and \(0<\delta<1/2\).
Then \(\tau(p-P)\le\sum_l\tau(q_l)=O(\delta\epsilon)\), by taking the kernel of the stacked \(q_l p\) on \(p\).
The scaled loss of the tested term is \(O(\sqrt\delta)\) by boundedness of its coefficient and the inverse bound \(\epsilon^{-R}\) on \(p\).
Fix \(\delta\) so the lower bound persists.
Terms of lower order at that phase on \(k\) tend to zero in the scaled norm, as do terms at a different phase on \(k\) and the bounded term.

For another generator put \(f_l(k_l)=(1-\beta_l k_l)^{-r_l}(1-q_l)\).
The squared norm of \(f_l(k_l)p\) is exactly \(\|f_l(k_l)\|_2^2\tau(p)\), since the two cyclic algebras have orthogonal centered parts by their Fourier supports.
The circle integral gives \(\|f_l(k_l)\|_2=O((\delta\epsilon)^{1/2-r_l})\).
On \(P\) we may use \(f_l\) for the corresponding inverse power.
By right restriction from \(p\) and boundedness of its left coefficient the scaled norm is \(O_\delta(\epsilon^{R-r_l+1/2})\).
Thus the tested term cannot cancel.
This proves the assertion without differentiability of any coefficient vector.

### Finite support of a solution at one phase

Take the largest order \(R\) in the \(X_i\).
For a generator and phase of that order write \(b_i\) for the corresponding numerator of \(X_i\), possibly zero.
In (6) use \(B=H^{-1}\sum_i A_i^* b_i\) as numerator.
Apply the preceding separation to each zero residual \(A_i Z-X_i\).
For \(z=\beta^{-1}\) we obtain
\[
                   \pi_z(A_i) \xi=b_i(z),\qquad \xi=B(z),           \tag{7}
\]
where \(\xi\) is square summable and the right sides have finite support.

To see that \(\xi\) has finite support, consider each \(g_i\) on its orbits in the set of cosets, with the unit phases of its action.
On an infinite orbit remove the phases by a diagonal unitary along the orbit, also absorbing \(\alpha_i\).
There (7) is an ordinary \(p_i\)-th difference with finitely supported right side.
A sequence with that difference zero on a tail is eventually a polynomial of degree less than \(p_i\) there, by successive summation.
Square summability makes it zero on that tail, at both ends.
On a finite orbit meeting the right side the support is already finite.
Only finitely many orbits meet that side.
On all other orbits the homogeneous equation gives
\((1-\alpha_i\pi_z(g_i))\xi=0\) on the orbit, since the difference is normal.
It follows that \(\xi-\alpha_i\pi_z(g_i)\xi\) has finite support for each \(i\).

Join cosets by the generator edges and remove the finitely many edges on which the resulting equality fails.
On each remaining connected component \(|\xi|\) is constant, hence zero on any infinite component.
Only finitely many components touch removed edges.
On any original component untouched by the removals, \(\xi\) restricted to that component is killed by every \(\pi_z(A_i)\).
The inequality \(\pi_z(H)\ge cI\) holds by the same finite vector and arc test used above.
It forces this restriction to vanish.
This proves finite support.

Lift \(\xi\) by the chosen representatives to a finite group-ring element \(b\).
For every \(i\), the numerator \(A_i b-b_i\) has zero vector at \(\beta^{-1}\).
Division of the finitely many Laurent polynomials on the cosets therefore gives a right factor \(1-\beta k\) in the group ring.
Subtract \(b(1-\beta k)^{-R}\) from \(Z\), and its images from the \(X_i\).
This lowers the order at this generator and phase without adding any others.
Repeat until all right sides are group-ring elements.
At that stage (6) gives \(Z\in L^2\) for the remaining solution.
Using just one equation along the orbits of left multiplication by \(g_i\) in \(G\), all infinite, the same two-tail summation argument gives finite support.
This proves (3).

### Finite coordinates for rational cyclic fractions

We prepare to apply (3) and reduce coefficients.
For a finite list of cyclic terms with poles at one pass to common generators \(k_j\) as in the statement, keeping poles at one.
All rewritings of \((1-x)^{-r}\) with \(x^m=k_j\), \(m\ne0\), use integer Laurent polynomials in \(x\) and the denominator \((1-k_j)^r\).
This includes a negative \(m\) by inversion.
For each generator use fixed coset representatives as above.
The coordinates of a finite cyclic sum consist of its finite group-ring part and finitely many coefficients of
\[
                         x(1-k_j)^{-r},\qquad r\ge1,                \tag{8}
\]
with \(x\) a chosen representative.
Obtain them by taking the principal part of each Laurent fraction at one, collecting the remaining polynomials as group-ring terms.
For these operations integer inputs give integer outputs by expansion at one or division by \(1-z\).
Over \(\mathbb C\) this is a unique description of the value in \(U\).
Indeed the separation above eliminates every top coefficient of a vanishing sum in these coordinates, and then one continues in lower orders.

Over any field use the same coordinates with zero defined by vanishing of all coordinates.
Left multiplication by group elements and finite linear combinations acts by translation followed by the same Laurent operations.
This is a left module, since sequential shifts on each coset are multiplication by the corresponding Laurent monomials, and the polynomial parts behave as ordinary group-ring elements.
The operations commute with change of coefficients.
Zero in these coordinates is an identity after any evaluation inverting the original and common denominators.

For every infinite order \(l\), left multiplication by \(1-l\) is injective on this module over **every** field.
Indeed in a vector fixed by \(l\) the finite set of cosets with nonzero principal parts for each \(j\) is permuted by \(l\).
Translation to a new representative multiplies the Laurent fraction by a monomial, which preserves nonzero principal parts.
Some \(l^N\), \(N>0\), thus preserves each of these cosets.
Two such cosets for different generators are disjoint, since at a common label \(y\) the nonidentity \(y^{-1}l^N y\) would belong to both cyclic subgroups.
On each occupied coset combine its principal part and the polynomial coefficients there.
Invariance by \(l^N\) would make this Laurent fraction invariant under multiplication by a nonconstant monomial.
It must vanish in the rational function field.
The remaining group-ring part also vanishes by infinite order.
This proves injectivity and hence the same for positive powers of \(1-l\).

### Two ways to remove the outer denominators

Let \(L=\langle g,h\rangle\) and set
\[
                          X=b c^{-1}d,\qquad Y=d a^{-1}b .
\]
These are finite cyclic sums by moving the right labels across each inverse.
All generators needed are conjugates of \(h\) or \(g\) and their powers.
Fix the common generators for the entire lists allowed by the prescribed supports of \(b,d\).
For (5) alone one can use just the common generators for the terms of \(X\).
Indeed changing to a further common power is injective on the coordinates over any field.
To see this on a cyclic group, split a fraction along the finitely many cosets of the smaller subgroup.
If all resulting components are Laurent polynomials there, recombination makes the original fraction a Laurent polynomial.
Different original cosets stay disjoint within each direction, and the polynomial part is unchanged as a group-ring value.

If \(L\) is nonamenable, the solution \(Z=P Q\) satisfies
\[
                         a Z=X,\qquad c Z=\lambda Y .               \tag{9}
\]
By (3) the solution belongs to the space with the indicated right cyclic subgroups and orders.
Use its finite list of coordinates as additional unknowns.
Both equations now hold in the coordinates (8).

If \(L\) is amenable take a nonzero common left multiple
\[
                          D=w a=w' c\qquad\text{in }\mathbb Z L
\]
with \(D\) primitive.
For existence take a right Følner set \(F\) sufficiently invariant under the finitely many powers in \(a,c\).
For \(a\), more than half the labels \(x\in F\) have \(x a\) supported in \(F\).
Those translates are independent over \(\mathbb Q\) by infinite order.
The same is true of \(c\), so the two spans in \(\mathbb Q F\) have nonzero intersection.
Clear all denominators.
If a prime divides all coefficients of \(D\), it divides all coefficients of both multipliers, by injectivity of right multiplication by \(a,c\) in the group ring over the prime field.
This follows by the infinite cyclic orbits on the right.
Divide out the content to obtain the primitive choice.
Then \(w,w'\) stay nonzero in every characteristic.
In this case use just the equation
\[
                                w X=\lambda w' Y                   \tag{10}
\]
in the same finite coordinates, obtained by multiplication of (4) by \(D\).

### Specialization while retaining two nonzero numerators

Introduce a rectangular array of variables \(T_{xy}\) for the products \(b_x d_y\), with \(x,y\) in the given supports.
Impose all its two by two minors as zero.
The coordinates of \(X,Y\) are integer linear forms in \(T\), including those of \(Y\) since the scalar coefficients commute.
In (9) include the chosen coordinates of \(Z\) as independent variables, using the same basis (8) and the finite polynomial support.
Thus (9) or (10) together with the minors is a finite homogeneous system of positive degrees over \(\mathbb Z[\lambda]\), with a nonzero complex solution.

After the indicated map to \(k_0\) the system has a nonzero solution in a finite extension.
Here are details of this specialization.
If no such solution exists, every variable is nilpotent modulo the reduced homogeneous ideal.
Indeed otherwise adjoining its inverse gives a nonzero finitely generated algebra over \(k_0\), whose quotient by a maximal ideal is a finite extension by the [residue field theorem](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
It follows that in some sufficiently large degree every monomial belongs to the ideal.
The matrix of monomial multiples of the equations at that degree then has full spanning rank.
A nonzero minor witnessing this rank remains nonzero before reduction in the subring of \(\mathbb C\).
This gives the same spanning conclusion over \(\mathbb C\), contradicting the original solution.

In (9) the reduced second equation gives \(c Z=0\) because \(\lambda\) maps to zero.
Thus \(Z=0\) by the injectivity on the coordinates.
In either case \(T\ne0\), so it factors as a nonzero column times a nonzero row over the extension field.
These give \(b',d'\) as asserted.
The first equation of (9) or the reduction of (10) gives (5).

For the rational case of the statement take \(b,d\) primitive integral.
In (10) ordinary reduction after multiplying by \(t\) suffices.
In (9) the coordinates of \(Z\) are rational because the finite linear system has rational right sides and at most one solution, by injectivity of \(a\).
They are integral at \(p\).
Otherwise multiply the first equation by the least positive power of \(p\) making all solution coordinates integral at \(p\).
Reduction gives a nonzero vector killed by \(a\), again impossible.
Now reduce (9) itself, using \(p\nmid t\).
This proves the assertion about the actual reductions.

### Consequences of the zero sum

In (5) use only the conjugates and common powers for \(c^{-1}\), as justified above.
All required denominators become units in any division ring embedding of \(kG\), since they are nonzero.
The product of the four nonzero images cannot vanish, giving the first restriction.

For the second, if \(w b'=0\) we already have ordinary zero divisors.
Otherwise set \(M=w b'\), \(N=d'\), and \(J=\langle h\rangle\).
Group the supports as
\[
                          M=\sum_i s_i M_i,\qquad
                          N=\sum_j N_j t_j ,
\]
where the nonzero \(M_i,N_j\) are over \(kJ\) and the cosets on each side are distinct.
On the cell \(s_i J t_j\) the fraction is \(s_i (M_i N_j/c)t_j\).
Under the condition on \(d\), for different \(j\) the right cyclic subgroups \(t_j^{-1}J t_j\) have trivial intersection.
For fixed \(j\) the cells are disjoint.
Zero in (8) therefore requires every \(M_i N_j/c\) to be a Laurent polynomial.
Under the alternative condition on \(b\) with \(w=1\), any two cells with different \(i\) meet in at most one label, by the same reasoning with left subgroups.
For fixed \(i\) they are disjoint.
Thus in this case too, upon passing to common right generators, no two cells can share a refined infinite coset.
Every refined fraction is polynomial, hence so is every original one.

Now use the cyclic splitting of [C2186 (3)](Yin_C_A2186_v1.md#a-test-for-a-single-intervening-denominator).
Explicitly take \(c_1=(1-h)^l\) with \(l\) the minimum of \(v\) and the orders of the \(M_i\) at one, and \(c_2=c/c_1\).
Then \(c_1\mid M_i\) and \(c_2\mid N_j\) for all indices, over the given field.
The two group-ring elements
\[
                   \sum_i s_i(M_i/c_1),\qquad
                            \sum_j (N_j/c_2)t_j
\]
are nonzero by the distinct cosets and their product is zero by (5).
This proves the restrictions.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:04 |
| status | open |
| reason | Independent verification is pending for cyclic closure and the residue field tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic closure for a system with a gap and the scaling tests with arbitrary complex or rational coefficients. |
| argument | [Argument](#argument) | Circle representations, leading coefficient equations, finite support, coordinates, specialization and ordinary zero divisors. |
| dependency | [The26b, Yin U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions for the homogeneous specialization argument after adjoining an inverse. |
| dependency | [C2248](Yin_C_A2248_v1.md#decision-reviewed-cyclic-comparison) | Rewriting Laurent denominators with roots of unity and the projection argument for the leading poles, repeated here without a height. |
| support | [C2186](Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Single intervening denominator and splitting test (3), given directly here over the resulting field. |

### Decision reviewed-cyclic-gap

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:07 |
| status | proved |
| reason | The fiber equations force finite support at each leading pole. This closes the simultaneous system, and homogeneous specialization gives the stated residue field restrictions in both subgroup cases after independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic closure for a system with a gap and the scaling tests with arbitrary complex or rational coefficients. |
| argument | [Argument](#argument) | Circle representations, leading coefficient equations, finite support, coordinates, specialization and ordinary zero divisors. |
| dependency | [The26b, Yin U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions for the homogeneous specialization argument after adjoining an inverse. |
| dependency | [C2248](Yin_C_A2248_v1.md#decision-reviewed-cyclic-comparison) | Rewriting Laurent denominators with roots of unity and the projection argument for the leading poles, repeated here without a height. |
| support | [C2186](Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Single intervening denominator and splitting test (3), given directly here over the resulting field. |
| review | [R2217](../audits/reviews/Yin_R_A2217_v1.md#finding) | Complete cyclic closure argument and both residue tests, including the coefficient fields, right and left support conditions, and cited interfaces. |
