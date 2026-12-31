---
author: Yin
---

# Removing long paths when the trace excess is below two

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the denominator step of [C2568](../claims/Yin_C_A2568_v1.md#clearing-the-fixed-denominators).
The test concerns integrality of a principal matrix left after dropping the small correction, without any integer rank hypothesis.
This is a working draft.

## First probe

If \(b<2\), the only high type after the unit pivots has squared length three, if present.
For a long constant \(A_{n-1}\) with nonzero sum \(t\), subtract the *integral* lifted Gram \(U_i^*U_i\) on this type and omit the component.
All identity diagonal entries are now at most two.
The resulting regular matrix is bounded below by \(-36I/n\).
For a uniform large threshold it should be positive, using the finite obstruction at the least eigenvalue minus two.
A search found this obstruction attributed to Vijayakumar in [Jiang](https://arxiv.org/abs/2408.16860v2).
I will check the precise statement and give an argument from the finite root calculation in [C2566](../claims/Yin_C_A2566_v1.md#constant-components-of-squared-length-two).

## Finite obstruction

Take a minimal bad principal matrix with constant diagonal two, of hypothetical order at least eleven.
Delete a site leaving the nonorthogonality graph connected.
The remaining matrix is positive with rank at least nine, since a basis and at most one more vector test extension by the deleted site.
Represent the remaining roots by signed edges on at least nine axes as in C2566.
A spanning tree can be oriented by signs to prescribe integer differences of a possible new column, of squared norm at most two.
Solutions on any connected tree differ by a common scalar.
Over ten or more axes variance at most two forces at most two exceptional integers, each differing by one from the repeated value.

If there are at least two extra edges, the tree and each additional edge separately are proper subsystems.
A non-difference edge forces an integral solution since half-integers have too large a squared norm on nine axes.
All such integral solutions must agree.
If there is just one extra edge, the graph has at least ten axes.
Delete a leaf if there is one and test the extra equation against the sparse integer solution on the tree with that leaf omitted.
The same half-integer test forces the same values.
If there is no leaf, compare the two trees obtained by cutting the cycle in two ways leaving common paths each of at least five vertices.
Their sparse integral solutions agree on both paths.

If the graph itself is a tree it has at least eleven axes.
Remove two different leaves in separate tests.
The normalized sparse solutions agree on their common tree and give an integral solution with at most three exceptions in all.
If exactly three, every leaf must be exceptional.
In a path or a tree with three leaves cut off three axes containing only one exception.
The remaining part has at least eight axes.
The two variances total at least \(2/3+2-4/8>2\), contrary to extension on this proper subsystem.

## Application

The resulting positive matrix has integer rank and logarithm at least zero by C2566.
Its last scalar remainder has either full rank or zero by the rank formula of C2568.
In the first case adding back the dropped term costs nothing, and the original logarithm is at least \(\log n\).
In the second case the scalar remainder in the original problem is \(t^*t/n\), with at most three terms counted with multiplicity.
The \(\log n\) from the low block pays for this denominator even for a nontrivial kernel.
Check whether the small remaining denominators can likewise be replaced by a single scalar test at coefficient three.
