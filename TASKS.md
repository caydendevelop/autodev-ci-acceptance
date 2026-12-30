# Work item

Plan exactly one task T01 with no dependencies. Edit only Sources/GaugeKit/Gauge.swift.
Keep the enum and exact public signature. Replace the identity return in percent with
an integer clamp to 0...100 using min and max. Preserve every in-range integer and
handle Int.min and Int.max without overflow. No new dependencies, imports or other edits.
Run python3 -m unittest discover -v in the worker. Swift and Xcode run separately in CI.
