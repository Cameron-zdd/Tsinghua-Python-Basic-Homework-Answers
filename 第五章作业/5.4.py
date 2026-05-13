from datetime import date

# 构造日期
day = date.today()

# 定义天气预报数据
t1 = (day, "北京", "多云", 20, 34)
t2 = (day, "哈尔滨", "小雨", 10, 15)
t3 = (day, "上海", "多云转小雨", 19, 25)
t4 = (day, "武汉", "中雨", 19, 24)
t5 = (day, "深圳", "阴转阵雨", 25, 30)
t6 = (day, "西安", "小雨转多云", 16, 30)
t7 = (day, "成都", "阴转晴", 17, 29)
t8 = (day, "香港", "阵雨", 26, 32)

# 将天气数据存储为嵌套元组
weather_data = (t1, t2, t3, t4, t5, t6, t7, t8)

# 按最高温度从大到小排序
sorted_weather = sorted(weather_data, key=lambda x: x[4], reverse=True)

# 输出排序结果
for record in sorted_weather:
    print(f"日期: {record[0]}, 城市: {record[1]}, 天气: {record[2]}, 最低温度: {record[3]}°C, 最高温度: {record[4]}°C")