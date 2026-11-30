# Reproduce

- From the repository root, run `python3 -IB audit/check_lattices.py` and compare `audit/lattice-replay.txt`.
- Run `lean -DwarningAsError=true formal/NormPairs.lean` and compare `audit/lean-axioms.txt`.
- Enter `supplement/` and run `shasum -a 256 -c SHA256SUMS` followed by `python3 -IB verify.py`. Compare `audit/companion-replay.txt`.
- Build the cited TeX with the instructions in [paper/BUILD.md](paper/BUILD.md).
- Open `illustration/guide.html` for the offline rotatable 3D guide. Its GIF is generated from `illustration/diagram.py` by `illustration/make_guide.py` with Pillow.
- Verify the package with `shasum -a 256 -c SHA256SUMS.txt`.
