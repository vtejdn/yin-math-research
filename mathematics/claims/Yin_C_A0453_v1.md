---
author: Yin
---

# The exact nullity of a tensor difference of affiliated operators

## Statement

Let \(M,N\) be finite von Neumann algebras with faithful normal finite traces \(\tau,\sigma\).
For \(X\in U_M=L^0(M)\) write
\[
  p_{\lambda,j}(X)=\pi_{\ker(X-\lambda)^j},\qquad
  e_{\lambda,j}(X)=p_{\lambda,j}(X)-p_{\lambda,j-1}(X)
                         \quad(\lambda\in\mathbb C,\ j\ge1)
\]
with \(p_{\lambda,0}=0\).
Use powers in the affiliated algebra and kernel projections in the von Neumann algebra.
Take \(Y\in U_N\) and
\[
                 D=X\otimes1-1\otimes Y\in L^0(M\bar\otimes N).
\]
For \(a\in Z(M)\), \(b\in Z(N)\) we obtain
\[
 \boxed{\displaystyle
   (\tau\otimes\sigma)\big((a\otimes b)\pi_{\ker D}\big)=
     \sum_{\lambda\in\mathbb C}\sum_{j\ge1}
          \tau(a e_{\lambda,j}(X))\,\sigma(b e_{\lambda,j}(Y)).}     \tag{1}
\]
The series is absolutely convergent and has at most countably many nonzero terms.
In particular \(a=b=1\) gives the full kernel dimension.
Finite square matrices of different sizes are allowed by replacing \(M,N\) by their separate matrix algebras with **unnormalized** matrix traces.
There is no normality, boundedness, approximation or group hypothesis.

