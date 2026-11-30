---
layout: post
title: "SIG-Bus：在QGIS中读取GTFS并整合乘客需求数据"
lang: zh
ref: sig-bus-gtfs-demanda-qgis
category: "交通运输工程"
permalink: /zh/2026/06/16/sig-bus-gtfs-demand-qgis.html
image: /assets/images/posts/sig_bus_mapa_carga.png
---

SIG-Bus的目标很明确：在QGIS中读取GTFS数据，与各站点的上车数据交叉分析，并按线路输出汇总报告，除QGIS本身外不依赖任何外部组件。该项目于2020年在CEFET-MG（米纳斯吉拉斯联邦技术教育中心）作为PIBIC（本科科研启动计划）项目启动，项目申报在2019年提交，并于2025年在该校的科学技术周上展示。

![SIG-Bus：QGIS中按路段显示的乘客载客量地图](/assets/images/posts/sig_bus_mapa_carga.png)

## 数据整合的难题

除了基本的几何读取之外，QGIS并不原生支持GTFS。分析一个公交网络，需要交叉使用三类来源各异的信息：线路的几何形状、计划时刻表和实际的乘客需求。没有专用工具时，把这些数据合并起来是一项重复的手工劳动。

上车数据来自[贝洛奥里藏特市政府的开放数据门户](https://dados.pbh.gov.br/dataset/estimativa-de-embarque-nos-pontos-de-parada)，格式为CSV，带有坐标和自己的线路编码。这些标识符与GTFS数据中的并不直接对应。如何建立可靠的空间关联，又不与相邻的平行线路产生错误匹配，是这项工作的技术核心。

## 插件的工作方式

SIG-Bus把流程分为六个依次执行的步骤：

1. **GTFS校验：** 检查数据的完整性，并在缺少`calendar.txt`文件时生成合成日历。
2. **GTFS导入：** 将文件转换为GeoPackage，创建站点、线路几何和行程的空间图层，并建立便于查询的索引。
3. **需求导入：** 加载上车数据CSV，通过空间连接把需求点关联到GTFS站点，并限定在线路的主导服务模式内，以避免误匹配。
4. **线路与时段选择：** 用户选择线路和时间区间（全天或具体的某一小时，0点到23点）。
5. **需求分配：** 生成`tramos_demanda`图层，包含各路段的累计载客量和行程次数。
6. **可视化：** 自动应用分级样式，突出显示客流量最大的路段。

## 各站点的时刻图层

筛选某条线路后，插件会自动生成**`horarios_paradas`**图层，这是一个点图层，包含所选线路上全部行程的时刻。

对于每个站点，该图层记录以下字段：

- `arrival_time`和`departure_time`
- `stop_sequence`和`stop_name`
- `trip_id`、`shape_id`和`direction_id`

该图层由GeoPackage数据库中的`stop_times`、`trips`和`stops`三张表直接连接而成，并以`trip_id`建立索引。借助它，可以查看服务在一天中的分布，找出班次间隔不规律的站点，或核对某条线路在各个时段的覆盖情况。

> 与SIG-Bus的所有图层一样，`horarios_paradas`基于内存，重新打开QGIS后需要重新生成。

## 按路段分配需求

`tramos_demanda`图层是插件最主要的分析成果。各路段的载客量按**流量守恒**计算：站点*i*的上车人数累加到上一路段的载客量上。

由于票务数据只记录上车，没有下车记录，该方法假定所有乘客都在终点站下车。这样得到的是**实际载客量的上限**，适用于：

- 同一条线路内各路段之间的相对比较
- 识别各时段中载客最多的路段
- 分析需求的逐小时分布

仓库中的`METHODS.md`文件详细说明了各项假设、边界情况和结果解读建议。

## 2025年科学技术周与当前状态

该项目于2025年在CEFET-MG科学技术周上展示。在那个版本之后，又加入了两项功能：**按需求聚类对路段分类**，并自动应用分级样式；以及**生成PDF报告**，报告包含两张叠加在线路几何上的地图（累计载客量和聚类分组）。

完整的代码仓库在[GitHub](https://github.com/d-camargo/sig-bus)上。所有测试都使用贝洛奥里藏特市的真实GTFS数据，`docs/gtfsfiles.zip`文件包含这批数据，方便需要复现分析的读者使用。

如果你想试用这个插件，但手头没有这个文件，我可以直接发送`.zip`。请通过电子邮件（[eng.dcamargo@outlook.com.br](mailto:eng.dcamargo@outlook.com.br)）或[WhatsApp](https://wa.me/553135653353)（+55 31 3565-3353）联系我。
