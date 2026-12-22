data = [{"楼号":1,'建筑面积':3240,"年前消耗":328000,"投诉数":12,"层数":6,"户数":48},
     {"楼号": 2, '建筑面积':3000 , "年前消耗": 268000, "投诉数": 5, "层数": 6, "户数": 45}
     ,{"楼号": 3, '建筑面积': 3000, "年前消耗":412000 , "投诉数": 9, "层数": 5, "户数": 40}
     ,{"楼号":4,'建筑面积':3000,"年前消耗":169000,"投诉数":3,"层数":7,"户数":50},
     {"楼号":5,'建筑面积':3200,"年前消耗":305000,"投诉数":7,"层数":5,"户数":36},
     {"楼号":6,'建筑面积':2400,"年前消耗":158000,"投诉数":2,"层数":6,"户数":46},
     {"楼号":7,'建筑面积':2800,"年前消耗":388000,"投诉数":11,"层数":5,"户数":38},
     {"楼号":8,'建筑面积':2800,"年前消耗":241000,"投诉数":4,"层数":5,"户数":40},
     {"楼号": 9, '建筑面积':2600 , "年前消耗": 172000, "投诉数": 6, "层数": 5, "户数": 40},
     {"楼号": 10, '建筑面积':3000 , "年前消耗": 365000, "投诉数": 8, "层数": 7, "户数": 56}]
data.sort(key = lambda x:x['投诉数'], reverse = True)
data_people = [x["楼号"]for x in data]
print(f"按照业主代表楼号排序(投诉数){data_people}")
for item in data:
     per_emergency = int(item["年前消耗"]/item["建筑面积"])
     item["单位能耗"] = per_emergency
data.sort(key = lambda x:x["单位能耗"], reverse = True)
data_per = [x["楼号"] for x in data]
print(f"按照节能代表楼号排序(单位能耗){data_per}")
data.sort(key = lambda x:x['层数'], reverse = True)
data_build = [x["楼号"]for x in data]
print(f"按照建筑代表楼号排序(施工难度){data_build}")
data.sort(key = lambda x:x['户数'], reverse = True)
data_life = [x["楼号"]for x in data]
print(f"按照环境代表楼号排序(受影响居民){data_build}")
def annul_cost(b):
     "年前消耗" in b
     return b['年前消耗']*0.55
l = annul_cost({"楼号":1,'建筑面积':3240,"年前消耗":328000,"投诉数":12,"层数":6,"户数":48})
print(l)
def classify(count,thr) :
     if count >= thr:
          print("高")
     else :
          print('低')
     return count
a = classify(int(input()),int(input()))
def rank_building (bs,m) :
     bs_id = [(b[m],b["楼号"])for b in bs]#将b从列表里拿出来挨个遍历找到和键对应的抽出来
     bs_id.sort(reverse = True)
     return bs_id
b = rank_building(data,"投诉数")
print(b)



