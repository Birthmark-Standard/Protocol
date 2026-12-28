@echo off
rem Runs the whole H series, builds the tables and judges the predictions.
rem Close the window or press Ctrl+C to stop. Start it again to go on from there.
cd /d "%~dp0"
set OMP_NUM_THREADS=1
set OPENBLAS_NUM_THREADS=1
set MKL_NUM_THREADS=1
set PYTHONUTF8=1
python -m sna.h all --out results/H %*
echo.
pause
