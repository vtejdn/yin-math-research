---
author: Yin
---

# Independent review of the interval of scalar logarithmic determinants in C3027 v1

## Finding

At 2027-01-02T05:28 UTC I independently checked the complete statement and argument of C3027 v1 for Yin.
I was an isolated agent with no role in the development of the proof.
I received the fixed claim, the A0006 v2 contract and the cited mathematical inputs listed below, without development discussions, assessments or prior findings.
The argument establishes all the stated conclusions, including the two different effectiveness assertions and the separate free pair construction.
The resulting interval lies strictly above zero and leaves the general lower bounds in A0006 v2 open.

### Group and trace

The shift height and the base coordinates at \(0,\ldots,n-1\) recover the length and each letter of a positive word.
In particular there are \(2^n\) distinct choices at length \(n\), with decidable recognition.
The simultaneous left action preserves \(p^{-1}q\), and changing the sign of the second array changes the bilinear term by the sign used on the central group.
Thus both actions descend for every deletion pattern.
The bilinear law has commutator \(f(u,v')-f(u',v)\) in the central coordinate, so translates of the two array generators give all the retained central generators.
The central group and the quotient by it in the nilpotent factor are torsion-free, as are the shift quotient and the last cyclic factor.
The nilpotent factor and the shift quotient each have derived length at most two, giving the asserted bound of four.
The shift and array coordinates distinguish all nine letters from one another, the identity and \(z\), also for \(e=0\).
Hence the augmentation and absolute coefficient sum are \(512-9-502=1\) and \(512+9+502=1023\).

