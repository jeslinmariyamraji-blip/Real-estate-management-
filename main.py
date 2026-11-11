"""Entry point for the Real Estate Management System."""

# The original menu module starts the application when imported.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))
import remenu  # noqa: F401
