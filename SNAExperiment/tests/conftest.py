"""The runs use one thread per worker. With more, the maths library adds in another order and the last digits differ, so the
tests that compare digit for digit do the same."""
import os

for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"

# the scripts of the G series (judges, comparisons) are in archive/, and the tests of the shared code use them
import sys                                       # noqa: E402
from pathlib import Path                         # noqa: E402

sys.path.append(str(Path(__file__).resolve().parents[1] / "archive"))
