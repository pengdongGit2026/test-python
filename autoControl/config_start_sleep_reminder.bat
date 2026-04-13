@echo off
REM Windows定时睡眠提醒工具配置启动脚本
REM 允许用户自定义参数

title Windows定时睡眠提醒工具 - 配置模式

echo ==========================================
echo     Windows定时睡眠提醒工具配置启动器
echo ==========================================
echo.

REM 获取用户输入的时间间隔
set /p interval=请输入提醒时间间隔（分钟，默认30）:
if "%interval%"=="" set interval=30

REM 验证时间间隔是否为数字
echo %interval%| findstr /r "^[1-9][0-9]*$" >nul
if %errorlevel% neq 0 (
    echo 错误: 时间间隔必须是正整数
    pause
    exit /b 1
)

REM 获取用户输入的密码
set /p password=请输入解锁密码（默认1234）:
if "%password%"=="" set password=1234

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未检测到Python，请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查主脚本是否存在
if not exist "windows_sleep_script.py" (
    echo 错误: 主脚本文件 windows_sleep_script.py 不存在
    echo 请确保该文件与批处理文件在同一目录下
    pause
    exit /b 1
)

REM 显示配置信息
echo.
echo 配置信息:
echo   提醒间隔: %interval% 分钟
echo   解锁密码: %password%
echo.
echo 按任意键开始运行程序...
pause >nul

REM 启动主程序
echo.
echo 正在启动Windows定时睡眠提醒工具...
python windows_sleep_script.py -t %interval% -p %password%

REM 检查程序退出状态
if %errorlevel% equ 0 (
    echo 程序已正常退出
) else (
    echo 程序异常退出，错误代码: %errorlevel%
)

echo.
echo 按任意键退出...
pause >nul