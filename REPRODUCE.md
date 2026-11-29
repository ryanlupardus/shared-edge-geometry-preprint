# Reproduce the exact computation

Use Python 3.10 or later. All methods use the standard library. Obtain the tagged repository or versioned ZIP, then run from its root in PowerShell.

```powershell
py -3 --version
py -3 -I -B .\verify_all.py
if ($LASTEXITCODE -ne 0) { throw 'Exact verification failed' }
```

If the Python launcher is absent, replace `py -3` with `python` in both commands. The same command with `python3` works on systems using that executable name. `-I` isolates Python from user environment settings and `-B` prevents bytecode writes. Use normal Python execution with assertions enabled. The wrapper checks the entire public inventory and its SHA-256 manifest before replay. Only Git checkout metadata is excluded, along with the manifest itself. To check the outer ZIP against its separately supplied digest, run `Get-FileHash -Algorithm SHA256 -LiteralPath '<downloaded ZIP>'` before extraction. Compare against the trusted published digest.

Expected result after the integrity line:

```text
PASS method 1: 140 frontier rows regenerated in memory, byte-identical.
PASS method 2: 140 rows, 2 support bounds, 131 separations, 82 overlaps.
PASS method 3: 140 rows, 2 support bounds, 213 explicit witnesses; coverage byte-identical.
PASS replay: all three exact methods.
```

Rows by seed order 5 through 11 are 45, 21, 21, 16, 14, 12, and 11. Across the 140 rows there are 215 strict tests, of which 213 have explicit rational point or line witnesses. The remaining two are supporting-line bounds. The [coverage proof](CERTIFICATE_COVERAGE.md) explains the infinite-to-finite reduction.

A nonzero exit means the recorded verification did not complete. For an inventory or checksum error, keep output files outside the repository and try a new extraction. Preserve exact file bytes, including line endings. For a computational error with a valid manifest, retain the first error, Python version, and ZIP digest for reproducibility. The original archived verifier can rewrite the frontier CSV when launched directly. The wrapper invokes it in memory.

To rebuild the PDF locally, run `tectonic REPORT.tex` from the release root. The supplied PDF was compiled with Tectonic 0.17.0. Use a work copy so the PDF rebuild does not alter the checked package. Rebuilds can differ in PDF bytes across TeX environments. Certificate verification requires neither TeX nor network access.
