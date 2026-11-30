@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo 没找到 .venv，请确认在「测试学习」文件夹内运行
  pause
  exit /b 1
)
".venv\Scripts\python.exe" build_baguwen.py
echo.
echo 已更新「八股本.html」，把它发到微信文件传输助手就能在手机上看。
pause
