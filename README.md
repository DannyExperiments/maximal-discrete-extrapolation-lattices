# Maximal discrete extrapolation lattices

[![Diagnostics](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/diagnostics.yml) [![Partial Lean](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/pdf.yml) [![Checksums](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/maximal-discrete-extrapolation-lattices/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666165-blue)](https://doi.org/10.5281/zenodo.24666165)

![Three complex lattice patches stacked in three dimensions](illustration/guide.gif)

Manuscript answering the existence part of [Fenner–Green–Homer, Open Question 11.11](https://link.springer.com/article/10.1007/s00454-025-00816-4). The full-rank additive lattices that occur as (Q_\lambda) are the imaginary quadratic integer rings of discriminants −3, −4 and −7. Each is maximal among all discrete (Q_\mu). The general characterization of maximal parameters remains open here.

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Rotatable 3D lattice guide](illustration/guide.html) · [Planar lattice guide](illustration/index.html) · [Literature audit](audit/LIT-125.md)

The proof uses the integer action of the overgroup parameter on a discrete lattice, two principal congruences, and explicit lattice generation. The earlier author preprint already gives the Gaussian and Eisenstein generation equalities and a general discrete-subring congruence. The −7 parameter was already known to be discrete. The contribution is maximality by the overgroup obstruction, the full-rank lattice-only classification, and the generation proof for the −7 lattice. [Author preprint, p. 36](https://arxiv.org/pdf/1212.2889v6#page=36)

## Related exact enumeration

The [separate companion](supplement/PROOF.md) gives 144 cubic and 6,714 quartic extrapolation polynomials, with preserved [cubic](supplement/degree-3.csv) and [quartic](supplement/degree-4.csv) CSVs. Cubic enumeration answers the neighboring Question 11.8. Fenner, Green and Homer’s Lemma 7.8 gives the exact Bernstein word-count criterion and credits Pinch. Occil previously reported the maximum cubic depth 46 and the depth-5,284 quartic example. The companion verifies the universal quartic upper bound and the four extremizers in each degree. It is independent of the lattice proof.

## Checks

```sh
python3 audit/check_lattices.py
lean formal/NormPairs.lean
(cd supplement && shasum -a 256 -c SHA256SUMS && python3 verify.py)
shasum -a 256 -c SHA256SUMS.txt
```

Lean checks the four integral norm pairs and the resulting three discriminants. The number-theoretic and geometric lattice proof is analytic. See [build instructions](paper/BUILD.md), [status](audit/STATUS.md), and [AI disclosure](AI_DISCLOSURE.md).

[Attribution and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Provenance](PROVENANCE.md) · [Reproducibility](REPRODUCIBILITY.md) · [License status](LICENSE_STATUS.md)

The verbatim companion has a separate [attribution update](audit/COMPANION-ATTRIBUTION.md).
