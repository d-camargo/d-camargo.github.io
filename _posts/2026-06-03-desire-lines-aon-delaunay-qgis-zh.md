---
layout: post
title: "Desire Lines 0.2.0：基于Delaunay三角网的AoN分配与QGIS易用性改进"
lang: zh
ref: desire-lines-aon-delaunay-qgis
category: "交通运输工程"
permalink: /zh/2026/06/03/desire-lines-aon-delaunay-qgis.html
image: /assets/images/posts/desire_lines_v020.png
---

Desire Lines插件发布了0.2.0版本，新增流量分配工具，并改进了使用体验。这一版的重点是在由Delaunay三角剖分构建的网络上进行*All-or-Nothing*（全有全无，AoN）分配，为交通工程师和城市规划人员提供了一种新的空间分析方式。

![Desire Lines概念与QGIS中的Delaunay三角剖分](/assets/images/posts/desire_lines_v020.png)

## AoN（Delaunay）分配：按最小成本选路

这一版最主要的新功能是**AoN (Delaunay)**选项卡。此前，插件只用简单的直线连接起点和终点。现在，插件可以完成以下两步：

1. 根据所提供分区的质心，自动生成**基于Delaunay三角剖分的连接网络**。
2. 把起讫点（O-D）矩阵中的出行需求分配到这个新建的网络上，让流量沿成本最小（几何距离最短）的路径通过。

如果手头没有完整数字化的路网，这种做法很适合做初步的网络分析，可以看出交通流在区域内大体是如何分布的。

> 插件还提供**Split by direction**选项，为每个方向的流量分别生成属性字段（`flow_ab`和`flow_ba`），便于分析出行模式中的不对称现象。

## 实例：圣保罗大都市区乘客O-D矩阵

为了演示在Delaunay网络上做分配的效果，插件仓库提供了**圣保罗大都市区（RMSP）乘客起讫点矩阵**的数据集。

加载圣保罗的交通分区及对应的出行矩阵后，插件会构建Delaunay网络，并自动分配出行流量。结果清楚地显示了这座大都市的主要出行走廊：指向市中心的强烈放射状需求，以及外围地区之间的联络流量。整个过程运行快、占用资源少，不需要完整的街道路网图。

![使用Delaunay分配的圣保罗大都市区乘客O-D矩阵（QGIS）](/assets/images/posts/Delaunay_matriz_od_saopaulo.png)

完整数据以及复现这张流量图的说明，见[官方仓库中的RMSP示例文件夹](https://github.com/d-camargo/desire_lines/tree/main/examples/RMSP)。

## 坐标参考系（CRS）的自动处理

要准确计算最短路径和距离，插件必须使用投影（以米为单位）坐标，而不是地理（以度为单位）坐标。0.2.0版本把这一步自动化了：

* **自动检测UTM带：** 根据输入数据找到对应的本地UTM带。
* **大范围区域的回退方案：** 如果分析范围很大，跨越多个UTM带，插件会自动选用**SIRGAS 2000 / Brazil Albers（EPSG:10857）**投影，保证在全国范围内计算结果在度量上保持一致。

## 灵活的输入与实时校验

这一版调整了使用方式，使其更贴合QGIS的日常工作流程。现在，项目面板中任何处于活动状态的图层，都可以直接在插件输入的下拉菜单中选择，不再局限于导入的特定文件名。

此外，插件会对**属性表进行实时校验**，在建模开始之前检查所需字段是否存在。输出的GeoPackage文件也可以完全自定义，保存路径设置清晰，并带有安全的默认值。

## 更便捷的分级渲染

查看结果不再需要手动配置：插件会自动应用基于**自然间断点（Natural Breaks，Jenks）**算法的分级样式。处理完成后，生成的图层会按分配的流量大小自动着色，主要的期望线和交通通道一目了然。样式仍然可以完全编辑，并与QGIS标准的符号系统面板相衔接。

## 如何安装

0.2.0版本可以下载后手动安装：

1. 在发布仓库中直接下载压缩包`desirelines-0.2.0.zip`。
2. 在QGIS中，打开菜单**插件 > 管理并安装插件**。
3. 选择**从ZIP安装**，然后指向下载的文件。

如需查看完整源代码或跟进开发进度，请访问[GitHub上的Desire Lines官方仓库](https://github.com/d-camargo/desire_lines)。
