# Windows定时睡眠提醒工具使用说明

## 功能说明
此Python脚本可以在64位Windows系统中运行，实现以下功能：
1. 按设定的时间间隔控制桌面进入睡眠状态（关闭显示器）
2. 弹出提示信息："你已观看过长时间，请休息"
3. 要求输入密码才能结束脚本运行并恢复桌面

## 系统要求
- 64位Windows操作系统（Windows 7/8/10/11）
- Python 3.6或更高版本

## 安装依赖
此脚本只使用Python标准库，无需额外安装第三方包。

## 使用方法

### 基本使用
```cmd
python windows_sleep_script.py
```

### 自定义时间间隔和密码
```cmd
python windows_sleep_script.py -t 45 -p mypassword
```
- `-t` 或 `--time`: 设置时间间隔（分钟），默认30分钟
- `-p` 或 `--password`: 设置解锁密码，默认为"1234"

### 命令行参数详解
- `-h` 或 `--help`: 显示帮助信息
- `-t MINUTES` 或 `--time MINUTES`: 设置提醒时间间隔（分钟）
- `-p PASSWORD` 或 `--password PASSWORD`: 设置解锁密码

## 使用示例
1. 每30分钟提醒一次（默认）：
   ```cmd
   python windows_sleep_script.py
   ```

2. 每60分钟提醒一次，密码设为"restnow"：
   ```cmd
   python windows_sleep_script.py -t 60 -p restnow
   ```

3. 每15分钟提醒一次，使用默认密码：
   ```cmd
   python windows_sleep_script.py -t 15
   ```

## 注意事项
1. 运行时请确保脚本具有足够的权限控制显示器电源状态
2. 密码输入框会隐藏输入内容以保护隐私
3. 如果输入错误密码，可以重新输入
4. 点击密码输入框的"取消"按钮将不会停止程序，而是跳过本次验证
5. 可以随时按 Ctrl+C 强制退出程序

## 工作原理
1. 脚本使用Windows API函数SendMessageW向所有窗口广播显示器电源管理消息
2. 当达到设定时间间隔时，发送关闭显示器的指令
3. 同时弹出Tkinter对话框显示提醒信息并要求输入密码
4. 输入正确密码后，发送打开显示器的指令并退出程序
5. 支持Ctrl+C快捷键立即终止程序

## 故障排除
如果脚本无法正常工作，请检查：
1. 是否在Windows系统上运行
2. Python解释器是否正确安装
3. 是否以足够权限运行脚本（可能需要管理员权限）
4. 防病毒软件是否阻止了脚本运行