# Build receipt

- Tectonic 0.17 with a pre-existing resource bundle and fixed source date epoch. Two independent builds matched byte for byte. Both A4 pages rendered and inspected. No unresolved citations or overfull boxes.
- Lean v4.30.0 compiled the norm-pair and discriminant lemmas. The kernel reports only standard Lean axioms as recorded in lean-axioms.txt.
- The independent Python arithmetic diagnostic verified 282 exact lattice descents with integer coordinates and the seven base cases.
- The preserved polynomial verifier accepted both CSVs by byte comparison against its exhaustive output, after all original companion checksums passed. Full output appears in companion-replay.txt.
- The offline guide passed JavaScript syntax verification. Its three-frame lattice animation was rendered with the installed bundled Python and Pillow, decoded, and the −7 frame visually inspected.
- Pinned CI configuration includes separate checksum, exact diagnostics, dependency-free Lean and PDF jobs. Local equivalents passed. Hosted jobs require a repository dispatch and have no recorded hosted result.
