import os
import sys
import ctypes
from ctypes import wintypes
import subprocess

def create_desktop_shortcut(target_path, shortcut_name, arguments="", icon_path=None, description=""):
    """
    在Windows桌面上创建快捷方式

    Args:
        target_path (str): 目标文件路径
        shortcut_name (str): 快捷方式名称
        arguments (str): 运行参数
        icon_path (str): 图标路径（可选）
        description (str): 描述信息
    """
    try:
        # 获取桌面路径
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")

        # 确保目标文件存在
        if not os.path.exists(target_path):
            print(f"错误: 目标文件不存在: {target_path}")
            return False

        # 创建快捷方式文件路径
        shortcut_path = os.path.join(desktop, f"{shortcut_name}.lnk")

        # 使用Windows Script Host创建快捷方式
        import win32com.client
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(shortcut_path)
        shortcut.Targetpath = target_path
        shortcut.Arguments = arguments
        if icon_path and os.path.exists(icon_path):
            shortcut.IconLocation = icon_path
        shortcut.Description = description
        shortcut.save()

        print(f"快捷方式已创建: {shortcut_path}")
        return True

    except ImportError:
        # 如果没有win32com，则使用另一种方法
        print("正在使用备用方法创建快捷方式...")
        return create_shortcut_without_win32(desktop, target_path, shortcut_name, arguments)
    except Exception as e:
        print(f"创建快捷方式时出错: {e}")
        return False

def create_shortcut_without_win32(desktop, target_path, shortcut_name, arguments=""):
    """
    不使用win32com库创建快捷方式
    """
    try:
        # 创建VBS脚本来创建快捷方式
        vbs_content = f'''
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = "{desktop}\\{shortcut_name}.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{target_path}"
oLink.Arguments = "{arguments}"
oLink.Save
'''

        # 写入VBS文件
        vbs_path = os.path.join(os.getenv('TEMP'), 'create_shortcut.vbs')
        with open(vbs_path, 'w') as f:
            f.write(vbs_content)

        # 运行VBS脚本
        subprocess.run(['cscript.exe', '//nologo', vbs_path], check=True)

        # 删除临时VBS文件
        os.remove(vbs_path)

        print(f"快捷方式已创建: {desktop}\\{shortcut_name}.lnk")
        return True

    except Exception as e:
        print(f"创建快捷方式失败: {e}")
        return False

def main():
    # 获取当前目录
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # 查找批处理文件
    bat_files = [
        "start_sleep_reminder.bat",
        "config_start_sleep_reminder.bat"
    ]

    target_bat = None
    for bat_file in bat_files:
        bat_path = os.path.join(current_dir, bat_file)
        if os.path.exists(bat_path):
            target_bat = bat_path
            break

    if not target_bat:
        print("错误: 未找到批处理文件")
        print("请确保以下文件之一存在于脚本目录中:")
        for bat_file in bat_files:
            print(f"  - {bat_file}")
        return

    # 创建快捷方式
    success = create_desktop_shortcut(
        target_path=target_bat,
        shortcut_name="睡眠提醒工具",
        description="定时提醒休息，保护视力",
        arguments=""
    )

    if success:
        print("\n桌面快捷方式创建成功!")
        print("您现在可以通过桌面快捷方式快速启动睡眠提醒工具。")
    else:
        print("\n创建快捷方式失败。")
        print("请确保:")
        print("1. 在Windows系统上运行此脚本")
        print("2. 具有写入桌面的权限")
        print("3. 相关批处理文件存在于同一目录中")

if __name__ == "__main__":
    main()