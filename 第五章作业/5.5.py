import csv
from datetime import datetime

# 保存天气数据到 CSV 文件
def save_weather_to_csv(file_path, weather_data):
    with open(file_path, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        # 写入每条天气数据
        for record in weather_data:
            writer.writerow([record[0].strftime('%Y-%m-%d'), record[1], record[2], record[3], record[4]])

# 从 CSV 文件读取天气数据
def read_weather_from_csv(file_path):
    weather_list = []
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            # 将每行数据转换为元组并添加到列表
            date_obj = datetime.strptime(row[0], '%Y-%m-%d').date()
            city = row[1]
            description = row[2]
            low_temp = int(row[3])
            high_temp = int(row[4])
            weather_list.append((date_obj, city, description, low_temp, high_temp))
    return weather_list

# 按日期和最高温度排序
def sort_weather_data(weather_list):
    return sorted(weather_list, key=lambda x: (x[0], -x[4]))

# 示例天气数据
from datetime import date
day = date.today()
weather_data = [
    (day, "北京", "多云", 20, 34),
    (day, "哈尔滨", "小雨", 10, 15),
    (day, "上海", "多云转小雨", 19, 25),
    (day, "武汉", "中雨", 19, 24),
    (day, "深圳", "阴转阵雨", 25, 30),
    (day, "西安", "小雨转多云", 16, 30),
    (day, "成都", "阴转晴", 17, 29),
    (day, "香港", "阵雨", 26, 32)
]

# 保存到文件
file_path = 'weather_data.csv'
save_weather_to_csv(file_path, weather_data)

# 从文件读取并排序
weather_list = read_weather_from_csv(file_path)
sorted_weather = sort_weather_data(weather_list)

# 输出排序结果
for record in sorted_weather:
    print(f"日期: {record[0]}, 城市: {record[1]}, 天气: {record[2]}, 最低温度: {record[3]}°C, 最高温度: {record[4]}°C")