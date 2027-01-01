# Reproducing the finite checks

Use Python 3.10 or later with NumPy from the repository root. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

The test constructs the window isometry explicitly and checks orthogonality to 10⁻¹⁰. For j=144 and K=4 a polar input reaches the fourth ladder step above the output ground and the transverse coherent input loses less than half the original polarization reversal. For four integer and half-integer spins it diagonalizes the sum of squared component errors divided by j. The reported values are finite diagnostics of transverse cancellation. They do not establish uniform asymptotic bounds or certify the optimal constant.

## Example output

```text
40 4 max sum D^2 / j = 8.717648517544351
80.5 4 max sum D^2 / j = 9.951699779233309
160 4 max sum D^2 / j = 8.666088094427652
320.5 4 max sum D^2 / j = 9.399521248203339
```

The [analytical argument](../science/inversion.md) supports the general statement.

[Code](check.py) · [Model](../science/result.md)
