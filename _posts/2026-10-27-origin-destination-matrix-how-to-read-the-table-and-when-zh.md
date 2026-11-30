---
layout: post
title: "起讫点矩阵：如何读懂这张表，以及何时改用堆叠格式"
description: "起讫点（O/D）矩阵怎么读：行、列、对角线与边际总量，它与产生-吸引（PA）矩阵的区别，以及什么时候应该把数据改成堆叠格式保存。"
lang: zh
ref: matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar
category: "交通运输工程"
image: /assets/images/posts/matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar.webp
permalink: /zh/2026/10/27/origin-destination-matrix-how-to-read-the-table-and-when.html
---

每一项交通需求研究都从一个简单的问题开始：每个地方有多少人出发，又去了哪里。**起讫点矩阵（Origem e Destino，简称O/D）**就是保存这个答案的表格。本文说明它是怎样构建的，以及如何读它的行、列和对角线。我还会介绍，为什么如今同样的数据常常改用另一种格式保存，也就是堆叠格式。

![期望线地图：各市的出行汇聚到一个中心，线条粗细与流量成正比](/assets/images/posts/matriz-origem-e-destino-como-ler-a-tabela-e-quando-empilhar.webp)

## 矩阵之前：分区与形心

要统计出行，首先要把区域划分为**交通分析区**（TAZ，英文 *Traffic Analysis Zones*）。每个分区是一块被当作单一单元处理的区域。在模型中，它由一个点来代表，即**形心**，出行从这里"出发"，也在这里"到达"。

