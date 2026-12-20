---
author: Yin
---

# The graph on the right representation kernel and its extension

## Finding

At 2026-12-20T09:57 UTC I independently reviewed the full statement and argument of [C920 v1 as registered at 2026-12-20T09:53 UTC](../../claims/Yin_C_A0920_v1.md#decision-initial).
I was a separate review agent for Yin with no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with the contracts of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I formed my mathematical findings from the claim and the necessary dependency arguments before consulting independent findings on those inputs.
I received no proposer discussion, defense or earlier review of C920.

I find the proof valid.
The description over \(\overline I^{\,A}\) holds for every right action in the statement.
The extension to all of \(A\) and the equivalence involving closability on \(D\) are established under either of the two additional hypotheses.
This is a graph theorem and supplies no integrality conclusion for arbitrary group matrices or Task completion judgment.

### The column estimate

For a column of height \(r\), the left matrix in (5) has size \(r\) and its derivative has size \(r\) by \(rd\).
The right factor in its Leibniz term is the zero \(rd\) by \(d\) block column \(\rho(L)\).
The identity moving \(f\) to the left follows on powers by associativity and preserves membership in \(I\).
This needs no rule relating \(b(x^*)\) to \(b(x)\).

The odd multiple-angle polynomial equals \((-1)^n T_m(x)\) before division by \(m\), where \(T_m(\cos t)=\cos(mt)\).
Its normalized derivative at zero is one, so dividing by \(x\) gives the required degree \(n\) polynomial in \(1-x^2\) with value one at \(1\).
The geometric sum bound yields \(|f_n(t)|\le 1\) and the sine bound gives \(|f_n(t)|\le 1/(m\sqrt{1-t})\) for \(0\le t<1\).
The norm squared of the column is the norm of \(|L|^2|f_n(h)|^2\), giving the factor \(1/(m\sqrt\lambda)\) in norm.
Contractivity of the matrix representation puts the spectrum of \(J\) in \([0,1]\), with projection \(P_L\) at \(1\).
Bounded convergence against its finite tracial spectral measure gives \(L^2\) convergence to \(P_L\).
Right multiplication by bounded \(B\) costs at most \(\|B\|\) in \(L^2\), while for arbitrary affiliated \(B\) continuity of multiplication gives convergence in measure.
The formulas include \(L=0\) and the endpoint \(\lambda\|L\|^2=1\).

For a single filter used uniformly, the two scalar coordinates with \(L=(x/\sqrt\lambda,0)\), first coordinate left and second coordinate right, realize the scalar tests.
Taking the real part preserves the derivative one of \(x f(1-x^2)\).
Strict improvement would force the difference from the normalized extremal polynomial to change sign across each of the \(m\) intervening open intervals.
It already has a multiple zero at zero, so even counting that zero among the \(m\) distinct roots forces degree greater than \(m\).
This also excludes strict improvement for \(n=0\).
The assertion allows smaller bounds for individual columns.

### Finite systems and the common projection

The common kernel reduces \(\pi(D)\) because \(x a\) and \(x a^*\) lie in \(I\) for \(x\in I\) and \(a\in D\).
Its projection belongs to \(M\) by the meet formula and commutes with \(M\) by generation.
For \(X=P_L B\) of size \(r\) by \(d\), the [affiliated support identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) give \(X^\dagger X=q_L\) in size \(d\) and \(L_\pi L_\pi^\dagger=\mathbf 1_r-P_L\) in size \(r\).
Thus \(q_Lv=0\) is equivalent to \(Xv=0\), precisely the condition that \(Bv\) lie in \(L_\pi U\).
Restriction of systems gives inclusion of the kernel summands, hence monotonicity of \(q_L\) by testing columns of complementary projections.
In particular every admissible projection in (1) is dominated by \(p=\mathbf 1_d-q\).

For \(qv=0\), a larger system's solution restricted to a smaller list solves its equations.
Multiplication by \(L_\pi^\dagger\) then yields \(e_Lw_{L'}=w_L\).
The difference \(w_{L'}-w_L\) has left support under \(e_{L'}-e_L\) and the same trace on its right support by polar decomposition.
For two lists above \(L_0\), comparison through their union bounds the rank of the difference by \(2\tau(\mathbf 1-e-e_{L_0})\).
Normality drives this bound to zero.
Completeness in measure applies even if the increasing sequence approaching the supremum of traces omits some equations, since the estimate compares its limit with the entire net.
Each equation holds eventually in the net and passes to the limit by continuity, as does left support under \(\mathbf 1-e\).
Solving for the \(d\) columns of \(p\) and compressing on the right by \(p\) gives one \(T\) on both prescribed supports.

Expanding \(b(xa)p\) shows that the columns of \(\rho(a)p\) satisfy every system with witnesses from \(\pi(a)T-b(a)p\).
Thus \(q\rho(a)p=0\), and using \(a^*\) gives \(p\rho(a)q=0\) after taking adjoints.
Norm continuity extends commutation to \(A\).
For a left generating list, \(b(ax)=\pi(a)b(x)\) propagates the same witness to every equation.
In the finite image case density implies \(\rho(D)=\rho(A)\).
Reducing a word from its right end works because multiplication on the left preserves the ideal generated by the listed differences, starting from the lift of the identity.
Independence of the images of the lifts then kills the final remainder of every word combination in \(I\).
This also allows the single zero column for \(I=0\).

### The two graphs

The fiber over zero is closed and linear.
The left multiplication argument first fixes \(a\in D\), so the source norm remains null without uniform control on a family of lifts.
In the faithful normal trace representation, [Kaplansky density](../literature/AP18/Yin_U001.md#ap18-u001) applies to \(\pi(D)\) by generation.
Strong approximation on the trace vector gives \(L^2\) approximation of each bounded multiplier, hence approximation in measure.
Spectral truncation and closedness then give the full left \(U\)-action.

By (4) the fiber contains the rows of \(X\).
The \(d\) by \(r\) left multiplier \(X^\dagger\) puts the rows of \(q_L\) in the fiber.
The same module property gives all of \(\mathcal V q_L\), and normality gives convergence of \(q_L\) to \(q\) in measure.
Conversely (1) forces every row over zero to vanish on the right by \(p\).
Subtracting \(b(x)q\) over zero and approximating in norm now gives exactly (2), without requiring density of \(I\) in the kernel on \(A\).

Commutation of \(p\) with the right action makes \(b_0\) a derivation vanishing on \(I\).
For \(e=0\) the left support of each entry of \(b_0(a)\) lies under the common kernel by \(\pi(x)b_0(a)=0\), so the residual vanishes.
For finite-dimensional image it is a linear map of \(\rho(a)\), continuous by finite coordinates.
In either case \(b(\cdot)p\) is continuous from norm to measure.

For [C914 (5)](../../claims/Yin_C_A0914_v1.md#a-norm-test-for-derivations) the target is \(M_d(M)\) with normalized matrix trace times \(\tau\).
Left multiplication by \(\mathbf 1_d\otimes\pi(a)\) preserves a matrix supported in the first row and acts there by \(\pi(a)\).
Right multiplication by \(\rho(a)\) acts on that entire row.
These are unital star representations, and the inclusion preserves continuity in measure.
The first row \(R\) of the implementer therefore gives \(T'=Rp\) by right commutation and \(p^2=p\).
Every row over zero from the ideal remains available on \(D\), and continuity of the complementary component confines the fiber to \(\mathcal Vq\).
The same subtraction and density argument gives (3).
A nonzero \(q\) has a nonzero row, proving the stated closability criterion.
For an \(s\) by \(t\) source the output has size \(s\) by \(td\), with right projection \(\mathbf 1_t\otimes q\).
Fixed corner inclusions, compression and finite sums give entrywise convergence in measure, and the source norm has the corresponding finite entrywise criterion.
Thus the approximations combine in every fixed size.

### Inputs and scope of the comparison

I checked the [triangular splitting](../../claims/Yin_C_A0914_v1.md#splitting-an-upper-triangular-representation) through the norm case of [C896](../../claims/Yin_C_A0896_v1.md#recovering-the-involution).
The continuous triangular homomorphism extends from the dense domain and the unitary image is bounded in measure by scaling.
[C894](../../claims/Yin_C_A0894_v1.md#unitarization) applies to the whole image group.
For the resulting invariant metric the upper left entry \(h\) has full support since the first column of the similarity has a left inverse.
Invariance makes \(h\) commute with the left unitary representation and gives the implementer \(h^{-1}k\) from the upper right entry \(k\) at scale one, with the minus sign on the right action.
The span of the unitaries gives the identity throughout the completion.
I reused [R871](Yin_R_A0871_v1.md#finding), [R853](Yin_R_A0853_v1.md#finding) and [R851](Yin_R_A0851_v1.md#finding) for the unchanged dense-domain, similarity and arbitrary-group inputs.

For the comparison with [C919](../../claims/Yin_C_A0919_v1.md#decision-reviewed-input-energy), take the full group norm and right action by augmentation times \(\mathbf 1_d\).
The weighted differences \(\sqrt{p(s)}(s-1)\) generate the augmentation ideal on the left by the word identity \(gh-1=g(h-1)+(g-1)\).
In [C916 v2 coordinates](../../claims/Yin_C_A0916_v2.md#harmonic-coordinates), \(KB=B\) and \(L_\pi L_\pi^\dagger=K-P\), so \(P_LB=PB\).
Since \(L_\pi^*L_\pi=2(\mathbf 1-A_{\rm walk})\), the compression of the filter matrix \(J\) to \(K\) is \((1-2\lambda)K+2\lambda J_{\rm walk}\) for the [operator of C919](../../claims/Yin_C_A0919_v1.md#a-spectral-measure-for-the-increments).
The choice \(\lambda=1/4\) always meets the norm condition by \(\|L\|\le2\), whereas \(\lambda=1/2\) need not.
The comparison supplies no premise for the graph argument.

### Source scope

I found no unresolved mathematical dependency.
I used [R791](Yin_R_A0791_v1.md#finding) at the unchanged support identities of C837 and checked the [JZ19 relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The recorded AP18 Theorem 2.3.1, printed p. 34, and [FK86, §§1.2 and 1.4–1.5, pp. 271–272](../literature/FK86/Yin_U001.md#measure-topology-interface) supply the bounded strong approximation and the complete topological star algebra, respectively.
The finite trace hypotheses persist under all fixed matrix amplifications.
I accepted these source statements at their recorded scope without re-auditing the original proofs.
The scalar lower bound appears to be the derivative estimate at zero in Bernstein's inequality for algebraic polynomials.
I have flagged that identification for source verification outside the supplied inputs.
The alternation argument proves the needed bound independently of that attribution.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0920_v1.md#statement) | Both representations, largest projection, unrestricted ideal graph, both sufficient hypotheses for the full graph, closability, fixed rectangles, finite generation and the uniform polynomial optimum. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0920_v1.md#argument) | Whole argument including (1)–(6), the support inverses and directed limit, density and the two fibers, continuity and triangular splitting, all named inputs at use and the separate walk comparison. |
