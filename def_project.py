import os
import pandas as pd
import matplotlib.pyplot as plt#调用数据库，让前面一长串变成简称


plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]#设置文字
plt.rcParams["axes.unicode_minus"] = False#让坐标轴负号显示正常

output_dir = r"D:\PPT.小组作业\output"#定义文件夹输出路径
os.makedirs(output_dir,exist_ok = True)#保证这个文件夹可以出现

def draw_bar(df,top_list,output_path):#定义画树状图的函数df是pandas表格数据
    """df 需要 包含：楼号，单位面积"""
    df = df.sort_values("单位面积",ascending= False)#是降序
    colors = ["orange" if b in top_list else "skyblue" for b in df["楼号"]]
    plt.figure(figsize = (10,6),dpi = 150)#分别为画面尺寸和清晰度
    plt.bar(df["楼号"],df["单位面积"],color=colors)#画柱状图
    plt.title("各栋楼单位面积能耗对比",fontsize = 16)#图像名称
    plt.xlabel("楼号",fontsize = 12)#x轴
    plt.ylabel("单位面积能耗",fontsize = 12)#y轴
    plt.xticks(rotation=45)#x轴楼号旋转45°防止挤在一起

    for i,v in enumerate(df["单位面积"]):#遍历每根柱子的位置和值
        plt.text(i,v,f"{v:.2f}",ha ="center",va = "bottom",fontsize = 9)#ha = "center"是居中 va = "bottom"在柱子顶端
    plt.tight_layout()#自动调整边距，防止文字被裁掉
    plt.savefig(output_path,dpi = 150)#保存图片到指定位置
    plt.close()#关闭当前图片释放内存
def draw_pie(series,output_path):#画饼图，series是各种投诉数的合计次数，后面依旧保存途径
    plt.figure(figsize = (8,8),dpi = 150)#新建画面
    plt.pie(
        series.values,#饼图各块的大小
        labels = series.index,#饼图每块的名称
        autopct = "%1.1f%%",#自动显示百分比，保留一位小数
        startangle = 90#从九十度开始画
    )
    plt.title("各类型投诉占比",fontsize = 16)
    plt.tight_layout()
    plt.savefig(output_path,dpi = 150)
    plt.close()
energy = pd.read_csv(r"D:\PPT.小组作业\energy_bills.csv")
building = pd.read_csv(r"D:\PPT.小组作业\building_info.csv")
complaints = pd.read_csv(r"D:\PPT.小组作业\complaints.csv")
#将这三个表格改成pandas 表格
df = pd.merge(energy,building,on = "楼号",how = "left")#按照楼号把能耗和楼栋信息表合并，how=left是表示以energy为准
df["建筑面积"] = pd.to_numeric(df["建筑面积"],errors = "coerce")#若数据不能转换变成NaN,不报错
df["户数"] = pd.to_numeric(df["户数"],errors = "coerce")
df["单位面积"] = df["建筑面积"]/df["户数"].round(2)#保留俩位小数
top3 = df.sort_values("单位面积",ascending = False).head(3)["楼号"].tolist()#head（3）只取前三行['‘]取楼号列，.tolist（）转化成python表格，给画图函数判断高亮
complaints["投诉次数"] = pd.to_numeric(complaints["投诉次数"],errors = "coerce").fillna(0)
#转变不了的边NaN，再用fillna（0）填零
type_sum = complaints.groupby("投诉类型")["投诉次数"].sum()#对投诉分组求和
draw_bar(df,top3,os.path.join(output_dir,"bar.png"))#调用树状图函数并保存
draw_pie(type_sum,os.path.join(output_dir,"pie.png"))#调用饼状图图像并保存
print("完成",output_dir)




