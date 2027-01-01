---
author: Yin
---

# Independent review of the length-seven bound for two inverse pairs

## Finding

At 2027-01-01T11:02 UTC a separate agent for Yin reviewed the complete statement and argument of [C2906 v1](../../claims/Yin_C_A2906_v1.md#statement), including the finite calculation.
The reviewer had no role in developing the proof.
The initial inputs were the fixed mathematics, the A0006 v2 contract, the cited mathematical passages and the three J22 files bound below.
No prior review, assessment, development discussion or author defense was used.

I find the length-seven conclusion and the length-five implication valid for positive semidefinite \(3-A\), including the possibility of a kernel.
The restriction on actual identity lists in (1) and the numerical bound in (2) also hold independently of positivity under their stated hypotheses.

### Short relations

Left convolution restricts to identical copies on the right cosets of \(K\), preserving positivity and the trace at the identity.
The character estimate in [C2877](../../claims/Yin_C_A2877_v1.md#circle-characters) uses only positivity.
In particular the free radial vectors have limiting normalized correlation \(\sqrt3/2\) in each direction, and taking the norms on quotient fibers cannot decrease any correlation by Cauchy–Schwarz.
Twisting by a character realizing both signs would therefore give a limiting lower bound \(2\sqrt3>3\) for the Rayleigh quotients.
This excludes the free abelian pair.
For a commuting pair satisfying a nontrivial exponent relation, torsion-freeness gives an infinite cyclic group and coprime positive heights after orientation.
The same estimate excludes sign product \(+1\) on \(a^t b^{-l}\) and forces \(l+t\le5\), including the exclusion of equality at six by the nonzero derivative \((t-l)\sin(\pi/6)\) in C2877.

Cyclic reduction preserves sign and leaves a nonempty word.
In the noncommuting case one occurrence of either generator would make it a power of the other.
Hence the less frequent generator occurs twice.
For opposite orientations the two nonzero intervening exponents have absolute sum at most three, so one can orient the conjugation with initial exponent one.
The [necessity test](../../claims/Yin_C_A2873_v1.md#conjugation-to-a-power) uses disjoint cosets and limit quotients exceeding three for \(\alpha=1\) or odd \(m\) in this range.
This leaves \(\alpha=-1,\ |m|=2\), with odd total count of the \(a\) letters.

For equal orientations [the short-word reduction](../../claims/Yin_C_A2873_v1.md#the-possible-short-relations) gives \(c^2=a^{i-j}\) with \(0\le i-j\le3\).
The first two differences give commutation.
For difference two, \(u=ca^{-1}\ne1\) and \(aua^{-1}=u^{-1}\) give normal forms \(u^l a^s\).
An identity of this form forces \(u^{2l}=1\) by conjugation and then \(l=s=0\).
Thus the signs on \(a,u\) can be freely prescribed to realize those on \(a,b=u a^{1-i}\), a contradiction.
For difference three a finite quotient by the infinite central \(\langle a^3\rangle\) would embed \(K\) into \(q^{-1}\mathbb Z\) by the [lift-exponent average](../../claims/Yin_C_A2900_v1.md#truncating-by-the-sum-of-lengths), where \(q\) is the quotient order.
Indeed the kernel has trivial \(q\)-th powers and \(K\) is torsion-free.
Thus the quotient is infinite, and the four values of \(i\) reduce to \(b=c\) or \(ca^{-1}\) up to inversion and conjugation.
In the [zero-parameter compression](../../claims/Yin_C_A2873_v1.md#the-central-parameter-and-the-sign-on-the-cube-root), positivity passes to this parameter by continuity.
For \(\alpha=1\) the path test on \(l\) vertices gives at least \(2+4(l-1)/(3l)>3\) for \(l>4\), for either \(\beta\).
This forces \(\alpha=-1\) and the relation has negative sign because \(i+j\) is odd.

### Positivity without injectivity

With no relation through length five the identity coefficient of each \(Y=f_c(A)\) is 36.
The reduced-word recurrence gives \((P_2(3),P_3(3),P_4(3))=(5,6,3)\), hence \(f_1(3)=231\) and \(f_2(3)=234\).
If \(AY=3Y\), then \(Y^p=f_c(3)^{p-1}Y\).
In the [prime cyclic count](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) a constant returning list must use the identity and every other orbit has size \(p\).
Thus \(\tau(Y^p)\equiv36\pmod p\), whereas the power identity gives zero modulo \(p\) for \(p=7\) when \(c=1\) and \(p=13\) when \(c=2\).
Neither prime divides 36.
This argument uses integral coefficients and torsion-freeness and rules out annihilation of each specific vector.

For the [central edge tree](../../claims/Yin_C_A2877_v1.md#pushing-a-finite-tree-to-the-group) the unsigned neighbor sums inside are \(27,18,9,3\).
Every contribution pairing an outside residual with an inside value in the same fiber has nonnegative sign under the absence of negative returns through eight, since their free distance is at most \(7+1\).
The linear fiber sum intertwines translations on finite vectors even if several vertices coincide.
Positivity now forces each pushed vector into the kernel of \(3-A\).
Summing the four trees gives signed radial coefficients \(36,27,15,6,1\) before projection and hence \(f_1(A)\delta_e\) afterwards, contradicting nonannihilation.

For \(f_2\), nonannihilation makes the quadratic form strictly positive.
Expanding independently by the [recurrence](../../claims/Yin_C_A2877_v1.md#counting-reduced-walks) gives \((z-3)f_2=3P_3+2P_5\) and coefficients of \((z-3)f_2^2\) in increasing \(P_j\) order
\[
 (648,891,675,576,351,213,96,44,12,4).
\]
Degrees one through five have trace zero.
For degrees six through nine a proper power would give a relation of length at most four, and reflection into the inverse would fix a letter or reverse an adjacent pair.
Thus each cyclic class has \(2j\) readings.
The two admissible exterior letters around each cyclic reading at six or seven contribute the extra \(-24b_6,-28b_7\) in degrees eight and nine.
Substituting in the negative trace and dividing by four recovers [the strict inequality](../../claims/Yin_C_A2877_v1.md#two-pairs-without-a-relation-through-length-five) with coefficients \(360,182,48,18\) and threshold 162.

### Finite verification

At first negative length eight, the two generator counts have the same parity, so a negative sign forces both counts odd and the generator signs opposite.
Torsion-freeness excludes pure powers and the girth assumption forbids the commutation implied by a single occurrence.
Inverting either or both generators throughout a list preserves the hypotheses and permits normalization of the distinguished word alone.
As a separate check on enumeration, for \(k\) odd occurrences of \(b^{\pm1}\) and \(r\) runs of each generator, the number of indexed cyclically reduced strings of length \(n\) is
\[
 \frac{n}{r}\binom{k-1}{r-1}\binom{n-k-1}{r-1}4^r.
\]
Choose the two run compositions, their orientations and a starting site for a distinguished \(b\)-run, then forget which of the \(r\) runs was chosen.
For \(n=8,9\) and \(2\le k\le n-2\) the only powers to subtract are twelve cubes at \(n=9,k=3\), from three positions of the single \(b\)-letter in the root and four choices of orientations.
Division by \(2n\) yields \(98+98=196\) classes at eight and \(148+370+26=544\) at nine.

I checked both implementations of the identifications on \(1+4\sum_{j=0}^6 3^j=4373\) names.
Splitting a reading \(pq=1\) identifies \(p\) with \(q^{-1}\) for either middle cut.
Each stored extension or inversion represents a genuine operation on the common group element, so merging competing targets is sound even when the class representative changes.
The two implementations reset the data by copying or by fresh round numbers with a checked bound and copying a row before mutation.
Their absent-transition values stop traversals, and their length sentinels cannot trigger a rejection.
Before any merge of distinct classes the two minimizing names are distinct, so the reduced comparison is nonempty.
Its length is bounded by the summed lengths and cancellation preserves sign, justifying thresholds six and eight.
A repeated class on a generator path forces torsion.
These are necessary tests in every realization, irrespective of additional identities.

I ran both documented commands from the repository root with Node.js 22.22.2.
The first program retained 56 of 58 distinguished choices and counted \(56,1867,415,100\) cliques including the distinguished word in sizes one through four, with none larger.
The recursion visits every increasing extension, including a final vertex without successors.
Among 72 all-eight quadruples the outcomes were 2 direct rejections, 12 commutator powers and 58 forced positive classes.
The second program retained 192 of 196 starts, counted 292 quadruples and checked every triangle of the undirected compatibility graph for a common neighbor.
There was none, and the 228 all-eight quadruples split as \(4,32,192\) in the same order.
The different totals count different choices of distinguished class.
Every true list gives a clique since every required pair and triple with the distinguished word must pass.
The commutator path returning after thirteen repetitions would force a relation of length four by torsion-freeness.
The remaining certified returns have positive sign and length eight.

Consequently \(n_8+n_9\le4\), and four negative classes at eight force at least one positive class there.
The weighted upper bounds in the two cases \(n_8\le3\) and \(n_8=4\) are 162 and 144, respectively.
Since \(b_6,b_7\le0\) at first negative length eight, both contradict the strict inequality.
This excludes the last length without asserting realizability of any surviving list.

### Sources and limits

The cited mathematical passages supply the inputs used at their stated scopes.
The [C1773 procedure](../../claims/Yin_C_A1773_v1.md#simultaneous-tests-on-identities) is a precedent for the identifications, and [C1858](../../claims/Yin_C_A1858_v1.md#statement) provides comparison only.
No three-color counts, metabelian hypothesis or quotient distinctness theorem enters the J22 computation.
I found no missing substantive source for the deductions in C2906.
I did not audit the search history, J17 or the full upstream proof chains.

The [short-case logarithmic bound](../../claims/Yin_C_A2873_v1.md#statement) is invoked with injectivity restored.
The [two length-six exceptions](../../claims/Yin_C_A2904_v1.md#statement) have opposite signs and give surjections from the respective one-relator groups in [C2905](../../claims/Yin_C_A2905_v1.md#statement).
Its further identifications are relative to those groups and the sphere counts require the additional radius-seventeen hypothesis.
These applications leave open general logarithmic bounds at first negative length six or seven.
This finding covers C2906 v1 and its use of the stated inputs, with no completion finding for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2906 v1 statement](../../claims/Yin_C_A2906_v1.md#statement) | Both positivity conclusions, the independent list restrictions and the logarithmic scope. |
| [Finding](#finding) | [C2906 v1 argument](../../claims/Yin_C_A2906_v1.md#argument) | Whole proof, computations and mathematical citation interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and determinant convention only. |
| [Finding](#finding) | [C2873 v1](../../claims/Yin_C_A2873_v1.md#statement) | Short-case bound for positive injective operators. |
| [Finding](#finding) | [C2873 v1 conjugation](../../claims/Yin_C_A2873_v1.md#conjugation-to-a-power) | Necessity under positivity. |
| [Finding](#finding) | [C2873 v1 reductions](../../claims/Yin_C_A2873_v1.md#the-possible-short-relations) | Short words and changes of generators. |
| [Finding](#finding) | [C2873 v1 central parameter](../../claims/Yin_C_A2873_v1.md#the-central-parameter-and-the-sign-on-the-cube-root) | Sign for infinite central quotient. |
| [Finding](#finding) | [C2877 v1 characters](../../claims/Yin_C_A2877_v1.md#circle-characters) | Character inequality and cyclic heights. |
| [Finding](#finding) | [C2877 v1 tree](../../claims/Yin_C_A2877_v1.md#pushing-a-finite-tree-to-the-group) | Degree-four tree geometry and weights. |
| [Finding](#finding) | [C2877 v1 walks](../../claims/Yin_C_A2877_v1.md#counting-reduced-walks) | Signed reduced-word polynomials. |
| [Finding](#finding) | [C2877 v1 degree four](../../claims/Yin_C_A2877_v1.md#two-pairs-without-a-relation-through-length-five) | Strict return inequality with nonannihilation checked here. |
| [Finding](#finding) | [C2900 v1](../../claims/Yin_C_A2900_v1.md#truncating-by-the-sum-of-lengths) | Lift exponents for a finite central quotient. |
| [Finding](#finding) | [C2208 v1](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) | Scalar prime congruence in a torsion-free group. |
| [Finding](#finding) | [C1773 v1](../../claims/Yin_C_A1773_v1.md#simultaneous-tests-on-identities) | Path identification method only. |
| [Finding](#finding) | [C1858 v1](../../claims/Yin_C_A1858_v1.md#statement) | Comparison of central quotient settings only. |
| [Finding](#finding) | [C2904 v1](../../claims/Yin_C_A2904_v1.md#statement) | Scope and forms of the length-six exceptions. |
| [Finding](#finding) | [C2905 v1](../../claims/Yin_C_A2905_v1.md#statement) | Applicability of the additional quotient identifications. |
| [Finding](#finding) | [J22 reproduction](../../computations/programs/Yin_J_A0022/readme.md#reproduction) | Commands and finite scope of the 2027-01-01 inputs. |
| [Finding](#finding) | [J22 lists](../../computations/programs/Yin_J_A0022/lists.mjs) | Code, complete rerun, normalized cliques and decisive returns. |
| [Finding](#finding) | [J22 verifier](../../computations/programs/Yin_J_A0022/verify.mjs) | Code, complete rerun, all distinguished choices and triangle tests. |
