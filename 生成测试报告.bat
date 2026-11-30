@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================
echo  1/2  运行测试，收集结果
echo ============================================
".venv\Scripts\python.exe" -m pytest -q --alluredir=allure-results --clean-alluredir
if errorlevel 1 (
  echo.
  echo 注意：有测试失败，报告里会显示失败详情。
)

echo.
echo ============================================
echo  2/2  生成 HTML 报告并打开
echo ============================================
"tools\allure-2.46.2\bin\allure.bat" generate allure-results -o allure-report --clean

echo.
echo 报告已生成：allure-report\index.html
echo 正在启动本地服务打开（按 Ctrl+C 可停止）...
"tools\allure-2.46.2\bin\allure.bat" open allure-report
