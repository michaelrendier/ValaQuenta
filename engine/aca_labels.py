"""aca_labels -- standing labels for report functions whose output is mostly narrative (ACA protocol, falsifiability sweep 2026-12-15).

A *report function* takes no input and returns a dictionary of typed constants, a few computed numbers and prose ('claim', 'reading', 'confidence', 'status'). Its output cannot
differ from what was written into it, so it is not evidence for the statements in it. ``report_with_narrative`` leaves the function and its output as written and adds one key,
``aca_kind``, saying so; the docstring gets the same sentence. It never changes a number, never removes a key, and never makes a claim true.

``retracted`` marks a function whose output was shown to contradict its own computation or an independent computation; it adds a ``retracted`` key naming the entry of the
register (``ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md``) and the replacement.
"""
from __future__ import annotations

import functools
from typing import Any, Callable, Optional

_PAGE = "https://github.com/michaelrendier/Ainulindale/blob/main/wiki/155_falsifiability_sweep_valaquenta_and_udeo.md"

NARRATIVE_SENTENCE = ("REPORT WITH NARRATIVE (falsifiability sweep 2026-12-15, {aca}): takes no input; typed constants and prose are returned as written; "
                      "the 'claim', 'reading', 'confidence' and 'status' strings are not test results and no check in the output compares independent computations unless it says so.")


def report_with_narrative(aca: str) -> Callable:
    """Decorator for a no-input report function (see the module docstring).

    :param aca: the register entry that covers the engine, for example ``ACA-023``
    :returns: the decorator
    """
    def deco(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def wrapper(*a: Any, **k: Any) -> Any:
            r = fn(*a, **k)
            if isinstance(r, dict) and "aca_kind" not in r:
                r = dict(r)
                r["aca_kind"] = {"kind": "REPORT WITH NARRATIVE", "entry": aca, "page": _PAGE, "meaning": NARRATIVE_SENTENCE.format(aca=aca)}
            return r
        wrapper.__doc__ = NARRATIVE_SENTENCE.format(aca=aca) + "\n\n" + (fn.__doc__ or "")
        wrapper.aca_kind = "REPORT WITH NARRATIVE"
        return wrapper
    return deco


def retracted(aca: str, replacement: Optional[str] = None) -> Callable:
    """Decorator for a function whose output was shown to contradict a computation (adds a ``retracted`` key).

    :param aca: the register entry
    :param replacement: the name of the computed replacement, if there is one
    :returns: the decorator
    """
    def deco(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def wrapper(*a: Any, **k: Any) -> Any:
            r = fn(*a, **k)
            if isinstance(r, dict) and "retracted" not in r:
                r = dict(r)
                r["retracted"] = {"entry": aca, "replacement": replacement, "page": _PAGE}
            return r
        wrapper.__doc__ = f"RETRACTED ({aca}): see the register and the autopsy" + (f"; replacement: {replacement}" if replacement else "") + ".\n\n" + (fn.__doc__ or "")
        wrapper.aca_kind = "RETRACTED"
        return wrapper
    return deco