In the Hilbert–Schmidt centralizer situation of [Jaikin-Zapirain, JZ19, Corollary 9.4 and Proposition 9.9](../literature/pdf/JZ19.pdf#page=60), the two factors correspond to the entrywise conjugate of the adjoint and the original operator, respectively.
The two lists of unweighted dimensions coincide, so (1) gives **equality** in the [centralizer lower bound](Yin_C_A0002_v1.md#statement).
The extra step is the exclusion of any contribution from a compression with no eigenvectors.
We prove it using a free projection of trace \(1/l\) for each \(l\) in a tracial extension of just one factor.
We then apply (1) to remove a scalar parameter from a weighted rank test for an arbitrary rectangular pencil.

In particular for a unital \(*\)-subring \(S\) of a finite tracial von Neumann algebra, the [single parameter conclusion (7)](#a-central-pairing-under-extension-of-the-coefficient-field) applies to any bounded central weight \(a\).
It needs vanishing of the kernel pairings over the tensor square at \(a\otimes a^*\).
The resulting [group application](#passing-from-integral-to-complex-center-valued-ranks) changes the diagonal Fourier test in [C450](Yin_C_A0450_v1.md#statement) to a test using inverse elements in the second coordinate, and gives a separate proof of the coefficient transfer for central traces.

## Argument

### Conventions on modules and traces

For the algebra operations use [Anantharaman and Popa, Theorem 7.2.8](../audits/literature/Miy26/Yin_U004.md#miy26-u004) in each finite tracial algebra.

Use right modules of affiliated columns.
For a matrix \(C\) its image is the module of the range projection \(CC^\dagger\), and its kernel is the module of \(I-C^\dagger C\), with \(C^\dagger\) the relative inverse.
These facts follow from the four relative inverse identities, as in the [finite system calculation of C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
The same facts apply to maps between projection modules by extending the map by zero.
Isomorphisms of such modules preserve trace dimension and also preserve the trace of the projection paired with a fixed bounded central element.
Indeed the polar part of an affiliated matrix implementing the isomorphism has initial and final projections equal to the two projections and intertwines the central element.
Kernel and image give a splitting by the initial projection and the relative inverse.
Thus both dimension and its pairing with a central element are additive in the finite module calculations below.
Here the pairing is a trace of a **bounded projection** times the central element, without taking a trace of an unbounded matrix.

We use normal trace-preserving inclusions on passing to a tracial extension or to one tensor factor, normalizing the other factor to a state for this observation.
These inclusions preserve the affiliated operations, support projections and relative inverses.
For detail, a bounded operator of full support on both sides stays such by normality and spectral calculus.
Every affiliated \(x\) has a representation \(x=c d^{-1}\) with \(c,d\) bounded and \(d\) an affiliated unit.
One can take \(d=(1+x^*x)^{-1/2}\), and for finitely many \(x_i\) one can use \(d=(1+\sum_i x_i^*x_i)^{-1/2}\).
Two right fractions \(c d^{-1}=f h^{-1}\) can be compared after multiplication on the right by a common denominator for \(d^{-1},h^{-1}\).
All equalities then involve bounded elements, proving well-definedness in the extension.
This gives addition with common denominators.
For multiplication use a right fraction \(d^{-1}f=u v^{-1}\) so that \(d u=f v\) is a bounded equality, and for adjoints use the corresponding left fractions.
The projection and relative inverse formulas now hold by uniqueness, since the maps preserve the involution.
Elements from separate tensor factors commute by the bounded formulas and their inverses.
In particular algebraic splittings implemented by finite affiliated matrices remain splittings upon passing to these extensions.

### If one factor has no eigenvalues

Suppose \(p_{\lambda,1}(X)=0\) for every \(\lambda\).
Every nonzero complex polynomial in \(X\) is an affiliated unit.
Indeed finite traciality makes the right and left supports of \(X-\lambda\) equivalent, so full right support implies full left support.
Factor the polynomial into linear factors over \(\mathbb C\).

Normalize both traces to states during this step, omitting zero algebras.
Fix \(l\ge2\) and form the tracial free product of \(M\) with a two-point algebra having a projection \(p\) of trace \(1/l\).
Use [Anantharaman and Popa, AP18, §5.3, pp. 71–73](../literature/pdf/AP18.pdf#page=77) for the trace-preserving inclusions and freeness, as in [C421](Yin_C_A0421_v1.md#the-two-systems-of-copies).
Denote the new algebra by \(\widetilde M\).
Consider the row and its bounded version
\[
             W=(1,X,\ldots,X^{l-1}),\qquad
             W_0=(1+WW^*)^{-1/2}W.
\]
The factor on the left is an affiliated unit, and \(W_0 W_0^*\le1\).
For every nonzero scalar matrix projection \(Q\in M_l(\mathbb C)\), the row \(WQ\) has rank one.
A nonzero column of \(Q\) gives a nonzero polynomial in \(X\), hence a unit.
Thus \(W_0Q\) has rank one as well.

Let \(P\) project onto the common kernel of \(W_0\) and \((1-p)I_l\).
Suppose \(P\ne0\) and let \(Q\) be the support of the entrywise trace of \(P\), a nonzero projection in \(M_l(\mathbb C)\).
The [two-row argument of C7 v13, (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) gives
\[
 \begin{split}
 \operatorname{tr}_{\widetilde M}(P)
      &=\operatorname{Tr}_l Q-\operatorname{rk}(W_0Q)
                         -\operatorname{rk}((1-p)Q)\\
      &=\operatorname{Tr}_l Q/l-1\ \le0 .
 \end{split}                                                       \tag{2}
\]
Here \(\operatorname{Tr}_l\) denotes the ordinary unnormalized matrix trace.
For this use of C7 the two factors are tracial von Neumann algebras.
Their matrix amplifications are free over \(M_l(\mathbb C)\) by expanding entries of alternating products centered for the entrywise expectation.
Indeed each entry of a centered matrix has trace zero.
Thus the [free projection calculation of C7](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) applies exactly as in its proof of (4), including the correction by \(I_l-Q\) for deficient expected support.
Both rows are bounded and the projection calculation uses no group assumption beyond the freeness just verified.
This proves (2), a contradiction by faithfulness.

Write \(P_l=p I_l\) and \(C=W P_l\).
On \(P_l U_{\widetilde M}^{\,l}\), \(C\) is injective by the preceding argument.
The domain has dimension \(l\tau(p)=1\) for the normalized extended trace, so the range projection is the identity.
There is a column \(Z=C^\dagger\) with
\[
                      Z C=P_l,\qquad C Z=1.
\]
In these coordinates \(F=Z X C\) has its first \(l-1\) columns given by the forward shift with entry \(p\).
Indeed the \(j\)-th column of \(C\) is \(X^{j-1}p\), so multiplication on the left by \(X\) gives the next column for \(j<l\).
Write the last column of \(F\) as \((f_1,\ldots,f_l)^{\mathsf T}\), where \(f_i=p f_i p\).

In the affiliated algebra over \(\widetilde M\bar\otimes N\), the maps \(C\otimes1,Z\otimes1\) identify the original extended difference with
\[
                    F\otimes1-P_l\otimes Y
\]
on the \(l\) copies of the \(p\otimes1\) module.
For a kernel column \(\xi\), its last entry determines all earlier entries, since for \(i=l,l-1,\ldots,2\)
\[
      \xi_{i-1}=(p\otimes Y)\xi_i-(f_i\otimes1)\xi_l .
\]
This is an equality on affiliated columns, so no undetermined domains of successive unbounded operators occur.
The kernel dimension is at most \(\tau(p)=1/l\).
The normal inclusion preserves the original kernel dimension, and \(l\) was arbitrary.
Therefore \(\pi_{\ker D}=0\).
The same conclusion holds if \(Y\) has no eigenvalues, by exchanging the factors.
Scaling back to the original traces does not affect the vanishing.

### Removing the rest of the spectrum

Return to arbitrary \(X\).
The modules of the \(p_{\lambda,j}(X)\) at distinct \(\lambda\), with one finite \(j\) per \(\lambda\), form an algebraic direct sum on every finite list.
Indeed for relatively prime scalar polynomials \(f,g\), applying a Bézout identity in \(X\) gives
\[
        \ker\big(f(X)g(X)\big)=\ker f(X)\oplus\ker g(X).
\]
Here the kernels are on the right module and the evaluation of \(fg\) is the affiliated product.
For the inclusion from left to right, write \(1=u f+v g\) and split a vector killed by \(f(X)g(X)\) using these two summands.
Their intersection is zero by the same identity.
Thus a finite sum of root modules is an invariant projection module given by the kernel of the product polynomial.
The sum of their dimensions is at most \(\tau(1)\).
In particular only countably many \(\lambda\) have a nonzero root module and
\[
                 \sum_{\lambda\in\mathbb C}\sum_{j\ge1}\tau(e_{\lambda,j}(X))
                          \le\tau(1),                               \tag{3}
\]
where the first index ranges over \(\mathbb C\).
This also proves absolute convergence in (1), by the analogous estimate for \(Y\) and the bounds on the central multipliers.

Write \(P_X\) for the join of all root projections and \(P_i\) for an increasing sequence of finite sums as above, meaning the projections onto the sums, with supremum \(P_X\).
One can exhaust each of the countably many contributing eigenvalues and all finite orders in turn.
The projection \(P_X\) is invariant for \(X\), in the sense \((1-P_X)X P_X=0\).
Indeed this expression with \(P_i\) on the right is zero, and the difference has rank at most \(\tau(P_X-P_i)\to0\).
Products are continuous for this estimate by the rank bound on either factor.

The compression \(X_0=(1-P_X)X(1-P_X)\) has no eigenvalues in its corner.
Fix \(\lambda\) and let \(V\) be its eigenspace module there.
For \(v\in V\) we have \((X-\lambda)v\in P_X U_M\).
The map
\[
                     V\longrightarrow (P_X-P_i) U_M,\qquad
                  v\longmapsto(P_X-P_i)(X-\lambda)v
\]
is injective.
Indeed on its kernel \((X-\lambda)v\) belongs to \(P_i U_M\), so it is killed by \(f(X)\) for a nonzero scalar polynomial \(f\) annihilating that module.
Then \(f(X)(X-\lambda)v=0\).
Splitting this product into the root spaces of its distinct factors puts \(v\) in \(P_X U_M\), whence \(v=0\) by the choice of corner.
Thus \(\dim V\le\tau(P_X-P_i)\) for every \(i\), giving the assertion.

Define \(P_Y\) in the same way.
In the four tensor corners indexed in the order
\[
      (P_X,P_Y),\quad(P_X,1-P_Y),\quad(1-P_X,P_Y),\quad
      (1-P_X,1-P_Y),
\]
the difference \(D\) is block upper triangular by invariance.
Every nonempty diagonal block after the first has zero kernel by the preceding free projection argument applied in the corresponding finite corners.
Solving from the last block upwards, the whole kernel lies in the first corner.

Take increasing finite root sums \(P_i,Q_i\) in the first and second factors.
Their tensor products are invariant for \(D\).
The kernel on \(P_i\otimes Q_i\) is the intersection of the full kernel with this projection module.
Its dimension differs from the full dimension by at most
\[
                    (\tau\otimes\sigma)(P_X\otimes P_Y-P_i\otimes Q_i),
\]
by projecting onto the complementary part inside the first corner.
This bound tends to zero and bounds the error in the pairing in (1) after multiplication by \(\|a\|\|b\|\).
We have reduced (1) to finitely many nilpotent calculations, without requiring the root modules for different eigenvalues to be orthogonal.

### Finite root modules and their chains

The finite direct-sum identifications are isomorphisms implemented by affiliated matrices.
The maps adding vectors from the summands have inverses on their image modules by relative inversion.
Accordingly we may take the tensor products of these identifications.
The two matrices now act on separate factors, so the inverse identities still hold.
For different eigenvalues \(\lambda,\mu\) the corresponding difference is \(\lambda-\mu\) plus the difference of two commuting nilpotents.
The latter difference is nilpotent by the binomial formula, hence the whole block is invertible.
It remains to pair two modules for one common \(\lambda\).

On the first module \(P=\ker(X-\lambda)^s\) write \(L=X-\lambda\), so \(L^s=0\) on \(P\).
Let \(K_j=\ker(L^j|_P)\), \(0\le j\le s\).
Set
\[
             V_j=L^{j-1}K_j\quad(1\le j\le s),\qquad V_{s+1}=0 .
\]
Then \(V_j\) decreases because \(LK_{j+1}\subseteq K_j\).
All are projection modules, and \(L^{j-1}\) identifies \(K_j/K_{j-1}\) with \(V_j\).
Denote the projections of \(V_j\) by \(v_j\) and put \(w_j=v_j-v_{j+1}\).
We obtain
\[
                   \tau(a v_j)=\tau(a e_{\lambda,j}(X))
                                 \qquad(1\le j\le s).               \tag{4}
\]
Choose a right module map \(s_j:w_j U_M\to K_j\) with \(L^{j-1}s_j\) the inclusion.
This is available by the relative inverse of the surjection onto \(V_j\).

The copies \(L^{j-i}s_j\) for \(1\le i\le j\le s\) identify \(P\) with the direct sum of chains of lengths \(j\) on \(w_j U_M\).
For a fixed level \(i\), applying \(L^{i-1}\) to these copies for \(j\ge i\) gives the inclusions of the \(w_j U_M\), whose direct sum is \(V_i\).
This gives a basis of summands modulo \(K_{i-1}\) inside \(K_i\).
Induction from level one proves both the directness and the spanning assertion.
In these coordinates \(L\) sends level \(i>1\) to \(i-1\) by the identity and kills level one.

Take the same description in the second factor, with maximum length \(t\), and projections \(v'_j,w'_j\).
The block for chain lengths \(i,j\) has kernel equal up to module isomorphism to \(\min(i,j)\) copies of the \((w_i\otimes w'_j)\) module.
Indeed on a rectangular array its equations are \(x_{u+1,v}=x_{u,v+1}\), with entries past the bottom or right edge set to zero.
The entries are constant on each antidiagonal and the only free antidiagonals have \(u+v=2,\ldots,1+\min(i,j)\).
All coordinate changes involved are module isomorphisms preserving the paired dimensions.
Hence the contribution of the common root is
\[
 \begin{split}
 \sum_{i=1}^{s}\sum_{j=1}^t
          \min(i,j)\tau(a w_i)\sigma(b w'_j)
      &=\sum_{k=1}^{\min(s,t)}
             \tau(a v_k)\sigma(b v'_k)\\
      &=\sum_{k=1}^{\min(s,t)}
           \tau(a e_{\lambda,k}(X))\sigma(b e_{\lambda,k}(Y)).
 \end{split}
\]
Here the first equality counts the positive integers \(k\le i,j\), and the second uses (4).
Summing and taking the limit through finite root sums proves (1).

For the [Hilbert–Schmidt centralizer](../audits/literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism), use [JZ19, Corollary 9.4, pp. 523–524](../literature/pdf/JZ19.pdf#page=60).
Its first coordinate applies complex conjugation to the adjoint, using the dual Hilbert space, and the second applies the given operator.
For each power, the original and the adjoint have kernel projections of the same trace after conjugating the parameter, by polar equivalence of the two supports.
Conjugating the adjoint on the first coordinate returns the same parameter.
Thus (1) with identity weights gives
\[
     \dim_{H\times H} C_{HS}(X)=
                \sum_{\lambda\in\mathbb C}\sum_{j\ge1}
                             \tau(e_{\lambda,j}(X))^2.             \tag{5}
\]
Here the free cocompact \(H\)-set, the Hilbert–Schmidt centralizer with denominators cleared, and any matrix amplification have the [conventions of C2](Yin_C_A0002_v1.md#statement).
This use of the tensor formula makes no assertion about applying an unbounded operator to an arbitrary Hilbert–Schmidt vector.

### A central pairing under extension of the coefficient field

Let \(M\) have a faithful normal tracial state, let \(a\in Z(M)\) be bounded and let \(S\subseteq M\) be a unital \(*\)-subring.
Write \(S^{(2)}\) for the ring of finite sums of \(x\otimes y\) with \(x,y\in S\) inside \(M\bar\otimes M\).
Consider the condition
\[
   \mathcal P(S,a)\quad\Longleftrightarrow\quad
      \operatorname{tr}_M(a\pi_{\ker A})=0
               \text{ for every finite rectangular matrix }A
                         \text{ over }S .                          \tag{6}
\]
Use \(\operatorname{tr}_M=\operatorname{Tr}\otimes\tau\) in each size and the obvious amplification of \(a\).
For every \(\lambda\in\mathbb C\),
\[
 \mathcal P(S^{(2)},a\otimes a^*)
                   \quad\Longrightarrow\quad
                          \mathcal P(S[\lambda],a),                \tag{7}
\]
where \(S[\lambda]\) uses only polynomial operations in the central scalar.
Indeed the hypothesis already gives \(\mathcal P(S,a)\).
For a matrix \(A\) over \(S\) with \(n\) inputs, stack \(A\otimes I_n\) and \(I_n\otimes A\) vertically.
The kernel projection of the stack is \(\pi_{\ker A}\otimes\pi_{\ker A}\), since the individual kernel projections commute.
Its pairing with \(a\otimes a^*\) is the absolute square of the pairing in (6).

For iteration take real \(\lambda\) or \(\lambda=\mathrm i\) so the new ring is \(*\)-closed.
If \(S=K[G]\) for a conjugation-stable subfield \(K\subseteq\mathbb C\), then clearing finitely many scalar denominators nonzero at \(\lambda\) gives (6) also on \(K(\lambda)[G]\).
No rank invariance under coefficient embeddings is assumed in (7).

#### Regular closures and a central circle

Let \(R(S)\) be the actual \(*\)-regular closure of \(S\) in \(U_M\), and \(E(S)\) its closure for the rank metric \(\operatorname{rk}(x-y)\).
We use two direct consequences of (6).

* Under (6), every matrix projection \(P\) over \(E(S)\) satisfies \(\operatorname{tr}_M(aP)=0\).
  Indeed a projection over \(R(S)\) has image the coordinate image of the kernel of a finite system over \(S\) by [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
  Its paired dimension is the difference of the pairings on the full kernel and on the kernel of the restriction to omitted coordinates, by module equivalence on the initial support.
  The vanishing passes to \(E(S)\) since projections there are rank limits of projections over \(R(S)\) by the [relative inverse identity of C417, (8)](Yin_C_A0417_v1.md#operations-and-limits).
  The trace norm of a difference of projections is at most its rank.
  That same proof gives matrix regularity of \(E(S)\), and closure under increasing joins and decreasing meets of sequences of projections, by normality of the trace.
  The arguments only use the given \(*\)-ring, the finite tracial ambient algebra and the relative inverses there.

* Under (6) we also have \(\mathcal P(S[t,t^{-1}],a\otimes1)\) with \(t\) the central circle coordinate in \(M\bar\otimes L^\infty(\mathbb T)\), using Haar probability.
  Indeed for a Laurent matrix \(B(t)\) with \(n\) inputs and \(m\) outputs, let \(p=\pi_{\ker B}\), and take inputs in Fourier positions \(1,\ldots,L\), retaining every output.
  If the exponents are between \(-d\) and \(d\), the resulting window matrix has entries in \(S\) and at most \(L+2d\) output positions.
  Its kernel projection \(p_L\) is dominated by the compression \(C_L(p)\) to the input positions, since its range is in the global kernel.
  Its range as a projection is the space of window solutions.
  The range of the window matrix is likewise inside the global closed range and supported on the output positions.
  Each diagonal Fourier block of a global matrix projection has the same trace, including after pairing with \(a\otimes1\), by translation on the circle Fourier indices.
  Therefore the rank of the window matrix is at most \((L+2d)\operatorname{rk}B\), and
  \[
               0\le \operatorname{tr}_M(C_L(p)-p_L)
                         \le 2d\operatorname{rk}B .
  \]
  The pairing on \(p_L\) vanishes by (6).
  The pairing on \(C_L(p)\) equals \(L\) times the global pairing, so its absolute value is at most \(2d\|a\|\operatorname{rk}B\).
  Dividing by \(L\) proves the claim.
  This is the [finite window comparison of C411, (8)](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) for a single cyclic coordinate.

Apply the second assertion twice to \(S^{(2)}\).
After reordering factors this gives the tensor-square hypothesis for \(S[t,t^{-1}]\) with its two **independent** copies of the circle variable.
Set \(B_0=S[t,t^{-1}]\), \(\widehat M=M\bar\otimes L^\infty(\mathbb T)\), and \(\widehat a=a\otimes1\).
Every square matrix \(T\) over \(E(B_0)\), including on a projection corner \(q\) over that ring, satisfies
\[
               \operatorname{tr}_{\widehat M}
                    \big(\widehat a\,\pi_{\ker(T-\lambda q)|_q}\big)=0
                                       \qquad(\lambda\in\mathbb C). \tag{8}
\]
In fact the two copies of \(T\) belong over \(E(B_0^{(2)})\) by the normal factor inclusions, preservation of relative inverses and continuity for the rank metrics.
The kernel projection of \(T\otimes q-q\otimes T\) in the \(q\otimes q\) corner is therefore over the same ring.
Its trace paired with \(\widehat a\otimes\widehat a^*\) vanishes by the first assertion above.
Using (1) on the two equal corners makes that pairing
\[
     \sum_{\mu\in\mathbb C}\sum_{j\ge1}
               \left|\operatorname{tr}_{\widehat M}
                            (\widehat a\,e_{\mu,j}(T))\right|^2 .
\]
The term at \((\lambda,1)\) proves (8).
Every corner here uses its inherited trace, with no division by the trace of \(q\).

#### An arbitrary rectangular pencil

To prove (7), linearize any polynomial matrix at \(\lambda\) by using new input columns \(x_i=\lambda x_{i-1}\) and retaining the original polynomial output in these coordinates.
The new kernel projects isomorphically to the original one by the first coordinate, so their pairings agree.
It suffices to handle \(A-\lambda B\) for \(A,B\in M_{m,n}(S)\).
Neither a regular square pencil nor attainment of the generic rank at a scalar in \(S\) is assumed.

In the circle extension put \(A_0=A-tB\), \(p=A_0^\dagger A_0\), \(q=A_0 A_0^\dagger\).
Write \(r=\operatorname{rk} A_0\).
For every constant \(z\in\mathbb C\),
\[
                       \operatorname{rk}(A_0+z B)=r .              \tag{9}
\]
Indeed the [one-variable polynomial rank estimate of C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) makes \(\operatorname{rk}(A-u B)\) constant off a countable set of \(u\in\mathbb C\).
The estimate uses only dimension in a finite tracial algebra.
Integrate on \(u=t-z\), using the kernel projections of the fibers, obtainable from bounded resolvents of the positive Gram matrices.
This proves (9).
When \(r=0\), \(A_0=0\) implies \(A=B=0\) by the Fourier coefficients, so (7) for this input follows immediately from \(\mathcal P(S,a)\).

Identify the output module of \(q\) with the input module of \(p\) by \(A_0^\dagger\), leaving the output module of \(1-q\) unchanged.
Write \(U=U_{\widehat M}\) for the affiliated algebra, and work with the input decomposition \(p U^n\oplus(1-p)U^n\).
The output decomposition after this identification is \(p U^n\oplus(1-q)U^m\).
The matrix of \(A_0+zB\) becomes
\[
           \begin{pmatrix} p+zC&zD\\ zE&zF\end{pmatrix},\qquad
 \begin{array}{ll}
   C=A_0^\dagger Bp,&D=A_0^\dagger B(1-p),\\
   E=(1-q)Bp,&F=(1-q)B(1-p).
 \end{array}                                                       \tag{10}
\]
In this calculation \(D\) denotes the displayed block.
All four blocks are over \(E(B_0)\).
We first prove
\[
                         F=0,\qquad EC^jD=0\quad(j\ge0),            \tag{11}
\]
where the zeroth power in this corner is \(p\).

For every \(z\) outside a countable set, \(p+zC\) is invertible in the affiliated corner, since eigenvalues of \(C\) there are countable by (3).
At such \(z\ne0\) the Schur complement and (9) give
\[
                           F-zE(p+zC)^{-1}D=0 .
\]
Thus the matrix with block rows \((p+zC,D)\), \((zE,F)\) has rank \(r\) there.
At zero its rank cannot exceed \(r\).
Indeed the polynomial rank estimate still applies to an affiliated polynomial by first multiplying on the left by a common bounded affiliated unit clearing its finitely many coefficients.
For coefficient matrices \(A_i\) one may use \((I+\sum_i A_i A_i^*)^{-1/2}\).
Extend rectangular maps and corners by zero when making this calculation.
The rank at zero is \(r+\operatorname{rk} F\), giving \(F=0\).
Now \(E(p+zC)^{-1}D=0\) generically.
If \(E(p+zC)^{-1}C^jD=0\) generically, use the same argument with rows \((p+zC,C^jD)\), \((E,0)\).
At zero its rank is \(r+\operatorname{rk}(EC^jD)\), proving \(EC^jD=0\).
Use the identity
\[
    E(p+zC)^{-1}C^jD=EC^jD-zE(p+zC)^{-1}C^{j+1}D
\]
at generic nonzero \(z\) to obtain the next induction hypothesis.
This proves (11).

Now use the central affiliated unit \(s=t-\lambda\), which is nonzero almost everywhere on the circle, in place of \(z\) in (10).
The resulting pencil is \(A-\lambda B\).
All projections and auxiliary operators constructed next from \(C,D,E,F\) use the base ring \(E(B_0)\) and are independent of \(\lambda\).
The factors \(s,s^{-1}\) themselves need only belong to \(U\).

Let \(v\le p\) be the join of the range projections of \(C^jD\) for \(j\ge0\).
The module of \(v\) is invariant under \(C\), and \(Ev=0\) by (11), first on each finite sum and then by rank continuity.
Set \(w=p-v\), \(C_v=v C v\), \(C_w=w C w\) and \(E_w=E w\).
On inputs in the \(v\) and \(1-p\) modules, (10) has output only in the \(v\) module, where the row is
\[
                                (v+s C_v,\ sD).
\]
This row is onto that module.
Indeed a projection \(f\le v\) annihilating the row on the left satisfies \(f C_v=-s^{-1} f\) and \(fD=0\), so \(f C^jD=0\) for every \(j\).
The join defining \(v\) forces \(f=0\), proving surjectivity on affiliated columns.
The kernel of the row therefore has the same paired dimension as \(1-p\).
The latter pairing is zero by \(\mathcal P(B_0,\widehat a)\) on \(A_0\).

Projection of the entire kernel to the \(w\) module now has image exactly
\[
                     \ker(w+s C_w)\cap\ker E_w                   \tag{12}
\]
inside that module, with the preceding row kernel as its kernel.
Indeed the other output rows are precisely these equations up to the unit \(s\), and the \(v\)-output from any solution of them can be canceled by the surjective row.
Thus it remains to show that (12) has zero pairing.

Let \(u\le w\) be the projection onto the intersection of the kernels of \(E_w C_w^j\) in the \(w\) module for all \(j\ge0\).
It lies over \(E(B_0)\) by the decreasing meet property.
The intersection is invariant under \(C_w\).
In fact the test with \(j+1\) gives the test with \(j\) after multiplication by \(C_w\).
Any vector in (12) satisfies \(C_w\xi=-s^{-1}\xi\), so belongs to the intersection since \(s\) is central.
Conversely on \(u\) the \(E_w\) equation is automatic.
Writing \(L=u C_w u\), (12) is the kernel on \(u\) of
\[
                                   u+s L .
\]

Let \(b\le u\) be the join of the kernels of \(L^j\) on \(u\), \(j\ge1\), and put \(c=u-b\).
The \(b\) module is invariant under \(L\) and \(L_0=c L c\) is injective on its corner.
This follows by the same rank-tail argument used above for \(P_X\), now with the single root zero.
Explicitly, on a submodule in the kernel of \(cLc\), the map \(\xi\mapsto (b-\pi_{\ker L^j|_u})L\xi\) is injective since \(\ker L^{j+1}|_u\) lies in \(b\).
The dimension bound tends to zero.
Thus \(L_0\) is invertible on \(c\), with inverse over \(E(B_0)\) by relative inversion.
On \(b\), the diagonal block \(b+s b L b\) is also invertible in the affiliated corner.
It acts invertibly on each \(\ker L^j|_u\) by the finite geometric series and hence has zero kernel on \(b\), by the same dimension bound on the complementary part.
Zero kernel implies invertibility in a finite affiliated corner.
If a corner is zero omit it.

The \(b,c\) decomposition is upper triangular.
Since the first diagonal block is invertible, projection onto the \(c\) module identifies the kernel isomorphically with the kernel of \(c+s L_0\) there.
Multiplying on the left by \(L_0^{-1}\) gives
\[
                   L_0^{-1}+t c-\lambda c .
\]
Formula (8) applies to \(T=L_0^{-1}+t c\), an operator over \(E(B_0)\) on the \(c\) corner.
The resulting pairing is zero.
By the exact kernel calculations this proves
\(\operatorname{tr}_{\widehat M}(\widehat a\,\pi_{\ker(A-\lambda B)})=0\).
The matrix is now independent of the circle variable, so this is precisely the required pairing over \(M\).
This completes (7).

### Passing from integral to complex center-valued ranks

For a discrete group \(G\) write \(M_G\) for its group von Neumann algebra, \(T_G\) for the center-valued trace summed on the diagonal, and \(\Delta^+(G)\) for its torsion subgroup in the finite conjugacy center.
Consider
\[
        T_J(\pi_{\ker A})\in M_{\Delta^+(J)}
                     \qquad(A\text{ any matrix over }\mathbb ZJ). \tag{13}
\]
If (13) holds for every finite direct power \(J\) of \(G\), it also holds on \(G\) with all complex coefficients.
The conclusion includes every finite matrix projection over the rank closure of the complex regular closure, by the coordinate and rank limit calculation following (7).

To verify this let \(g\) have infinite order and finite conjugacy class \(C\) in \(G\).
Take the central element \(a=|C|^{-1}\sum_{h\in C}h^{-1}\).
Pairing a projection with \(a\) computes the \(g\)-coefficient of its center-valued trace, by averaging the diagonal Fourier coefficients over \(C\).
At a tensor step \(a\otimes a^*\) is the corresponding weight at \((g,g^{-1})\) in the direct square, again an infinite-order element of finite conjugacy class.
Consequently (13) gives the starting conditions (6) on all powers, since clearing scalar denominators also permits rational matrices.
Apply (7) on every direct power to adjoin one real scalar at a time and then \(\mathrm i\), preserving conjugation stability at every step.
Any fixed finite matrix only needs finitely many of these extensions, by taking the real and imaginary parts of its coefficients.
This proves vanishing of every such Fourier coefficient.
Infinite conjugacy classes have zero coefficients automatically for a bounded central operator, by square summability.

For \(s\) adjunctions it suffices to have (13) on \(G^{2^s}\).
Indeed it passes to a smaller power as a direct factor by pairing with group elements trivial on the other coordinates, and each step of (7) consumes only the current group and its square.
No approximation by finite groups or preservation of rank by embeddings of coefficient fields is used.

In particular the [integral triangular determinant identity](Yin_C_A0451_v1.md#the-determinant-identity) tests (13) over \(J\) using only integral determinant bounds over \(J^2\).
For a finite conjugacy class, restrict first to the centralizer as in [C419](Yin_C_A0419_v1.md#traces-against-a-fixed-unitary).
Integral determinant bounds pass to subgroups because the spectral distribution is unchanged on supported matrices.
Thus integral determinant bounds on all finite direct powers of \(G\) suffice for the full complex center-valued conclusion.
This implication uses the fixed-weight pairing transfer, without any field-embedding premise.
The [consequences for finite denominators and nilpotence indices](Yin_C_A0451_v1.md#statement) then hold for this class as well.
These conclusions restrict the source of a possible failure of [A0003](../tasks/Yin_T_A0003_v3.md#contract).
They leave the integral scalar rank assertion of [A0001](../tasks/Yin_T_A0001_v1.md#contract) unresolved.

### Comparison and checks

The comparison on 2026-12-13 UTC used the terms “Hilbert–Schmidt centralizer”, “Jaikin”, “tensor difference”, “eigenvalue”, “von Neumann dimension”, “free projection” and “Sylvester kernel”.
The bounded search led to the [existing inspection of JZ19, Section 9](../audits/literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism).
Corollary 9.4 and Propositions 9.7 and 9.9 were rechecked on [journal pp. 523–526](../literature/pdf/JZ19.pdf#page=60).
The finite matrix formula there is exact, whereas Proposition 9.9 states the lower bound for affiliated operators.
The [independent review of the cutoff completion](../audits/reviews/Yin_R_A0003_v1.md#whole-argument-finding) verifies the earlier lower bound at its stated scope.
The proof of (1) instead works on affiliated modules and uses the free projection step (2) to remove the part without eigenvalues.
The tracial free product input was checked in AP18, §5.3, pp. 71–73.
The operator-valued free projection theorem enters through the [existing C7 calculation](Yin_C_A0007_v13.md#decision-vertex-graph-ranks), with its stated source boundaries.
The delegated research agent developed this proof for Yin on 13 December 2026 UTC, independently of the trace pairing method of C450.
The comparison is limited to the specified results and makes no priority claim.

For a normal \(X\) the generalized kernels equal the ordinary kernels, so only \(j=1\) contributes in (1), in agreement with the product spectral measure for two normal inputs.
For two nilpotent Jordan blocks of lengths \(r,s\), the formula counts \(\min(r,s)\) with the usual unnormalized traces.
If a pencil has a fixed nonzero kernel at every parameter, (10) retains the full generic term before isolating (12).
For example \(A=(1,0)\), \(B=(0,1)\) has generic and actual nullity one, and the extra kernel in (12) is zero since \(D\) maps the complementary input onto \(p\) in the generic decomposition.
No assumption of a closed range on Hilbert space was used to split any of these maps.

## Assessment history

### Decision tensor-differences

| Field | Value |
| --- | --- |
| date | 2026-12-13T07:24 |
| status | open |
| reason | The exact tensor formula, the general weighted change of coefficients and the group consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact tensor difference formula (1) with central weights, full centralizer dimension (5), the fixed weight test (7) for adjoining one scalar and the group application. |
| argument | [Proof](#argument) | Whole proof including (1)–(13), unbounded inputs and extensions, free compression, root modules, all rectangular pencils and the central tests on powers. |
| dependency | [Affiliated operations](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Anantharaman and Popa, Theorem 7.2.8 and closure conventions in finite tracial algebras. |
| dependency | [Tracial free products](../literature/pdf/AP18.pdf#page=77) | Section 5.3, printed pp. 71–73, for adjoining the two-point algebra with its prescribed trace. |
| dependency | [Two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and the bounded free projection proof with scalar amalgamation before matrix amplification. |
| dependency | [Hilbert–Schmidt centralizer](../audits/literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism) | Identification in Corollary 9.4 for the tensor difference with the transposed operator and comparison with Propositions 9.7 and 9.9. |
| dependency | [Matrix images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse identities, coordinate systems and support modules. |
| dependency | [Regular closure](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) for dimensions of projections as differences, applied with a unital star subring. |
| dependency | [Rank completion](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, meets, joins and projection approximation. |
| dependency | [One-variable estimate](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Maximal polynomial rank outside a countable set, extended to a finite list of affiliated coefficients by a common denominator. |
| dependency | [Centralizer transfer](Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) | Coset trace over the centralizer of a finite conjugacy class element. |
| dependency | [Determinants](Yin_C_A0451_v1.md#argument) | Equation (4) and the consequences of support for finite denominators and nilpotence indices. |
| support | [Centralizer chains](Yin_C_A0002_v1.md#statement) | Conventions of the earlier lower bound and comparison of the two arguments. |
| support | [Windows](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | The cyclic truncation argument given here with the central pairing. |
| support | [Trace pairing](Yin_C_A0450_v1.md#statement) | Comparison only with the separate transfer on the direct square. |

### Decision reviewed-tensor-differences

| Field | Value |
| --- | --- |
| date | 2026-12-13T07:55 |
| status | proved |
| reason | The independent review verifies the full tensor difference formula including unbounded operators, the arbitrary rectangular pencil and the coefficient extension at a central weight. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact tensor difference formula (1) with central weights, full centralizer dimension (5), the fixed weight test (7) for adjoining one scalar and the group application. |
| argument | [Proof](#argument) | Whole proof including (1)–(13), unbounded inputs and extensions, free compression, root modules, all rectangular pencils and the central tests on powers. |
| dependency | [Affiliated operations](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Anantharaman and Popa, Theorem 7.2.8 and closure conventions in finite tracial algebras. |
| dependency | [Tracial free products](../literature/pdf/AP18.pdf#page=77) | Section 5.3, printed pp. 71–73, for adjoining the two-point algebra with its prescribed trace. |
| dependency | [Two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and the bounded free projection proof with scalar amalgamation before matrix amplification. |
| dependency | [Hilbert–Schmidt centralizer](../audits/literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism) | Identification in Corollary 9.4 for the tensor difference with the transposed operator and comparison with Propositions 9.7 and 9.9. |
| dependency | [Matrix images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse identities, coordinate systems and support modules. |
| dependency | [Regular closure](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) for dimensions of projections as differences, applied with a unital star subring. |
| dependency | [Rank completion](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, meets, joins and projection approximation. |
| dependency | [One-variable estimate](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Maximal polynomial rank outside a countable set, extended to a finite list of affiliated coefficients by a common denominator. |
| dependency | [Centralizer transfer](Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) | Coset trace over the centralizer of a finite conjugacy class element. |
| dependency | [Determinants](Yin_C_A0451_v1.md#argument) | Equation (4) and the consequences of support for finite denominators and nilpotence indices. |
| support | [Centralizer chains](Yin_C_A0002_v1.md#statement) | Conventions of the earlier lower bound and comparison of the two arguments. |
| support | [Windows](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | The cyclic truncation argument given here with the central pairing. |
| support | [Trace pairing](Yin_C_A0450_v1.md#statement) | Comparison only with the separate transfer on the direct square. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0395_v1.md#tensor-differences) | Whole proof and sources, with the exact free product, projection, convergence and centralizer conventions. |

## Current assessment

[Selected decision](#decision-reviewed-tensor-differences)
