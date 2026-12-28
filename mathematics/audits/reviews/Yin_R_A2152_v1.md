---
author: Yin
---

# Independent review of the spectral bounds for an integral member of a scaling relation

## Finding

At 2026-12-28T11:20 UTC I completed an initial independent mathematical review for Yin of the [C2187 v1 proposal](../../claims/Yin_C_A2187_v1.md#decision-initial) dated 2026-12-28T11:18 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the fixed statement and argument and checked the cited project inputs at their uses, without proposer discussion, author defenses or prior review findings.
**The whole argument supports the stated bounds and exclusions.**

### Polynomial estimates and opposite denominators

For \(s<t\) the conjugating unit in C1988 is \(P^{-1}\), and for \(s>t\) it is \(P\).
The unit hypothesis on \(d\) handles a root at zero, and C1988 handles every linear factor with nonzero root.
For \(0<|w|<1/\|d\|\) the resolvent is bounded, so the common weight in C1988 (2) applies.
The upper projection vanishes for \(C>\log^+\|d\|\), forcing the lower weight to be one for every positive \(C\).
Choosing also \(e^{-C}<\|d\|\) verifies convergence to zero in trace square norm after normalization, since the normalized powers are contractions.

The monomial rows through degree \(N\) have a finite union of supports and a nonzero integral maximal minor.
The monic change of rows has determinant one even for complex coefficients.
In (8) the exponent of \(\eta\) is \(N^2/(2l)+O_l(N)\), so the asserted decay defeats the factorial.
For the spectral step I checked that polynomial factorization gives spectral mapping in the bounded operator algebra, since the factors commute.
The spectral radius formula applies there without normality, and the finitely many residual powers contribute bounded factors independent of \(n\).
Rescaling a monic polynomial of degree \(l\) costs exactly \(c^{-l}\).

With \(u=s^j,\ v=t^j\), moving \(P^j\) past \(h(d/u)\) gives \(h(d/v)P^j\).
For \(h\ne0\) the image of \(h(d/u)C\) has rank \(\operatorname{rk}C>1-\operatorname{rk}B\), so \(B\) cannot kill that image.
The two coefficient denominators \(u^n,v^n\) are coprime.
The expression with the larger denominator bounds each coefficient of \(T(z^n)\) by a fixed multiple of \(\|d^n\|_2/\max(u,v)^n\), precluding even equality in the operator norm bound.
For a commensurating label the intersection has finite index in both lattices.
Multiplication by a nonzero denominator on the finite free Laurent module stays injective after localization, so its determinant and adjugate permit the stated move in both directions.
The resulting common denominators are nonzero Laurent polynomials, hence injective by torus Fourier transformation, and the numerators remain injective because \(P^j\) is a unit.

For the rectangle, left multiplication by \(L\) moves past \(A\) and right multiplication by \(R\) moves past \(C\), yielding exactly \(t^{jm}LBYC=s^{jm}AXDR\).
Neither product vanishes, and divisibility gives the two lower bounds on their norms.
Under an exponential upper bound in \(m\) one fixes \(j\) after choosing a common exponential base for both products of the varying norms.
All constants depending only on \(j\) then disappear upon taking \(m\)-th roots.

### One denominator

C2186 (5) applies with the primitive \(A\), the integral \(B,d\) and the coprime powers \(u,v\).
The constant monomial gives \(B\) itself.
Injectivity and the first coefficient bound now give the assertions at \(u\) by the same minor and trace estimates.
Truncating \(A^{-1}\) splits \(T(h)\) into an operator of norm at most \(x\) and a remainder of rank at most the tail trace of \(|A^{-1}|\).
The kernel of that remainder meets the spectral space of \(|T(h)|\) strictly above \(x\) only in zero.
This proves the stated distribution bound even for a noncommuting \(B\).
Integrating \(x^{-\delta}\) up to \(\|B\|b_h\) gives (9) for \(\delta<1\).
For \(\delta=1\) the cap at one gives a term of order \(a_h\) and the logarithmic term, also when the upper cutoff is below \(a_h\).
If \(M_v(f)<1\), one can fix \(\epsilon>0\) with \(M_v(f)^{1-\epsilon}M_u(f)^\epsilon<1\) before taking the limsup over powers and the finite set of remainders.
This verifies the endpoint without assuming a lower bound on \(a_h/b_h\).
Taking \(f=z\) yields the radius bound and its unbounded-power consequences.
Adjunction exchanges \(s,t\), and conjugating polynomial coefficients preserves the class of monic test polynomials.

For the coordinate estimate the unique leading label prevents cancellation at every value of the remaining phases.
The degree is at most \(w\), and a disk of radius \(x^{1/w}<1\) cuts out circle measure \(O(x^{1/w})\) uniformly in its center.
This gives the claimed tail after integration, with the trivial probability bound at small cutoffs.
Monomials have bounded inverse, and a simple circle zero gives a linear local sublevel bound.

### Strictness for a cyclic denominator

For a cyclic inclusion, substitution by a positive power preserves the two adjacent Laurent expansions and substitution by a negative power exchanges them.
Averaging thus respects the inclusion, with coefficients zero off the embedded subgroup.
Translations shift indices, so the two images of each C2186 transfer cancel, including singleton intersections.
The relation for any fixed \(n\) has finitely many rational terms and admits a common scalar clearing all negative valuations at a chosen prime.
No uniform bound on that scalar is needed after undoing it.
The simple poles give bounded coefficients in both geometric expansions.
For fixed \(a,b,x\), the equation \(x=ayhb\) with \(h\in H\) requires \(y\in a^{-1}xb^{-1}H\), and each such \(y\) determines \(h\) uniquely.
Consequently (10) uses a constant independent of \(x,n\).

The difference of squared norms tends to zero for every fixed \(m\).
Each weight in the variance identity on \(S^m\) is positive, so invariance in the limit extends by the triangle inequality to each fixed element of \(N\).
For each finitely generated \(J\le N\) one first fixes the finite ball of radius \(R>2/\eta\).
The resulting estimates apply simultaneously on that ball at one sufficiently late heavy coordinate, which may depend on \(J\).
An orbit reaching distance \(R\) would give \(R+1\) distinct coordinates of mass at least \(\eta/2\), exceeding total mass one.
Thus the stabilizer has finite index and lies in a conjugate of \(H\).
In the infinite case the normal cyclic core is central because inversion would move a nontrivial power of the conjugating element.
The product of the coset factors is multiplicative by permutation of the indices and injective by the power formula and torsion-freeness.
This makes every such \(J\) abelian and hence makes \(N\) abelian.

Appending \(w\) gives \(w^{-1}Nw\subseteq N\), so the increasing union of conjugates is invariant under \(w^{\pm1}\) and contains \(N\).
Since \(S\subseteq wN\), the quotient is cyclic.
Both the finite and infinite quotient cases give the virtually locally indicable hypothesis of C513.
The trace law of \(d\) is unchanged on passing to \(G\), and injectivity removes the omitted-zero qualification.
Boundedness controls the positive logarithm, so C513 contradicts C1328 (3) with the two operators ordered to give ratio below one.
Thus the coset supremum tends to zero, excluding \(v\ge\|d\|_{\ell^1}\) by (10).
The strict operator bound at \(u\) handles the other side, and a scalar denominator supplies both representations directly.
At scale \(1/64\) the claimed integer lower bound follows since \(1-g\) has a simple circle zero in the coordinate generated by \(g\ne1\).

### Source scope and limits

The four declared project dependencies cover the substantive inputs used here.
The square of interchanges in C2171 v2, part 5, is a comparison only.
I checked the mathematical uses of basic bounded operator, Fourier and Laurent series facts as standard background.
I did not audit external source editions, independently reprove the input Claims, assess novelty or review completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2187 v1 statement](../../claims/Yin_C_A2187_v1.md#statement) | All hypotheses and conclusions, including the commensurator and growth exclusions, right versions, tail exponents and cyclic example. |
| [Finding](#finding) | [C2187 v1 argument](../../claims/Yin_C_A2187_v1.md#argument) | Whole proof of (2)–(6), including (7)–(10), the moving coset estimate and all direct interfaces. |
| [Finding](#finding) | [C2186](../../claims/Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Formula (5) at \(P^j\) and rational transfers on cyclic cosets and their intersections. |
| [Finding](#finding) | [C1988](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Invertibility of linear shifts and the common weight in the two spectral limits for powers. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Omitted-zero determinant class on the virtually locally indicable support subgroup. |
| [Finding](#finding) | [C1328](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Divergence of the absolute logarithms for the appropriately ordered pair of affiliated units. |
| [Finding](#finding) | [C2171 v2](../../claims/Yin_C_A2171_v2.md#decision-reviewed-automorphism-cofactor) | Comparison with the scalar integral power argument in part 5 only. |
