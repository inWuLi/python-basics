import csv

try:
    with open(input(),"r",newline="",encoding="utf-8-sig") as f:
        test = list(csv.reader(f))
except FileNotFoundError:
    print("文件不存在！")
    raise SystemExit

for i in test[1:]:
    for j in range(1,4):
        i[j] = int(i[j])
num = len(test)-1
max_m = 0
max_e = 0
max_p = 0
sum_m = 0
sum_e = 0
sum_p = 0
for score in test[1:]:
    sum_m += score[1]
    sum_e += score[2]
    sum_p += score[3]
    if score[1]>max_m:
        max_m = score[1]
        name_m = score[0]
    if score[2]>max_e:
        max_e = score[2]
        name_e = score[0]
    if score[3]>max_p:
        max_p = score[3]
        name_p = score[0]

print("各科平均分：")
print("数学：",sum_m/num)
print("英语：",sum_e/num)
print("物理：",sum_p/num)
print("各科最高分及对应学生：")
print("数学:",max_m,"--",name_m)
print("英语:",max_e,"--",name_e)
print("物理:",max_p,"--",name_p)