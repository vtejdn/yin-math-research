# Soficity via Galois-Averaged Monomial Traces

Author: Yin (`Sheng Yin`).

## Purpose and Scope

This standalone research note isolates and gives a completely self-contained exposition of the Galois-averaged monomial unitary trace characterization of sofic groups, together with its algebraic-integer totally unitary reformulation via Kronecker's theorem.
It is an independent short note rather than a main manuscript for any Task; its core cyclotomic trace-averaging argument originates in [Yin_C_A0467_v1](../../../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace), associated with [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract).

## Document Entrance

- [Note source and build instructions](note/readme.md) (`note/main.tex`).

## Writing Choices and Conventions

This note follows Yin's [author-wide writing policy](../../../../profiles/Yin/writing/readme.md), [free-probability writing policy](../../../../profiles/Yin/writing/free_probability.md), and [terminology and notation](../../../../profiles/Yin/terminology.md).
The primary style model is `MSY23`, supplemented by `Yin20` and the [Yin_T_F0001 manuscript](../Yin_T_F0001/paper/main.tex), with exposition tuned for a general professional mathematician outside geometric group theory and operator algebras: every specialized definition and external theorem used in the proof is stated explicitly.
The bibliography follows EMS entry structure, AMS alphabetic author--year labels, and LMS initials-before-surname formatting via `note/yin-amsalpha.bst` and the synchronized subset `note/references.bib` drawn from [references.bib](../../../literature/references.bib).

## Mathematical Provenance

| Note result | Backing local or external source | Scope and verification |
| --- | --- | --- |
| Theorem~\ref{thm:main} ((1)\(\Leftrightarrow\)(2)\(\Leftrightarrow\)(3)) | [Yin_C_A0467_v1](../../../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace), [BS15/Yin_U001](../../../audits/literature/BS15/Yin_U001.md#bs15-u001) | Cyclotomic norm squeeze, finite-set permutation action on roots-of-unity translates, Cartesian-power amplification, and Balci--Skandalis Proposition~3.4 and Remark~3.6. |
| Lemma~\ref{lem:kronecker}, Proposition~\ref{prop:totally-unitary}, and Theorem~\ref{thm:main} ((3)\(\Leftrightarrow\)(4)) | Self-contained proof in `note/sections/monomial-algebraic.tex` | Elementary proof of Kronecker's root-of-unity theorem and exact identification of totally unitary algebraic-integer matrices with root-of-unity monomial unitary matrices. |
| Remark~\ref{rem:nonsofic-hyperlinear} and Remark~\ref{rem:dropping-monomiality} | [Bur26](../../../literature/references.bib), [BJ26/Yin_U001](../../../audits/literature/BJ26/Yin_U001.md#bj26-u001), `AP17` | Contextual implications for nonsofic hyperlinear groups and rank-metric linear approximation when monomiality is omitted. |

## Definition and Citation Check

A whole-note definition, citation, cross-reference, and TeX syntax check of `note/main.tex` and all three section files was completed on 2026-12-15.
All 22 labels and every `\ref`/`\eqref` resolve without duplicates or missing targets; all 7 citations match `note/references.bib` one-to-one with zero unused entries; all definitions are introduced before use without bracketed definition titles, with Kronecker's theorem and Balci--Skandalis's permutation-trace criterion proved directly in the text; all TeX sources are ASCII-clean and sentence-oriented.
Local PDF compilation and layout inspection were not requested in this round and remain to be run when desired.
