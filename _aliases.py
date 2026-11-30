"""ValaQuenta._aliases -- compatibility aliases for the 2026-11-30 restructure.

``ValaQuenta.modules.<engine>`` (the old layout) and ``ValaQuenta.<loose engine file>`` keep importing for one release: each old dotted name resolves to the same module object as its new
name (``ValaQuenta.engines.<category>.<engine>``, ``ValaQuenta.working.engines_pending.<file>``). New code uses the new names.
"""
import importlib
import importlib.abc
import importlib.machinery
import sys


class _AliasFinder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def __init__(self, table):
        self.table = table

    def _new(self, fullname):
        for old, new in self.table.items():
            if fullname == old or fullname.startswith(old + "."):
                return new + fullname[len(old):]
        return None

    def find_spec(self, fullname, path=None, target=None):
        return importlib.machinery.ModuleSpec(fullname, self) if self._new(fullname) else None

    def create_module(self, spec):
        return importlib.import_module(self._new(spec.name))

    def exec_module(self, module):
        pass


def install(table):
    """Install the finder (idempotent).

    :param table: {old dotted prefix: new dotted prefix}
    :returns: None
    """
    if not any(isinstance(f, _AliasFinder) and f.table is table for f in sys.meta_path):
        sys.meta_path.insert(0, _AliasFinder(table))
