---
author: Yin
---

# Sparse resampling in the rank metric and a compression by anticommuting involutions

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
A fixed projection with absolutely summable dyadic coefficients can compress the [length projections of C499](Yin_C_A0499_v1.md#a-projection-with-prescribed-trace) to infinitely many distinct traces.
Approximating this projection in rank even to a specified fixed accuracy would give divergence in A0006.
We exclude such accuracy for a class of overgroups by changing the signs of a small random proportion of the generators.
The same construction gives subgroup descent for direct sums of finite abelian groups acted on by permutations and coordinate isomorphisms.

## Statement

Use countable discrete groups, left convolution, the group trace \(\tau\) summed on matrix diagonals as \(\operatorname{tr}\), and rank given by the trace of the range projection.
For \(G\) write \(M_G=\mathcal N(G)\), \(U_G=L^0(M_G)\), and let \(R_G\) be the actual \(*\)-regular closure of \(\mathbb CG\) in \(U_G\).
Write \(E_G\) for its [closure in the rank metric](Yin_C_A0417_v1.md#comparing-two-projection-lattices), with distance \(d(A,B)=\operatorname{rk}(A-B)\).

### Abelian lamps

Let \(K=\bigoplus_{i\in I}K_i\) with countable discrete abelian \(K_i\) and countable \(I\).
Take \(G=K\rtimes\Gamma\), where \(\Gamma\) permutes the factors by isomorphisms.
Neither the acting group nor the action is assumed sofic.
The assertions also hold for the more general inclusions \(K\le G\) specified [below](#a-cocycle-on-the-ambient-group).

Given a matrix projection \(P\) over \(E_G\), consider the maximum over projections \(q\) of the same size over \(M_K\),
\[
    m_s(P,K)=\max_q F_s(P,q),\qquad
    F_s(P,q)=\operatorname{tr}(P\wedge q)-s\operatorname{tr}q,\qquad 0<s<1.
\]
At every point of differentiability in \(s\) the maximizer \(q_s\) is unique.
View \(q_s\) as a matrix function on \(\prod_i\widehat K_i\) with product Haar law.
From \(\omega\) obtain \(\omega^\epsilon\) by independently replacing each coordinate with probability \(\epsilon\) by a fresh independent Haar sample.
Then
\[
           \Pr\{q_s(\omega^\epsilon)\ne q_s(\omega)\}
                   \longrightarrow 0\qquad(\epsilon\downarrow0).       \tag{1}
\]
More generally, any complex measurable function on a countable product of standard probability spaces satisfying (1) for the corresponding coordinate laws has the [conditional atom property (7)](#conditional-atoms-after-fixing-finitely-many-coordinates).
For finite coordinate spaces it is essentially countable-valued.

If every \(K_i\) is finite, the [filtrations in C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) are equal for \(K\le G\).
In particular
\[
 E_G\cap U_K=E_K,\qquad
 E_G\otimes_{E_K}U_K\longrightarrow U_G\ \text{is injective by multiplication},
 \qquad s(\mathbb E_K P)\text{ is over }E_K .                        \tag{2}
\]
Here \(\mathbb E_K\) is entrywise trace-preserving subgroup expectation and \(s\) of a positive operator denotes support.
This gives a case of the [wreath product question of C460](Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product) without approximation hypotheses on \(\Gamma\).

### The compression and its rank threshold

There is a finitely generated solvable group \(J\), one projection \(\pi\in M_J\) of trace \(1/8\) in \(\ell^1(J)\) with dyadic rational Fourier coefficients, and markings in \(J\) giving the projections \(p_n\) of [C499, (3)](Yin_C_A0499_v1.md#a-projection-with-prescribed-trace) for \(I_n=\mathbb Z_{\ge0}\setminus\{n\}\), \(n\ge1\).
They satisfy
\[
          \pi p_n\pi=\tau(p_n)\pi=(1/2-2^{-n-2})\pi .                \tag{3}
\]
The \(p_n\) are evaluations of one fixed rational expression with actual affiliated inverses.
There are projections \(\pi_N\in\mathbb QJ\) with dyadic coefficients, \(N\ge1\), satisfying
\[
      \|\pi_N-\pi\|_{\ell^1}\le 2^{1-N},\qquad
      \operatorname{rk}(\pi_N-\pi)=1/4,\qquad
      \pi_N p_n\pi_N=\tau(p_n)\pi_N\quad(1\le n<N).
\]

More generally, suppose \(0\ne p\in M_G\) is a projection and there are involutions \(h_n\in G\) such that
\[
                       p h_n p=a_n p
\]
for infinitely many distinct real \(a_n\).
If some projection \(Q\) over \(E_G\) in size one satisfies
\[
                d(p,Q)<\tau(p)
        \quad\Longleftrightarrow\quad
                2\tau(p\wedge Q)>\tau(Q),                            \tag{4}
\]
there is a finitely generated group carrying an injective positive integral Gram matrix of determinant zero in the convention of A0006.
This implication allows torsion and can change the group.
It applies to \(\pi\) in (3) and its images in overgroups.

For the specified \(\pi\), the distance to the projections over \(E_J\) is **exactly** \(1/8\).
This lower bound persists in every overgroup satisfying the [sign condition](#changing-signs-of-the-involutions), by the more general estimate (11).
The [extension test](#extending-a-cocycle-from-a-subgroup) applies to both the abelian lamps and the sign condition.
Thus the norm approximation in (3) gives no such witness to (4).

## Argument

We use [the affiliated module conventions of C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
In particular subgroup inclusions preserve traces, relative inverses and dimensions of images and kernels of maps between projection modules.
For discrete abelian groups we use the [Fourier identification with the compact dual](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface), taking the symbol of a left translate \(a\) to be \(\omega(a)\).
The dual of a direct sum carries product Haar measure, as seen by integrating the characters of finite support.

### A cocycle on the ambient group

Let \(A=\bigoplus_{j\in D}A_j\) with countable discrete abelian \(A_j\) and countable \(D\).
Suppose \(G\) acts by permuting the factors by isomorphisms.
Take a map \(c:G\to A\) with
\[
                    c(gh)=c(g)+g c(h).                               \tag{5}
\]
For the abelian lamp assertions it suffices to have \(I\subseteq D\), \(A_i=K_i\) for \(i\in I\), with \(c|_K\) the coordinate inclusion and \(K\) fixing these indices and acting trivially on these factors.
In the semidirect product in the statement use \(A=K\) with the action through \(\Gamma\) and \(c(k\gamma)=k\).

We construct the perturbation for any (5).
Put
\[
             L=\bigoplus_{r\ge1}\bigoplus_{j\in D}(A_j\oplus\mathbb Z),
             \qquad \widetilde G=L\rtimes G .
\]
The action preserves the copy \(r\), transports the \(A_j\) as above, and carries each extra cyclic generator to that at the transported site.
In the first copy let \(\xi_j\) be the Haar character of \(A_j\) and \(u_j\in[0,1)\) the argument of the circle variable divided by \(2\pi\).
For \(a\in A\) use the unitary in \(M_L\) given by
\[
           b_\epsilon(a)=\prod_{j:\,a_j\ne0}
               \big(\mathbf1_{\{u_j\ge\epsilon\}}+
                        \mathbf1_{\{u_j<\epsilon\}}\xi_j(a_j)\big).
\]
This is a homomorphism in \(a\) and \(g b_\epsilon(a)g^{-1}=b_\epsilon(ga)\).
Thus (5) gives a trace-preserving automorphism of \(M_{\widetilde G}\) by
\[
          \Phi_\epsilon|_{M_L}=\mathrm{id},\qquad
          \Phi_\epsilon(g)=b_\epsilon(c(g))g\quad(g\in G).
\]
Indeed the multiplication and adjoint on finite sums of \(M_L g\) are preserved by (5) and commutativity of \(M_L\).
The inverse uses \(b_\epsilon^*\), and the trace sees only the unchanged coefficient at the identity of \(G\).
The resulting unitary on the trace Hilbert space therefore implements the automorphism on the von Neumann algebra.

For each fixed \(g\) the change has rank at most \(\epsilon|\operatorname{supp}c(g)|\) by the union bound.
Consequently
\[
           d(\Phi_\epsilon(T),T)\longrightarrow0
                    \qquad(T\text{ a fixed matrix over }E_G).       \tag{6}
\]
In fact the estimate for \(g\) first gives convergence for finite group-ring sums.
Addition, products and adjoints preserve convergence in rank, and the relative inverse costs at most a factor three by [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits).
This proves (6) over \(R_G\).
Use rank approximation and the isometry of \(\Phi_\epsilon\) for \(E_G\).

### Sparse resampling of the maximizer

Use the hypotheses on \(K\) following (5).
Write \(L_I\) for the part of \(L\) on the indices in \(I\) in all copies, and set \(B=L_I\times K\) inside \(\widetilde G\).
The product is direct by the action hypothesis.
The automorphism \(\Phi_\epsilon\) preserves \(M_B\) in both directions.

The [complete lattice argument in C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) gives a largest maximizer of \(F_s(P,q)\) over projections in \(M_B\) of the specified size.
It is fixed by all finite permutations of the copies of \(L\), since they commute with the action, fix \(P\), and preserve \(B\).
Its entries therefore lie in \(M_K\).
Indeed the orbit of every Fourier label of \(B\) with nonzero lamp part in \(L_I\) is infinite, while the coefficients are square summable and constant on that orbit.
Consequently the maximum over \(M_B\) equals \(m_s(P,K)\) for every \(s\), and the largest maximizers agree.

The value function is convex and Lipschitz as a supremum of affine functions with uniformly bounded slopes.
Fix any point of differentiability \(s\).
For a sequence of trials \(V_l\) over \(M_B\) with loss tending to zero, \(\operatorname{tr} V_l\) tends to \(-\partial_s m_s(P,K)\).
Indeed the trials at \(s-h\) and \(s+h\) bound the traces between the negatives of the right and left difference quotients up to the loss divided by \(h\).
Pass first to limits inferior and superior in \(l\), then let \(h\downarrow0\).
In particular the largest maximizer \(q_s\) is unique by faithfulness.
By supermodularity from C417 the trials \(V_l\wedge q_s\) have at most the loss of \(V_l\).
Their traces have the same limit and hence
\[
         d(V_l,q_s)=\operatorname{tr}V_l+\operatorname{tr}q_s
                            -2\operatorname{tr}(V_l\wedge q_s)
                     \longrightarrow0 .
\]
Here the kernel of the difference of projections is the sum of their common range and their common kernel.

Now \(\Phi_\epsilon(q_s)\) maximizes for \(\Phi_\epsilon(P)\) over \(M_B\), with the same maximal value.
Its loss for \(P\) is at most \(d(P,\Phi_\epsilon(P))\).
Indeed for any trial \(V\) and input projections \(P,P'\), intersecting \(V\wedge P\) with \(P\wedge P'\) costs at most \(\operatorname{tr}(P-P\wedge P')\) in dimension and leaves a subprojection of \(V\wedge P'\).
Interchanging the inputs gives the asserted bound on the change in intersection trace.
By (6) this loss tends to zero, giving \(d(q_s,\Phi_\epsilon(q_s))\to0\).
On the compact dual this automorphism substitutes \(\omega_i\xi_i\) for \(\omega_i\) on \(u_i<\epsilon\), independently for each \(i\).
The substitution holds first on characters and then on all bounded measurable functions by normality.
Conditional on \(\omega\), the changed coordinates have fresh independent Haar law.
The trace rank of a matrix function is the integral of its pointwise rank, by taking the support projection of its Gram matrix.
The rank of a nonzero matrix is at least one, proving (1).

### Conditional atoms after fixing finitely many coordinates

For any complex measurable function \(f\) on a countable product of standard probability spaces, suppose
\[
                   \Pr\{f(\omega^\epsilon)\ne f(\omega)\}
                              \longrightarrow0
\]
under independent resampling as in (1), using the given coordinate laws.
For almost every \(\omega\) there is a finite \(F\subseteq I\) such that
\[
                 \Pr_{\eta}\{f(\omega_F,\eta_{I\setminus F})
                                        = f(\omega)\}>0,             \tag{7}
\]
where \(\eta\) is an independent sample.
In particular for finite coordinate spaces \(f\) is essentially countable-valued.

To prove this choose a measurable representative on the product.
Let \(B_A\) be the event in \(\omega\) that resampling exactly the coordinates of \(A\subseteq I\) gives the same value with positive probability.
These events are jointly measurable in the indicator of \(A\) and \(\omega\) by integration in the independent sample.
For fixed \(A'\subseteq A\) one has \(B_A\subseteq B_{A'}\) up to null sets.
Indeed fix the coordinates outside \(A\).
There are at most countably many atoms of the conditional law of \(f\).
For each such value, the points attaining it where its conditional probability after also fixing \(A\setminus A'\) is zero form a null set by integration.
This proves the inclusion.

For disjoint \(A,C\),
\[
                       B_A\cap B_C\subseteq B_{A\cup C}
                               \quad\text{almost surely}.           \tag{8}
\]
Fix the remaining coordinates and denote the other two blocks by \(a,b\), respectively.
For fixed \(b\) only countably many values \(v\) can be atoms under variation of \(a\).
If such a \(v\) is not an atom under joint variation, the set of \(a\) for which \(v\) has positive probability under variation of \(b\) is null by integration.
Taking this countable union for each fixed \(b\) and integrating proves (8).

Put \(B_A^*=\bigcup_{F\text{ finite}}B_{A\setminus F}\).
Up to null sets this event is unchanged by finite changes in \(A\), by the preceding monotonicity.
Equation (8) holds also for the starred events by taking unions over the finite exceptions.
Color the indices independently and uniformly with \(n\ge2\) colors.
For a single color class \(A\), for almost every fixed \(\omega\) the probability in the coloring of \(\omega\in B_A^*\) is either zero or one.
Indeed changing any finite set of colors preserves membership almost surely by the finite-change assertion and Fubini, simultaneously for countably many finite modifications.
Thus the event is independent of every finite cylinder of colors and hence of itself.
This probability is the same for all colors by symmetry.
Where it is one, almost surely all color classes work, so repeated use of (8) for the starred events gives \(\omega\in B_I^*\) up to a null set.
It follows that
\[
        \Pr_\omega(B_I^*)\ge \Pr_{\omega,A}(\omega\in B_A^*)
                      \ge \Pr\{f(\omega^{1/n})=f(\omega)\}.
\]
The last inequality holds because the conditional probability of equality is bounded by the indicator of \(B_A\).
Let \(n\to\infty\) to obtain (7).
For finite coordinate spaces the possible restrictions to finite \(F\) form a countable list, each contributing at most countably many atoms.

Apply this conclusion to each entry of \(q_s\) for finite \(K_i\).
Every essentially countable-valued function here belongs to \(E_K\).
Indeed first truncate to finitely many values outside a set of small measure.
Each level set can be approximated in measure by a finite-coordinate set since these form a generating algebra.
Their indicators belong to \(\mathbb CK\) by finite Fourier inversion, and scalar rank distance is the probability of disagreement.
Thus the maximum over \(M_K\) is attained over \(E_K\) at differentiability points.
Both value functions are Lipschitz, so they agree everywhere by density of those points.
The [dual test of C460, (1)](Yin_C_A0460_v1.md#a-dual-test-using-the-full-subgroup-algebra) now gives equality of the filtrations, since this holds in particular for each input projection over \(R_G\).
Equation (2) follows by [C417, (3)](Yin_C_A0417_v1.md#conclusions).

### An explicit compression

Let \(H\) be generated by involutions \(x_i\), \(i\in\mathbb Z\), and a central involution \(z\), with \(x_i x_j=z x_j x_i\) for \(i\ne j\).
Concretely use \(\mathbb F_2^{(\mathbb Z)}\times\mathbb F_2\) with multiplication
\[
             (v,a)(w,b)=\left(v+w,a+b+\sum_{i>j}v_i w_j\right).
\]
Bilinearity gives associativity, the zero pair is the identity and one obtains the inverse by keeping \(v\) and adding \(\sum_{i>j}v_i v_j\) to \(a\).
Take \(x_i\) from the respective unit vectors with last coordinate zero and \(z=(0,1)\).
The simultaneous shift of indices is an automorphism.

Use a direct sum of copies \(H_j\), \(j\in\mathbb Z\), writing the generators as \(x_{i,j}\) and \(z_j\).
Let \(t\) shift \(j\) forward and \(u\) shift \(i\) forward just at \(j=-1\).
Form the semidirect product by \(\mathbb Z^{(\mathbb Z)}\rtimes\mathbb Z\), the copies of \(\mathbb Z\) at the sites acting by their respective internal shifts and the final factor by \(t\).
Take the direct product with \(L_{\{0\}}\) of [C248, (3)–(4)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) to give \(J\).
This is solvable since the \(H_j\) have central commutators and both the shift group and the additional factor are solvable.
Before taking the additional finitely generated factor, \(t,u,x_{0,-1}\) generate the group since the commutators recover the \(z_j\).

In the copy \(H_{-1}\) write \(x_i=x_{i,-1}\), \(z=z_{-1}\), and put
\[
     e=(1-z)/2,\qquad
     X=\sum_{i\ge0}a_i e x_i,\qquad
     a_{3l}=a_{3l+1}=a_{3l+2}=-2^{-l-1}\quad(l\ge0).
\]
The series is absolutely summable in \(\ell^1\), with the sum of norms from \(l=N\) onward equal to \(3\cdot2^{-N}\).
The \(e x_i\) are selfadjoint and anticommute in the corner with unit \(e\).
Thus \(X^2=e\sum_i a_i^2=e\), since \(3\sum_{l\ge0}4^{-l-1}=1\).
Set
\[
       p=(e+X)/2,\qquad f=(1+x_{0,0})/2,\qquad \pi=pf .
\]
Then \(p\) has trace \(1/4\) by the distinct nonidentity labels of \(X\).
The commuting factor \(f\) has trace \(1/2\) in a different direct summand, giving the stated projection \(\pi\) of trace \(1/8\).
All its coefficients are dyadic.
Compressing \(Xx_i+x_iX=2a_i e\) by \(p\) and using \(Xp=pX=p\) gives
\[
                p x_i p=a_i p,\qquad \pi x_i\pi=a_i\pi
                               \quad(i\ge0).                         \tag{9}
\]

For \(n\ge1\) set \(t_n=t u^{-3n}\) and \(b_j=t_n^j x_{0,0}t_n^{-j}\).
These \(b_j\) are independent commuting involutions, one in each \(H_j\), with \(b_{-1}=x_{3n}\).
The subgroup with \(t_n\) is the binary lamplighter since \(t_n\) has shift height one.
Use \(b_j\) as the lamp labels for the length projection \(p_n\) of (3).
The fixed rational formula is [C499, (6)](Yin_C_A0499_v1.md#a-fixed-expression-for-the-length-test) with the reflection there, so its shift input is \(t_n^{-1}\).
In \(L_{\{0\}}\) write the generators of C248 as \(v,y,z',d\) with \(v\) the shift.
Use \(v^n z'v^{-n}\) as the second commutator letter.
Indeed
\[
         [v^l y v^{-l},v^n z'v^{-n}]=d^{\mathbf1_{\{n\}}(l)}
\]
by conjugating the formula for length \(l-n\) by \(v^n\).
The two factors commute and \(d\) is central of infinite order in this additional factor.
Thus the same interval calculation and affiliated inverses in C499 apply, with the marked letters varying and the formula fixed.
Equivalently \(p_n\) requires site \(-1\) closed and excludes just length \(n\), apart from a null event of an infinite open run.
The excluded event has probability \(2^{-n-2}\), including the condition at \(-1\).
On \(f\) site zero is closed, hence the length is zero, giving \(p_n f=(1+x_{3n})f/2\).
Equation (9) now proves (3).

For \(N\ge1\) take
\[
        X_N=\sum_{0\le i<3N}a_i e x_i-2^{-N}e x_{3N},\qquad
        \pi_N=(e+X_N)f/2 .
\]
The last squared coefficient \(4^{-N}\) equals the omitted sum of squares, so \(X_N^2=e\) and \(\pi_N\) is a projection.
For \(n<N\) the coefficient at index \(3n\) is unchanged, so (9) still gives the stated compression.
The tail estimate and \(\|f\|_{\ell^1}=1\) give
\(\|\pi_N-\pi\|_{\ell^1}\le(3\cdot2^{-N}+2^{-N})/2\).
Yet \((X_N-X)^2\) is a strictly positive multiple of \(e\), since it is the sum of the squared coefficient differences times \(e\).
Thus the support of \((\pi_N-\pi)^2\) is \(ef\), of trace \(1/4\).

### The threshold for a rank approximation

Return to arbitrary \(p,h_n,a_n\) in the statement, retaining a sequence of distinct values.
The equivalence (4) follows from the rank distance formula for projections.
By [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits) one may replace \(Q\) by a sufficiently close projection over \(R_G\), still satisfying (4).
Put \(W=p\wedge Q\) and \(\delta=2\tau(W)-\tau(Q)>0\).
The kernel on \(W\) of \((Q-W)h_n W\) has dimension at least \(\delta\), since its range is in \(Q-W\).
On that kernel \(Q h_n Q\) acts by \(a_n\), since \(Wh_n W=a_n W\).

These are large drops for one fixed complex word pencil.
Use the [finite graph equations of C158, (3)](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) for \(y=Qx\), then for \(w=Qh_n y\), and append \(w-\lambda x=0\).
The only variable group label is \(h_n\), and the coefficients and other labels are fixed.
On affiliated columns the map to \(x\) takes the solution module onto \(\ker(Qh_n Q-\lambda)\).
Its own kernel is independent of \(\lambda\), since there \(x=y=w=0\).
Dimension additivity therefore gives a nullity increase of at least \(\delta\) from the minimum at each corresponding \(\lambda=a_n\), as a nonreal \(\lambda\) gives zero eigenspace by selfadjointness.
The whole calculation takes place over the subgroup of the finite marking by the subgroup inclusion property.
This contradicts the finiteness of the set in [C498, (2)](Yin_C_A0498_v1.md#statement) under continuity for integral word matrices in the unrestricted class.
Consequently an integral word matrix has a marked nullity jump.
By [C461, (1)](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) this gives the stated injective Gram matrix.

### Changing signs of the involutions

Suppose \(H=H_{-1}\le G\) and (5) holds.
Assume there is a subset \(D_0\subseteq D\) on which all \(A_j=\mathbb F_2\), with each such index and factor fixed by \(H\).
Require \(c(z)=0\), all \(c(x_i)\), \(i\ge0\), supported there, and
\[
                      \bigcup_{i\ge0}\operatorname{supp}c(x_i)
                                      \text{ infinite}.              \tag{10}
\]
Then for every projection \(Q\in E_G\),
\[
                             2\tau(p\wedge Q)\le\tau Q .              \tag{11}
\]
This covers \(G=J\).
Indeed the quotient of the direct sum of the \(H_j\) by its central coordinate groups gives a module of binary coordinates indexed by \((i,j)\).
Use the base component modulo those central coordinates as \(c\), the shifts acting by their permutations, with the additional factor acting trivially.
More generally any semidirect product of \(H\) by a countable group acting by permutations of the \(x_i\) up to factors \(z\) and fixing \(z\) has the condition, by projection of \(H\) onto its binary coordinate quotient.
There is no approximation hypothesis on the acting group.

To prove (11), write \(b_i=b_\epsilon(c(x_i))\) for \(0<\epsilon<1\).
These random signs commute with \(H\), and \(\Phi_\epsilon(e)=e\).
The separate coordinate signs are independent with probability \(\epsilon/2\) of being negative.
Almost surely at least one \(b_i\) is negative.
Indeed by (10) select successively indices \(i\) with at least one fresh coordinate.
Given the previously used coordinates, the probability of a positive sign at the next index is at most \(1-\epsilon/2\), by conditioning also on all but one fresh coordinate in that product.
The probability that the first \(m\) selected signs are positive is therefore at most \((1-\epsilon/2)^m\).

By anticommutation,
\[
           (X-\Phi_\epsilon(X))^2
                         =4e\sum_{i\ge0}a_i^2\mathbf1_{\{b_i=-1\}} .
\]
The right side has support \(e\), since the sum has full support and commutes with \(e\).
Thus \(p-\Phi_\epsilon(p)\) has rank \(\tau e=2\tau p\), and \(p\wedge\Phi_\epsilon(p)=0\).
Let \(V=p\wedge Q\).
Then \(V\) and \(\Phi_\epsilon(V)\) have zero meet, so by modularity
\[
          2\tau V=\tau(V\vee\Phi_\epsilon(V))
                 \le\tau(Q\vee\Phi_\epsilon(Q))
                 \le\tau Q+d(Q,\Phi_\epsilon(Q)).
\]
Equation (6) proves (11).
It holds with any subprojection of \(p\) on the left, in particular with \(\pi\) in any such overgroup of \(J\).
The zero projection attains distance \(\tau\pi\).
This proves the exact distance assertion even for complex coefficients and rank limits.

### Extending a cocycle from a subgroup

Here is a sufficient condition for the two applications of (5) in an ambient group which need not be a semidirect product.
Suppose \(K\le L_0\le G\), writing \(K=H\) in the case of (10), and suppose \(c_0:L_0\to A^0\) satisfies the respective hypotheses in \(L_0\).
Choose representatives \(s_x\) of the left cosets \(x\in G/L_0\), taking \(s_{L_0}=1\), and put
\[
                     \alpha(g,x)=s_{gx}^{-1}g s_x .
\]
Assume that for each \(g\in G\) only finitely many \(x\) have \(c_0(\alpha(g,x))\ne0\).
For \(g\in K\) require all these values off the coset \(L_0\) to vanish.

Use one copy of \(A^0\) per coset, taking their direct sum.
Let \(g\) transport the copy at \(x\) to \(gx\) by the action of \(\alpha(g,x)\).
Define \(c(g)\) in the copy at \(gx\) by \(c_0(\alpha(g,x))\).
The identity \(\alpha(gh,x)=\alpha(g,hx)\alpha(h,x)\) gives both the action law and (5).
The first assumption gives finite support, and on \(K\) the second leaves just the original cocycle at the distinguished coset.
The required coordinates there are fixed by \(K\).
Hence the relevant conclusion applies.

For example, for \(G=L_0*D'\) with any countable \(D'\), take the reduced words not ending in a nontrivial syllable of \(L_0\) as representatives, including the empty word.
Left multiplication by a syllable has trivial \(\alpha\) except possibly at the empty word, since cancellation of the first syllable leaves another representative.
The product law gives finite support for each word, and the condition on \(K\) follows as well.
The finite-support assumption for this coinduction is substantive.
For \(G=L_0\times\mathbb Z\) with the representatives in the second factor, each \(g\in L_0\) with \(c_0(g)\ne0\) contributes that same nonzero value at every coset.
Neither the exclusion above nor the general threshold implication decides whether (4) can be realized in some other overgroup.

## Current assessment

[Selected decision](#decision-reviewed-sparse-resampling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:28 |
| status | open |
| reason | The compression, rank threshold, resampling, conditional atom and subgroup descent arguments await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse resampling, conditional atoms, finite abelian lamps, compression, determinant implication and exact distance under the indicated cocycle conditions. |
| argument | [Argument](#argument) | Construction of the automorphism, comparison of maxima, conditional atoms, Clifford relations, finite systems, change of signs and extension of the cocycle. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of relative inverses, approximation of projections, complete-lattice maximization and conclusions under equality of filtrations. |
| dependency | [C460](Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | The dual test (1) with all subgroup projections and input projections over the regular closure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Fourier representation of the discrete abelian groups on their compact duals. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Trace-preserving inclusions and dimensions of affiliated kernel and image modules. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The fixed group for the singleton at zero and the shifted commutator test. |
| dependency | [C499](Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Length projection and fixed rational realization with the reflected shift. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite homogeneous equations for multiplication by a fixed element of the regular closure. |
| dependency | [C498](Yin_C_A0498_v1.md#decision-reviewed-uniform-complex-radii) | Finiteness of parameters of large drops for fixed complex pencils under integral rank continuity. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Divergence for an injective integral Gram matrix from an unrestricted marked jump. |

### Decision reviewed-sparse-resampling

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:42 |
| status | proved |
| reason | The automorphisms from the cocycle give rank continuity of the maximizing projection. The conditional atom argument and the sign changes give the two different consequences for the finite lamps and the infinite Clifford sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse resampling, conditional atoms, finite abelian lamps, compression, determinant implication and exact distance under the indicated cocycle conditions. |
| argument | [Argument](#argument) | Construction of the automorphism, comparison of maxima, conditional atoms, Clifford relations, finite systems, change of signs and extension of the cocycle. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of relative inverses, approximation of projections, complete-lattice maximization and conclusions under equality of filtrations. |
| dependency | [C460](Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | The dual test (1) with all subgroup projections and input projections over the regular closure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Fourier representation of the discrete abelian groups on their compact duals. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Trace-preserving inclusions and dimensions of affiliated kernel and image modules. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The fixed group for the singleton at zero and the shifted commutator test. |
| dependency | [C499](Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Length projection and fixed rational realization with the reflected shift. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite homogeneous equations for multiplication by a fixed element of the regular closure. |
| dependency | [C498](Yin_C_A0498_v1.md#decision-reviewed-uniform-complex-radii) | Finiteness of parameters of large drops for fixed complex pencils under integral rank continuity. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Divergence for an injective integral Gram matrix from an unrestricted marked jump. |
| review | [Independent finding R447](../audits/reviews/Yin_R_A0447_v1.md#finding) | All statements including the conditional atom lemma, the general cocycle hypotheses, the shift marking, finite dyadic approximations and the strict rank threshold. |