在巴西，实践中的参考是[圣保罗地铁的起讫点调查](https://www.metro.sp.gov.br/pesquisa-od/)。无论哪种调查，分区的划法都不是中性的：落在一个分区内部的出行，在分区之间的分析中会消失。

## 什么是O/D矩阵

从形式上看，O/D矩阵是一张方形的双向表，行数和列数都等于分区数（n x n）。每个单元格 `T_ij` 保存从起点分区 `i` 出发、到达终点分区 `j` 的出行量。这个出行量对应一个确定的时段（[IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)）。时段很重要：早高峰矩阵和全天矩阵描述的是不同的现象。

经典的需求建模分为四个阶段：出行生成、出行分布、方式划分和路网分配。O/D矩阵是第二阶段的产物，即把各分区生成的出行分配到可能的目的地之间（[MIT，四阶段模型课程](https://ocw.mit.edu/courses/1-201j-transportation-systems-analysis-demand-and-economics-fall-2008/a73e9a7cb5edbbd0d0b955ca172c0856_MIT1_201JF08_lec05.pdf)）。

## 如何读：行、列和对角线

读法的约定是固定的：**行是起点，列是终点**。以A、B、C三个分区为例，表格如下：

| 起点 \ 终点 | A | B | C | 产生总量 |
|---|---|---|---|---|
| **A** | `T_AA` | `T_AB` | `T_AC` | `O_A` |
| **B** | `T_BA` | `T_BB` | `T_BC` | `O_B` |
| **C** | `T_CA` | `T_CB` | `T_CC` | `O_C` |
| **吸引总量** | `D_A` | `D_B` | `D_C` | `T` |

**主对角线**（`T_AA`、`T_BB`、`T_CC`，起点与终点重合）只记录**区内出行**：在同一分区内开始并结束的移动。其余单元格保存**区间出行**。[IPEA的报告](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)提醒人们注意这些滞留在对角线上的出行所占的比重。这个比重取决于分区的设计。

## 边际总量显示出行的两极

把一行相加，得到起点分区**产生**的出行总量：`O_i = Σ_j T_ij`。把一列相加，得到终点分区**吸引**的出行总量：`D_j = Σ_i T_ij`。所有单元格之和就是研究区域的出行总量，按行加或按列加结果相同（[MIT](https://ocw.mit.edu/courses/1-201j-transportation-systems-analysis-demand-and-economics-fall-2008/a73e9a7cb5edbbd0d0b955ca172c0856_MIT1_201JF08_lec05.pdf)；[代尔夫特理工大学](https://ocw.tudelft.nl/wp-content/uploads/transportation-lecturenotes.pdf)）。

在实践中，这些总量回答了规划中常见的一个问题：哪些分区产生大量出行，哪些分区吸引大量出行。通常，产生出行多的是居住区，吸引出行多的是就业和服务中心。

## 产生-吸引矩阵与起讫点矩阵并不相同

有一个区别让很多人感到困惑。**产生-吸引（PA）矩阵**以出行者的住所为基准来组织出行，不考虑行程的方向。因此，上班的去程和回家的返程都计入同一个产生分区。而**O/D矩阵**是有方向的，并且绑定于某个时间段。

所以早高峰的O/D矩阵是不对称的，从外围到市中心的流量很强。晚高峰的矩阵则呈现相反的流动。把PA矩阵当作O/D矩阵来用的人，就丢掉了这种方向信息。

## 把矩阵调整到观测总量

来自抽样或模型的矩阵，很少与真实的交通量或客流量计数吻合。为了让两者一致，人们使用**双比例平衡**，即*迭代比例拟合*（Iterative Proportional Fitting，IPF），也称Furness法或Fratar法。它交替地缩放行和列，直到矩阵的边际总量收敛到观测值（[MIT，O/D推断课程](https://ocw.mit.edu/courses/1-258j-public-transportation-systems-spring-2017/885a09028bf362983423907d32d179d5_MIT1_258JS17_lec10.pdf)；[IPEA](https://repositorio.ipea.gov.br/server/api/core/bitstreams/73062b38-3c78-4aae-9c44-590ab3a3cebd/content)）。

另一类方法是**双约束重力模型**。它依据**阻抗**来分配出行，阻抗即从一个分区到另一个分区的成本（时间、距离或广义成本）。同时，它遵守产生总量和吸引总量的约束（[代尔夫特理工大学](https://ocw.tudelft.nl/wp-content/uploads/transportation-lecturenotes.pdf)）。代尔夫特的同一份讲义还介绍了用增长系数更新矩阵的方法。

## 数据从哪里来

十年一次的住户调查，例如[圣保罗地铁](https://www.metro.sp.gov.br/pesquisa-od/)的调查，仍然是用来对样本做统计扩样的实地依据。这类调查正与**电子票务**的微观数据（智能卡，*smart cards*）结合使用，后者记录每一次上车。[圣保罗大学理工学院的一篇学位论文](https://teses.usp.br/teses/disponiveis/3/3138/tde-10072024-082128/pt-br.html)展示了如何利用这些记录构建公共交通的O/D矩阵，方法是把每张卡的行程串联起来。

新的数据来源也带来各自需要留意的地方。一项[关于瑞典诺尔雪平移动网络数据的研究](https://doi.org/10.1155/2020/3267474)，把手机推断出的需求与该市的需求模型作了比较。在原有分区下，两者的一致性很弱。当出行被汇总到数量更少的分区后，一致性变得显著。作者还观察到，随着提取出行所用的方法不同，各矩阵之间存在系统性差异。

## 堆叠格式（stacked）

n x n的表格是展示矩阵的经典方式，但并非保存矩阵最方便的方式。在**堆叠格式**（也叫长格式，或 *tidy*）中，表格的每一行是一个起点-终点对。流量和其他属性放在明确的列中：

| origin | destination | trips | mode | period |
|---|---|---|---|---|
| A | B | `T_AB` | 公交 | 早高峰 |
| A | C | `T_AC` | 公交 | 早高峰 |
| B | A | `T_BA` | 小汽车 | 早高峰 |

[美国联邦公路管理局（FHWA）的报告](https://www.fhwa.dot.gov/policyinformation/analysisframework/docs/long-distance_model_implementation_report_final.pdf)记录了从表格形式的调查数据到TransCAD等软件所用矩阵文件之间的转换。堆叠格式可以直接对接关系型数据库，以及Pandas、GeoPandas和dplyr等数据科学库。它还允许丢弃没有出行的配对，而不必保存一个值为零的单元格。

此外，堆叠格式是在QGIS中生成**期望线**的天然输入。表格的每一行变成一条连接两个形心的线段，线条粗细与流量成正比。

矩阵本身的形式也在研究中被讨论。[IEEE Transactions on Intelligent Transportation Systems上的一篇文章](https://doi.org/10.1109/tits.2019.2924971)认为，传统的O/D矩阵可能丢失地理信息。作为替代，作者提出了另一种结构，即O/D张量，用来为预测模型提供输入。

本文有一个局限：我收集的材料中没有测量每种格式的内存或处理开销。因此我在这里不比较性能，只讨论数据的组织方式。

## 小结

打开一个O/D矩阵时，请核对四件事：

- 所用的分区；
- 它覆盖的时段；
- 这张表是PA还是O/D；
- 边际总量是否已按观测计数调整过。

如果下一步是用Python、R或地理信息系统做分析，请用堆叠格式保存数据。n x n的表格留到展示的时候再用。

## 从矩阵到期望线：Desire Lines插件

正是为了这最后一步，我开发了**Desire Lines**，这是一个根据O/D矩阵构建期望线的插件。它支持本文讨论的两种形式：n x n表格和堆叠格式。因此，矩阵可以按它到你手里时的格式直接导入，每个起点-终点对都会变成一条连接两个形心的线。
