"""ValaQuenta.engine.layout -- where the engines live (the 2026-11-30 restructure): ``engines/<category>/<engine>/``.

``engine_dirs()`` maps every engine name to its directory, so tools never hard-code a category.
"""
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINES = os.path.join(ROOT, "engines")


def engine_dirs():
    """Every engine directory under ``engines/<category>/``.

    :returns: {engine name: absolute path}, sorted by name
    """
    out = {}
    for d in sorted(glob.glob(os.path.join(ENGINES, "*", "*", ""))):
        d = d.rstrip(os.sep)
        if os.path.exists(os.path.join(d, "__init__.py")) and not os.path.basename(d).startswith("__"):
            out[os.path.basename(d)] = d
    return out


def engine_dir(name):
    """The directory of one engine.

    :param name: the engine name (``noether``)
    :returns: its absolute path
    """
    return engine_dirs()[name]


def category_of(name):
    """The category directory name of an engine.

    :param name: the engine name
    :returns: the category (``physics``)
    """
    return os.path.basename(os.path.dirname(engine_dir(name)))
