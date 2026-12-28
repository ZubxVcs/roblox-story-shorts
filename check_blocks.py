"""Validate every builder in templates/blocks.py without Blender.

Run:  python3 scripts/check_blocks.py

Executes the block definitions against stubbed engine functions that enforce the
argument shapes engine.py really uses, then calls every builder listed in BLOCKS.
Catches a dropped paren, a 4-tuple where the engine wants a 3-tuple, a kind that
is not one of cyl/ball/cone/taper, a non-positive box size, in about a second.

It proves nothing about lighting, framing or texture look. A builder that passes
is still unrendered until a Blender pass runs on the laptop; say so to Karl.
"""
import math
import random
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "templates" / "blocks.py"
KINDS = {"cyl", "ball", "cone", "taper"}

errors: list[str] = []
calls: dict[str, int] = {}


def _c(name: str) -> None:
    calls[name] = calls.get(name, 0) + 1


def _vec3(name: str, value) -> None:
    if not (
        isinstance(value, (tuple, list))
        and len(value) == 3
        and all(isinstance(x, (int, float)) for x in value)
    ):
        errors.append(f"{name} is not a 3-tuple of numbers: {value!r}")


def mat(col, e=0, rough=.55, metal=0, bump=0, scale=8, var=0):
    _c("mat")
    if not (isinstance(col, str) and len(col) == 6):
        errors.append(f"mat colour is not 6 hex chars: {col!r}")
    return ("m", col)


def brickmat(c1, c2, mortar, scale=1.0, bw=.7, rh=.3, flat=False):
    _c("brickmat")
    for c in (c1, c2, mortar):
        if not (isinstance(c, str) and len(c) == 6):
            errors.append(f"brickmat colour is not 6 hex chars: {c!r}")
    return ("b", c1)


class Obj:
    def __getattr__(self, name: str):
        return 1


def box(loc, size, m, bev=.05, parent=None, rot=(0, 0, 0)):
    _c("box")
    _vec3("box.loc", loc)
    _vec3("box.size", size)
    _vec3("box.rot", rot)
    if any(x <= 0 for x in size):
        errors.append(f"box size is not positive: {size!r}")
    return Obj()


def prim(kind, loc, m, scale=(1, 1, 1), parent=None, rot=(0, 0, 0), seg=24):
    _c("prim")
    _vec3("prim.loc", loc)
    _vec3("prim.scale", scale)
    _vec3("prim.rot", rot)
    if kind not in KINDS:
        errors.append(f"prim kind is not one of {sorted(KINDS)}: {kind!r}")
    return Obj()


def char(*a, **k):
    _c("char")
    return Obj()


def text(t, loc, m, size, ex=.12):
    _c("text")
    _vec3("text.loc", loc)
    if not isinstance(t, str):
        errors.append(f"text payload is not a string: {t!r}")


def tree(x, y, s=1, seed=0):
    _c("tree")


def bench(x, y):
    _c("bench")


def lamp(x, y, night):
    _c("lamp")


def car(x, y, colour, night):
    _c("car")


def building(x, y, w, h, d, style, night, rnd, shop=True):
    _c("building")


def bunting(z, y):
    _c("bunting")


def cam(pos, target, lens, focus, fstop=.35):
    _c("cam")
    _vec3("cam.pos", pos)
    _vec3("cam.target", target)
    _vec3("cam.focus", focus)


def light(kind, energy, colour, loc=(0, 0, 10), rot=(0, 0, 0), size=4):
    _c("light")
    _vec3("light.loc", loc)
    _vec3("light.rot", rot)
    if kind not in {"SUN", "AREA", "POINT", "SPOT"}:
        errors.append(f"light kind is not SUN/AREA/POINT/SPOT: {kind!r}")


def empty(loc, parent=None, rot=(0, 0, 0)):
    _c("empty")
    _vec3("empty.loc", loc)
    return Obj()


def day():
    _c("day")


def crown(*a, **k):
    _c("crown")


def word(*a, **k):
    _c("word")


def lockbar(*a, **k):
    _c("lockbar")


def snow(*a, **k):
    _c("snow")


NS = {
    "math": math, "random": random,
    "mat": mat, "brickmat": brickmat, "box": box, "prim": prim, "char": char,
    "text": text, "tree": tree, "bench": bench, "lamp": lamp, "car": car,
    "building": building, "bunting": bunting, "cam": cam, "light": light,
    "empty": empty, "day": day, "crown": crown, "word": word,
    "lockbar": lockbar, "snow": snow,
}


def main() -> int:
    source = SRC.read_text()
    head, sep, tail = source.partition("BLOCKS=")
    if not sep:
        print(f"no BLOCKS= line in {SRC}")
        return 2
    NS["__file__"] = str(SRC)
    # blocks.py imports engine.py, which imports bpy at module level; stub it so the
    # check runs without Blender. engine's own calls are replaced by the NS entries below.
    import types
    if "bpy" not in sys.modules:
        sys.modules["bpy"] = types.ModuleType("bpy")
        sys.modules["bmesh"] = types.ModuleType("bmesh")
        mu = types.ModuleType("mathutils")
        mu.Vector = lambda v=(0, 0, 0): list(v)
        mu.noise = types.SimpleNamespace(noise=lambda *a: 0.0)
        mu.Matrix = types.SimpleNamespace(Translation=lambda v: None)
        sys.modules["mathutils"] = mu
        eng = types.ModuleType("engine")
        for k, v in list(NS.items()):
            setattr(eng, k, v)
        sys.modules["engine"] = eng
    exec(compile(head, str(SRC), "exec"), NS)
    match = re.search(r"\(([^)]*)\)", tail)
    if not match:
        print("could not read the BLOCKS tuple")
        return 2
    names = [n.strip() for n in match.group(1).split(",") if n.strip()]
    failed = 0
    for name in names:
        fn = NS.get(name)
        if not callable(fn):
            print(f"{name:14} MISSING (BLOCKS lists a name that is not defined)")
            failed += 1
            continue
        errors.clear()
        calls.clear()
        try:
            fn()
        except Exception as exc:  # noqa: BLE001 - report every failure and keep going
            print(f"{name:14} EXC {type(exc).__name__}: {exc}")
            failed += 1
            continue
        counts = " ".join(f"{k}:{v}" for k, v in sorted(calls.items()))
        if errors:
            print(f"{name:14} ERR {errors[:3]} ({counts})")
            failed += 1
        else:
            print(f"{name:14} OK  {counts}")
    print(f"\n{len(names) - failed}/{len(names)} builders clean")
    if failed:
        print("Fix the shapes above, then run again. A clean run still needs a Blender pass for look.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
