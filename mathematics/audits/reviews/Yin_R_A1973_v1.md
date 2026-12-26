---
author: Yin
---

# Independent review of exact divisibility and logarithmic loss for the prescribed columns

## Finding

At 2026-12-26T20:55 UTC I found the full statement and argument of [C2006 v1, initial decision](../../claims/Yin_C_A2006_v1.md#decision-initial) correct under their stated hypotheses.
I reviewed the fixed text as an isolated agent for Yin and had no role in its development.
I formed my mathematical judgment from the claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the cited mathematical passages before checking the selected decisions and review coverage of the direct dependencies.
I used no development discussions, drafts, defenses or prior findings on C2006.
The determinant conclusion requires realization along an unbounded sequence.
The claim supplies neither such a realization nor a proof that divisibility recovers (1).

### The columns and the two arithmetic estimates

The indicator gives exactly \(j\) means equal to one, with all remaining means zero, so the long blocks have \(r\ell=L/2+O(\ell)\) and the others have depth one.
The two letters in C1222 lie in distinct free factors and the triangle lift lies in a separate direct factor before embedding.
These properties persist in \(\Gamma\) and \(G\).
The tree adjacency bound gives \(\operatorname{Re} h\ge 2-\sqrt3\), also for the adjoint, so division by \(h\) on either regular side has the asserted norm bound.

Eliminating \(y_{i+1}\) gives the diagonal operator \(D_0 C h/Q\) in C1222 (7).
With the specified inputs all connecting residuals vanish and the final one has operator norm at most
\[
       Q^{-r}(4\|D_0 C\|)^r=\exp(-L/2+o(L)).
\]
The disjoint long blocks have the same bound on their direct sum.
In C560 the two relators applied to \(d\) give \(a^2-b^3\) and \(b^3-(ab^{-1})^7\), both zero.
Consequently (4) there acts on these columns by \(A_r^*A_r\) tensored with the identity, at an additional cost bounded by \(3\|d\|\).
The word equations keep the original variables.
Row splitting evaluates a signed sum and the adjoint splitting copies an old input.
The positive paths give the required parity, and the two subsequent Schur corrections use inverse entries \(0\) and \(1/2\), respectively.
Thus each marked coordinate still reads \(a-1\) on its own column and zero elsewhere, and the residual acquires only the final factor \(-1/2\) up to signs and permutations.
Collection over output cosets is isometric for the summed squared norms.
The bound \(\|AB\|_2\le\|A\|_2\|B\|\) applied to (1) and \(BV\) gives (6) since \(N\) is polynomial.

I checked the following two distinct controls on the displayed circuits.

* The pivot equation cancels \(D_0\) and introduces only a denominator \(Q_g\mid Q\) beyond \(Q^i\).
  The triangle factors commute past \(h^i\).
  One solve in each of two parallel families adds at most the common denominator \(9|\det D_g|\), whose logarithm is \(O(1+l_g)=o(L)\).
  A path uses point labels on the two sides of a scalar matrix, one diagonal line label, or the two translations in C1110 (2), with only boundedly many further translations.
  The routing differences in C1108 (19) are computed separately from the input.
  Thus collecting scalar paths by their ordered labels leaves polynomially many terms before expanding \(h^i\), also for each gate.
  Word prefixes and bounded row sums preserve this count.
  Copying and a bounded number of local splittings preserve a uniform bound on the number of stage indices per row, including the connecting term from the next stage.
  Each final link depends on just one preceding column.
* For (11) cancellation of scalar paths cannot be presumed.
  In C1107 the fixed evaluation, interpolation and matrix formulas have \(O(\log P)\) levels of bounded amplification, hence polynomial unsigned amplification.
  A binary multiplication with \(B\) bits costs at most \(2^{O(B)}\) in the unsigned sum.
  Here \(B=O(P)\), including the correction branch, and the shifted inputs and digit recombinations have total shift \(O(P^{0.9}\log P)\) in the product construction.
  The middle recurrence of C1108 traverses at most two stacks and \(O(P^{0.9}\log P)\) doublings, and the diagonal shifts obey the same bound.
  The subset maps in C1110 have fixed arity over \(O(\log P)\) levels around bounded-bit cyclic convolutions.
  Transposition reverses paths, with partial additions using subsets of them.
  The polynomially many parallel summands and the fixed number of successive operations therefore cost \(\exp(O(P))\) per stage, also at intermediate gates.
  Each stage starts from the explicit \(x_i,y_{i+1}\), so this loss occurs once.
  The factors left after extracting \(Q^{-i}\) cost at most \(\exp(O(P+l_g+r+rP^{1-10^{-9}}))=\exp(o(L))\), absorbing polynomial factors.
  This verifies the pre-expansion bound used in (12), including subsums in split outputs.

### Exact division, the module and closed paths

Within a connected cluster the distance between successive centers is at most \(2r\), so a polynomial ball suffices after one translation even if the original centers have unbounded lengths.
The finite tree flow in (8) is unique by leaf removal.
Both prefix maps preserve the ball and integrality, with coefficient norm bound \(M\).
Since \(D_2(fh)=f\), the two tests at step \(b\) kill all terms of degree greater than \(b\).
The support bound gives an \(\ell^2\)-to-\(\ell^1\) loss \(\exp(o(L))\), as does \(2M^{b+1}\) for \(b<m\).
The lattice spacing is at least \(\exp(-\theta L/2-o(L))\), strictly larger than the bound from (6) because \(\theta<3/4\) is fixed.
Iterating (8) yields (2), with inverse cost \((2-\sqrt3)^{-m}=\exp(o(L))\).

The right \(R_0\)-linear map \(f\mapsto[Ef]\) on \(R_0^D\) descends to (3) since \(Eh^m=YX\).
If \(Ef=Yv\), injectivity gives \(Xh^{-m}f=v\).
Projection to the separate retained cosets extracts \((a-1)h^{-m}f_k\in R_0\).
The vector \(h^{-m}f_k\) occupies finitely many right cosets \(\Lambda g\).
Translation by \(a\) has infinite orbits on them since it commutes with \(\Lambda\) and no nonzero power belongs to \(\Lambda\).
Starting at a zero coset and using the finite rational difference successively gives \(h^{-m}f_k\in R_0\), exactly the required kernel assertion.

For either graph, summing split rows after undoing representative changes sends a kernel vector extended by zero to a kernel vector for \(Y\).
The distinct input cosets and retention of every color give injectivity.
Tree transport makes the remaining labels the conjugates of products around based closed paths, with each two-edge move in \(S^{-1}S\).
In the first graph, infinite index would allow escape by positive words from every vertex of any nonempty finite set \(T\).
Otherwise a finite forward orbit would be invariant under both permutations and their inverses.
Taking a common escape length \(b\) gives the row contraction \(1-2^{-b}\) for the killed walk to that power.
Hence \(R_TJ=I\) over \(\ell^1(L_0)\), and applying injectivity columnwise to \(v(I-JR_T)\) gives \(v=(vJ)R_T\).
Empty \(T\) forces \(v=0\) directly.
For \(f=ph\) with \(p\) summable and \(f\) finite rational, the inverse series converges in \(\ell^2\) by the bound \(\|f\|_1 2^{-n/2}\) on \(fT_*^n\).
Each coefficient is a finite rational sum by uniqueness of positive words.
Outside the support ball of \(f\) any nonzero coefficient ends positively, so both forward children have half its value and their descendant levels preserve its absolute mass.
Summability excludes this possibility.
Thus \(p\) is finite rational and cancellation can be repeated \(m\) times, contradicting the surviving input classes and proving (4).

### The sparse estimate and the logarithmic exponent

Contracting the disjoint first-site edges in (10) gives the free tree.
The marks at height \(b\) cannot force a mark at \(d+1\) since that would require \(2^{b-d-1}>|\operatorname{supp}f|\) distinct initial sites.
Similarly \(2^{d-1}>|F|\) prevents propagation from level \(d\) to level one.
Each initially marked first site therefore has unmarked successors, and each added first site has two marked successors.
In the nonnegative forest, two forced zeros in a triple force the third, including the level-zero boundary.
Propagation from \(x\) can thus maintain \(v(y)=v(y\zeta_1)+v(y\zeta_2)\) with \(|v|\le1\) below the cutoff.
At and above the cutoff the unscaled equal or opposite values maintain the bound \(2^b\).
Zero propagates beyond every mark along the path from \(x\), which gives the required vanishings even on paths with decreasing steps.
At negative depth \(t\) at most one positive word of length \(t\) reaches \(x\).

The numerator of the generating function over \((1-z)^n\) has degree less than \(n\), giving polynomial coefficients even at the initial zeros.
On \(|z|=q\) one has \(|q^2-z|=q|1-z|\).
The coefficient estimate and the binomial sum give exponential rate at most \(0.9\log(2/3)+0.1\log4<-1/5\) on the negative levels after the factor \(2^{-t}\).
Interpolation up to \(b=O_C(m)\) costs \(\exp(O_C(m\log m))\).
Each right factor \(h\) replaces \(p(k)\) by \(2(p(k)-p(k+1))\) with the harmonic weight preserved, so the pairing vanishes.
The diagonal weight is one and \(|F|e^{-m/5}=o(1)\), proving (9) uniformly in the word lengths.

In any nonzero coset part of a multiplier, a longest word has at least \(2^{j-1}\) positive extensions of length \(j\) without cancellation, each uniquely attained at maximal length.
Thus \(m_f\le r+O(\log L)\).
At least one cluster test through \(m_f\) is nonzero, giving the lower norm bound \(Q^{-m_f}\exp(-o(L))\) by the same lattice and support estimates.
For the reverse bound the forest of \(p\) centers and \(u\) components has \(2p+u\) sites, of which at least \(p+2u\) have degree one.
Hence (13) gives \(|\operatorname{supp}t_{b+1}|\le|\operatorname{supp}t_b|+|\operatorname{supp}v_b|\), bounding each support by the sum of the unexpanded supports.
With \(j=\lceil21 C_0\log_2 L\rceil\), this is at most \(2^{j/20}\).
If \(m_f\ge j\), the last \(j\) divisions give \(t_{m_f}h^j\) with support of size at most \(\exp(O(j))\) and mass outside \(\operatorname{supp}t_{m_f-j}\) bounded by \(Q^{-(m_f-j)}\exp(o(L))\).
Applying (9) coset by coset and restoring the remaining powers and tail costs only \(\exp(o(L))\) since \(j\ell+j\log j+r=o(L)\).
For \(m_f<j\) the unsigned bound alone suffices.
This proves both norms in (12) and hence (5), allowing zero entries separately.

### Traces and simultaneous splittings

The Haar arc \(|a-1|\ge1\) has measure \(2/3\).
The retained rows give \(\pi V^*V\pi\ge\pi\), so normalization on that corner contracts the output norm.
The trace missed by the small spectral projection is at most \(\exp(-\theta L/2+o(L))\).
Each diagonal compression of \(Q_Y\) by a coset inclusion has trace \(\tau_G(Q_Y)\) by right translation.
Thus \(N\tau_G(Q_Y)\ge2D/3-o(1)\), and injectivity allows the whole small mass to enter the omitted-zero logarithm.
Since \(LD/N\to\infty\), its negative contribution dominates \(\log K\).

In (14) each color acts by a partial permutation with unitary entries before multiplication by \(Y_s\).
The bound \(K\) and the estimates on subsums are uniform over all partitions.
The same corner calculation with \(d_c\ge1\) gives at least \(d_c/2\) small mass for large \(L\), yielding (15) with the input trace.
Representative changes and restriction to \(L_c\) preserve that trace.
Components below the density threshold account for at most \(\delta D=o(D)\) marked inputs.
For every other component (15) is strictly negative, impossible over a sofic group by C451 applied to the square integral matrix \(A_c^*A_c\), which doubles the logarithm.
Refining each part to \(\Lambda\)-cosets preserves its vanishing and projects the resulting loops to the original component, giving finite index in \(\Lambda\) for the intersection at each marked base.

Finally the retained stage-zero entry ensures every initial sum \(\sum_{q<b}v_qh^q\) is nonzero for \(1\le b\le m\).
Injectivity then makes each corresponding \(t_b\) nonzero.
A gap of length \(l\) gives \(t_b=t_{b+l}h^l\) and forces at least \(2^{l-1}\) sites in the polynomial support of \(t_b\), so every gap is \(O(\log L)\), including a terminal gap.
The bound on stages per row gives \(\gg_\theta\sqrt L/\log L\) distinct inputs in the orbit, with the fixed circuit and coefficient bounds understood.
Its stabilizer in \(H\) is therefore proper with at least this index and contains a conjugate of the nonsofic loop group at every nonexceptional marked input.

### Source scope

I checked the selected proved decisions below and the corresponding independent statement and argument bindings in [R1966](Yin_R_A1966_v1.md#finding), [R1441](Yin_R_A1441_v1.md#finding), [R1440](Yin_R_A1440_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding), [R505](Yin_R_A0505_v1.md#finding), [R1065](Yin_R_A1065_v1.md#finding), [R1064](Yin_R_A1064_v1.md#finding) and [R393](Yin_R_A0393_v1.md#determinants-and-center).
I found the direct sources adequate for the indicated uses.
I relied on the established constructions within those scopes and checked the additional intermediate coefficient estimates directly.
I did not re-audit the underlying literature or assess completion of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2006_v1.md#decision-initial) | Fixed proposal and selected inputs at the time of the review. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2006_v1.md#statement) | All quantifiers, (1)–(5), prescribed columns, exponent, determinant consequence and restrictions on every simultaneous splitting. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2006_v1.md#argument) | Whole argument through (15), including both arithmetic estimates, free tree calculations, module and graph arguments, uniformity, stage gaps and the remaining obstruction. |
| [Finding](#finding) | [C1999](../../claims/Yin_C_A1999_v1.md#decision-reviewed-first-excess) | All output cosets in (6), the scalar hypothesis, compression and summed traces. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Indicator, fixed group, last links, determinant and inverse bounds, polynomial size and vanishing ratio \(N/(DL)\). |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting in both directions, path signs, original variables and the two Schur corrections. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Equations (5)–(12), free letters, embeddings, stages, sparse lifts, direct sum and scale parameters. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Triangle generators, relator column, infinite order and tensor formula at parameter two. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Prime products, pivot and outer maps, point and line translations, digit shifts and separate routing summands in (7) and (11) of C2006. |
| [Finding](#finding) | [C1107](../../claims/Yin_C_A1107_v1.md#decision-reviewed-convolution) | Signed scalar formulas, bit growth, integral corrections, interpolation, common factors and transposed path counts. |
| [Finding](#finding) | [C1110](../../claims/Yin_C_A1110_v1.md#decision-reviewed-recovery) | Two translations around the scalar matrix, subset maps and four-coordinate convolution circuits. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative omitted-zero logarithm for integral matrices over a sofic group, applied to the Gram matrix. |
| [Finding](#finding) | [C655](../../claims/Yin_C_A0655_v1.md#restrictions-of-the-inducing-module) | Comparison with restriction of simple modules only. The finite index proof here uses the killed walk and summability. |
| [Finding](#finding) | [C1947](../../claims/Yin_C_A1947_v1.md#a-preimage-on-one-of-the-inserted-blocks) | Comparison with a specified single output only. Its preimage estimate imposes no prescribed pair of translations in (1). |
