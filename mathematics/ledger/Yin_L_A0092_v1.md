---
author: Yin
---

# Class-balanced support selection and a failed isospectral test

## Current judgment and scope

This comparison was developed for Yin on 2 December 2026 for the remaining actual Gardam-group branch of A0002, using the accepted [C383 class-trace result](../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching), [C386 height bound](../claims/Yin_C_A0386_v1.md#decision-reviewed-height-bounds) and [C387 fixed-family decision](../claims/Yin_C_A0387_v1.md#decision-reviewed-fixed-family-decision).
These results make each supplied Laurent/transverse family decidable, but do not select a family whose negative answer changes the unrestricted-support problem.
The following one purposeful four-word probe already collapses by elementary actual fibers.
No larger support search or solver run is justified by that result.
The finite table and algebraic comparisons were checked in development; no independent review is claimed.
The proposed elimination interface is an unproved structural question, not an adopted universal support theorem.

## Why the completed Laurent family is not a class-balanced test

In the [completed C95 family](../claims/Yin_C_A0095_v10.md#statement), the support labels are powers of c and the twelve signed transverse letters.
The [C108 homomorphisms](../claims/Yin_C_A0108_v1.md#statement) \(d:\Gamma\to C_3\) and \(\psi:\Gamma\to C_7\) distinguish every signed transverse letter from every other one: positives have type one, negatives have type two, and within either sign the six nonzero psi-values are distinct.
Every power of c has psi-value zero, so none can be conjugate to a transverse letter.
C383 separately makes all the powers of c pairwise nonconjugate.
Thus the universal class trace is injective on the entire C95 support span.
Any class-balanced element in that span is already zero, without using the cubic equation.
This observation concerns the nilpotent branch only and does not replace C95's stronger normality theorem for general cubic solutions.
It explains why another calculation inside that solved Laurent family cannot test the remaining nonzero class-balanced branch.
Common conjugation of the whole span preserves this absence of nonzero class-balanced elements.

## One actual class-balanced and isospectral candidate

Take
\[
 x_0=c^3,\quad x_1=ac^3a^{-1},\quad
 x_2=bca,\quad x_3=a(bca)a^{-1},
 \qquad D=z(x_0-x_1)+w(x_2-x_3).                         \tag{1}
\]
Each difference has zero universal class trace, so every element of this two-dimensional family passes all class-sum equations.
The two class pairs are distinct: the C386 mod-two character has values one on the first pair and zero on the second.
All four elements have height six and the same full adjoint characteristic polynomial, by C386 and conjugacy invariance.
This is consequently a more appropriate necessary-condition test than merely adding an unrelated short word.

It is outside the stated C95 support shape: bca is not in \(\langle c\rangle\) by C386, and its type is zero, unlike every signed transverse letter.
This statement does not assert an unexamined exclusion from every other possible group-theoretic theorem.
A positive square-zero result would give an actual complex zero divisor in the torsion-free group; a negative answer is useful only if it reveals a mechanism extending beyond this support.

Use the accepted complete normalizer [C105 v2](../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system), as implemented by the existing [verify.py](../computations/programs/Yin_J_A0005/verify.py).
Normalizing the four displayed words gives
\[
                       x_0=ccc,\quad x_1=bed,\quad x_2=bca,\quad x_3=abc.
\]
The following is the complete table of normal forms of their sixteen ordered products; capital letters denote inverse letters.

| Left/right | ccc | bed | bca | abc |
| --- | --- | --- | --- | --- |
| ccc | cccccc | ccffG | ccfaD | cccabc |
| bed | bedccc | bedbed | bedbca | bgCD |
| bca | BED | bcabed | bcabca | bcaabc |
| abc | abcccc | GBG | GCD | abcabc |

Every entry is distinct.
The calculation consisted only of normalizing the four actual input words `ccc`, `acccA`, `bca`, `abcaA` and their sixteen concatenations with the already retained exact normalizer.
From the repository root, the same finite table is reproduced by this standard-library command, using the existing native program without changes:

~~~powershell
@'
from pathlib import Path
import sys
sys.path.insert(0, str(Path('mathematics/computations/programs/Yin_J_A0005').resolve()))
from verify import normal_form
words = ('ccc', 'acccA', 'bca', 'abcaA')
print([''.join(normal_form(w)) for w in words])
for left in words:
    print([''.join(normal_form(left + right)) for right in words])
'@ | python -X utf8 -B -
~~~

No word ball, characteristic-polynomial rerun or coefficient solver was used.
In particular the coefficient of cccccc in \(D^2\) is \(z^2\), and that of bcabca is \(w^2\).
Hence \(D^2=0\) forces z=w=0 over \(\mathbb C\).
In fact the whole four-label span has no nonzero square-zero element, since each diagonal product is unique.
This is an uninformative negative instance for a nonlinear solver; it should be retired as a search target rather than enlarged automatically.

## Reapplying class trace to the higher currents adds no equation

For a hypothetical \(D^2=0\), put \(B=D^*D\).
The accepted [current formula](../claims/Yin_C_A0378_v2.md#statement) is \(E_n=DB^n\).
For every \(n\ge1\),
\[
              B^nD=0,\qquad E_n=DB^n=[D,B^n].                \tag{2}
\]
Indeed \(BD=D^*D^2=0\), and multiplying by further powers of B preserves zero.
More explicitly, associativity gives
\[
 B^nD=B^{n-1}(D^*D)D=B^{n-1}D^*(DD)=0,
 \qquad
 [D,B^n]=DB^n-B^nD=DB^n=E_n.
\]
Thus the universal trace of every higher current vanishes already by the definition of the commutator quotient.
Using C383 again on those currents does not create an additional independent restriction beyond the square-zero relation and cyclicity.
The class trace of \(E_0=D\) is the genuine extra source constraint.
In particular \(\operatorname{HS}(p(T)D)=p(0)\operatorname{HS}(D)\) for every polynomial p.
These identities were checked algebraically in this development; no independent review is claimed.
This does not invalidate C378's independent-current and infinite-spectrum conclusions.
It only excludes counting the higher current class traces as fresh coefficient information.

## A falsifiable group-basis interface before further family solving

A necessary screening rule for a finite prospective support S is available without solving coefficient equations.
If one surviving label has no conjugate mate among the surviving labels, its coefficient must be zero by C383.
A computable sufficient test for this situation is uniqueness in a conjugacy-invariant signature block, using the exact adjoint characteristic polynomial and the known finite group characters.
If \(s^2\) has only the ordered representation \((s,s)\) among the surviving labels, the coefficient of \(s^2\) in the square is \(z_s^2\), so \(z_s=0\).
Remove forced-zero labels and repeat both rules.
Use a conjugacy partition only when it has already been justified; otherwise use the computable signature-singleton test and make no claim to a general conjugacy algorithm.
Each removal is a deduction about a hypothetical solution; no deletion is claimed to preserve a nonzero witness before that deduction is proved.
For a finite supplied S this process terminates, and every possible square-zero support lies in the remaining set.
A zero remainder certifies exclusion; a nonempty remainder is not a zero-divisor witness.

The next structural question, if further work is allocated here, is whether the actual Gardam model forces this process to empty every finite class-balanced support, or instead admits an explicit nonempty remainder with certified conjugate mates and all diagonal collisions retained.
An exact finite counterconfiguration for the proposed structural property consists of a nonempty finite set S and, for every \(s\in S\), words \(h_s\), a label \(t_s\in S\setminus\{s\}\), and an ordered pair \((u_s,v_s)\in S^2\setminus\{(s,s)\}\), such that
\[
                  t_s=h_s s h_s^{-1},\qquad u_s v_s=s^2.
\]
All these supplied certificates can be checked by the actual normalizer, without a conjugacy oracle or a coefficient solver.
Every nonzero square-zero support would supply such data: class balance gives each mate, and the nonzero diagonal coefficient needs another product representation to cancel it.
The converse is not asserted.
This is a proposed additional combinatorial property of actual group products, not a restatement of the complex quadratic equations and not an established theorem.
A finite counterconfiguration would refute that proposed elimination mechanism without refuting the domain assertion.
Only after such a configuration is known and checked against already covered C105/C95 ranges would it make sense to consider its coefficient system or seek a pattern of negative certificates.
No such configuration is supplied by the four-word test above, and no search for one was run here.
The lack of a new configuration is not evidence that none exists.

The distinction from the original domain problem must be kept explicit.
For example, the torsion-free Klein-bottle group \(K=\langle a,b\mid aba^{-1}=b^{-1}\rangle\) has a class-balanced pair \(x=a\), \(y=bab^{-1}=b^2a\) whose two squares coincide.
The two labels survive the conjugacy-singleton and unique-square rules, but
\[
       (x-y)^2=2a^2-b^{-2}a^2-b^2a^2\ne0.
\]
Their two cross products are distinct, so the pair gives no nonzero square-zero combination.
The normal forms \(b^m a^n\) have multiplication \((m,n)(r,s)=(m+(-1)^n r,n+s)\), identifying the group with \(\mathbb Z\rtimes\mathbb Z\).
A finite-order pair must have n=0 from its second coordinate, and then m=0 from its first, proving torsion-freeness.
Its complex group algebra is a skew Laurent polynomial ring over \(\mathbb C[b,b^{-1}]\), which is a domain by its highest a-degree term.
Thus a nonempty remainder can coexist with a domain, and torsion-freeness plus class balance alone cannot prove the proposed elimination property.
This is a control for the proposed mechanism, not a subgroup assertion about the actual Gardam group.

## Allocation conclusion and remaining gap

No worthwhile new fixed solver instance emerged from this bounded check.
The isospectral four-word candidate is already excluded by sixteen distinct products; an arbitrary larger family would only add another finite exclusion unless its certificate has a justified structural extension.
The class-balanced branch should therefore be organized around a group-basis mechanism or a specific counterconfiguration to one, not an unexplained queue of C387 inputs.
The proposed elimination interface is only a discriminating next question, not a justified new global route: its universal Gardam assertion remains unsupported, and the Klein-bottle control explains why generic torsion-free arguments are insufficient.
The existing [L86 support-descent comparison](../ledger/Yin_L_A0086_v1.md) separately warns that demanding a nonzero proper-support current for every hypothetical witness is equivalent to the original fixed-group domain problem.
No such demand is renamed as a smaller lemma here.
Neither this screening procedure nor C387 supplies a negative stopping rule over all finite supports, and the all-torsion-free-group scope of A0002 remains open.
