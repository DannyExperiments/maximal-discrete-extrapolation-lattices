# Offline manuscript build

From the repository root, with the installed Tectonic 0.17 and an existing resource bundle containing the AMS, LaTeX and Latin Modern files:

```sh
SOURCE_DATE_EPOCH=1795996800 tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" paper/main.tex
```

The single TeX input embeds its three bibliography entries. The standalone references.bib duplicates those entries for citation-library use.
