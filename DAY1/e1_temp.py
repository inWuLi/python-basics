while True:
    print("请输入温度或输入q退出：")
    she=input()
    try:
        if she == "q":
            break
        hua = float(she)*1.8+32.0
        print(f"华氏度为：{hua:.1f}")
    except ValueError:
        print("请输入数字！")


