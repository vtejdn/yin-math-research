---
author: Yin
---
# Affine obstructions and polynomial transformations of cubic adjoint solutions

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with a faithful normal tracial state, and let \(D\in M\) satisfy
\[
 [D,[D,[D,D^*]]]=0.
\]
Write
\[
 H:=[D,D^*],\qquad
 \mathcal E(X):=[X,[X,[X,X^*]]],\qquad
 T:=\tfrac12(L_H-R_H)\quad\text{on }L^2(M,\tau),
 \qquad E_n:=T^nD.
\]
The inner product is \(\langle X,Y\rangle_2:=\tau(Y^*X)\), linear in its first argument.
Here \(L_HX:=HX\) and \(R_HX:=XH\).
The operator \(T\) is bounded and self-adjoint.
Let \(\mu_D(B):=\langle\mathbf1_B(T)D,D\rangle_2\) be its scalar spectral measure at \(D\).

The following assertions hold.

1. If \(H\ne0\), then \(\alpha D+\beta D^*+\gamma\), for \(\alpha,\beta,\gamma\in\mathbb C\), is both nonnormal and a solution of \(\mathcal E(X)=0\) exactly when either \(\alpha\ne0,\beta=0\) or \(\alpha=0,\beta\ne0\).
2. The measure \(\mu_D\) is supported on \([0,\infty)\).
   For every polynomial \(p\in\mathbb C[t]\), the element
   \[
                         F:=p(T)D
   \]
   satisfies \(\mathcal E(F)=0\) and
   \[
   \tau([F,F^*]^2)
       =2\int_{[0,\infty)}t|p(t)|^4\,d\mu_D(t).
                                                               \tag{1}
   \]
   In particular, \(F\) is nonnormal exactly when
   \[
                        [D^*,F]\ne0.                            \tag{2}
   \]
   If \(D\) is nonnormal, every \(T^nD\), \(n\ge0\), is nonnormal.
3. Put \(p^\natural(t):=\overline{p(\overline t)}\), \(q(t):=t\,p(t)p^\natural(t)\), and \(T_F:=\tfrac12\operatorname{ad}_{[F,F^*]}\) on \(L^2(M,\tau)\).
   On the closed subspace \(\mathcal K:=\overline{\operatorname{span}}\{E_n:n\ge0\}\),
   \[
                    T_F|_{\mathcal K}=q(T)|_{\mathcal K}.        \tag{3}
   \]
   Consequently
   \[
     \mu_F=q_*(|p|^2\mu_D),\qquad
     r(T_F)F=(p\cdot(r\circ q))(T)D
                    \quad(r\in\mathbb C[t]),                    \tag{4}
   \]
   where \(\mu_F\) is the spectral measure of \(T_F\) at \(F\).
   Every finite iteration of these polynomial transformations is therefore one polynomial transformation of the original \(D\).
