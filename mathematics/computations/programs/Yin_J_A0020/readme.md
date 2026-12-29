---
author: Yin
---

# Exact coefficients of the two walks from integer return counts

## Question and scope

When do the three finite comparisons in [C2258](../../../claims/Yin_C_A2258_v1.md#tests) first succeed on small inputs?
I tested the exact series of [C2260 (4)–(5)](../../../claims/Yin_C_A2260_v1.md#computation-at-the-two-original-column-counts) for [A0009 v4](../../../tasks/Yin_T_A0009_v4.md#contract).
The comparison at the fixed translation uses \(-[e^*(I-Z^*Z)^{l+1}e]_\beta\) and \(+[x^*(I-YY^*)^l x]_\beta\).
The opposite signs matter even at the first step.

## Files

| File | Role |
| --- | --- |
| [walks.py](walks.py) | Compute \(a_l,v_l,S_l\) from a list of integer counts, compare with the exact thresholds and report first passages. |
| [verify.py](verify.py) | Check both marked words by direct free reduction in a small model, compare the projection cases by a second recurrence and check the cyclic input by binomial expansion. |

## Reproduction

Run the following commands at the repository root with Python 3.10 or later.
I used Python 3.14.3 and the standard library.
All calculations use integers or rational numbers.
The programs print their results and require no saved inputs or random choices.

```text
python -B mathematics/computations/programs/Yin_J_A0020/walks.py
python -B mathematics/computations/programs/Yin_J_A0020/verify.py
python -B mathematics/computations/programs/Yin_J_A0020/walks.py --table 1 0 0 0
```

Supply \(C_0=n\) followed by \(C_q=\mathrm t((9I-B^*B)^q)\) for \(1\le q\le h\) to evaluate another example through time \(h-1\).
Here \(\mathrm t\) is the summed matrix trace over the canonical group trace.
The last command takes \(B=[3]\).
It gives \(a_0=v_0=3/256\), \(a_1=297/16384\) and \(v_1=369/32768\).
The input checks do not determine whether an arbitrary list comes from an admissible matrix.

## Integer recurrence

Use \(m,j,N\) from C2258 and \(F\) from C2260.
For \(H(z)=F(9mz)\) we have \(H_0=1\) and
\[
           H_q=m^{q-1}\big((m-3n)9^q+3C_q\big)\qquad(q\ge1).
\]
For \(i=j,N\) form \(\Phi=m-(m-i)/H\) and \(U=z\Phi(U)\).
Substitution in C2260 (1) gives
\[
 F_{i/m}(9m^2z)=1+\frac mi(H(U)-1).
\]
Starting from \(W_{0,0}=1\), \(W_{q,0}=0\) for \(q>0\), the program computes
\[
 W_{q,b}=[z^q]U^b
        =\sum_{t=0}^{q-b}\Phi_t W_{q-1,t+b-1}\quad(1\le b\le q).
\]
It then multiplies the two series in C2260 (5) by their denominators to recover the readings in ascending degree.
At degree \(q\) the common denominator used for the readings is \((9m^2)^q\).
The divisions required to give integers are checked at runtime.
The triangular recurrence uses \(O(h^3)\) integer operations, with growing operand lengths.

For a padded Gram matrix equal to \(\alpha\) times a projection of normalized trace \(p\), the second calculation uses \(c=i/m\) and \(d=d_i\).
Inserting \(F(z)=(1-p)/(1-z)+p/(1-(1-\alpha)z)\) in C2260 (1) gives
\[
             (1-z)d(1-cd)=z\alpha(p-cd)(1-d).
\]
The verifier solves this quadratic coefficient by coefficient starting from \(d(0)=0\).
The separate direct check uses \(m=4,T=[1],j=1\) in [C2254 v2](../../../claims/Yin_C_A2254_v2.md#a-rational-choice-of-columns).
It multiplies words in the free letters before the embedding into two generators, at times \(0,1,2\) for both translations.

## Results and limits

The columns record the first \(L\) with \(S_L>1/3\), the first \(l\) with \(a_l<1/(9m^2N)\) and the first **degree** \(K\) with \(\theta_K>N+1/2\).
A dash means no witness in the indicated run, which checks degrees \(1\) through one more than the last time.

| Input | Last time | First \(L\) | First \(l\) | First \(K\) |
| --- | --- | --- | --- | --- |
| \(B=[3]\) | 271 | 34 | 271 | 1 |
| \(B=\operatorname{diag}(3,0)\) | 31 | — | — | — |
| \(B=[1-b]\) with \(b\) generating \(\mathbb Z\) | 95 | — | — | 27 |
| \(B=[1+b]\) with \(b\) generating the group of order two | 383 | 244 | — | — |

The two coefficient calculations agreed at every checked time in all three projection cases.
In the first case the free projection lower edge \((\sqrt{42}-\sqrt{26})^2/256>1/144\) from [C2257](../../../claims/Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) gives \(a_{k-1}\le(143/144)^k\).
The verifier uses the first \(k\) with \(4608(143/144)^k<1\), namely 1211, as a search bound.
For the infinite cyclic example the constant term of \((7+b+b^{-1})^k\) agreed with the walk recurrence at each input degree.
The last case has nullity \(1/2\) and lies outside both torsion-free classes.
These checks supply finite examples only.
No proof or independent review of the Claims depends on the program.
