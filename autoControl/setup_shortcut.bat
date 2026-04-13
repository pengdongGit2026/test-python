@echo off
REM 睡眠提醒工具桌面快捷方式创建脚本

title 创建桌面快捷方式

echo ========================================
echo    睡眠提醒工具 - 创建桌面快捷方式
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未检测到Python，请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查创建快捷方式的脚本是否存在
if not exist "create_shortcut.py" (
    echo 错误: create_shortcut.py 文件不存在
    echo 请确保该文件与批处理文件在同一目录下
    pause
    exit /b 1
)

REM 检查必要的批处理文件是否存在
if not exist "start_sleep_reminder.bat" (
    echo 错误: start_sleep_reminder.bat 文件不存在
    echo 请确保该文件与批处理文件在同一目录下
    pause
    exit /b 1
)

echo 正在创建桌面快捷方式...
echo.

REM 运行Python脚本创建快捷方式
python create_shortcut.py

echo.
echo 按任意键退出...
pause >nul