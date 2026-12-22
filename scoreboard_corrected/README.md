# Sport Vision: corrected version

Based on https://github.com/realsleep/scoreboard, commit 800715f.

Changes:
- scores are saved and compared as numbers
- Start and End match also save the typed score
- the timer flag is cleared at the end and at the beginning of a match
- Reset clears the data and opens the first page
- the last team of an odd list gets a free round
- a new list of teams clears the old results
- the ESP8266 clears the panel before the start screen

Status: 12 of 12 checks passed on a computer with simulated hardware (`pc_tests/results.txt`).
Not tested on the physical scoreboard.
