import rioxarray as rxr
import os  # 导入os库，用于检查文件是否存在

# 1. 定义文件路径
nc_file_path = 'precipitation2024.nc'
base_tiff_file_path = 'precipitation_'

# 2. 直接用 rioxarray 打开 NetCDF 文件，并指定变量
rds = rxr.open_rasterio(nc_file_path, variable='prec')

# 打印数据的基本信息
print(f"成功打开文件: {nc_file_path}")
print(f"数据维度: {rds.dims}")
print(f"时间维度范围: {rds.time.min().values} 到 {rds.time.max().values}")
print(f"总共有 {rds.sizes['time']} 个时间层。")
print("-" * 30)

# --- 循环转换所有时间层 ---
print("开始批量转换所有时间层...")
for i in range(rds.sizes['time']):
    # 3. 根据循环变量 i 选择当前时间层
    rds_sliced = rds.isel(time=i)

    # 4. 使用循环变量 i 提取并格式化当前时间层的时间戳
    timestamp = rds.time.isel(time=i).values

    # 将 numpy datetime64 对象转换为 Python 日期字符串
    # str(timestamp.astype('datetime64[D]')) 会得到 'YYYY-MM-DD' 的格式
    date_str = str(timestamp.astype('datetime64[D]')).replace('-', '_')

    # 构建最终的输出文件路径
    tiff_file_path = f"{base_tiff_file_path}{date_str}.tif"

    # 检查文件是否已存在，如果存在则跳过，避免重复工作
    if os.path.exists(tiff_file_path):
        print(f"文件已存在，跳过: {tiff_file_path}")
        continue

    # 5. 保存为 GeoTIFF
    rds_sliced.rio.to_raster(tiff_file_path)

    print(f"已转换 {i + 1}/{rds.sizes['time']}: {tiff_file_path}")

print("\n🎉 所有时间层转换完成！")