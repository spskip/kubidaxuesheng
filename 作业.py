complain = [12,5,9,3,7,2,11,4,6,8]
emergency = [328000,268000,412000,196000,305000,158000,388000,241000,172000,365000]
area = [3240,3000,3000,3000,3200,2400,2800,2800,2600,3000]
per_area = [101.23,89.33,137.33,65.33,95.31,65.83,138.57,86.07,66.15,118.67]
def average (a):
    return sum(a)/len(list(a))
max_emergency = 0
count = 1
id = 0
for i in emergency:
    if i > max_emergency:
        max_emergency = i
        id = count
    count += 1
emergency_sum = sum(emergency)
complain_sum = sum(complain)
complain_average = average(complain)
emergency_average = average(emergency)
print(f"10栋楼的总投诉数为{complain_sum},总花费为{emergency_sum},投诉数的平均值为{complain_average}，总花费数的平均值{emergency_average},费用最高的楼层为{id}")
complain.sort()
print(complain)
new = sorted(complain,reverse = True)
print(new)
for j in range (len(complain)):
    print(j)

with open (r"D:\PPT.小组作业\complaints.csv","r",encoding="utf-8") as f:
    reader = csv.DictReader(f)
    complaints = list(reader)#先把csv字典这个可迭代的用列表包起来
    build = [x for x in complaints if x["投诉类型"]=="漏水"]#先遍历，然后如果x是符合要求的保留下来，语法结构
    build.sort(key = lambda x:int(x["投诉次数"]),reverse = True)
with open (r"D:\PPT.小组作业\rank.csv","w",encoding="utf-8-sig",newline="") as out:#忘记newline可能会出现莫名其妙的空格
    writer = csv.DictWriter(out,fieldnames=['楼号','投诉类型',"投诉次数"])#fieldnames是规定表头有哪些列表，顺序按这个排
    writer.writeheader()#写表头把fieldnames写在表格第一行
    writer.writerows(build)#writerows把字典一行一行的写进去