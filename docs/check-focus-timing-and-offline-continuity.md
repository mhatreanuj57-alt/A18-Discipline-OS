# Check focus timing and offline continuity

## Test pause accounting

Start a short custom focus interval and pause it for a measured duration.

On resume compare the remaining time with the value at pause. Exclude paused time from active work.

## Check task linked logging

Start a session from one of two test tasks and finish it.

Compare both task histories. A single session should be credited only to the linked task.

## Compare focus and break totals

Complete one short focus interval followed by a break of a different length.

Compare the work total with the focus duration alone to catch accidental break credit.

## Review sound selection persistence

Select different local sounds for interval start and finish on a test device. Reopen settings.

Check both selections retain their respective labels without changing system volume.

## Check offline relaunch

On an already offline test device save a sample task, close the app and reopen it.

Verify the task and local history are available before any connection is restored.
