@echo off
rem Runs H5 and builds its tables.
rem Close the window or press Ctrl+C to stop. Start it again to go on from there.
cd /d "%~dp0"
set OMP_NUM_THREADS=1
set OPENBLAS_NUM_THREADS=1
set MKL_NUM_THREADS=1
set PYTHONUTF8=1
python run_h5.py %*
echo.
pause
