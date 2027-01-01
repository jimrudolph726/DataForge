# P-01B — Disposable comparison harness

**GUI verification pending.** See [screening and protocol](../../docs/research/P-01-screening.md) and [observations](../../docs/research/P-01-results.md). Run from this folder in PowerShell.

## Shared fixtures (Python standard library only)

```powershell
python -B -m unittest -v
python -B trace_check.py
```

The trace check runs three producers concurrently. It measures elapsed time through their final events. It does not measure presentation or engine performance.

## Isolated setup and launch

On a connected Windows x64 machine with compatible CPython, use a fresh virtual environment outside the repository. The version here is an experiment target only.

```powershell
$envPath = Join-Path $env:TEMP ("dataforge-p01-" + [guid]::NewGuid())
python -m venv $envPath
$exe = Join-Path $envPath 'Scripts\python.exe'
& $exe -m pip install --only-binary=:all: PySide6-Essentials==6.12.1
& $exe -m pip freeze
& $exe -B run.py quick --nodes 25 --rows 100
& $exe -B run.py widgets --nodes 25 --rows 100
```

Close each window before the next. Repeat with 100 and 500 nodes, 100 and 1000 rows. Capture stdout separately for each run. Console traces report the harness state, so compare them with actual visible states independently.

## Interaction script

1. Use Node 1, Add, set Target to the new number and Connect. Select the new node as source, set Target to 1 and Connect. Expect “Cycle rejected” and the original link intact. Change Target to 2 and Connect.
2. Drag a card and pan the background. Zoom with the wheel or buttons. Press F6 to focus the graph. Arrows move the selected node. Shift+arrows pan. Tab through the controls and scroll the preview. No optional animation is used.
3. On a fresh launch change Minimum. Check that the preview label changes to STALE and the original sample stays unchanged. This global filter is illustrative. There is no actual data transformation or refresh.
4. Run the success simulation. Repeat with Fail. During a separate Run, press Cancel while waiting. Check warnings persist after the warning event. Check that the cancellation request precedes confirmation. Restart between measured trials.

Numbered controls substitute for port gestures in both drafts. The static preview, generic labels and single illustrative filter limit what can be inferred about authoring. Check keyboard focus, scaling, Narrator output, pointer precision and visual consistency before benchmarking. Record defects even if they prevent timing a candidate.
