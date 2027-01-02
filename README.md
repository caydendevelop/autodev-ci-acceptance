# Readout

The Swift package and the native app share one function that labels an integer.
For a value below 0 display LOW. Use OK from 0 through 79, HIGH from 80 through
99 and FULL for 100 or above. All signed integers must be supported. The Linux
worker runs Python contract checks. The macOS CI guest tests the Swift function
and builds the native app. See TASKS.md for the single change requested.
