---
author: Yin
---

# DoS: Which transformations can reduce a general cubic witness?

## Question and reused scope

The contract of [A0002](../tasks/Yin_T_A0002_v1.md#contract) concerns every torsion-free discrete group and every finite pair of complex group-ring elements.
The accepted [fixed-group equivalence](../claims/Yin_C_A0095_v1.md#statement) replaces it by the assertion that every finite \(D\) satisfying \(\operatorname{ad}_D^3(D^*)=0\) is normal, still in every such group.
The accepted [Laurent-family theorem](../claims/Yin_C_A0095_v10.md#decision-reviewed-full-laurent-family) now covers every \(P(c)+W\) in the stated Gardam group, with arbitrary finite Laurent \(P\) and \(W\) in the twelve fixed transverse letters.
It does not place an arbitrary witness in that family.

The bounded question here is whether mixing a witness with its adjoint supplies such a normalization, and which remaining legal mechanism could actually lower support.
The short trace calculation below is a new proof development, not an independent review.
The polynomial-current comparison reuses the expressly unreviewed development [L63](../ledger/Yin_L_A0063_v1.md#the-exact-serre-to-current-interface) at its stated finite-tracial-algebra scope.
No new literature result, group embedding or native computation is assumed.

## Exact obstruction to affine mixing with the adjoint

Work in a finite von Neumann algebra with a faithful tracial state \(\tau\), in particular the group von Neumann algebra of any discrete group.
Put
\[
 H=[D,D^*]=H^*,\qquad
 E_D=[D,[D,H]],\qquad Q=[D,[D^*,H]].
\]
Assume \(E_D=0\) and \(H\ne0\).
Then, for arbitrary complex scalars \(\alpha,\beta,\gamma\), the element
\[
                         F=\alpha D+\beta D^*+\gamma
\]
is both nonnormal and a solution of \(E_F=0\) if and only if
\[
 (\alpha\ne0,\ \beta=0)\quad\hbox{or}\quad
 (\alpha=0,\ \beta\ne0).
\]
Thus a genuine mixture of \(D\) and \(D^*\) cannot preserve both requirements.

First set \(A=[H,D]\), so \(A^*=[D^*,H]\).
Traciality gives
\[
 \tau(HQ)=\tau\bigl(H[D,A^*]\bigr)
         =\tau\bigl((HD-DH)A^*\bigr)
         =\tau(AA^*).
\]
If \(Q=0\), faithfulness forces \(A=0\).
But a second cyclic rearrangement gives
\[
 \tau(H^2)=\tau\bigl(H(DD^*-D^*D)\bigr)
          =\tau\bigl(D^*(HD-DH)\bigr)=\tau(D^*A)=0,
\]
and then \(H=0\), a contradiction.
Therefore \(Q\ne0\).
This implication uses no cubic hypothesis.

Now put \(\kappa=|\alpha|^2-|\beta|^2\).
The scalar \(\gamma\) contributes to neither commutator, and direct expansion gives
\[
                         H_F=\kappa H.
\]
Taking adjoints of \(E_D=0\) gives \([D^*,[D^*,H]]=0\).
The Jacobi identity gives
\[
 [D,[D^*,H]]-[D^*,[D,H]]=[[D,D^*],H]=[H,H]=0.
\]
Consequently
\[
\begin{split}
 E_F&=[F,[F,H_F]]\\
 &=\kappa\bigl(\alpha^2[D,[D,H]]
       +2\alpha\beta[D,[D^*,H]]
       +\beta^2[D^*,[D^*,H]]\bigr)\\
 &=2\alpha\beta\kappa Q.
\end{split}
\]
Because \(H\) and \(Q\) are nonzero, nonnormality requires \(\kappa\ne0\), while the cubic equation then requires \(\alpha\beta=0\).
These are exactly the two stated cases.
If \(|\alpha|=|\beta|\), the mixture is normal and has discarded the obstruction.
If \(\alpha\beta\ne0\) and \(|\alpha|\ne|\beta|\), it remains nonnormal but fails the cubic equation.
The common-adjoint-scalar conclusion in C95 v10 therefore cannot be imposed on an arbitrary witness by this mixing operation.
This result is conditional on a nonnormal witness; it constructs no such witness in a torsion-free scalar group algebra.

## What the legal elementary operations do and do not give

Nonzero complex scaling and scalar translation preserve the cubic relation and nonnormality:
\[
 H_{\alpha D+\gamma}=|\alpha|^2H_D,
 \qquad E_{\alpha D+\gamma}=\alpha^2|\alpha|^2E_D.
\]
Taking the adjoint gives \(H_{D^*}=-H_D\) and \(E_{D^*}=-E_D^*\).
Unitary conjugation gives \(H_{UDU^*}=UH_DU^*\) and \(E_{UDU^*}=UE_DU^*\).
When using it inside a scalar finite group ring, the unitary and the resulting expression must actually lie in that ring; an arbitrary von Neumann algebra unitary does not supply finite support.
Conjugation by a group element always meets that requirement and permutes the support.
Group isomorphisms, injective group homomorphisms into a torsion-free target, and unitary character twists induce the corresponding injective star maps and preserve both equations and nonvanishing.
Their existence and any required target support restriction must be proved, not inferred from the formulas.

Restricting to group-element conjugations, injective group maps, character twists, adjoints, and scalar affine changes, these operations only relabel or invert nonidentity support, rescale its coefficients, and remove an identity coefficient.
Conjugation by a more general finite group-ring unitary is legal if one is actually supplied, but no such unitary with a controlled support-reducing effect is supplied by the existing results.
In particular, a witness minimal in support size may be assumed to have zero identity coefficient, but cannot be translated so that an arbitrary chosen support label becomes the identity using these formulas.
Arbitrary nonunitary similarity does not intertwine the genuine adjoint and has no such covariance formula.
Subtracting a nonconstant cyclic polynomial is likewise not scalar translation.
The [actual peeling criteria](../claims/Yin_C_A0095_v2.md#a-separated-singleton-top-layer) obtain a permitted deletion only after proving the required commutator equations; they do not authorize a general cyclic subtraction.

For a concrete control on left multiplication, let \(a,b\) freely generate a free group and take the normal element \(D=1+a\).
Its left translate is \(Z=b+ba\), and
\[
                 H_Z=bab^{-1}+ba^{-1}b^{-1}-a-a^{-1}\ne0.
\]
Moreover the coefficient of \(b^3a^{-1}b^{-1}\) in \(E_Z\) is one.
It comes from the summand \(Z^3Z^*\), choosing \(b\) in all three unstarred positions and \(a^{-1}b^{-1}\) in the starred position.
If the starred position occurs earlier, its terminal \(b^{-1}\) cancels the leading \(b\) of the following factor, leaving no negative \(b\); within \(Z^3Z^*\), any other choice either introduces a positive \(a\) or removes the required negative \(a\).
Free reduction therefore proves the claimed coefficient without a support sample or a matrix substitution.
Taking adjoints provides the corresponding failure for right multiplication.
This is a failure of a proposed preservation operation, not a counterexample to normality of cubic solutions.

## The polynomial-current route is legal, but its support reduction is missing

The affine-mixing obstruction does not rule out all nonlinear transformations.
The current identities in [L63](../ledger/Yin_L_A0063_v1.md#the-exact-serre-to-current-interface) give a genuinely different candidate.
Retain their notation
\[
 T_D=\tfrac12\operatorname{ad}_H,
 \qquad E_n=T_D^nD,
 \qquad [E_i,E_j]=0,
 \qquad [E_i,E_j^*]=H_{i+j+1},
 \qquad [H_m,E_j]=2E_{m+j}.
\]
For a finite polynomial \(p(t)=\sum_i a_it^i\), put \(F=p(T_D)D\).
It belongs to the same finite scalar group algebra if \(D\) does.
The current relations give
\[
 H_F=\sum_{i,j}a_i\overline{a_j}H_{i+j+1},
 \qquad [F,H_F]=-2\sum_{k,i,j}a_ka_i\overline{a_j}E_{k+i+j+1}.
\]
Every term in the last sum commutes with \(F\), so \(E_F=[F,[F,H_F]]=0\).
This conclusion follows from the indicated current identities, not from arbitrary polynomial functional calculus in \(D\).

The nonnegative spectral measure \(\mu_D\) for \(T_D\) at the vector \(D\) and the [moment identities in L63](../ledger/Yin_L_A0063_v1.md#a-positive-quadratic-form-and-its-moment-identities) give
\[
 \tau(H_F^2)=2\int_{[0,\infty)}t\,|p(t)|^4\,d\mu_D(t).
\]
Indeed \(\tau(H_mH_n)=2\int t^{m+n-1}\,d\mu_D(t)\), and inserting the displayed formula for \(H_F\) yields this equality term by term.
Thus nonnormality is retained exactly when \(p\) does not vanish \(t\,d\mu_D(t)\)-almost everywhere.
For \(p(t)=t^n\), it is retained whenever \(D\) is nonnormal.
The underlying L63 identities and source applicability remain at their original development status; this draft is not an independent acceptance of them.

A precise first support-reduction target is now available.
For a hypothetical minimal nonnormal witness with support \(S\), deleting original support labels without introducing replacements would require a finite polynomial \(p\) for which
\[
 \operatorname{supp}(p(T_D)D)\subsetneq S,
 \qquad \int t|p(t)|^4\,d\mu_D(t)>0.
\]
Cancelling one coefficient of \(D\) is insufficient: every coefficient introduced outside \(S\) must also vanish.
An iterate \(T_D^nD\) is a sum of products of at most \(2n+1\) original support or inverse-support factors, so finite support alone supplies no bound or cancellation of that exterior support.
Neither the spectral positivity nor the known return classification supplies this support lemma for arbitrary \(D\).

There is an exact finite-matrix control explaining why purely tracial reasoning cannot establish the missing step.
For \(D=e_{12}\in M_2(\mathbb C)\), one has \(D^2=0\), \(H=\operatorname{diag}(1,-1)\), and \(T_DD=D\).
Consequently every polynomial current is \(p(T_D)D=p(1)D\): it either retains the same nonnormal direction or becomes zero.
This is not a scalar torsion-free group-ring counterexample.
It shows that a successful support-reducing argument must use an additional scalar group-support property absent from the general finite-tracial current identities.

## Consequence for the research allocation

Increasing the cyclic degree in the completed Gardam family supplies no further cases inside that family and no normalization of an arbitrary witness.
Affine adjoint mixing is now ruled out as that normalization mechanism by the exact calculation above.
The explicitly supplied support relabellings give no support contraction beyond removing the identity coefficient; a further deletion requires a separately proved peeling theorem or another actual operation.
The existing polynomial-current route supplies a legal candidate operation, but its first unproved step is the simultaneous exterior-support cancellation with nonzero positive spectral mass just stated.
That is a substantive group-support question; it should be addressed before commissioning any larger fixed alphabet or nonlinear coefficient solver for the Gardam model.

Even a support-reduction theorem for every finite element of this fixed Gardam group would settle only that group's domain assertion.
The all-group contract additionally requires either a uniform argument valid for every torsion-free group or an actual transfer taking each hypothetical witness into a proved scalar setting while preserving the genuine adjoint, finite support and nonnormality.
No such transfer to the Gardam group or its controlled Laurent family is present in the reused results.
A passage into matrices does not supply it: the completed theorem is scalar, whereas nonnormal square-zero matrices already satisfy the cubic relation.
This bounded investigation therefore recommends stopping cyclic-degree enlargement, retaining the completed family, and treating the stated support-reduction lemma or another genuinely all-group input as the next gate for renewed normality research.
