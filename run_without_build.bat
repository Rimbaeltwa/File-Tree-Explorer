@echo off
cd /d "%~dp0"
py -3 file_tree_exporter.py 2>nul || python file_tree_exporter.py
pause
