---
author: Yin
---

# Small generating observations forced by an exact rational Schur realization

The support and quotient tests of [C2853](Yin_C_A2853_v1.md#statement) have a further consequence using only a solution on one side.
The integer rows of the pivot give a small observation of a Bernoulli shift.
The observable recovers fractional parts by linear prediction, and a second integer block reads the residues simultaneously.
The cost of the missing boundary values can be arbitrarily small.

In a parallel investigation for Yin on S49, the scalar test, the packet construction for cyclic recurrences and the comparison using a modular identity were obtained for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I developed the general finite-support recovery argument and the binomial minor test on 1 January 2027 UTC.

## Statement

Let \(G\) be countably infinite, and suppose there are integral group-ring matrices \(A,B,C,D\) and a finite rational group-ring matrix \(Y\) with
\[
           D\in M_s(\mathbb ZG),\qquad \ker\lambda_G(D)=0,\qquad
           DY=C,\qquad S=A-BY,                                        \tag{1}
\]
where \(S\) has \(d\) columns, \(Y\) has size \(s\)-by-\(d\), and \(\lambda_G\) is left convolution.
Write
\[
              r_i=\sum_j\|D_{ij}\|_1,\qquad J_D=\prod_i r_i .
\]
Every \(r_i\) is positive by dense image of an injective square matrix in a finite von Neumann algebra.
Use Shannon entropy in bits.
The observation windows read translates \(Fg\) at \(g\) for a finite set \(F\), as in [C2859](Yin_C_A2859_v1.md#statement).

Suppose the reduction modulo one of \(S\) uses only labels of an amenable subgroup \(K\le G\).
Suppose there is a finite alphabet \(\mathcal A\subset\mathbb Z^d\), of size \(N\ge2\), with the following property.
Two configurations in \(\mathcal A^K\) differing at only finitely many sites and having identical images under left convolution by \(S\) modulo one must agree.
We allow integral row operations on the output to prove this property.

1. For any product law on \(G\) with a common marginal on \(\mathcal A\), and any \(\epsilon>0\), there is a finite observation of entropy at most \(\log_2 J_D+\epsilon\) at one site, having a finite-window decoder on every input in the support.
   If \(N>J_D\), the same bound holds for every finite Bernoulli alphabet, with the window and decoder allowed to change.
   In particular the supremum of finite Rokhlin entropies of free ergodic probability preserving actions of every countable overgroup is at most \(\log_2 J_D\) in that case.
2. For the two targets of C2853 one may take \(N\ge2^J\), where \(J=R\) for the scalar and \(J=\ell r-v_2(\det H)\sim hM/2\) for the normalized matrix.
   For the scalar target with \(2^R\ge2J_D\), there is also a generating observation modulo null sets with at most \(3J_D\) symbols and the same entropy bound for every finite Bernoulli alphabet.
3. The existence of such a uniform finite entropy bound alone cannot exclude all the torsion-free overgroups in (1).
   There is a two-generator finitely presented torsion-free group containing the dyadic affine group with only trivial sofic images and such a bound for all finite Bernoulli alphabets.
   This last construction gives no realization (1) for the two specified targets.

For inputs in \(\mathcal A\), the observation in part 1 prior to boundary data and final corrections has at most \(J_D\) symbols and the linear recovery property in the next paragraph.

## Argument

### Recovering the residues

For each finite vector observation \(f\) with values in \(\mathcal A\), let \(f_g\) be its right translate and use
\[
           z=Y f-\lfloor Y f\rfloor,\qquad
           w=Dz=C f-D\lfloor Y f\rfloor .
\]
These are fields computed by finite rows of left convolution.
Thus \(w\) is integer valued.
The \(i\)-th entry takes at most \(r_i\) values, since each \(z\)-entry is in \([0,1)\) and the two signed sums give an interval of integer length \(r_i\) missing at least one endpoint.

For the centered variables the translates of \(w\) determine \(z\) linearly in \(L^2\).
To specify the action, let \(\rho(a)\) send a single-coordinate function at \(g\) to the same function at \(ga^{-1}\), with products transformed in the same way.
This is a unitary representation and \((D z)_1=\rho(D) z_1\) for the observation at the identity.
On the orthogonal complement of the constants the representation embeds in a multiple of the regular representation.
Indeed take products on finite nonempty supports of centered single-coordinate basis functions, using a fixed orthonormal basis containing the constant.
These products are an orthonormal basis there by density of finite-coordinate functions.
Their orbits are permutation representations on cosets of finite subgroups, since the stabilizer acts freely by translations on the finite nonempty support.
Each orbit representation embeds in the regular one by normalized coset indicators.
In particular \(\rho(D)\) is injective on the corresponding centered columns.
By spectral calculus, with \(T=\rho(D)\) restricted to these columns,
\[
           z_1-\mathbb E z_1
                 =\lim_{\delta\downarrow0}(T^*T+\delta I)^{-1}
                                      T^*(w_1-\mathbb E w_1)           \tag{2}
\]
in \(L^2\).
The right side is in the closed linear span of centered translates by polynomial approximation for each fixed \(\delta\).
The means are fixed by the law.
Thus all translates of \(w\) recover \(z\) almost surely, and
\[
                         S f=-Bz\pmod1                               \tag{3}
\]
by (1).
This calculation applies to a finite observation of any finite Bernoulli input, without independence between its translates.

### The boundary of a finite class

Take the actual input as \(f\).
It suffices to add observations with arbitrarily small entropy so that \(f\) is recovered from (3).
The assumed uniqueness on \(K\) also holds for finite differences on \(G\) by partitioning into right cosets.
Let \(L\subset K\) be a finite support of the convolution modulo one.
To recover a set \(V\) of inputs, it is enough to know the outputs on \(LV\) and the inputs on \(L^{-1}LV\setminus V\).
Two assignments with the same data could otherwise be extended with identical exterior values to produce a forbidden pair.

Put \(T=L^{-1}L\cup\{1\}\).
Choose a nonempty finite \(F\subset K\) with \(|Fa\triangle F|\le\delta|F|\) for all \(a\in T\), by right Følner sets.
Use a finite priority field \(P_g\) with the same independent law on the sites in \(F T\), and hence in each \((F T)g\), breaking ties by a fixed offset order.
As in [C2859](Yin_C_A2859_v1.md#finite-priorities-and-rare-marks), these priorities can be read from translates of one binary mark of arbitrarily small entropy in the original input, with tie probability on each such finite set at most \(\delta\).
Choose the number of bins large after \(F,T\), then the mark probability small.
No independence from the input is needed here.
For a constant law nothing needs to be sent.

Assign \(g\) to the site of least priority in \(Fg\).
The class of each assigned site \(c\) is finite, contained in \(F^{-1}c\).
For \(a\in T\), the sets \(Fg,Fag\) differ by at most \(\delta|F|\) sites.
Except for a tie, their union has a uniform position for the minimum by exchangeability on that union.
The probability that \(g,ag\) are assigned differently is thus at most \(2\delta\).
Flag \(g\) and send its actual symbol if some \(ag,\ a\in T\), has a different assignment, sending a default symbol otherwise.
The flag probability is at most \(2|T|\delta\), so the additional entropy tends to zero.
Because \(T\) is symmetric this sends all the required exterior values for every class.
The marks recover the classes themselves.
Finite search within each class now recovers \(f\) from the residues and these auxiliary observations.

The resulting observation generates modulo null sets.
The correction in [C2859](Yin_C_A2859_v1.md#exact-recovery) makes the decoder finite and everywhere correct on the support with arbitrarily small extra entropy.
If \(N>J_D\), apply the construction to the uniform law on \(\mathcal A\), also on every countable overgroup by the same windows on right cosets.
Putting its upper bound into [Seward, Theorem 6.6](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) and letting \(\epsilon\downarrow0\) gives the bound on the supremum of finite entropies, converting both sides to bits.
The same formula and the equality of infima of C2859 then give the finite-window conclusion on every finite alphabet.

### Two tests on the affine subgroup

For the scalar case use the full alphabet of residues from \(0\) to \(2^R-1\).
Here
\[
          S=2^{-R}U(x)t^m,\qquad
          U(X)=(1+X+\cdots+X^{M-1})(1+X)^M .
\]
On each orbit of \(x\) on the left, (3) gives a recurrence of order \(2M-1\) modulo \(2^R\) for the field \(t^m f\).
The end coefficients are one, so a finite difference of two inputs with identical output vanishes.
Indeed it must vanish along the entire orbit once it vanishes on \(2M-1\) consecutive positions.
Translation by \(t^m\) is a permutation of the sites.

For the normalized matrix use only the selected inputs of [C2853, (3)](Yin_C_A2853_v1.md#the-binomial-minor-in-the-normalized-system) and put all other coordinates zero.
After differencing rows, multiplying on the left by \(t^{-1}\) and reducing modulo one, the matrix has coefficient \(-2^{-r}H\) at the identity, with other labels \(t^{-1},t^{-1}xt\).
Use one integral vector per distinct value of \(H z\bmod 2^r\) on integral columns of size \(\ell\).
There are at least \(2^{\ell r-v_2(\det H)}\) such values.
Indeed the cokernel modulo \(2^r\) is a quotient of \(\mathbb Z^\ell/H\mathbb Z^\ell\), of order \(|\det H|\) before quotienting by the multiples of \(2^r\).
This index follows also by triangular integral row reduction.
The quotient has order a power of two and so has order at most \(2^{v_2(\det H)}\).
There are at least two values since the first diagonal entry \(M\) is not divisible by \(2^r\), as \(r\ge M>2k\) by the expression in C2853 with \(m=2k+1\ge3\).
In the order of decreasing height and then increasing dyadic translation both other labels move sites strictly forward by left multiplication.
The first site of a finite nonempty disagreement has distinct output there.
This proves part 2 for the matrix, including the asymptotic from C2853.

### Three extra states for the scalar recurrence

Suppose \(2^R\ge2J_D\).
Encode an arbitrary finite Bernoulli alphabet as a fixed finite number of bits.
While there are more than \(R\) bits, use \(R\) of them as \(f\), replace those by the \(\lceil\log_2 J_D\rceil\) bits encoding \(w\), and keep the others.
This decreases the length by at least one.
Pad with zeros as needed for a last application of (2)–(3) with \(R\) input bits, leaving \(w\) in an alphabet of size at most \(J_D\).
Here each intermediate field is a finite observation of the original independent symbols.
For each step, the reconstruction needs the recurrence initial values on every left \(x\)-orbit, in addition to the \(w\)-field of that step.

At each site prepare a fixed packet of \(b\) bits giving all these initial values for all steps, using the site and the following \(2M-2\) positions along the orbit for the corresponding \(t^m f\).
For a nonconstant original law choose two distinct letters of positive probability.
Mark the occurrences along each orbit of the first letter followed by \(l>b\) copies of the second.
Marks have spacing at least \(l+1\) and occur almost surely in both directions on every orbit, by independence on disjoint intervals and countability.
Use a third symbol at a mark and write the packet bits at the next \(b\) sites, filling unused sites with zeros.
This is one ternary finite observation, since \(b,l\) are fixed.
Its probability of a nonzero symbol is at most \(b+1\) times the marker probability and tends to zero as \(l\) grows.
Its entropy thus tends to zero.
Read these packets first and invert the finitely many replacements in reverse order using (2) and the two-sided recurrences.
This proves the \(3J_D\) alphabet assertion with almost sure recovery.
A constant original law again needs no extra symbols.

### Why a finite bound alone is insufficient

Take [C2484, (1)–(2)](Yin_C_A2484_v1.md#statement) for prime two at precision one and a power of two large enough that \(b<n\) there.
We obtain a finitely presented torsion-free \(H\), an infinite-order central element \(\zeta\) and matrices over \(\mathbb F_2H\) with
\[
           U_1 V_1=(1-\zeta)I_n,\qquad V_1\text{ of size }b\times n .
\]
Apply [C2590](Yin_C_A2590_v1.md#embedding) to \(H\) times the dyadic affine group.
The product is finitely presented and torsion-free.
The two-generator overgroup given there is again finitely presented and torsion-free and has only trivial sofic images.

On this overgroup take \(n\) independent fair bits per site and record their \(b\)-bit image under \(V_1\).
Applying \(U_1\) gives the differences along \(\zeta\), so the packet construction with order one recovers the input almost surely with one additional ternary observation of arbitrarily small entropy.
The same repetition with \(n\) bits replaced by \(b\) works for any finite alphabet.
Thus one can use \(3\cdot 2^b\) symbols and at most \(b+\epsilon\) bits of entropy per site for a generating observation.
The exact local correction of C2859 is available if the alphabet bound is dropped.
This uses a single modular precision and permits successive nonlinear recoding.
It does not give the simultaneous recovery by the same bounded integral rows (1)–(3) at large denominator, or a fixed integral template of unbounded negative logarithm.

## Current assessment

[Selected decision](#decision-reviewed-residue-code)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:56 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coding on one side of integral elimination, two large input alphabets, the uniform entropy implication, and a torsion-free example limiting its use. |
| argument | [Argument](#argument) | Regular representation on centered functions, fractional residues, finite classes under amenability, an injective minor on representatives, sparse initial values and the modular comparison. |
| dependency | [C2853](Yin_C_A2853_v1.md#decision-reviewed-schur-denominators) | Scalar and normalized affine matrices, their row differences and valuation estimates. |
| dependency | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Marks independent on prescribed finite sets, exact correction and equality of infima. |
| dependency | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | Theorem 6.6 on finite Bernoulli bases, for passing to other alphabets. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | A strict modular compression at precision one on a finitely presented torsion-free group. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding that preserves torsion-freeness and finite presentability while killing all sofic images. |

### Decision reviewed-residue-code

| Field | Value |
| --- | --- |
| date | 2027-01-01T01:00 |
| status | proved |
| reason | Regular injectivity recovers centered fractional parts even with finite stabilizers in the Bernoulli basis. Small boundary data suffice for the two affine systems. The three-state packet needs only almost sure recovery, and a finite entropy bound by itself is possible in the indicated class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coding on one side of integral elimination, two large input alphabets, the uniform entropy implication, and a torsion-free example limiting its use. |
| argument | [Argument](#argument) | Regular representation on centered functions, fractional residues, finite classes under amenability, an injective minor on representatives, sparse initial values and the modular comparison. |
| dependency | [C2853](Yin_C_A2853_v1.md#decision-reviewed-schur-denominators) | Scalar and normalized affine matrices, their row differences and valuation estimates. |
| dependency | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Marks independent on prescribed finite sets, exact correction and equality of infima. |
| dependency | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | Theorem 6.6 on finite Bernoulli bases, for passing to other alphabets. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | A strict modular compression at precision one on a finitely presented torsion-free group. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding that preserves torsion-freeness and finite presentability while killing all sofic images. |
| review | [R2850](../audits/reviews/Yin_R_A2850_v1.md#finding) | Independent review of the one-sided observation, entropy implications, minor and packet tests, and modular comparison. |
