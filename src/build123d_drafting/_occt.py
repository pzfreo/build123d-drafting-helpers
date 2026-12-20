"""The Open CASCADE binding build123d uses: OCP up to 0.14, nanocct from 0.15.

Ask build123d rather than trying imports: upgrading it leaves the old OCP wheel
installed, and CadQuery installs OCP alongside nanocct.
"""

import importlib
from types import ModuleType

from build123d.topology import shape_core

BINDING = shape_core.TopoDS_Shape.__module__.split(".")[0]


def occt(name: str) -> ModuleType:
    """``occt("BRepCheck")`` is ``OCP.BRepCheck`` or ``nanocct.BRepCheck``."""
    return importlib.import_module(f"{BINDING}.{name}")
