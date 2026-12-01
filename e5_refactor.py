import csv

#读取
def top_words(text,k=10):
    k = int(k)
    try: 
            with open(text,"r",encoding = "utf-8-sig") as f:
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



def column_stats(rows):
    try:
        with open(rows,"r",newline="",encoding="utf-8-sig") as f:
            test = list(csv.reader(f))
    except FileNotFoundError:
         print("文件不存在！")
         raise SystemExit
    row = len(test)
    column = len(test[0])
    ##计算各科平均值
    for i in range(1,column):  #第i个科目
        sums = 0
        maxs = -1
        name = ""
        for j in range(1,row):   #第j个学生
            score = int(test[j][i])
            sums += score
            if maxs < score :
                maxs = score
                name = test[j][0]
        print(f"{test[0][i]}科目平均分为：{sum/(row-1)},最高分为：{max}，对应学生为：{name}")



if __name__ == "__main__":
    print("我在直接运行时打印")