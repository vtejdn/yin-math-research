---
author: Yin
---

# Independent review of the common channel maps for transposed types

## Finding

On 2026-12-26T19:36 UTC an isolated agent outside proof development reviewed the [candidate of 2026-12-26T19:28](../../claims/Yin_C_F0653_v1.md#decision-linked-candidate) for Yin.
I read the fixed statement and full argument, checked the indicated Axis B scope and the listed fixed inputs, and formed the finding without development discussion or other review findings.

**Verdict.** The argument establishes (S1)–(S18), both singular index estimates in the new coordinates, and the separation of determinant tests at the stated scope.
I found no mathematical gap requiring repair.
I used the existing results at the interfaces below and checked the changes in their arguments needed here.
For source coverage, the new steps use those identified inputs and direct linear algebra.
I found no missing reference for these steps.
This review does not certify the proofs and bibliographies of all earlier results anew or decide convergence on Axis B.

### The two orientations

On a self-paired simple tuple \(M\), the equations \(M_jT=\sigma_j H_1 M_j^{\mathsf T}\) have an invertible solution.
Strict expansion gives scalar endomorphisms, so the second solution \((H_1^{\mathsf T},T^{\mathsf T})\) is \(\tau(T,H_1)\) with \(\tau^2=1\).
Consequently \((H_1^{-1}M_j)^{\mathsf T}=\tau\sigma_j H_1^{-1}M_j\), including the drift.
The linear equations and the nonvanishing determinant test work over the level field after finite extension.
For distinct types we can choose the signed transpose itself for the partner, even with no copies of that partner on the plus side.

The common auxiliary order works by direct repetitions and intersection of the finitely many determinant open sets.
Hermitian tuples are Zariski dense here by the complex basis argument in the proof.
Both normalized algebras contain every auxiliary matrix unit, so products on both sides isolate and relocate single auxiliary blocks of the space in (S5).
Conjugation by \(U\) interchanges the normalized generators and the respective noise ideals.
For another substitution of this order, \(U^{-1}U'\) and its inverse are in the input algebra.
Changing input generators therefore preserves the algebra and ideal by double inclusion, and the output calculation uses \(U'U^{-1}\).
This justifies applying the flip even when \(U\) itself is not fixed by it.
In particular the flip takes the stable input ideal onto the stable output ideal and preserves the space of maps from output to input.

On the combined class \(a\), the scalar \(\tau_a\) cancels in the normalized input generators.
The simple action classification and simultaneous density thus permit precisely the same diagonal prescription on these copies.
A strict tuple with no noise has order one and is equivalent to constant drift.
Thus every selected type has a nonzero noise, which suffices to realize those prescriptions in the ideal by multiplying on both sides.
Spectral idempotents and the corrected inter-coordinate units preserve each direct summand, since all generators do.
Their basis construction has identity diagonal blocks even if the copies are separated in the flag.
The idempotents can be inserted repeatedly in products giving the units.
The input change \(V\) and output change \(J V^{\mathsf T}J\) preserve (S1), and the reversed order on the minus side makes both upper triangular.
The flip of a pure input unit is the output unit on the partner with exchanged indices.

Sandwiching \(U^{-1}\) as in (S8) uses a stable input unit on the left and an output unit on the right.
Its chosen entry has the required diagonal ratio since \(\tau_a^{-1}=\tau_a\).
For a fixed point, averaging with \(\tau_a\Phi\) retains the diagonals \(I,\tau_a I\) and makes the minus matrix \(\tau_a T_a^{\mathsf T}\).
For distinct partners the flip yields the minus matrix \(T_{\bar a}^{\mathsf T}\).
The second change therefore gives exactly
\[
  \operatorname{diag}(T_a^{-1},I)
  \operatorname{diag}(T_a,\tau_a T_{\bar a}^{\mathsf T})
  \operatorname{diag}(I,T_{\bar a}^{-\mathsf T})=S_a .
\]
Each factor acts within its own group of copies.
No identification of two multiplicity spaces or splitting of extensions is needed.
Repeating the change on every coordinate leaves the ordinary units intact.
The induced middle changes are legitimate since the three groups stay upper triangular.
Real common compression then gives the stated signed transpose relation on the diagonal squares by (S2), with the even-order condition retained for alternating squares.

### Inverse corners and the scalar observation

The two parts of \(B_a\) are triangular in their respective orders with diagonal \(cS_a\).
The input and output corners obtained from the second line of (S4) and \(N_*\) are \(S_aB_a\) and \(B_aS_a\).
Each is \(cI\) plus a nilpotent matrix in its corner.
The common selector is the corner identity and lies in the stable ideal, so inversion there gives \(B_a^{-1}S_a\) and \(S_a B_a^{-1}\) in the respective ideals.
Multiplying (S9) by the marked observation cancels \(B_a\).
Multiplying (S10) on the left by \(\mathbf D_{a,i}N_*\) returns \(\mathbf D_{a,i}N_*\) by the same cancellation, and the output identity follows in reverse order.
Conjugating the output action by \(S\) gives \(B_a^{-1}S_a=(S_a B_a)^{-1}\) there too.

On trace copies, the fixed trace after one common action \(T\) evaluates to \(\sum_l\rho_l D T x_l\).
The equal row pair makes its input row space invariant under all normalized generators.
Each removal of a common noise kernel takes the span of products of the previous rows with noise generators, still invariant under all generators.
Hence the trace multiplied by any stable action survives every removal.
This gives bounded readout maps on regular compacts for the finite list in (S9)–(S10), independently of the rows \(\rho_l\).
The same reasoning applies to the fixed summed observation on the shorter list of copies and to transposed output actions.
It recovers the corresponding linear combinations and requires no separate access to the two terms of a scalar sum.

### Transfer of the two singular index estimates

The probabilistic arguments use the plus pencil on the original sample.
Restriction to it is a homomorphism on normalized words preserving the noise count.
For the ordinary projection summands, a high power of a lift with zero diagonal on constant simples vanishes on the whole extra flag.
Sandwiching by lifts of the pure selector on \(H\) leaves a unipotent matrix in the desired corner and zero elsewhere.
For sufficiently large \(r\), the polynomial \(1-(1-x)^r\) on this matrix gives the extended selector in the ideal.
This idempotent and sandwiching now give the ordinary units and (S11) extended by zero in every noise power.
On undoing the triangular changes in the source equations, the last right side remains zero and the first lies in \((\ker Q)^\perp\).
The terms from the last component and from the kernel filling disappear on the indicated physical complements.
The adjoint exchanges the two kernels.
Thus the source identities concern the specified compression of the completed inverse.

For the logarithmic cutoff abbreviate \(B=B_a^+\).
The pairing in (S12) is \(w_0^*P_a B B^{-1}P_a^{-1}v_0=w_0^*v_0\).
Right multiplication by the first map in (S11) reads \(\rho_{\cdot l_a}B^{-1}\) on coordinate \(k\).
The Gaussian map is repeated on the copies, so the balanced frame bound applies to the row \(\rho_{\cdot l_a}B^{-1}P_a^{-1}\) in that order.
The transpose calculation still reads \(\rho_{\cdot i_a}\) and tests against \(\overline{w_*}\).
The restriction on the largest quotient sites costs at most \(p_a\) columns per site as before.
Thus the sum of squared site norms outside the discarded sites has the same lower bound, which together with the unchanged upper vector test gives visibility.
Deletion uses the lower bound \(1/2\) with the same \(v\) in the linear functional on the revealed domain.
The uniform test already counts \(v\) as an unrestricted vector, so it needs no estimate of a conjugate of \(B^{-1}\) by \(P_a\).
The Gaussian transfer, widths and two ranges are unchanged, giving the asserted rate through \(d=n\).

For the fixed index let \(L=L_{a,e_l}\).
The prescribed probe rows satisfy \((LB^{-1})B=L\), and their stacked columns lie in the range of the same selector as before.
The drift identity acts on the entire selector.
For the visibility estimate, transpose of the second map in (S11) gives \(C_{a,i_a}B^{-\mathsf T}D_{a,k}\).
Precomposing the trace row with \(C\) and then this map still uses a stable action.
Contracting the physical entries with the indicated column of \(P_Y\) yields precisely the column of stacked entries of \(LB^{-1}\) tested by \(\ell C\), since transposition of \(B^{-\mathsf T}y\) gives \(y^{\mathsf T}B^{-1}\).
The transposed kernel correction vanishes in this contraction.
The bound costs only the fixed channel constants and the polynomial norm of \(P_Y\).

At a failed site the selected \(d_1+2\) pivots all use the same \(a,k\).
They retain the identity coefficient matrix, regardless of possible effects on other types.
There are still only \(d_1+1\) new complex parameters there, since \(B^{-1}\) is fixed over the field and the selected \(L\)'s are common parameters.
Their use has bounded degree per occurrence, preserving the common determinant degree bound \(O(n)\).
In particular the marked test still uses the original \(F_{i,a}\).
Its normalization reads the unmodified multiplicity coordinate \(l_a\) of the row after multiplication by \(\mathcal H_{j_a}\), so ordinary pure units suffice for the subsequent forcing and recovery.
The coefficient vector \(\theta\) of the observation still belongs to \(S(U)\) of the fixed-index proof even for singular source weights \(U_a\).
The later Gaussian tests use the same family \(Y_{\theta,a}\) with the changed inverse, without new parameters or conditioning on the final projection.
The independent oblique projections in this proof remain available.
The final orthogonal compression intertwines every multiplicity similarity, giving the same \(d_0\) and \(151n/(\log n)^6\) bound under further common compressions.
All new field entries require only finitely many level exclusions.
The two arguments keep the original array assumptions, arbitrary coupling, almost sure area and sheet conventions and level-independent physical exclusions.

### The mixed term and its limit of applicability

Write \(b=\bar a\), \(\tau=\tau_a\) and \(\sigma=\sigma_*\).
For the nonzero entry in position \(ji\) the partner has a nonzero entry in position \(ij\).
The pair prescribed on class \(b\) has \(K_-^{\mathsf T}=\tau C_{a,i}D_{a,j}\) in original order.
The transpose drive contributes \(\sigma\) in the first block and the reverse leaf edge contributes \(\sigma\) in the second term.
Thus the two products in the ordered expression of the mixed estimate are
\[
  \tau\sigma\,Y_g(h)^{\mathsf T}A C_{a,i}D_{a,j}A X_f(e),
  \qquad
  \sigma\,Y_g(e)^{\mathsf T}A C_{b,j}D_{b,i}A X_f(h).
\]
These are exactly the two terms in (S16).
At the initial member \(P_X^*=\mathcal R^{\mathsf T}\) and \(P_Y=\mathcal R\) give the projected inverse and its ordinary transpose on the two solutions by the square equations.
Applying (S9) on classes \(b,a\) contributes one \(\tau\) to each recovered minus component.
After the common physical contractions the first product therefore has sign \(\tau^2=1\) on \(m_a\) copies of \(uw^{\mathsf T}\), and the second has sign \(\tau\) on \(m_b\) copies of \(wu^{\mathsf T}\).
This gives (S18) and the polynomial differential by linearity and the chain rule.
Interchanging the endpoints multiplies the insertion by \(\tau\).
A missing group gives an empty summand, and a fixed point gives both terms on one block, including zero for an alternating pair with \(u=w\).

This calculation concerns recovered functionals.
It does not replace the raw site columns pointwise, solve first-direction matching or give a mixed probability estimate.
In the last example the contraction is \(F_{21}-F_{12}\).
It vanishes for symmetric \(F\) and equals one for \(e_2 e_1^{\mathsf T}\).
For \(I+txy^{\mathsf T}\) the rank-one determinant formula gives \(\det(I+F)^2\) for symmetric \(F\), uniformly bounded in \(t\) for contractions, and \(1+t\) for that unrestricted test.
Indeed \(y^{\mathsf T}x=0\) gives invertibility, and the formula extends to singular \(I+F\) by polynomial identity.
The example separates the determinant tests without asserting realization by the arrays.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0653_v1.md#statement) | Full hypotheses and simultaneous pure maps (S1)–(S4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0653_v1.md#argument) | Whole argument from the normalized algebras through (S18) and the concluding example. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0653_v1.md#normalization) | Triangular changes, both directions, repeated copies and real compression. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0653_v1.md#recovery) | Inverse corners, preservation and readout on the last quotient. |
| [Finding](#finding) | [Singular indices](../../claims/Yin_C_F0653_v1.md#cutoffs) | Both estimates and extension to the ordinary projection summands. |
| [Finding](#finding) | [Balanced observation](../../claims/Yin_C_F0653_v1.md#logindex) | Order of the inverse and the similarity in (S12) and in both frame tests. |
| [Finding](#finding) | [Probe directions](../../claims/Yin_C_F0653_v1.md#fixedindex) | Placement of (S13), transpose recovery and the unchanged marked test. |
| [Finding](#finding) | [Mixed coefficient](../../claims/Yin_C_F0653_v1.md#mixed) | Both terms, dimensions, signs, contractions and differential. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0653_v1.md#scope) | Matching boundary and both determinant examples. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the Moore–Penrose convergence question only. |
| [Finding](#finding) | [Common comparison](../../claims/Yin_C_F0628_v1.md#statement) | Array, realization, completed inverse, flag and repeated spaces. |
| [Finding](#finding) | [Diagonal actions](../../claims/Yin_C_F0628_v1.md#actions) | Normalized algebras, amplification and classification of simple actions. |
| [Finding](#finding) | [Common units](../../claims/Yin_C_F0628_v1.md#units) | Spectral selectors and unit lifts before the final designated noise adjustment. |
| [Finding](#finding) | [Middle solution](../../claims/Yin_C_F0628_v1.md#middle) | Triangular changes and removal of the kernel terms. |
| [Finding](#finding) | [Self-pairing](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion, transpose and equation (2) with zeros omitted. |
| [Finding](#finding) | [Stable ideal](../../claims/Yin_C_F0643_v1.md#actions) | Definition of the output-to-input space and stable powers. |
| [Finding](#finding) | [Amplified actions](../../claims/Yin_C_F0643_v1.md#prescription) | Auxiliary units, conjugation and factorization of the action space. |
| [Finding](#finding) | [Signed projection](../../claims/Yin_C_F0645_v1.md#square) | Additional summands, ordinary and crossing signs and the repeated projection. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0645_v1.md#lifts) | Common substitution for the two orientations and constant summands. |
| [Finding](#finding) | [Diagonal constraints](../../claims/Yin_C_F0651_v1.md#statement) | Paired, symmetric and alternating hypotheses only. |
| [Finding](#finding) | [Trace system](../../claims/Yin_C_F0622_v1.md#statement) | Equal row pair on the indicated copies over the finite extension. |
| [Finding](#finding) | [Noise quotients](../../claims/Yin_C_F0623_v1.md#active) | Invariant row spaces and survival of words with sufficiently many noises. |
| [Finding](#finding) | [Observation rows](../../claims/Yin_C_F0647_v1.md#pivots) | Trace combinations on solution columns and common multipliers. |
| [Finding](#finding) | [Fixed row](../../claims/Yin_C_F0647_v1.md#forcing) | Survival of the summed observation under the preserving multiplier. |
| [Finding](#finding) | [Logarithmic cutoff](../../claims/Yin_C_F0632_v1.md#statement) | Index range, rate, assumptions and common compressions in (2). |
| [Finding](#finding) | [Ordinary equations](../../claims/Yin_C_F0632_v1.md#sources) | Schedule and projected source identities (7)–(8). |
| [Finding](#finding) | [Frame tests](../../claims/Yin_C_F0632_v1.md#observations) | Extension of selectors, coordinate counts and both visibility implications. |
| [Finding](#finding) | [Balanced pair](../../claims/Yin_C_F0632_v1.md#balance) | Estimate (4) for arbitrary rows and allowed column restrictions. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0632_v1.md#rows) | Pairing in (14) and revealed coefficient test. |
| [Finding](#finding) | [Uniform test](../../claims/Yin_C_F0632_v1.md#uniform) | Parameter count and unbounded vector in the sign estimate. |
| [Finding](#finding) | [Gaussian maps](../../claims/Yin_C_F0632_v1.md#transfer) | Intertwining and simultaneous transfer over similarities. |
| [Finding](#finding) | [Large indices](../../claims/Yin_C_F0632_v1.md#large) | Second width, site costs, range extension and area conclusion. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0639_v1.md#statement) | Fixed index, scale, compression and probability scope of (1). |
| [Finding](#finding) | [Probe matrices](../../claims/Yin_C_F0639_v1.md#probes) | Oblique projections, transpose equations and the maps (5). |
| [Finding](#finding) | [Site changes](../../claims/Yin_C_F0639_v1.md#movements) | Drift on the selector and recovery for visibility (8). |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0639_v1.md#pivots) | Same-type selection and identity matrix for (9). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0639_v1.md#count) | Site and common variable counts and degrees. |
| [Finding](#finding) | [Marked row](../../claims/Yin_C_F0639_v1.md#test) | Functional normalization in (13) and multiplicity coordinate. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0639_v1.md#forcing) | Ordinary common units recovering the active target in (15). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0639_v1.md#return) | Common orthogonal complement, index bound and level-independent enlargement. |
| [Finding](#finding) | [Second directions](../../claims/Yin_C_F0645_v1.md#second) | Drive and reverse edge factors in (10)–(11). |
| [Finding](#finding) | [Ordered subtraction](../../claims/Yin_C_F0636_v1.md#statement) | Coefficient of the distinguished variable in (2). |
| [Finding](#finding) | [Projected inverse](../../claims/Yin_C_F0647_v1.md#probes) | Active insertion, extraction and choice of first physical group. |
| [Finding](#finding) | [Square equations](../../claims/Yin_C_F0649_v1.md#slots) | Elimination and transpose source for (37). |
| [Finding](#finding) | [First directions](../../claims/Yin_C_F0645_v1.md#matching) | Separate matching requirement (4) only. |
