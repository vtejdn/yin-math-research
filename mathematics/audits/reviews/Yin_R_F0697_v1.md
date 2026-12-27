---
author: Yin
---

# Independent review of one finite system for all cyclic tuples

## Finding

On 2026-12-27T05:34 UTC an isolated agent outside proof development reviewed the complete [candidate of 2026-12-27T05:29](../../claims/Yin_C_F0693_v1.md#decision-universal-system-candidate) for Yin.
The initial inputs were the fixed candidate, its specified mathematical inputs, the relevant Task scope and the applicable rules.
The reviewer received no development discussion, author defense or prior review finding on this candidate.

**The proof has a gap in the [second optimization](../../claims/Yin_C_F0693_v1.md#second).**
The comparison \(\partial J'\le\partial H'\) is false even inside the minimizing \(Q\) for the generic matrices of the proof.
The example below refutes this intermediate comparison only.
The universal assertion, including its simultaneous recovery consequence, remains unproved by this argument.

### The two optimizations

The substitution restricts to an injection on \(E\) tensored with the auxiliary space and has image in \((\sum_j A_jE)\) tensored with that space.
This gives the required dimension inequality.
For equality with \(E\subseteq\ker b\), the annihilators of \(\sum_j A_jE\) and \(E\) give the source and target row spaces, respectively.
The converse follows by taking the annihilator of the target and using the same inequality.
In particular \(E=\mathbb C^l\) excludes \(b=0\).

For the generic coefficients multiplication by \(A_0\) embeds \(R(Q)\) in \(Q\).
Intersection preservation and the inclusion for sums give (6) with the stated sign.
In the sum argument for (7), the codimensions are \(\dim((H'+Q_1)/H')\) and \(\dim((Q_1+Q_2)/(H'+Q_1))\).
Both intersections contain the indicated scalar rows, so the two uses of (6) prove preservation.
In the first minimum the trial value divided by \(h_r\) has upper limit \(cl=1/(16l)\).
Nonnegative boundary bounds the dimensions of competitive spaces, and hence the number of objective values.
Every intermediate space in (7) contains the prescribed rows.
The successive restrictions on \(f\) cost at most \((l-1)\partial Q_*<h_r\) conditions since multiplication by \(A_0^{-1}A_1\) carries the preceding restricted rows into \(Q_*\).
The shift specialization certifies independence before multiplying by \(f\), including the single row when \(l=1\).
Thus the two denominator clearings give \(\dim W_k\sim l h_k\) and \(\partial W_k=o(h_k)\).
The monomial translates preserve (7).

The second objective has a negative minimum.
For \(H'\) of smaller boundary, put \(r'=\dim(Q/H')\) and \(d=\dim(H'/J')\).
The auxiliary minimization yields (7) on \(J'\) since \(S(J')=S(H')\), but comparison with \(H'\) gives only
\[
             \partial J'-\partial H'\le c d .
\]
Consequently the second objective gives at most
\[
       \partial Q-\partial H'\le \lambda r'+(\lambda+c)d .
\]
The bound from \(J'+S(Q)\) in the candidate gives
\[
       \partial Q-\partial H'\le (1+c)s'-cr'
\]
after this same substitution.
For \(s'=r'\) the last upper bound is \(r'\).
The additional term \(cd\) also prevents the proposed deduction of \(\dim(Q/J')\le (1+c)s'/c\) from the sign of \(\partial Q-\partial H'\).

### Failure of the boundary comparison inside the chosen spaces

Take \(l=2,\ g=1,\ c=1/64\), with any fixed admissible positive \(\epsilon\).
Write \(tv=vB\) for rows, where \(B=A_0^{-1}A_1\).
For any finite row space \(X\),
\[
 \partial X=\dim(X+tX)-\dim X
\]
because \(R(X)A_0\) is the kernel on \(X\) of multiplication by \(B\) followed by the quotient modulo \(X\).

Set \(m=66\) and let \(a_m\) be the symmetric polynomial \((x^m-y^m)/(x-y)\) in the two eigenvalues of \(B\).
It belongs to \(F\) by the recurrence \(a_1=1,\ a_2=\operatorname{tr} B,\ a_{i+2}=(\operatorname{tr}B)a_{i+1}-(\det B)a_i\).
The \(2\times 2\) matrix identity \(B^2=(\operatorname{tr}B)B-(\det B)I\) gives \(B^m-a_m B=-(\det B)a_{m-1}I\).
The three rows \(b,a_m b,b_1 b\), where \(b_1\) is the first entry of \(b\), are independent over \(\mathbb C[t]\).
Indeed specialize \(A_0=I,\ A_1=\operatorname{diag}(x,y)\) with independent variables \(x,y\).
In the first coordinate, after division by \(b_1\), a relation gives
\[
              P(x)+a_m Q_1(x)+b_1 Q_2(x)=0 .
\]
Varying \(b_1\) and then \(y\) forces all three polynomials to vanish.

For every sufficiently large \(k\) and every minimizer \(Q\subseteq W_k\) of the second objective, we can multiply these three rows by the same nonzero scalar in \(F\) to obtain \(e,f,h\), respectively, with
\[
                  e,te,\ldots,t^m e,\ f,tf,\ h\ \in Q .
\]
Indeed comparison with \(W_k\) gives
\(\lambda\dim(W_k/Q)\le\partial W_k-\partial Q=o(h_k)\).
For the fixed list before scaling, clear its denominators and multiply also by the polynomial \(f_0\) in the [seed argument](../../claims/Yin_C_F0693_v1.md#seed).
The entire list still belongs to \(W_k\) after multiplication by any polynomial in \(U_{k-C'}\) for a sufficiently large fixed \(C'\).
Membership of each row in \(Q\) costs \(o(h_k)\) linear conditions on this last polynomial, leaving a nonzero choice.
The common factor cancels when testing independence or membership in \(F b\).
In particular \(\partial Q\ge3\), since for each \(N\)
\[
      3(N+1)\le \dim\sum_{i=0}^N t^i Q\le \dim Q+N\partial Q .
\]
The lower bound uses the three independent rows and each new summand adds at most the dimension of \((Q+tQ)/Q\).

Now take the complex span
\[
 H'=\langle e,te,\ldots,t^m e,f,tf\rangle,\qquad
 w=t^m e-t f .
\]
The independent chains give \(\partial H'=2<\partial Q\).
Moreover \(S(H')=\langle e,f,w\rangle\).
The matrix identity gives inclusion of \(w\).
For the reverse inclusion, cancel the common multiplier and test proportionality to \(b\) for \(P(t)e+(\alpha+\beta t)f\) by taking the determinant of the two rows at the diagonal specialization above.
It requires \(P(x)-P(y)+\beta(x^m-y^m)=0\), so \(P(t)+\beta t^m\) is constant.

Write \(S=S(H')\).
The distinct powers in the two chains give \(S\cap tS=0\), hence \(\partial S=3\).
For any \(S\subseteq J\subseteq H'\), the two constant rows \(e,f\) are independent modulo \(tJ\), so \(\partial J\ge2\).
Equality implies \(J+tJ=\langle e,f\rangle\oplus tJ\).
Every vector of \(J\) with zero constant terms then lies in \(tJ\).
Starting with \(w\), division by \(t\) puts \(t^{m-1}e-f\) in \(J\).
Adding \(f\) and repeating gives \(e,te,\ldots,t^{m-1}e\in J\).
Together with \(f,w\) these require \(\dim J\ge m+2\).
In this case
\[
       \partial J+c\dim J\ge 2+(m+2)/64>3+3/64
                         =\partial S+c\dim S .
\]
For \(\partial J\ge3\) the minimum is attained only at \(S\).
Thus the prescribed minimizer is uniquely \(J'=S\), with \(\partial J'=3>2=\partial H'\).
This example leaves (8) itself undecided.

### Conditional checks after the gap

The annihilator of the image sum is \(R(H')\), giving the asserted difference of boundaries with complex linear duals.
Provided (7) and (8) hold together, the line tests force both kernel conditions.
In (9) the extra space \(K'\) contributes exactly the lost dimension \(\dim(W\cap D_0K)\) without enlarging \(W\).
Its dimension is at most \((g+1)\dim E_0\).
The type one bounds follow from (7) and the injection into \(g\) copies of the noise image sum.
For \(E_0\ne0\) the weighted difference is bounded below by
\[
      \left(\frac{\rho c}{g(1+c)}-\epsilon(g+2)\right)\dim E_0>0 .
\]
For \(E_0=0\) the type one gain alone suffices.
These are the two projected tests required by the fixed array argument.

Evaluation on a common dense open set and joint normalization give a nonzero limiting triple at each point, even when the row bases have poles there.
For every normalized solution the substitution gives \(\operatorname{rank}Z\le\operatorname{rank}Y\).
The loss estimate would force equality since \(\epsilon l<1\).
The positive gain then excludes \(u=0\), and cyclicity applied to \(\ker Y\) proves injectivity.
The noise preimage identity follows from injectivity of \(Z\).
Compactness applies to the closed set of all normalized solutions over the compact family.
A left inverse after projection off \(K\) requires zero common noise kernel.

With these finite properties, the first inverse and the exterior tests of [all-site recovery](../../claims/Yin_C_F0680_v1.md#argument) use only the fixed auxiliary maps and the specified common preparation.
The admissible independent auxiliary information, endpoint exposure, sparse supports and summable bounds remain as there under arbitrary coupling across sizes.
The first inverse can be fixed before the varying channel factors are chosen.
Taking all channel matrix units in the initial recovery absorbs the images of both extra spaces and the final projected left inverse.
No union over coefficients is required, even for choices based on the sample.
The exterior inverses and the projections removing translations are common, and the two ranges both avoid the sparse forces.
Keeping the same left inverse of the original noise stack at one tuple gives at most \((2g+1)l^2\) scalar variables for the remaining iteration.
After \(s\le1+\log_2 n\) steps its matrix on \(V_0'\oplus U\) has total degree at most \(2s\).
The span of the coefficient images therefore has the stated polylogarithmic cost.
The uniform error recurrence gives \(e^{C(\log n)^2}\) on the sum of discrepancies.
The sharper linear logarithm uses the original common one-variable degree and chart conditions on the family.
These implications do not extend coordinate recovery to a nonzero common noise kernel.

### Sources and closure

The earlier row constructions are comparisons, and the array estimates are fixed project inputs checked here at their stated interfaces.
I found no missing external theorem in the new reasoning.
This review does not independently rederive the underlying probability estimates or decide the singular evaluation problem.
Closure requires a valid simultaneous gain and loss argument or another proof supplying the required finite properties, followed by independent review of the repaired version and affected implications.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0693_v1.md#statement) | Both tuple hypotheses, the universal system, all normalized triples, compact bounds and the all-site consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0693_v1.md#argument) | Whole proof, including the sum property, both optimizations, duality and the conditional downstream implications. |
| [Finding](#finding) | [Seed](../../claims/Yin_C_F0693_v1.md#seed) | First minimum, field spanning and small relative boundary. |
| [Finding](#finding) | [Second optimization](../../claims/Yin_C_F0693_v1.md#second) | Failure of the auxiliary boundary comparison inside the prescribed minimizing spaces. |
| [Finding](#finding) | [Dual equations](../../claims/Yin_C_F0693_v1.md#dual) | Two projected dimension estimates conditional on (7) and (8). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_F0693_v1.md#specialization) | Existence at poles and the conditional rank, preimage and compactness arguments. |
| [Finding](#finding) | [Array application](../../claims/Yin_C_F0693_v1.md#array) | Sample-dependent choices, both discrepancies and coefficient counting given the finite properties. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation motivation only. |
| [Finding](#finding) | [Row pairs](../../claims/Yin_C_F0622_v1.md#statement) | Equal-dimensional row pair convention. |
| [Finding](#finding) | [Curve construction](../../claims/Yin_C_F0493_v1.md#minimum) | Boundary and row space comparison. |
| [Finding](#finding) | [Projected test](../../claims/Yin_C_F0494_v1.md#statement) | Two types, projections, weights and admissible dimensions. |
| [Finding](#finding) | [All-site estimate](../../claims/Yin_C_F0680_v1.md#statement) | Array law, ordinary preparation, common space and quantifiers. |
| [Finding](#finding) | [Finite criteria](../../claims/Yin_C_F0680_v1.md#criteria) | Auxiliary system and uniform left inverses. |
| [Finding](#finding) | [Initial recovery](../../claims/Yin_C_F0680_v1.md#initial) | Fixed inverse, projections and matrix units for the two extra spaces. |
| [Finding](#finding) | [Exterior iteration](../../claims/Yin_C_F0680_v1.md#exterior) | Common site maps, halving and error propagation. |
| [Finding](#finding) | [Degree count](../../claims/Yin_C_F0680_v1.md#dimension) | Formal inputs, coefficient images and the one-variable improvement. |
