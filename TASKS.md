# Work item

Plan exactly one task T01 with no dependencies. Edit only Sources/ReadoutKit/Readout.swift.
Preserve the public enum and exact function signature. Implement label with integer
comparisons only. Return "LOW" for negative values, "OK" from 0 through 79, "HIGH"
from 80 through 99 and "FULL" from 100 up. Handle Int.min and Int.max. No imports,
dependencies or other files. Run python3 -m unittest discover -v in the worker.
Swift and Xcode are handled separately by CI.
