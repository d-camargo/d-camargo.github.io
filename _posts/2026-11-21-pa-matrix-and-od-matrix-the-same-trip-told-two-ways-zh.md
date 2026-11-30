---
layout: post
title: "PA矩阵与OD矩阵：同一次出行的两种讲法"
lang: zh
ref: matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos
category: "交通运输工程"
image: /assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp
permalink: /zh/2026/11/21/pa-matrix-and-od-matrix-the-same-trip-told-two-ways.html
---

两张表可以描述一座城市里完全相同的出行，单元格却几乎都不一样。**产生-吸引（PA）矩阵**与**起讫点（OD）矩阵**就是这种情况。本文说明两者各记录什么，交通模型为什么同时使用它们，以及如何从一种转换为另一种。文中的两个数值示例来自英国政府的技术指南和加州大学尔湾分校（UC Irvine）的一门课程。

![等距插画，画面从中间分成两半：左侧，箭头把居住区与就业中心连接起来；右侧，道路、公交和火车上标有起点、终点标记和时钟；中央，循环的箭头表示两种矩阵之间的转换](/assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp)

## 这些矩阵出现在哪里

经典的交通规划使用**四阶段模型**。第一阶段是出行生成：每个分区产生和吸引多少出行。随后是出行分布（出行去往哪里）、方式划分（使用哪种交通方式）和路网分配（经过哪些道路）。《[Transportation Planning Handbook](https://doi.org/10.1002/9781119174660)》（第239页）指出，这一模型是需求预测中使用最广的方法。

城市被划分为**交通分析区（TAZ）**，即作为统计单元的小块区域。出行矩阵是一张表，每一行和每一列都是一个分区，每个单元格保存连接该分区对的出行量。

区分PA与OD的问题很简单：表中的行代表什么？在PA矩阵中，行是出行**产生**的分区。在OD矩阵中，行是车辆或人员实际**离开**的分区。

## PA矩阵：以出行者的住所为基准

在**基于住家**的出行中（英文 *home-based*，例如家到单位、家到学校），产生端始终是居住的一端。行程方向无关紧要：上班的去程和回家的返程，产生分区都是这个人居住的地方。**吸引**端是活动的一端，如工作地、学校或商店。两种格式之间的区别见英国交通部（Department for Transport）技术指南[TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf)的附录D。[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf)的规划课程材料也讨论了这一点。

因此，全天的PA矩阵高度**不对称**。从居住地到工作地的单元格累计了该分区对的去程和返程，反方向的单元格则很少甚至为零。这种不对称是有用的信息：它显示了卧城式居住区与就业中心之间的失衡。

有一个例外。在**非基于住家**的出行中（*non-home-based*，例如从单位到餐厅、从商店到银行），两端都不是住所。此时按惯例把起点视为产生，把终点视为吸引。这类出行因此一开始就是OD格式（[TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)）。

## OD矩阵：地理位置、方向与时段

OD矩阵记录的是实际的移动。**起点**是某一时刻移动开始的地点，**终点**是移动结束的地点。因此OD矩阵只有与某个时段绑定才有意义：早高峰、晚高峰、平峰或全天。《[Transportation Planning Handbook](https://doi.org/10.1002/9781119174660)》（第1068页）同样把需求视为按一天中的时段估算。

在全天范围内，OD矩阵趋于**对称**：早上从分区i去分区j的人，下午通常从j返回i。下文[TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf)的两分区示例展示了这种平衡。但在单个高峰内，矩阵是失衡的，几乎只有单一方向。下文[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf)的五分区习题说明了这种情形：早高峰时，出行只从居住分区出发。

[弗吉尼亚理工大学](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content)的一项研究生研究还补充了另一处差异。在PA表中，区域内各分区的产生量之和等于吸引量之和。按时段划分的OD矩阵则没有这个性质。

## 两分区示例

[TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf)附录D的教学示例使用一个有两个分区的区域。分区1住着10,000人，在分区2工作。分区2住着1,000人，在分区1工作。每人每天一去一回，共计22,000次出行。

在全天PA矩阵中，分区1这一行接收其居民的20,000次出行（10,000次去程加10,000次返程），全部由分区2吸引。分区2这一行接收2,000次出行，由分区1吸引。

| PA（全天） | 分区1 | 分区2 |
|---|---|---|
| **分区1** | 0 | 20,000 |
| **分区2** | 2,000 | 0 |

在全天OD矩阵中，起作用的是实际方向。从1到2的有分区1居民的10,000次去程和分区2居民的1,000次返程，共11,000次。从2到1的有分区2居民的1,000次去程和分区1居民的10,000次返程，同样是11,000次。

| OD（全天） | 分区1 | 分区2 |
|---|---|---|
| **分区1** | 0 | 11,000 |
| **分区2** | 11,000 | 0 |

两张表的总量相同（22,000次出行），但内部的单元格讲述的是不同的故事：PA显示谁住在哪里、在哪里工作；OD显示每个方向上有多少交通量通过。

## 模型为什么两种都用

出行生成与出行分布阶段使用PA格式。每个分区的产生量取决于住户数据（人口、收入），吸引量取决于土地利用（就业岗位、入学人数、商业面积）。保持这种联系，模型才能对人口和土地利用的变化作出响应。英国的可变需求建模指南正是出于这个原因，建议使用PA格式或*tour*结构（出行链）工作（[TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)）。

交通分配阶段的做法正好相反。它把车辆加载到路网的各路段上，以估算延误和拥堵。为此，它需要知道每次出行的方向和时间。按[Hoel等人](https://openlibrary.org/isbn/9780495667896)的描述（第637页），分配从起讫点对以及车辆随时间离开各起点的速率出发。这些数据构成一个OD矩阵。因此，分配需要按时段划分的OD矩阵。

四阶段模型的参考书籍描述了同样的转换。据[McNally](https://doi.org/10.1108/9780857245670-003)（第15页），出行分布输出的矩阵是PA格式。之所以把它们转换为OD，是因为路径选择需要这种格式，并按一天中的时段做调整。[Ortúzar与Willumsen](https://doi.org/10.1002/9781119993308)记录了同一点：在分配之前，PA矩阵必须变成有方向的OD矩阵。

美国联邦公路管理局（FHWA）关于[多分辨率建模](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf)的报告，对**动态交通分配**（DTA）和微观仿真提出了同样的要求。两者都使用随时间变化的OD矩阵。该报告我只查阅了摘要。

## 如何把PA转换为OD

转换在分配之前立即进行，按时间段把去程和返程分开（[TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)）。[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf)的材料把规则写成：

**T<sub>ij</sub><sup>OD</sup> = PAFactor × T<sub>ij</sub><sup>PA</sup> + APFactor × T<sub>ji</sub><sup>PA</sup>**

**PAFactor**是该出行目的的出行中，在该时段内按去程方向（从产生端到吸引端）发生的比例。**APFactor**是按返程方向发生的比例。第二项使用PA矩阵的**转置**（用T<sub>ji</sub>代替T<sub>ij</sub>）。原因在于物理意义：住在j、在i工作的人，其返程是从i到j的移动。

这些系数来自去程和返程出发时间的分布。[Ortúzar与Willumsen](https://doi.org/10.1002/9781119993308)指出，这类信息最好通过住户调查获得。也有参考值可用。一份[需求预测参数报告](https://doi.org/10.17226/14665)（第165页）给出了一张表，按一天中的时段、出行目的和方向列出分布。

在全天范围内，去程与返程平衡时，每个系数都是一半。套用到两分区示例：20,000的一半（10,000）加2,000的一半（1,000），得到从1到2的11,000次出行。反方向的计算得到相同的值，这就还原了对称的OD矩阵。

## 五分区示例与不同的时段

[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf)的习题使用一个假设的五分区区域。分区3和5只有居住功能，分别产生300次和700次家到单位的出行。分区1、2和4是就业中心，分别吸引450次、250次和300次出行。由于只有两个分区产生、只有三个分区吸引，PA矩阵可以放进一张紧凑的2x3表中，每天共1,000次出行。

在习题的早高峰中，返程系数为零。只有从3和5出发前往1、2和4的出行。因此，就业分区对应的行在OD矩阵中全为零。

在晚高峰，流向几乎完全反转：出行从1、2和4出发，前往3和5。仍有一小部分去程。为了容纳两个方向的流量，OD矩阵需要完整的5x5结构。2x3的PA矩阵在每个时段都会变成一个不同的5x5 OD矩阵。

## 从人到车辆

出行分布得到的是**人次出行**，而道路分配使用的是**车次出行**。下一步，把按小时划分的OD矩阵中的每个单元格，除以**平均车辆载客人数**（AVO），这个数值随出行目的而变。在[UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf)的习题中，家到单位采用的载客人数约为每车1.10人。其他基于住家的出行目的约为1.40人。

商用车和货运矩阵本身就是OD格式，在这一步之后再加总。北卡罗来纳州交通部的手册（[NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf)）描述了按车辆类别的这种划分：小汽车、卡车和半挂车。同一手册还讨论了如何把日交通量转换为按小时的矩阵。在城市物流文献中，[Taniguchi](https://openlibrary.org/isbn/9781482208924)（第102页）也使用按车型划分的货运OD矩阵。

## 只调整OD矩阵的风险

路侧的交通量计数和自动传感器只测量实际流量，也就是OD信息。一种调整方法是NCHRP 255迭代平衡，由[NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf)介绍。另一种是**基于计数的OD矩阵估计**（ODME）。两者都通过调整矩阵来复现观测到的交通量。

调整是有代价的。[TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf)提醒，直接用计数来校准OD矩阵，可能破坏它与PA矩阵所承载的行为之间的一致性。这种行为是人们居住地与活动场所位置之间的关系。一个与当前计数吻合的矩阵，并不能保证对土地利用不同的情景给出良好的预测。

## 小结

PA矩阵回答谁产生出行、谁吸引出行，因此为出行生成和出行分布提供输入。OD矩阵回答交通在何处、何时通过，因此为分配提供输入。两者之间的转换取决于按时段划分的去程与返程系数，以及矩阵的转置。关于资料来源要说明一点：两个数值示例来自政府技术文件和课程材料，而不是同行评审的论文。文中引用的书籍用作概念上的支撑。如果你在使用需求模型，在与计数对比或加载到路网之前，值得先确认每个矩阵是什么格式。

## 参考文献

- Department for Transport (2020). *TAG Unit M2.1: Variable Demand Modelling*. UK Government. [Link](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf).
- Department for Transport (2020). *TAG Unit M2.2: Base Year Demand Matrix Development*. UK Government. [Link](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf).
- Federal Highway Administration (2021). *Multiresolution Modeling for Traffic Analysis: State-of-Practice and Gap Analysis Report* (FHWA-HRT-21-082). U.S. Department of Transportation. [Link](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf).
- Hoel, L. A., Garber, N. J., Sadek, A. W. (2011). *Transportation Infrastructure Engineering: A Multimodal Integration*. Cengage Learning. [ISBN 9780495667896](https://openlibrary.org/isbn/9780495667896).
- McNally, M. G. (2007). The Four-Step Model. In: *Handbook of Transport Modelling*. Emerald Group Publishing. [DOI](https://doi.org/10.1108/9780857245670-003).
- McNally, M. G. (2024). *CEE 123 Transport Systems 3: Planning & Forecasting, Homework #7: Trip Table Adjustments (Solutions)*. University of California, Irvine. [Link](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf).
- Meyer, M. D. (ed.) (2016). *Transportation Planning Handbook*. Wiley. [DOI](https://doi.org/10.1002/9781119174660).
- North Carolina Department of Transportation (2019). *Origin-Destination Matrix Volume Development Techniques for the North Carolina Department of Transportation*. NCDOT, Transportation Planning Branch. [Link](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf).
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley. [DOI](https://doi.org/10.1002/9781119993308).
- Cambridge Systematics et al. (2012). *Travel Demand Forecasting: Parameters and Techniques* (NCHRP Report 716). Transportation Research Board. [DOI](https://doi.org/10.17226/14665).
- Taniguchi, E., Thompson, R. G. (eds.) (2015). *City Logistics: Mapping the Future*. CRC Press. [ISBN 9781482208924](https://openlibrary.org/isbn/9781482208924).
- Virginia Tech (2004). *Origin-Destination Trip Table Generation and Estimation Techniques*. VTechWorks. [Link](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content).