For \(K=(T_e+502z)/512\), the bound \(\|K\|_1\le511/512\) gives \(\|U_e^{-1}\|_1\le1\) by summing the inverse series with prefactor \(1/512\).
This also bounds the regular inverse, and \(U_e^{-1}(U_e^{-1})^*\) gives both inverse bounds for the square.
Functional calculus doubles the logarithmic determinant on passing to \(|U_e|^2\).
There is no zero spectrum, so the one-type full trace in C1883 agrees with the omitted-zero convention of the contract.
The strict spectral radius hypothesis follows from the same norm bound.
To check the trace formula even for this nonsymmetric walk, put \(M=1-tK\), \(0\le t\le1\).
The spectrum of \(M^*M\) lies in \([512^{-2},4]\), so differentiating the logarithm series about \(4\) under the trace is justified by a uniform geometric bound.
Cyclicity gives
\[
 \frac{d}{dt}\frac12\tau\log(M^*M)
 =\frac12\tau\big((M^*M)^{-1}(M^*M)'\big)
 =-\operatorname{Re}\tau(M^{-1}K).
\]
Integrating the uniformly convergent inverse series gives the claimed coefficients \(1/N\).
Words containing \(z\) have strictly positive last exponent.
Thus \(\tau(K^N)=R_N/512^N\), with reversal of the order of enumeration immaterial since all strings are counted.
In particular \(L\le-\log(1-9/512)\) gives \(\mathcal P(U_e)\ge\log503>0\).

### Effect of one deletion

Moving shift and sign elements to the right puts first increments at \(p\) and signed second increments at \(qs^e\).
The product law adds the previous first total times each new second increment.
Consequently the mixed sum in C3027 is exact, and its deletion can depend only on \(\Lambda_e\).
The position, sign exponent and array tests are unchanged by every deletion.
After those tests pass, deleting coordinates can only create returns.
In (3) the sign conjugation supplies the inverse of the second increment at \(ws^e\), giving exactly the one indicated commutator in \(4n+6\) letters.
Its contribution gives the lower bound in (4) regardless of other choices.

For a newly returning word, choose a deleted pair with nonzero mixed sum.
Both signed totals for that pair vanish.
Moving the first entry of the restricted signed list to the end changes the mixed sum by a signed multiple of the opposite total, hence by zero.
Two cyclic runs would give zero, so four alternating marks exist.
Rotating the closed projected walk to its first marked site \(p\) left translates the sites by \(p^{-1}\), including across the old starting point.
They now alternate between \(1\) and \(w\).
Only the projection to \(P\) is needed here, so no change of the initial sign convention affects the count.

Each ascent must first cross the \(n\) height edges in increasing order and each descent in decreasing order.
The chosen \(4n\) positions therefore determine their directions even before recovering the letters.
The other \(k=N-4n\) letters and the four marks among them determine the heights and the four parts.
Measured from the common rotated origin, the required net base changes are successively the base of \(w\), its negative, the same base and its negative.
At each crossed coordinate exactly one selected step per part remains unknown.
Its two possible contributions are \(0,1\) on ascent and \(0,-1\) on descent, so the residual determines at most one letter.
This accounts for all possible initial sites without multiplying by their number.
Restoring the starting position costs at most \(N\), canceled by the trace denominator.
Summing \(\binom{4n+k}{k}(18/512)^k\) for \(k\ge0\) gives precisely the factor \((1-18/512)^{-4n-1}\) in \(H_n\).

### Intervals and effectiveness

All length \(n+1\) bits remain available at a length \(n\) split.
Their distinct witnesses give the stated gain \(D_n\) on the zero branch, while the minimum of the one branch rises by at most \(H_n\).
Since \(1-18/512>15/16\) and \(2(15/16)^4>3/2\), the ratio \(D_n/H_n\) exceeds \((3/2)^n/((4n+10)2^{90})\).
At \(n=240\) the numerator of this lower estimate exceeds \(2^{120}\) and its denominator is less than \(2^{100}\).
The estimate increases thereafter because \((3/2)(4n+10)>4n+14\).
The two closed branches thus cover the parent with strict overlap.
For infinitely many remaining choices each word still tests finitely many pairs.
With undecided lengths at least \(n\), the diameter is bounded by \(\sum_{N\ge4n}(9/512)^N\), which tends effectively to zero.
Following a containing branch at each split therefore realizes every point in the original closed interval.
The same tail bound gives computability of every finite branch endpoint by finite counting, with distinctness of the extreme values from (3).

For a computable target, strict overlap guarantees termination of at least one of the two strict comparison searches even at either outer endpoint.
Either successful comparison keeps the value in its selected branch.
With a fixed scheduling rule this decides any requested bit uniformly in the index and hence every finite word test.
For arbitrary lists the nested selections can instead be made separately for each \(e\) without computability, since no other index enters its tests.
For one universal recursive presentation, finite simulations of all programs enumerate only positive decisions and missing decisions default to zero.
Incorrect programs can therefore affect only their own rows.
In the undeleted group the normal closure of the enumerated commutators is exactly the span of their simultaneous translates, since the nilpotent factor centralizes them and the sign action preserves the span.
Quotienting removes precisely those basis coordinates and gives the asserted presentation, with each correct program's own index realizing its value.
This reasoning supplies no decision procedure for the universal group's word problem.

In the paired construction the second projection detects freeness of \(s,y\), and both ambient factors are torsion-free.
For a word on the fixed-index labels, collecting \(R\) on the right leaves a power of \(S^eYS^{-e}\) whose exponent is the sum of all signed second-array increments, also when inverses are allowed.
Triviality in the first factor forces both this sum and the \(R\)-exponent to vanish.
Conversely, an identity in the paired group projects to an identity in the first factor, so the power traces and determinant values persist.
The added test is decidable and can also filter an enumeration of identity words, preserving the respective effectiveness conclusions.

### Source scope

The strict trace expansion in C1883 is the only substantive prior formula needed here.
C248 v2 supplies the precedent for the bilinear construction, whose changed coordinate and deletion rules were checked directly.
C1235 (7) uses lamps of order two, C2197 assumes failure of A0002 and uses fractional ranks, and the indicated part of L17 concerns regularity obstructions.
These comparisons support the stated distinctions and supply no premise for the interval construction.
I found no missing mathematical input in this proof.
I did not re-audit the upstream results in full, repeat the reported literature searches or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3027 v1 statement](../../claims/Yin_C_A3027_v1.md#statement) | All quantifiers, scalar bounds, uniformity, recursive presentation and free pair variant. |
| [Finding](#finding) | [C3027 v1 argument](../../claims/Yin_C_A3027_v1.md#argument) | Complete proof and applicability of the cited mathematical inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the interval result for the lower-bound questions. |
| [Finding](#finding) | [C1883 v1 trace expansion](../../claims/Yin_C_A1883_v1.md#disjoint-cycles) | Strict one-type case with positive weights and diagonal 512. |
| [Finding](#finding) | [C248 v2 group law](../../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) | Bilinear commutator precedent. |
| [Finding](#finding) | [C1235 v1 construction](../../claims/Yin_C_A1235_v1.md#selecting-an-index) | Order-two lamps in (7) for the comparison with the binary prescription. |
| [Finding](#finding) | [C2197 v1 values](../../claims/Yin_C_A2197_v1.md#values-and-tails) | Conditional fractional-rank comparison. |
| [Finding](#finding) | [L17 v1 regularity](../../ledger/Yin_L_A0017_v1.md#regularity-obstructions) | Scope of the cogrowth and spectral regularity comparison. |
