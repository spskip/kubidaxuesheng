import pandas as pd

df = pd.read_excel(r"D:\PPT.小组作业\数据.xlsx")

# 保存为 csv，编码用 utf-8-sig 防止 Excel 打开中文乱码
df.to_csv(r"D:\PPT.小组作业\数据", index=False, encoding="utf-8-sig")




