4. Take \(M=L(G)\), with its canonical trace, and \(D\in\mathbb C[G]\), for any discrete group \(G\).
   Every \(E_n\) and \(F\) belongs to the same scalar group algebra and has finite support.
   For an integer \(N\ge0\) and any finite desired support \(R\subset G\), define finite coefficient matrices \(B_{N,R}\) and \(C_N\) as in the [support test](#a-finite-linear-test-for-support-reduction).
   There exists a polynomial \(p\) of degree at most \(N\) for which \(p(T)D\) is nonnormal and has support in \(R\) if and only if
   \[
     \ker B_{N,R}\not\subseteq\ker C_N,
     \quad\text{equivalently}\quad
     \operatorname{rank}
       \begin{pmatrix}B_{N,R}\\ C_N\end{pmatrix}
          >\operatorname{rank}B_{N,R}.                          \tag{5}
   \]
   All matrices and ranks in (5) are over the actual complex coefficients after equal group elements have been collected.

No torsion-freeness is used in these transformation assertions.
In particular, they do not construct a nonnormal cubic solution in a torsion-free scalar group algebra or assert that (5) ever holds for a proper subset of the support of such a hypothetical solution.

## Inputs and proof boundary

The current-algebra argument below uses the classical Serre presentation of the positive part of affine \(\mathfrak{sl}_2\).
The exact accepted external input is [Kol15, arXiv:1310.0782v1, Section 2.1, printed pages 4--5](../literature/pdf/Kol15--arxiv-v1.pdf#page=4), also available as the [public original](https://arxiv.org/pdf/1310.0782v1).
Equations (2.1)--(2.4) give the loop realization, generators and Cartan matrix, and the proof of Proposition 2.1 explicitly states the positive-part Serre presentation.
The relevant original text was read for this argument.
This accepts that classical presentation theorem, with its exact application verified below, without re-auditing its original proof or the source's reference to Kac.
The inhomogeneous Onsager relations in Proposition 2.1 are not being applied.

The current identities and tracial positivity are extracted from [L63](../ledger/Yin_L_A0063_v1.md#the-exact-serre-to-current-interface); their complete needed proofs are included here.
The [independent L63 finding](../audits/reviews/Yin_R_A0300_v1.md#whole-finding) supports that previous interface at its declared scope.
It does not review the new transformations, composition formula or support test of this Claim.
No conclusion of another project Claim is a mathematical premise below.
The [A0002 contract](../tasks/Yin_T_A0002_v1.md#contract) and [C95 normality formulation](Yin_C_A0095_v1.md#statement) explain the intended application only.

## Argument

### Affine mixing with the adjoint

Assume \(H\ne0\), and set
\[
                     A:=[H,D],\qquad Q:=[D,[D^*,H]].
\]
Since \(H=H^*\), one has \(A^*=[D^*,H]\).
Traciality gives
\[
 \tau(HQ)=\tau\bigl(H[D,A^*]\bigr)
         =\tau\bigl((HD-DH)A^*\bigr)
         =\tau(AA^*).
                                                               \tag{6}
\]
If \(Q=0\), faithfulness implies \(A=0\).
A second cyclic rearrangement then gives
\[
 \tau(H^2)
  =\tau\bigl(H(DD^*-D^*D)\bigr)
  =\tau\bigl(D^*(HD-DH)\bigr)
  =\tau(D^*A)=0,
\]
contradicting \(H\ne0\).
Thus \(Q\ne0\); this implication did not need the cubic hypothesis.

For \(F:=\alpha D+\beta D^*+\gamma\), put \(\kappa:=|\alpha|^2-|\beta|^2\).
Direct expansion yields \([F,F^*]=\kappa H\).
Taking adjoints of \([D,[D,H]]=0\) gives \([D^*,[D^*,H]]=0\).
Jacobi gives
\[
 [D,[D^*,H]]-[D^*,[D,H]]=[[D,D^*],H]=0.
\]
The scalar term disappears from every commutator, so
\[
 \mathcal E(F)
 =\kappa\bigl(\alpha^2[D,[D,H]]
       +2\alpha\beta[D,[D^*,H]]
       +\beta^2[D^*,[D^*,H]]\bigr)
 =2\alpha\beta\kappa Q.                                       \tag{7}
\]
Nonnormality of \(F\) is equivalent to \(\kappa\ne0\).
With that condition, (7) vanishes exactly when \(\alpha\beta=0\).
This proves assertion 1, including all zero-coefficient cases.
A mixture with \(|\alpha|=|\beta|\) is normal; any mixture with \(\alpha\beta\ne0\) and unequal moduli fails the cubic equation.

### The needed current identities

Let \(e,f,h\) be the standard generators of \(\mathfrak{sl}_2(\mathbb C)\), with
\([e,f]=h\), \([h,e]=2e\) and \([h,f]=-2f\).
The accepted Serre presentation identifies the Lie algebra on two generators \(a,b\), subject to
\[
                    (\operatorname{ad}_a)^3b
                    =(\operatorname{ad}_b)^3a=0,
\]
with
\[
 \mathfrak n_+
 :=\operatorname{span}_{\mathbb C}
   \{e\otimes t^n,\ f\otimes t^{n+1},\
                        h\otimes t^{n+1}:n\ge0\},
 \qquad a=e\otimes1,\quad b=f\otimes t.                         \tag{8}
\]
The central cocycle of the full loop algebra is zero here: all exponents are nonnegative, and if both are zero its exponent prefactor vanishes.
The displayed subalgebra is generated by \(a,b\).
Their bracket is \(h\otimes t\), whose successive brackets produce all the displayed \(e\)- and \(f\)-vectors, and then the \(h\)-vectors.

The cubic hypothesis and its adjoint give the two defining Serre relations for \(D,D^*\).
The presentation therefore gives a Lie homomorphism
\[
                 \mathfrak n_+\longrightarrow M,\qquad
                       a\longmapsto D,\quad b\longmapsto D^*,
                                                               \tag{9}
\]
where \(M\) is regarded as a Lie algebra with its commutator bracket.
This uses the presentation's universal property, not merely a loop representation satisfying the two relations.
Injectivity of (9) is unnecessary.

The image of \(h\otimes t\) is \(H\).
It follows by induction that \(e\otimes t^n\) maps to \(E_n\).
Since
\[
 E_n^*=\left(-\tfrac12\operatorname{ad}_H\right)^nD^*,
\]
the vector \(f\otimes t^{n+1}\) maps to \(E_n^*\).
Writing \(H_m:=[E_{m-1},D^*]\) for \(m\ge1\), the loop brackets yield
\[
 [E_i,E_j]=0,\qquad [E_i^*,E_j^*]=0,\qquad
 [E_i,E_j^*]=H_{i+j+1},                                      \tag{10}
\]
\[
 H_m^*=H_m,\qquad
 [H_m,E_j]=2E_{m+j},\qquad
 [H_m,E_j^*]=-2E_{m+j}^*,\qquad [H_m,H_n]=0.                   \tag{11}
\]
Here \(i,j\ge0\) and \(m,n\ge1\).
For the adjoint assertion, \([E_i,E_j^*]^*=[E_j,E_i^*]\), and both have the same index.
Every expression in (10)--(11) is a finite Lie polynomial in bounded elements.
In particular, all expressions belong to \(M\), and
\[
                             [D,E_n]=0.                      \tag{12}
\]

### Positivity and moments

On \(L^2(M,\tau)\), set \(S:=\operatorname{ad}_D\).
Traciality gives \(S^*=\operatorname{ad}_{D^*}\), and Jacobi gives
\[
                         2T=SS^*-S^*S.
\]
Thus
\[
       2\langle TZ,Z\rangle_2
            =\|S^*Z\|_2^2-\|SZ\|_2^2.
\]
For \(Z=p(T)D=\sum_i a_iE_i\), equation (12) gives \(SZ=0\), whereas
\([D^*,Z]=-\sum_i a_iH_{i+1}\).
Consequently
\[
 \int t|p(t)|^2\,d\mu_D(t)
 =\langle Tp(T)D,p(T)D\rangle_2
 =\tfrac12\left\|\sum_i a_iH_{i+1}\right\|_2^2
 =\tfrac12\|[D^*,F]\|_2^2.                                  \tag{13}
\]
The closed subspace \(\mathcal K\) is invariant for the bounded self-adjoint \(T\), hence reducing.
Equation (13) on its dense polynomial vectors and continuity imply that \(T|_{\mathcal K}\) is positive.
This proves \(\operatorname{supp}\mu_D\subset[0,\infty)\).
There is no assertion that \(T\) is positive on the whole Hilbert space.
The measure has mass \(\tau(D^*D)\), with no probability normalization assumed.

For \(c_n:=\langle T^nD,D\rangle_2=\int t^n\,d\mu_D(t)\), self-adjointness and traciality give
\[
            \tau(E_iE_j^*)=c_{i+j}.
\]
Using (11) in a cyclic trace rearrangement gives
\[
 \tau(H_mH_n)
   =\tau([E_{m-1},D^*]H_n)
   =\tau(E_{m-1}[D^*,H_n])
   =2\tau(E_{m-1}E_n^*)
   =2\int t^{m+n-1}\,d\mu_D(t).                              \tag{14}
\]
In particular,
\[
                         \tau(H^2)=2\int t\,d\mu_D(t).
                                                               \tag{15}
\]

### Polynomial transformations and nonnormality

For \(F:=\sum_i a_iE_i\), identities (10)--(11) give
\[
 H_F:=[F,F^*]=\sum_{i,j}a_i\overline{a_j}H_{i+j+1},
                                                               \tag{16}
\]
\[
 [F,H_F]=-2\sum_{k,i,j}a_ka_i\overline{a_j}E_{k+i+j+1}.
\]
Every term in the last sum commutes with \(F\), by (10).
Hence \(\mathcal E(F)=[F,[F,H_F]]=0\).

Substitute (16) twice into \(\tau(H_F^2)\) and apply (14).
The sums are finite, so this gives
\[
 \begin{split}
 \tau(H_F^2)
 &=2\sum_{i,j,k,\ell}
       a_i\overline{a_j}a_k\overline{a_\ell}
          \int t^{i+j+k+\ell+1}\,d\mu_D(t)\\
 &=2\int t|p(t)|^4\,d\mu_D(t),
 \end{split}
\]
which is (1).
Since \(H_F\) is self-adjoint and the trace is faithful, \(H_F=0\) exactly when the last integral vanishes.
The nonnegative functions \(t|p(t)|^4\) and \(t|p(t)|^2\) have exactly the same zero set on \([0,\infty)\).
Their integrals therefore vanish simultaneously.
Equation (13) proves (2).
For \(p(t)=t^n\), nonnormality of \(D\) and (15) give positive measure on \(t>0\), and thus a strictly positive integral in (1).
This proves assertion 2, including \(n=0\).

### Composition and the transformed spectral measure

Equation (11) applied to (16) gives, for every \(j\ge0\),
\[
 \begin{split}
 T_FE_j
 &=\tfrac12[H_F,E_j]
   =\sum_{i,k}a_i\overline{a_k}E_{i+k+j+1}\\
 &=q(T)E_j,\qquad q(t)=t\,p(t)p^\natural(t).
 \end{split}                                                  \tag{17}
\]
Both sides define bounded operators.
The subspace \(\mathcal K\) is invariant for \(T_F\), and is therefore reducing since \(T_F\) is self-adjoint.
Equality on the dense span of the \(E_j\) extends to all of \(\mathcal K\), proving (3).

For a Borel set \(B\subset\mathbb R\), spectral calculus on this reducing subspace gives
\[
 \begin{split}
 \mu_F(B)
 &=\langle\mathbf1_B(T_F)p(T)D,p(T)D\rangle_2\\
 &=\int\mathbf1_B(q(t))|p(t)|^2\,d\mu_D(t).
 \end{split}
\]
This is the first identity in (4).
The second follows from \(r(T_F)|_{\mathcal K}=r(q(T))|_{\mathcal K}\).
Induction gives the finite-iteration assertion; an iteration with polynomials chosen from previous outputs still supplies, for that actual sequence, one finite polynomial in the original \(T\).
The formula makes no assertion about support reduction.

### A finite linear test for support reduction

Use the usual coefficient notation \([X]_g\) for \(X\in\mathbb C[G]\).
Since \(H\in\mathbb C[G]\), every \(E_n=T^nD\) and \(H_{n+1}=[E_n,D^*]\) is a finite group-ring element.
For the given \(N,R\), put
\[
 U_N:=\bigcup_{n=0}^N\operatorname{supp}(E_n),\qquad
 V_N:=\bigcup_{n=0}^N\operatorname{supp}(H_{n+1}).
\]
Define
\[
 B_{N,R}:=\bigl([E_n]_g\bigr)_{
                    g\in U_N\setminus R,\ 0\le n\le N},
 \qquad
 C_N:=\bigl([H_{n+1}]_g\bigr)_{
                    g\in V_N,\ 0\le n\le N}.                 \tag{18}
\]
An empty row set is allowed.
No algorithm for the word problem in an arbitrary group is assumed: the definition uses actual collected coefficients in the indicated finite products.

For the coefficient column \(a=(a_0,\ldots,a_N)^{\mathsf T}\), the support condition on \(F=\sum_na_nE_n\) is exactly \(B_{N,R}a=0\).
By (2) and \([D^*,F]=-\sum_na_nH_{n+1}\), nonnormality is exactly \(C_Na\ne0\).
This proves the kernel criterion in (5).
The kernel of the vertically stacked matrix is \(\ker B_{N,R}\cap\ker C_N\).
The dimension formula for these finite-dimensional kernels proves the equivalent rank criterion.

If \(R\) is a proper subset of \(\operatorname{supp}(D)\), satisfying (5) would give a genuine support decrease while preserving the cubic equation and nonnormality.
The criterion enforces every exterior coefficient's vanishing, not merely cancellation of one original label.
No universal rank inequality establishing this decrease is supplied.

## Elementary operations and two controls

Nonzero scaling and scalar translation preserve the two required properties, since
\[
 H_{\alpha D+\gamma}=|\alpha|^2H,\qquad
 \mathcal E(\alpha D+\gamma)=\alpha^2|\alpha|^2\mathcal E(D).
\]
Taking adjoints gives \(H_{D^*}=-H\) and \(\mathcal E(D^*)=-\mathcal E(D)^*\).
Unitary conjugation gives
\[
 H_{UDU^*}=UHU^*,\qquad
 \mathcal E(UDU^*)=U\mathcal E(D)U^*.
\]
For scalar group-ring work, the conjugating unitary and resulting expression must actually belong to that ring.
Group-element conjugation always does.
Injective star homomorphisms preserve both equations and nonnormality; group embeddings and unitary character twists supply such maps in their actual ranges.

Group-element conjugations, injective group maps, character twists, adjoints, and nonzero scalar affine changes merely relabel or invert the nonidentity support and rescale nonzero coefficients.
They can remove an identity coefficient, but do not delete another support label.
A hypothetical minimum-support nonnormal cubic solution can therefore be assumed to have zero identity coefficient.
Neither a general finite group-ring unitary with a support-decreasing effect nor a permissible arbitrary nonunitary similarity is supplied here.

For a concrete failure of one-sided translation, let \(a,b\) freely generate a free group.
The element \(D_0:=1+a\) is normal, whereas \(Z:=bD_0=b+ba\) satisfies
\[
 [Z,Z^*]=bab^{-1}+ba^{-1}b^{-1}-a-a^{-1}\ne0.
\]
The coefficient of \(b^3a^{-1}b^{-1}\) in
\[
 \mathcal E(Z)=Z^3Z^*-3Z^2Z^*Z+3ZZ^*Z^2-Z^*Z^3
\]
is one.
In the first summand it is obtained by choosing \(b\) in all three unstarred positions and \(a^{-1}b^{-1}\) in the starred one.
No other choice in that summand has the same freely reduced word.
In each other summand, the starred factor's terminal \(b^{-1}\) cancels the leading \(b\) of the following factor.
There is then no negative \(b\) left, so none can contribute to the target word.
Taking adjoints turns this example into a failure of right multiplication.
This control disproves a proposed preservation operation, without producing a nonnormal cubic solution in the free group algebra.

For the polynomial family, take \(D=e_{12}\in M_2(\mathbb C)\) with normalized trace.
Here \(H=\operatorname{diag}(1,-1)\), \(TD=D\), and \(D^2=0\), so
\[
                         p(T)D=p(1)D.
\]
Every polynomial transformation either keeps this nonnormal direction or becomes zero.
Thus the finite-tracial current identities alone do not ensure a smaller nonzero support.
This matrix example is not a scalar torsion-free group-ring counterexample.

## Scope of the remaining support question

If \(\operatorname{supp}(D)=S\), each \(E_n\) is a sum of products of \(2n+1\) labels from \(S\cup S^{-1}\).
Some of these products may coincide or reduce to shorter words.
Finite support therefore supplies the finite matrices (18), but no bound on exterior-support rank that forces (5).

The transformation formula provides a precise test for a fixed degree and desired support, and the composition formula removes the need to treat iteration as a new class of operations.
What remains is a structural reason, valid in the actual scalar group algebra, for a nonnormal cubic solution to admit the required decrease or some different contradiction.
The [accepted Laurent-support theorem](Yin_C_A0095_v10.md#decision-reviewed-full-laurent-family) for the selected Gardam group does not supply such a reduction for arbitrary supports or a transfer for all torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-transformations)

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T06:45 |
| status | open |
| reason | The complete candidate argument is fixed for independent whole-argument review; no review of its new transformation and support conclusions has yet been adopted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine mixing obstruction, polynomial preservation and exact nonnormality, composition and measure transport, and the finite support rank criterion. |
| argument | [Argument](#argument) | Complete finite-tracial proof from the stated classical Serre presentation, with the finite coefficient test. |

### Decision reviewed-transformations

| Field | Value |
| --- | --- |
| date | 2026-12-02T06:54 |
| status | proved |
| reason | Independent whole-proof inspection supports the affine obstruction, polynomial preservation, spectral transport and composition, and the exact fixed-degree support criterion; it supplies no universal support decrease. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four finite-tracial and scalar group-algebra assertions at their exact hypotheses and quantifiers. |
| argument | [Argument](#argument) | Complete classical-presentation, trace, transformation, spectral and actual-coefficient proof, with the operations and controls below. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0302_v1.md#whole-finding) | Entire statement, argument, exact source interface, elementary operations, both controls and the remaining support-reduction boundary. |
