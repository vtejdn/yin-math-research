---
author: Yin
---

# Weighted geometric sums and the two word conditions

## Finding

At 2026-12-25T05:19 UTC an isolated agent for Yin independently checked the full [initial proposal of C1871](../../claims/Yin_C_A1871_v1.md#decision-initial) dated 2026-12-25T05:17 UTC.
The reviewer had no role in development and received the fixed proposal, mathematical prerequisites, cited comparisons and applicable rules without development dialogue, defenses or prior findings on the submission.
The statement and proof pass at the stated scope, including the endpoints and the counterexample.
The [initial C1870](../../claims/Yin_C_A1870_v1.md#decision-initial) was open in the supplied inputs, so I verified its argument at the uses below.
This finding covers neither the other assertions of C1870 nor completion of either Task.

### Expansions and logarithms

For the geometric sum, \(P(A)(I-A)=I-Z\) gives \(U(A)=A\) and \(\ell(P(A))=0\) since \(A,Z\) are Haar.
For a selfadjoint contraction \(E\in N\) commuting with \(B=Y\) or \(Y^{-1}\), the two root values \(I\pm E\) are positive.
In [C1870's evaluation](../../claims/Yin_C_A1870_v1.md#evaluation-at-homogeneous-unitaries), \(|I+EB|\ge |I-B^2|/2=|I-Z|/2\).
In scalar coordinates this follows by minimizing \(|1+x e^{it}|\) over real \(x\), giving \(|\sin t|\).
The same lower bound holds with \(rE\) for \(0\le r\le1\).
For \(r<1\) every term of the logarithmic derivative has nonidentity degree, as \(B\) has infinite order in the grading.
The zero initial logarithm thus persists to the boundary by the integrable Haar bound and norm convergence on the cuts.

With \(E=C\) in the first case, \(V(w)=w(w+C)(I+Cw)^{-1}\) gives degrees \(y^j b\), \(j\ge0\), after multiplication by \(A^*\).
If \(C^2=I\) only degree \(b\) remains.
In the second case \(D=C^{-1}\in N\) is a selfadjoint contraction, so the preceding evaluation applies with \(E=D,\ B=Y^{-1}\).
The factor \(CY\) in \(Q(Y)=CY(I+DY^{-1})\) preserves the lower bound and contributes exactly \(\tau\log|C|\).
The reciprocal expression for \(V\) follows by dividing both \(Y+C\) and \(I+CY\) by \(CY\) in their commuting algebra.
The scalar identity
\[
 |1+x w|^2-|x+w|^2=(1-x^2)(1-|w|^2)
\]
gives contractions for \(w=rY^{-1}\) by joint calculus and a unitary quotient in the limit, including spectral values \(x=\pm1\).
The lower bound gives norm convergence on each cut \(|I-Z|\ge\epsilon>0\), and the trace of the complement tends to zero as \(\epsilon\downarrow0\), giving \(L^2\) convergence.
The term of order \(j\ge0\) between \(Y\) and \(A^*\) has degree \(y^{1-j}a^{-1}=y^{-j}b\).
For either expansion the word test kills every positive moment term by term inside the disk.
Telescoping each fixed power of contractions passes the vanishing to \(W\), whose unitarity then gives Haar law.

### Singular values

The ordered identity \((I-W)A Q(Y)=(I-A)T\) follows from \(V(Y)Q(Y)=Q(Y)-(I-Z)\).
It requires no interchange of \(C\) and \(A\).
The Haar logarithms of \(I-W,I-A\) vanish, so multiplicativity gives the claimed finite logarithm and injectivity.
On \(|I-Z|\ge s\), the map \(A Q(Y)\) is bounded below by \(s/2\).
It carries the singular subspace up to \(h\) in this cut onto a closed subspace of equal trace dimension on which \(I-W\) has norm at most \(4h/s\).
Projection onto the corresponding spectral subspace of \(|I-W|\) is injective there, since every nonzero vector in its orthogonal complement strictly exceeds the threshold in norm ratio.
The Haar chord bound gives \(F_T(h)\le s/2+2h/s\), including the discarded cut.
Take \(s=2\sqrt h\) for \(h>0\) and use injectivity at zero.
When \(d>0\), the joint scalar bound \(|1+c e^{it}|\ge||c|-1|\) gives the same argument globally at threshold \(2h/d\), hence \(F_T(h)\le h/d\).

### Order and scalar cases

If \(z\) acted trivially then both generators would be increasing bijections of finite order and would act trivially.
On an orbit where the central element moves right, both generators move right.
The inequality \(ba\le a\) throughout that orbit would imply \(y^2\le a^2<a^p\), using \(p>2\).
Thus some point moves right under \(b\), hence under every \(y^j b\) with \(j\ge0\) and every nonempty product of these letters.
For the second test, the letters move the designated point weakly left, strictly for \(j>0\).
Strict motion persists under composition with the other increasing letters, leaving only positive powers of \(b\) to check.
In the fixed point case of the introduction the first test itself gives infinite order of \(b\) after orienting the order.

For the presentation the basis matrix has determinant \(1/\sin\theta>0\) and intertwines rotation through \(\theta\) with \(M\).
Its increasing angular lift commutes with the half-turn because a half-circle of rays maps to a half-circle.
The conjugated translation therefore has displacement strictly between zero and \(\pi\) and its \(p\)-th power translates by \(\pi\).
This selects the value zero for \(a(-\pi/2)\) and gives \(b(0)=0\), while the integer homomorphism sends \(b\) to \(p-2\).
For \(p=3\), right multiplication by \(a\) gives the stated \(T\) and conjugates the squared modulus unitarily.
In the cyclic example all \(y^j b\) with \(j\ge0\) have positive exponent and \(b^2 y^{-1}b=1\).
The roots \((3\pm i\sqrt7)/4\) have modulus one, giving zero logarithm in place of \(\log(3/2)\).

### Source scope

The source checks pass at the invoked scope.
The [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) uses [HS07, Lemma 2.3 and Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) for a finite algebra with faithful normal tracial state, exactly the normalized matrix setting here.
I relied on that inspected input without reauditing the source proof.
The [trace differentiation in C1863](../../claims/Yin_C_A1863_v1.md#the-logarithm) works on compact invertible radial intervals by uniform approximation of the derivative.
The [Haar integral in C1491](../../claims/Yin_C_A1491_v2.md#extreme-products) uses only the spectral law and its radial majorant.
The second marking of [C1862](../../claims/Yin_C_A1862_v1.md#statement) excludes \(\alpha=\beta\), and [C9 v9](../../claims/Yin_C_A0009_v9.md#reductions-and-the-factored-eight-cycle-case) gives the signed comparison in its torsion-free setting.
Both are comparisons only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1871 statement](../../claims/Yin_C_A1871_v1.md#statement) | All three alternatives, both bounds, the order tests, the presentation and the scalar consequences. |
| [Finding](#finding) | [C1871 argument](../../claims/Yin_C_A1871_v1.md#argument) | Whole proof including the reciprocal boundary limit, ordered products, angular lift and cyclic example. |
| [Finding](#finding) | [C1870 initial](../../claims/Yin_C_A1870_v1.md#decision-initial) | Homogeneous evaluations for the geometric and linear polynomials, Haar law, factorization and singular subspace comparison as used here. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity and the logarithmic unit criterion with normalized trace. |
