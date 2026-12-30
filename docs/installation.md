# Installation and runtime prerequisites

## Offline pattern

The bundled Sublist3r result fixture is normalized using Python's standard library. It does not require Sublist3r, search-engine access, a target domain, or network connectivity:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Sublist3r tool

The README lists Sublist3r in the historical fleet Python environment but does not pin a release or dependency set. The upstream project has legacy dependencies and search-engine integrations that may have changed. Use the official [Sublist3r repository](https://github.com/aboul3la/Sublist3r), review its maintenance and Python compatibility, choose an exact commit, and install its dependencies in a disposable isolated environment. Do not treat an unpinned legacy install as reproducible.

Use only domains you own or are authorized to research. Search-engine and DNS queries are subject to provider terms and rate limits; avoid high-volume enumeration. The offline fixture does not contact search engines.

**Status: offline fixture runnable; Sublist3r versioned installation and live search-engine compatibility remain unverified.**
