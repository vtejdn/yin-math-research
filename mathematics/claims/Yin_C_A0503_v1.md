---
author: Yin
---

# Simultaneous recovery in free products with control of the word problem

The main agent for Yin developed this application of the [integral list of C502](Yin_C_A0502_v1.md#statement) on 13 December 2026 UTC for [S13](../strategies/Yin_S_A0013.md#route).
The starting points are [one supplementary factor without a word problem bound](Yin_C_A0124_v2.md#statement) and [one matrix at a time with the bound](Yin_C_A0446_v1.md#statement).
Keeping a single factor for all matrices at the original degree of computability turns out to be equivalent, throughout the torsion-free class, to a statement about individual integral nullities.

## Statement

Take discrete torsion-free groups with their canonical traces and unnormalized matrix traces.
Write \(U(G)=L^0(\mathcal N(G))\).
For a conjugation-stable subfield \(K\subseteq\mathbb C\), let \(D_K(G)\) and \(R_K(G)\) be the division closure and the \(*\)-regular closure of \(KG\) in \(U(G)\).
Every inclusion below uses the actual subgroup embedding.
For a marking use \(B_G\) for the set of words equal to the identity.
An oracle computes a real if an algorithm using that oracle gives rational approximations within \(2^{-n}\) at every requested \(n\).

Let \(X\) be an oracle and \((G_i)_{i\ge1}\) a sequence of finitely generated marked groups of computably specified marking lengths with word problems uniformly decidable in \(X\).
A single group is allowed by repetition.
Consider a nontrivial two-generator torsion-free group \(H\) with the following simultaneous properties for every \(i\) and every \(K\).
\[
  R_K(G_i)\subseteq D_K(G_i*H),\qquad
  D_{\mathbb C}(G_i*H)\cap U(G_i)=R_{\mathbb C}(G_i).             \tag{1}
\]

1. One can always achieve (1) with \(B_H\le_T X'\), where \(X'\) is the halting problem relative to \(X\).
   If all \(G_i\) are sofic one can take \(B_H\le_T X\).
   No algorithm for finding their sofic approximations is needed.
2. The following three universal assertions are equivalent.

   * \(\mathsf C\) of [C461](Yin_C_A0461_v1.md#from-individual-computability-to-uniform-spectral-bounds) holds in the torsion-free class.
     Each positive integral Gram matrix on each finitely generated marked group has nullity computable in its own word problem, with the algorithm allowed to depend on the matrix and group.
   * For each single finitely generated \(G\) there is such an \(H\) with \(B_H\le_T B_G\) giving just the complex equality in (1).
   * For every \(X\) and sequence as above one can achieve all of (1) with \(B_H\le_T X\).
     Moreover there is a countable torsion-free \(H_\infty\) with an enumerated generating list and word problem decidable in \(X\) on this list, satisfying (1) in place of \(H\) and
     \[
       D_K(H_\infty)=R_K(H_\infty),\qquad
       D_K(G_i*H_\infty)=R_K(G_i*H_\infty)                     \tag{2}
     \]
     for all \(i,K\).
     One may take \(H\) to be a free factor of \(H_\infty\).
3. [Individual determinant class on all torsion-free groups](../tasks/Yin_T_A0006_v2.md#contract) implies these equivalent assertions.
   Hence failure of even the simultaneous assertion would give all three of the following conclusions.
   * There is a torsion-free group with an injective positive integral Gram matrix of Fuglede–Kadison determinant zero.
   * [Complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) fails.
   * [Complete deletion of the local test](../tasks/Yin_T_A0003_v3.md#contract) fails.

Under \(\mathsf C\), for each single \(G\) choose \(H\) as in part 2.
Then \(B_{G*H}\equiv_T B_G\).
For every \(u\in U(G)\) the unrestricted equation (1) of A0003 is equivalent to \(u\in D_{\mathbb C}(G*H)\).
Complete deletion on \(G\) is equivalent to
\[
           D_{\mathbb C}(G*H)\cap U(G)=D_{\mathbb C}(G).          \tag{3}
\]
It is also equivalent to this equality for every two-generator torsion-free \(H\) with \(B_H\le_T B_G\).
This does not prove (3) on the original group.
The equivalences concern existence of the factors and of their word algorithms.
We do not ask for recognition of expressions in a closure or for a program taking arbitrary complex numbers as input.

## Argument

### Making one supplementary factor from a list of real numbers

For this step call the starting family \(S_i\), indexed from zero.
Suppose \((\rho_e)\) is a uniformly \(Z\)-computable sequence containing every nullity of a finite complex group-ring matrix on any of the \(S_i\).
Here \(Z\) is an oracle uniformly deciding their word problems.
Extra real numbers on the list are permitted.

Use a separate position for every tuple
\[
               \tau=(i,e,b,k,m,s),\qquad
               b,s\ge0,\quad k,m\ge1 .
\]
At this position set \(t=\rho_e-b\), \(\delta=t^k\).
Test the following strict inequalities by rational approximations for at most \(s\) computation steps, including the oracle calls.
\[
               0<t<1,\qquad 0<\delta<1/4,\qquad
               4m\delta<1-t<5m\delta.                           \tag{4}
\]
Use any fixed semidecision by shrinking enclosures.
When the test has succeeded, choose a subset \(I_\tau\) of the nonnegative integers as in [C429, (10)](Yin_C_A0429_v1.md#the-criterion-for-an-individual-matrix), so that
\[
              4\delta+\delta^2\sum_{\ell\in I_\tau}(1-\delta)^\ell
                                  =(1-t)/m .                      \tag{5}
\]
In fact start with \(z_0=((1-t)/m-4\delta)/\delta\in(0,1)\).
Approximate \(z_\ell\) within \(1/8\), take digit \(\epsilon_\ell=1\) if the approximation is at least \(1/2\) and zero otherwise, and use
\(z_{\ell+1}=(z_\ell-\epsilon_\ell\delta)/(1-\delta)\).
Digit one forces \(z_\ell\ge3/8\), and digit zero forces \(z_\ell\le5/8\).
This keeps the remainders in \([0,1]\) and the geometric expansion proves (5) for the positions with digit one.
All tests and digits use fixed procedures.
Put \(\Lambda_\tau=\mathbb N_0\setminus I_\tau\) in this case and put \(\Lambda_\tau=\varnothing\) if the bounded test has not succeeded.
This makes the sets uniformly decidable in \(Z\).
For every \(0<t<1\) coming from the list some choice of \(k,m,s\) succeeds, since the permissible interval for \(m\) has length \((1-t)/(20t^k)\) tending to infinity.

For every position use the group
\[
        P_\tau=\big((S_i*F_{b+1})^k\wr\mathbb Z\big)
                               \times L_{\Lambda_\tau},          \tag{6}
\]
where \(F_l\) is free of rank \(l\), the wreath product is restricted and \(L_\Lambda\) is the [group of length tests in C248](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths).
Changing the sets changes no marking lengths.
For arbitrary choices of the sets, these groups are torsion-free and their word problems can be decided uniformly from the word problems of the \(S_i\) and the sets.
Indeed free products use reduced forms, products use coordinate tests, wreath products use the shift and finitely many lamps, and the integer array law of \(L_\Lambda\) reads only finitely many bits.
Projection to the shift and then the base shows torsion-freeness of the wreath product.

Embed
\[
                 \left(\bigoplus_\tau P_\tau\right)*F_\infty
\]
in a nontrivial two-generator torsion-free group \(H\) by [C414](Yin_C_A0414_v1.md#the-common-ambient-group) with trivial central subgroup.
Here and below the direct sum uses finite support.
The input to that construction is a computable list of generators and a word algorithm, which can use any oracle.
The two free subgroup membership tests there read the free projection, reconstruct a proposed lift and check the discrepancy in the base.
Britton reductions thus give a word algorithm in the same oracle, and the images of the listed generators are given by computable words.
In particular \(B_H\le_T Z\).

### Recovering all graphs

Fix a finite matrix \(A\) over \(KS_i\) with nullity \(r\).
If \(r=b+t\) with \(0<t<1\) and \(b\) a nonnegative integer, take a position with \(\rho_e=r\) satisfying (4) and certified within the allotted time.
In the copy of \(S_i*F_{b+1}\) used in (6), append \(b\) free rows to the copy of \(A\), obtaining \(A_0\) of nullity \(t\).
With the last free row \(V\) form
\[
                  y=1-V(A_0^*A_0+V^*V)^{-1}V^* .
\]
By [C248, (8)–(9)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) this is a positive contraction of nullity \(t\) in the division closure over \(K\).
The row and positivity arguments use only a bounded input, and all adjoints and [Gram inversions](Yin_C_A0132_v1.md#argument) stay over the conjugation-stable field.
The sum of its \(k\) independent copies in the direct power is positive with kernel trace \(\delta\), by intersection of the kernels and the product trace.
Use this sum for the lamp weight and \(a_0=0,b_0=1\) in [C248, (5)–(6)](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions).
Its bounded matrix over \(D_K(P_\tau)\) has nullity (5), since the open edges have probability \(1-\delta\) and the four free coordinates per interval contribute \(4\delta\).
The direct sum \(Y\) of \(m\) copies therefore has nullity \(1-t\).
For integral \(r\) omit \(Y\) altogether.

Now work on \(S_i*H\) with \(T=\operatorname{diag}(A,Y)\), using the original \(S_i\) for \(A\).
Append \(c=\lceil r\rceil\) free rows \(W\) from \(F_\infty\) in the embedded free product, one new letter per row.
The rows consist of successive powers starting with exponent zero.
They reduce the kernel dimension from \(c\) to zero by the same row formula.
Thus \(B=T^*T+W^*W\) is an affiliated unit, and \(W\) maps the affiliated kernel of \(T\) onto the entire free module of dimension \(c\), by injectivity and equality of dimensions of these projection modules.
The [Gram identity of C124](Yin_C_A0124_v2.md#a-single-gram-inverse) gives
\[
                        TB^{-1}T^*=\operatorname{lp}(T).
\]
Its proof requires only boundedness for the extra block and membership in the division closure for the inverse calculation.

For \(u\in R_K(S_i)\), use \(A z=d x\) for a [graph system](Yin_C_A0502_v1.md#graphs-over-the-coefficient-field) with input \(x\) and a designated coordinate of \(z\) equal to \(ux\).
Every input has a lift, and all lifts agree on that coordinate.
The graph identities and actual projections persist in the larger affiliated algebra by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The original coordinates of \(B^{-1}T^*(d,0)^{\mathsf T}\), with the zero block omitted when appropriate, give a lift at input \(1\) by the displayed identity.
Extracting the designated coordinate proves the inclusion in (1).
For \(K=\mathbb C\) the opposite inclusion follows from [free-factor descent](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) of the regular closure for every countable supplementary group, since \(D_{\mathbb C}\subseteq R_{\mathbb C}\).
The construction uses no identification of \(e\) from \(A\) in forming the group.

### Lists with a jump and lists for sofic groups

Use \(S_i=G_{i+1}\) and take the class \(\mathcal J\) formed by finite direct products and free cyclic extensions from this sequence and \(\mathbb Z\), as in [C502](Yin_C_A0502_v1.md#statement).
On this class integral nullities are uniformly upper semicomputable in \(X\).
Indeed if \(D\) is one plus the square of the formal sum of absolute coefficients of an integral matrix \(A\), the rational traces
\[
                 h_l=\operatorname{tr}\big((I-A^*A/D)^l\big)
                                                \downarrow \nu(A)
\]
are computable by finite word tests and converge by bounded spectral calculus.
The oracle \(X'\) decides whether any \(h_l\) is strictly below a given rational, so bisection gives uniform \(X'\)-computability.
Part 2 of C502 supplies the required list with \(Z=X'\).

For sofic inputs all of \(\mathcal J\) is sofic.
For the direct product take product permutations, for which the error is bounded by the sum of the two errors and each nonidentity has a nonidentity component.
The infinite cyclic group uses finite cycles.
Free product with \(\mathbb Z\) is an HNN extension over the trivial subgroup, so [Collins and Dykema, Corollary 3.6](../audits/literature/CD11/Yin_U001.md#hnn-soficity) applies.
The [integral determinant estimate of C429](Yin_C_A0429_v1.md#a-bound-for-the-one-atom-model) gives a uniform rate for these moments.
For \(n\) inputs and \(D>1\), the trace of the spectral interval \((0,D^{-j}]\) of \(A^*A\) is at most \(n/j\) by nonnegativity of its logarithm integrated away from zero.
The rest of the error is bounded by \(n(1-D^{-j-1})^l\).
Choose \(j\) and then \(l\) by these bounds, treating the formal zero matrix separately.
Thus we can take \(Z=X\), proving part 1.

### One rate for all levels of the construction

Assume \(\mathsf C\).
If all complex ranks on torsion-free groups are integral, [the division ring criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) gives \(D_{\mathbb C}=R_{\mathbb C}\) on each group.
The same is true over every \(K\), since a nonzero element of \(D_K\) is a unit in the larger division ring and its actual inverse then belongs to \(D_K\).
Take \(H=H_\infty=F_2\), using free-factor descent.
Hence suppose complex strong Atiyah fails.
We will use the rate in [C461, (3)](Yin_C_A0461_v1.md#from-individual-computability-to-uniform-spectral-bounds) in exactly this case.

Start with \(H_0=1\).
At level \(j\) use the sequence
\[
                     S_{j,0}=H_j,\qquad
                     S_{j,i}=G_i*H_j\quad(i\ge1).
\]
Make the group (6) at every position \(\tau\) at this level, using \(S_{j,i}\) in place of \(S_i\).
Call the resulting two-generator supplementary group \(K_j\), and put \(H_{j+1}=H_j*K_j\).
For now use arbitrary sets \(\Lambda_{j,\tau}\subseteq\mathbb N_0\) in (6), without testing (4).
Code all their membership bits in one binary sequence \(w\).
Everything is defined for all \(w\).
The markings of \(S_{j,i}\) depend only on earlier levels, and their word problems have a single algorithm in \(X\oplus w\).
On input a word and level it recurses through strictly smaller levels, using the finite word reductions above.

At every level form \(\mathcal J_j\) from its sequence by the operations of C502.
Use the embedding of C414 once more on the restricted direct sum of all the resulting groups at all levels, with a separate summand for each finite construction.
Write \(\Gamma(w)\) for this two-generator torsion-free marked group.
There is one word algorithm in \(X\oplus w\), and the substitutions of words from every indicated group are computable independently of \(w\).
In particular the map to markings is continuous in \(w\), since each halting word test reads finitely many bits.
The sequence of all finite-support \(w\) gives a sequence of two-generator groups with uniformly \(X\)-decidable word problems whose marked closure contains every \(\Gamma(w)\).

Now C461 gives one \(X\)-computable moment rate for all integral matrices on this closure.
It may depend on the original sequence and the fixed construction.
In computing a nullity on a summand of level \(j\), substitute its matrix into the two-generator words to obtain the moment index from the rate.
Use the formal norm bound of the substituted matrix, then evaluate the moment in the summand itself.
All its traces agree with those in \(\Gamma(w)\) by subgroup inclusion.
Thus this calculation reads no bits of level \(j\) or later.
In particular the enumeration of [C502](Yin_C_A0502_v1.md#listing-the-values), performed separately for \(\mathcal J_j\), produces real numbers \(\rho_{j,e}\) uniformly computable from \(X\) and earlier levels only.

Use these real numbers for (4) and (5) at level \(j\).
For definiteness the time cutoff in (4) counts queries to earlier membership bits as single oracle steps.
Each bit in the resulting \(w\) is now computable in \(X\) by finite recursion on the level.
The rate was obtained on a family defined before choosing any of these bits, so there is no assumption of uniformity in a sequence chosen using its own algorithm.
The [graph calculation](#recovering-all-graphs) gives
\[
        R_K(H_j)\subseteq D_K(H_{j+1}),\qquad
        R_K(G_i*H_j)\subseteq D_K(G_i*H_{j+1}).
\]
Take \(H=K_0\) and \(H_\infty=\bigcup_j H_j\).
A word on the union has a computable containing stage, so the word problem on the generating list is decidable in \(X\).
Every regular expression uses finitely many letters and actual relative inverses and hence comes from a finite stage.
This proves (2), and free-factor descent gives the complex equality in (1) for the union as well.
It proves the strongest assertion in part 2 from the first.

### Converse and determinant consequences

Taking a constant sequence gives the single-group assertion.
Conversely assume just that assertion.
Reduced forms give \(B_{G*H}\equiv_T B_G\).
The kernel projection of any positive integral Gram matrix on \(G\) lies over \(R_{\mathbb C}(G)\), hence over \(D_{\mathbb C}(G*H)\).
By [C446, part 2](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) its trace is individually computable in the word problem of \(G*H\), even though complex constants are allowed in the expressions.
This proves \(\mathsf C\).

If complex strong Atiyah holds then \(\mathsf C\) holds because every individual nullity is an integer.
Otherwise [C491, part 2](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) applies.
Under individual determinant class it bounds the integral of the negative logarithm of positive singular values by a finite constant times its specified computable function of circuit size.
One integer larger than that constant can be fixed without knowing how to find it.
Every integral matrix has a circuit obtained by summing signed translates.
For an individual square matrix with bound \(M\), the trace of \(0<|A|\le2^{-j}\) is at most \(M/(j\log 2)\).
The remaining moment error above is at most \(n(1-2^{-2j}/D)^l\).
This gives \(\mathsf C\) by evaluation in the word problem.
Failure of \(\mathsf C\) therefore contradicts determinant class, and [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) then gives the injective Gram example.
It also exhibits a noninteger nullity whose kernel projection cannot be in the original complex division closure by C446.
By [the unrestricted finite-rank criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) this excludes complete deletion.
Finally that criterion identifies the unrestricted test with membership in \(R_{\mathbb C}(G)\).
Formula (1) yields (3) as the exact remaining condition.
If complete deletion holds then (3) holds for every countable supplementary group by free-factor descent and subgroup inclusion.
Conversely testing the indicated two-generator groups includes the one just constructed.

## Current assessment

[Selected decision](#decision-reviewed-word-problem-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:10 |
| status | open |
| reason | The degree of the supplementary factor, the construction through all levels and the converse require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One jump, the sofic case, all three universal properties, determinant and rank consequences and the remaining descent test. |
| argument | [Argument](#argument) | Whole proof including (4)–(6), the two countable embeddings, uniform rates before the choice of sets and the passage to the union. |
| dependency | [C502](Yin_C_A0502_v1.md#statement) | Uniform supply of real numbers containing all complex nullities at each level, and the graph description over each field. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Digit selection and interval supplement for one matrix, and the moment estimate using soficity. |
| dependency | [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The integer array groups, positive lamp calculation with both endpoint conditions, free rows and positive scalar compression. |
| dependency | [C414](Yin_C_A0414_v1.md#the-common-ambient-group) | Countable embedding into a two-generator group with a word algorithm, used with trivial central subgroup. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Inversion of invertible affiliated matrices by scalar Gram elimination in a division closure. |
| dependency | [C124](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | The Gram identity and the graph evaluation with a supplementary block, extended to bounded division closure inputs in that block. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of relative inverses, true inverses, traces and kernels on actual subgroups. |
| dependency | [C158](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Free-factor descent of the complex regular closure and graph systems. |
| dependency | [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the trivial subgroup for adjoining a free cyclic factor in part 1. |
| dependency | [C131](Yin_C_A0131_v1.md#which-rationality-is-detected) | Division ring criterion, identification of the unrestricted witnesses and the equivalence for complete deletion. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Uniform rate (3) on the marked closure of the finite-support parameters under failure of complex integrality, and the injective Gram reduction. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Trace computations for projections with arbitrary complex constants in a division closure. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Uniform spectral bound under determinant class in the nonintegral case. |

### Decision reviewed-word-problem-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:16 |
| status | proved |
| reason | The list of possible values suffices to build the groups before the input expressions are known. Applying a single rate on the closure of the finite-support parameters gives the required recursion through the levels. The converse uses only trace computability on the free product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One jump, the sofic case, all three universal properties, determinant and rank consequences and the remaining descent test. |
| argument | [Argument](#argument) | Whole proof including (4)–(6), the two countable embeddings, uniform rates before the choice of sets and the passage to the union. |
| dependency | [C502](Yin_C_A0502_v1.md#statement) | Uniform supply of real numbers containing all complex nullities at each level, and the graph description over each field. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Digit selection and interval supplement for one matrix, and the moment estimate using soficity. |
| dependency | [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The integer array groups, positive lamp calculation with both endpoint conditions, free rows and positive scalar compression. |
| dependency | [C414](Yin_C_A0414_v1.md#the-common-ambient-group) | Countable embedding into a two-generator group with a word algorithm, used with trivial central subgroup. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Inversion of invertible affiliated matrices by scalar Gram elimination in a division closure. |
| dependency | [C124](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | The Gram identity and the graph evaluation with a supplementary block, extended to bounded division closure inputs in that block. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of relative inverses, true inverses, traces and kernels on actual subgroups. |
| dependency | [C158](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Free-factor descent of the complex regular closure and graph systems. |
| dependency | [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the trivial subgroup for adjoining a free cyclic factor in part 1. |
| dependency | [C131](Yin_C_A0131_v1.md#which-rationality-is-detected) | Division ring criterion, identification of the unrestricted witnesses and the equivalence for complete deletion. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Uniform rate (3) on the marked closure of the finite-support parameters under failure of complex integrality, and the injective Gram reduction. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Trace computations for projections with arbitrary complex constants in a division closure. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Uniform spectral bound under determinant class in the nonintegral case. |
| review | [Independent finding R446](../audits/reviews/Yin_R_A0446_v1.md#finding) | All three parts, the uniformity of the auxiliary groups, the tower, and the distinction between recovery and descent. |
