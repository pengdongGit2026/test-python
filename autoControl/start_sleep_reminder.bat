@echo off
REM Windows定时睡眠提醒工具启动脚本
REM 作者：Claude
REM 日期：2026年4月13日

REM 设置标题
title Windows定时睡眠提醒工具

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

REM 启动主程序
echo 正在启动Windows定时睡眠提醒工具...
echo.

REM 默认参数：每30分钟提醒一次，密码为1234
python windows_sleep_script.py -t 30 -p 1234

REM 检查程序退出状态
if %errorlevel% equ 0 (
    echo 程序已正常退出
) else (
    echo 程序异常退出，错误代码: %errorlevel%
)

echo.
echo 按任意键退出...
pause >nul