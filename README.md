# Gauge

The native app and Swift package share one percent function. The displayed value should
stay between zero and one hundred, even for the smallest and largest signed integers.
See TASKS.md for the single change. Use the existing Python contract checks in the
worker. A separate macOS CI guest handles Swift tests and the native build.
