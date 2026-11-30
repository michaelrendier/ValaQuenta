Conventions
===========

Docstrings
----------

Docstrings are reStructuredText field lists, read by ``sphinx.ext.autodoc``:

.. code-block:: python

   def forced_sigma(self, E: float, sigma_0: float = 0.0) -> float:
       """Return the σ at which the two currents meet.

       :param E: energy scale; any real value, 0 included
       :param sigma_0: starting position of σ; any real value
       :returns: 0.5, exactly
       """

Types come from the annotations (``autodoc_typehints = 'description'``), so the
field lists do not repeat them. A docstring tells the caller what to do; it does
not record history. The history of a result lives in the wiki.

Confidence tiers
----------------

Every registry equation carries one, strongest first: ``ESTABLISHED``,
``THEORETICAL``, ``CONJECTURE``, ``OPEN``. A tier is a claim about the
mathematics, not about the code: the code runs at every tier.

The suffix ``:CALCULATED`` (for example ``ESTABLISHED:CALCULATED``, ``OPEN:CALCULATED``)
marks a result that this repository's own code produced and a test reproduces. It
makes the result falsifiable and reproducible today; it is not a certificate that
the statement holds outside the code. An engine's confidence floor is the lowest
tier of any of its equations. The numbers that the documentation states about the
repository itself (versions, counts, pages) are ``:CALCULATED`` by
``tools/doc_facts.py`` and checked by ``tests/test_doc_facts.py``.

Code in documents
-----------------

A short mechanism that is the contribution of a document is shown as a numbered
listing extracted from the source by name, with its docstring removed and its
statements verbatim, executed cold in an empty namespace, with its output
(``docs/listings.rst``, ``paper/make_paper.py``). A session at the registry is a
transcript with the prompt (the README session is run as a doctest). An established
or long mechanism is named and the file is pointed at. Every number in a table is a
fresh run, and the generators have a ``--check`` mode that fails when the committed
text differs from what the code prints.

Registry modules
----------------

A registry module is a directory ``modules/<name>/`` with ``maths.py`` (the
mathematics as plain functions), ``tools.py`` (an ``EquationModule`` subclass that
publishes them as a formulary), and ``manifest.json`` (provenance and UI
registration). See :mod:`ValaQuenta.engine.registry` for the six steps to add one.

Arithmetic
----------

``fractions.Fraction`` is exact where the mathematics is exact. Floats appear
only at an output boundary.
