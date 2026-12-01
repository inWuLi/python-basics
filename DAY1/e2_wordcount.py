#读取
def top_words(text,k=10):
    k = int(k)
    try: 
            with open(text,"r",encoding = "utf-8") as f:
                text = f.read()
    except FileNotFoundError:
        print("文件不存在")
        raise SystemExit

    #预处理
    for p in ",.:;?!\"\'":
        text = text.replace(p,"")
    text = text.lower()

    #统计并排序
    words = text.split()
    d = {}
    for w in words:
        d[w] = d.get(w,0)+1  #d.get(w,0)  -->  取d[w]的值，若d[w]不存在则返回0

    result = sorted(d.items(),key=lambda kv:kv[1],reverse=True)

    #打印结果
    print(f"词频TOP{k}:")
    print("单词        频率")
    for i in result[:k]:
        print(f"{i[0]:<12}{i[1]}")


if __name__ == "__main__":
    top_words(input("请输入文件名：") , input("请输入需要前几个词："))