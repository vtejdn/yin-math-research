---
author: Yin
---

# Yin_T_A0007: Hyperlinear Determinant Manuscripts and Notes

Primary Task: [Yin_T_A0007](../../../tasks/Yin_T_A0007_v3.md#contract).
This project folder collects manuscripts and standalone notes associated with `Yin_T_A0007`.
No main Task manuscript (`paper/`) has been started yet; the folder currently holds one standalone short research note.

## Documents

- **Soficity via Galois-averaged monomial traces** (standalone note): [TeX entry](soficity-galois-monomial-traces/main.tex) and [source and build record](soficity-galois-monomial-traces/readme.md) in `soficity-galois-monomial-traces/`.

## Writing Choices and Conventions

The standalone note follows Yin's [author-wide writing policy](../../../../profiles/Yin/writing/readme.md), [free-probability writing policy](../../../../profiles/Yin/writing/free_probability.md), and [terminology and notation](../../../../profiles/Yin/terminology.md).
The primary style model is `MSY23`, supplemented by `Yin20` and the [Yin_T_F0001 manuscript](../Yin_T_F0001/paper/main.tex), with completely self-contained exposition aimed at a general professional mathematician outside geometric group theory and operator algebras.
The bibliography follows EMS entry structure, AMS alphabetic author--year labels, and LMS initials-before-surname formatting via `soficity-galois-monomial-traces/yin-amsalpha.bst` and the synchronized subset `soficity-galois-monomial-traces/references.bib` drawn from [references.bib](../../../literature/references.bib).

## Mathematical Provenance

| Note result (`soficity-galois-monomial-traces/`) | Backing local or external source | Scope and verification |
| --- | --- | --- |
| Theorem~\ref{thm:main} ((1)\(\Leftrightarrow\)(2)\(\Leftrightarrow\)(3)) | [Yin_C_A0467_v1](../../../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace), [BS15/Yin_U001](../../../audits/literature/BS15/Yin_U001.md#bs15-u001) | Cyclotomic norm squeeze, finite-set permutation action on roots-of-unity translates, Cartesian-power amplification, and Balci--Skandalis Proposition~3.4 and Remark~3.6 (proved self-containedly in the note). |
| Lemma~\ref{lem:kronecker}, Proposition~\ref{prop:totally-unitary}, and Theorem~\ref{thm:main} ((3)\(\Leftrightarrow\)(4)) | Self-contained proof in `soficity-galois-monomial-traces/sections/monomial-algebraic.tex` | Elementary proof of Kronecker's root-of-unity theorem and exact identification of totally unitary algebraic-integer matrices with root-of-unity monomial unitary matrices. |
| Remark~\ref{rem:nonsofic-hyperlinear} and Remark~\ref{rem:dropping-monomiality} | [Bur26](../../../literature/references.bib), [BJ26/Yin_U001](../../../audits/literature/BJ26/Yin_U001.md#bj26-u001), `AP17` | Contextual implications for nonsofic hyperlinear groups and rank-metric linear approximation when monomiality is omitted. |

## Definition and Citation Check

A whole-note definition, citation, cross-reference, and TeX syntax check of `soficity-galois-monomial-traces/main.tex` and all three section files was completed on 2026-12-15.
All 22 labels and every `\ref`/`\eqref` resolve without duplicates or missing targets; all 7 citations match `soficity-galois-monomial-traces/references.bib` one-to-one with zero unused entries; all definitions are introduced before use without bracketed definition titles, with Kronecker's theorem and Balci--Skandalis's permutation-trace criterion proved directly in the text; all TeX sources are ASCII-clean and sentence-oriented.
Local PDF compilation and layout inspection were not requested in this round and remain to be run when desired.
