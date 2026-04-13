import ctypes
import time
import tkinter as tk
from tkinter import messagebox, simpledialog
import sys
import threading

# Windows API常量
WM_SYSCOMMAND = 0x0112
SC_MONITORPOWER = 0xF170
MONITOR_OFF = 2
MONITOR_ON = -1

class SleepManager:
    def __init__(self, interval_minutes=30, password="1234"):
        """
        初始化睡眠管理器

        Args:
            interval_minutes (int): 时间间隔(分钟)
            password (str): 解锁密码
        """
        self.interval = interval_minutes * 60  # 转换为秒
        self.password = password
        self.running = True
        self.monitor_off = False

    def turn_off_monitor(self):
        """关闭显示器"""
        ctypes.windll.user32.SendMessageW(
            ctypes.c_int(0xFFFF),  # HWND_BROADCAST
            ctypes.c_uint(WM_SYSCOMMAND),
            ctypes.c_uint(SC_MONITORPOWER),
            ctypes.c_int(MONITOR_OFF)
        )
        self.monitor_off = True

    def turn_on_monitor(self):
        """打开显示器"""
        ctypes.windll.user32.SendMessageW(
            ctypes.c_int(0xFFFF),  # HWND_BROADCAST
            ctypes.c_uint(WM_SYSCOMMAND),
            ctypes.c_uint(SC_MONITORPOWER),
            ctypes.c_int(MONITOR_ON)
        )
        self.monitor_off = False

    def show_message_and_get_password(self):
        """显示消息并获取密码"""
        def prompt_password():
            root = tk.Tk()
            root.withdraw()  # 隐藏主窗口

            # 显示提醒消息
            messagebox.showinfo("休息提醒", "你已观看过长时间，请休息")

            # 获取密码
            while True:
                user_password = simpledialog.askstring(
                    "密码验证",
                    "请输入密码以结束程序:",
                    show='*'
                )

                if user_password is None:  # 用户点击取消
                    result[0] = False
                    break
                elif user_password == self.password:
                    result[0] = True
                    break
                else:
                    messagebox.showerror("错误", "密码错误，请重新输入")

            root.destroy()

        result = [False]  # 使用列表以便在内部函数中修改
        prompt_password()
        return result[0]

    def sleep_cycle(self):
        """睡眠循环"""
        while self.running:
            time.sleep(self.interval)
            if not self.running:
                break

            # 关闭显示器进入睡眠状态
            self.turn_off_monitor()

            # 显示消息并验证密码
            if self.show_message_and_get_password():
                self.running = False
                self.turn_on_monitor()
                print("程序已停止，显示器已开启")
            else:
                print("密码验证失败或用户取消")

    def start(self):
        """启动睡眠管理器"""
        print(f"睡眠管理器已启动，每{self.interval//60}分钟执行一次")
        print("按Ctrl+C可以强制退出程序")

        try:
            self.sleep_cycle()
        except KeyboardInterrupt:
            print("\\n程序被用户中断")
            if self.monitor_off:
                self.turn_on_monitor()
        finally:
            print("程序已退出")

def main():
    # 可以通过命令行参数设置时间间隔和密码
    import argparse

    parser = argparse.ArgumentParser(description='Windows定时睡眠提醒工具')
    parser.add_argument('-t', '--time', type=int, default=30,
                        help='时间间隔(分钟)，默认30分钟')
    parser.add_argument('-p', '--password', type=str, default="1234",
                        help='解锁密码，默认为1234')

    args = parser.parse_args()

    # 检查是否在Windows系统上运行
    import platform
    if platform.system() != "Windows":
        print("警告: 此脚本只能在Windows系统上运行")
        print("当前系统:", platform.system())
        return

    # 创建并启动睡眠管理器
    manager = SleepManager(interval_minutes=args.time, password=args.password)
    manager.start()

if __name__ == "__main__":
    main()