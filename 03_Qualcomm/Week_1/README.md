# Qualcomm Snapdragon AI Lab Build & Present Challenge 2026 (81)

## Week 1 practice

Learn how to check your PC and make a text file. Open this Week_1 folder in File Explorer. Type `cmd` in the address bar and press Enter.

1. Type `prompt $G` and then `cls` to hide your personal path. Run this command. Find the Windows name, system type and RAM.

```bat
systeminfo | findstr /B /C:"OS Name:" /C:"System Type:" /C:"Total Physical Memory:"
```

2. Run `dir /b`. If replay already exists, use another new name throughout. Run one line at a time. Stop if mkdir or cd fails. The > sign replaces an existing file.

```bat
mkdir replay
cd replay
(echo Week 1 practice)>note.txt
dir /b
type note.txt
cd ..
type replay\note.txt
```

3. Check that both reads show `Week 1 practice`. Why can you still read the note after leaving the folder? Add your answer and actual observations to your report.
4. Capture only the required fields and commands. Leave out personal paths and account details.

[Log](project_log.md) | [Results](baseline_results.md)
