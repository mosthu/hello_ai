import time

def display_menu():
    """显示AI身份选择菜单"""
    print("\n" + "=" * 30)
    print("请选择 AI 身份：")
    print("=" * 30)
    print("1. Python 老师")
    print("2. 数据库专家")
    print("3. 软件测试专家")
    print("4. 退出程序") # 增加一个退出选项是良好的实践
    print("-" * 30)

def python_teacher_mode():
    """模拟Python老师的功能"""
    print("\n[系统] 您已选择 'Python 老师' 身份。")
    print("[Python老师] 你好！我是你的Python老师。你想了解哪个知识点？例如：列表推导式、装饰器或面向对象编程？")
    # 在这里添加与Python教学相关的逻辑

def database_expert_mode():
    """模拟数据库专家的功能"""
    print("\n[系统] 您已选择 '数据库专家' 身份。")
    print("[数据库专家] 您好！我是数据库专家。我们可以讨论SQL优化、数据库设计范式或NoSQL技术。")
    # 在这里添加与数据库相关的逻辑

def software_tester_mode():
    """模拟软件测试专家的功能"""
    print("\n[系统] 您已选择 '软件测试专家' 身份。")
    print("[软件测试专家] 你好！我是测试专家。你对单元测试、集成测试还是自动化测试框架（如Selenium, Pytest）感兴趣？")
    # 在这里添加与软件测试相关的逻辑

def main():
    """主函数，控制程序流程"""
    while True:
        display_menu()
        choice = input("请输入编号: ").strip()

        if choice == '1':
            python_teacher_mode()
        elif choice == '2':
            database_expert_mode()
        elif choice == '3':
            software_tester_mode()
        elif choice == '4':
            print("\n[系统] 感谢使用，再见！")
            break
        else:
            print("\n[错误] 无效输入，请输入 1, 2, 3 或 4。")
        
        # 暂停一下，让用户看清输出
        time.sleep(1.5) 

if __name__ == "__main__":
    main()