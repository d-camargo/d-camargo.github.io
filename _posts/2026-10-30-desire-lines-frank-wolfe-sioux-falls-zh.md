---
layout: post
title: "Sioux Falls与Frank-Wolfe：Desire Lines中的均衡交通分配"
lang: zh
ref: desire-lines-frank-wolfe-sioux-falls
category: "交通运输工程"
image: /assets/images/posts/desire-lines-frank-wolfe-sioux-falls.webp
permalink: /zh/2026/10/30/desire-lines-frank-wolfe-sioux-falls.html
---

均衡交通分配是交通规划工具在考虑拥堵时要解决的问题。LeBlanc、Morlok和Pierskalla在1975年发表的论文说明了如何在道路网络上计算它，论文使用的Sioux Falls路网，后来成为衡量各种实现的测试网络。**Desire Lines**的0.7.1版本开始用Frank-Wolfe算法做均衡分配，我在同一个路网上验证了结果。

![Sioux Falls路网，深色背景上绘有粗细不一的流量线条](/assets/images/posts/desire-lines-frank-wolfe-sioux-falls.webp)

## 为什么1975年的论文很重要

在它之前的历史有四个步骤：

- **1952年：** Wardrop提出用户均衡原理：没有任何驾驶员能靠单独改变路线来缩短自己的出行时间。
- **1956年：** Beckmann、McGuire和Winsten证明，这种均衡是一个凸优化问题的解。Ortúzar和Willumsen（2011）概括了后续发展：原理出现在1952年，数学表述晚了四年，而适用于实际应用的算法又过了“数年”（原文为“it took several more years”）才出现。
- **1956年：** Frank和Wolfe发表了一种非线性规划算法。
- **1975年：** LeBlanc、Morlok和Pierskalla（*Transportation Research* 9，309-318）把Frank-Wolfe应用到Beckmann的表述上，证明道路网络上的均衡是可以计算的。测试案例就是Sioux Falls。

此后这个路网一直在使用。它属于公开的**Transportation Network Test Problems**数据集（TNTP，由Hillel Bar-Gera整理），保存在[bstabler/TransportationNetworks](https://github.com/bstabler/TransportationNetworks/tree/master/SiouxFalls)仓库中。数据集的README写道，这个路网“was used in many publications”（在许多出版物中使用过），并且适合调试代码（“good for code debugging”）。我在这里也是这样用它的。

## 问题与路网

存在拥堵时，路段的出行时间取决于流量，而流量又取决于时间，因为驾驶员按时间选择路线。**全有全无**（AoN）忽略了这个循环：它把全部需求加载到自由流最短路径上。它可以用来诊断哪里会缺少容量，但它不是均衡解。

**Frank-Wolfe**（FW）通过迭代来处理这个循环。每次迭代中，它用当前时间做一次全有全无加载，得到一个方向，再通过对Beckmann函数的**线搜索**决定沿该方向前进多远。Ortúzar和Willumsen描述的是同一机制：最近一次全有全无分配给出一个下降方向。**MSA**（连续平均法）使用同样的方向，但在第k次迭代中按固定步长1/k前进，不做搜索。

路段时间遵循**BPR**函数，参数采用数据集的常用取值：

`t = t0 · (1 + 0.15 · (v/c)^4)`

其中`t0`是自由流时间，`v`是流量，`c`是容量。

根据TNTP的README，这个路网的基本情况如下：

- 24个分区和节点，76条有向路段，528个有需求的O/D对，共360,600次出行。
- 数据集自己就提醒，这个路网“is not considered as a realistic one”（不被视为真实路网）。
- 节点坐标是人工生成的，用来还原论文中的示意图。
- 论文中的需求（表1）以千辆/日为单位。TNTP中把它乘以了100，相当于日流量的0.1，可以近似理解为小时流量。
- 自由流时间的单位是0.01小时。
- 其他出版物中还存在与此略有差异的路网版本。因此下面的比较对象是TNTP版本，而不是“论文”。

![Sioux Falls路网，24个带编号的节点和76条成对绘制的有向路段；每条路段的粗细与其容量成正比](/assets/images/posts/desirelines01/1.webp)

*图1：路网。每一对线是方向相反的一对路段。粗细表示容量，图例给出四个参考值（5,000、10,000、20,000和25,000）。*

图2在同一个路网上叠加了需求。这些是**期望线**，与[关于起讫点矩阵的文章](/zh/2026/10/27/origin-destination-matrix-how-to-read-the-table-and-when.html)中出现的是同一个概念：期望线显示人们想去哪里，分配则显示他们走哪条路。

![Sioux Falls的期望线：24个节点之间的直线，粗细和不透明度随每一对之间的出行次数增加；最粗的线集中在10号节点周围](/assets/images/posts/desirelines01/2.webp)

*图2：期望线。每条直线连接一对分区，数值是往返出行次数之和。粗细表示该对的出行次数（图例：200、800、1,600和2,400）。*

## Desire Lines在这个主题上的做法

插件的**公路分配**面板提供三种方法：AoN、MSA和Frank-Wolfe。FW是面板的默认方法，默认设置为100次迭代、相对间隙0.001。在0.7版本之前，默认设置是10次迭代的MSA。

图3是FW在Sioux Falls路网上迭代100次的结果。

![Sioux Falls路网，显示Frank-Wolfe迭代100次分配的流量；路段粗细为流量，颜色随流量/容量比从浅灰变为深棕](/assets/images/posts/desirelines01/3.webp)

*图3：FW迭代100次分配的流量。粗细表示流量（图例：2,000、5,000、10,000和20,000，单位与TNTP需求一致，可近似理解为小时流量），颜色表示v/c比，色条范围为0到2.56。最大的比值出现在6号和8号节点之间的路段上。*

### 对照参考解的验证

对每条路段，误差为`|v − vref| / vref`，其中`vref`取自TNTP的参考解（`SiouxFalls_flow.tntp`）。参考的系统总出行时间（TSTT）为7,480,225。

| 场景 | 最大误差 | 平均误差 | TSTT | 相对间隙 |
|---|---|---|---|---|
| MSA，10次迭代（原默认设置） | 69.6 % | 13.7 % | 9,342,350 | 0.102 |
| MSA，100次迭代 | 8.9 % | 1.5 % | 7,622,065 | 0.0092 |
| Frank-Wolfe，50次迭代 | 5.3 % | 0.96 % | 7,484,340 | 0.0031 |
| **Frank-Wolfe，100次迭代（默认）** | **2.3 %** | **0.46 %** | **7,476,227** | **0.0014** |
| Frank-Wolfe，300次迭代 | 0.71 % | 0.14 % | 7,478,543 | 0.0004 |

图4把原默认设置和当前默认设置的逐路段误差并排放在一起。

![并排的两幅Sioux Falls地图，显示逐路段误差：左侧是迭代10次的MSA，许多路段为深棕色；右侧是迭代100次的Frank-Wolfe，几乎全部为浅灰色](/assets/images/posts/desirelines01/4.webp)

*图4：相对参考解的逐路段误差。色标范围为0到10 %，超出的值显示为色条末端的颜色。左侧为迭代10次的MSA（最大误差69.6 %，平均13.7 %）。右侧为迭代100次的Frank-Wolfe（最大误差2.3 %，平均0.46 %）。*

关于间隙有一个细节。迭代100次时，FW结束时的间隙是0.0014，高于0.001的容差。在面板默认设置下，终止运行的是迭代次数上限，而不是容差。在这个路网上，FW的间隙在第132次迭代时才首次降到0.001以下。它并不单调下降，而是在相邻迭代之间来回波动，如图5所示。

![相对间隙对迭代次数k（1到300）的对数坐标图，MSA为灰色，Frank-Wolfe为金色，虚线位于10的负3次方](/assets/images/posts/desirelines01/5.webp)

*图5：收敛情况。横轴：迭代次数k。纵轴：对数坐标的相对间隙。虚线标出10⁻³，即面板的默认容差。*

### 少了多少次迭代

我没有照搬文档中的某个倍数，而是在两次300次迭代运行的间隙序列上做了测量：

- FW在第50次迭代时达到0.0031的间隙。MSA直到第297次迭代才达到这个水平，约为前者的6倍。
- 迭代100次的FW，间隙为0.0014。而MSA迭代300次后是0.0031，超过前者的两倍，并且在300次之内始终没有达到0.0014。

这个结论只适用于这个路网和这个标准（间隙）。在其他路网上，比值可能不同。

## Frank-Wolfe的局限

Ortúzar和Willumsen描述了图5所显示的行为：Frank-Wolfe“tends to converge rapidly over early iterations but less so as it starts to approach the optimum”（前几次迭代收敛很快，接近最优解时则变慢），而且路段流量在迭代之间容易来回波动，使最终精度更难达到。两位作者还介绍了在路径流空间中工作的替代方法，例如Jayakrishnan等人（1994）的梯度投影算法，并指出这些方法在大型拥堵路网上收敛性质更好。Desire Lines目前提供AoN、MSA和FW。插件中没有基于路径的方法，这篇文章也不承诺会有。

## 数据准备方面的一课

误差并不总是来自算法。方法文档的第6节记录了一个案例：数据和配置都与TNTP相同，只是把**每个要素当作双向**而不是单向，最大误差就升到73.6 %，平均误差升到19.4 %，TSTT变为3,743,234，约为参考值的一半。

原因在于容量。TNTP路网已经把两个方向作为独立的路段给出，共有38对相反方向的路段。如果插件为每个要素都生成两个方向，每个方向就有两条容量相同的平行弧段，有效容量因此翻倍。容量翻倍后，出行时间下降，TSTT也随之下降。

在QGIS中，分配之前请检查公路图层的**方向字段**。插件读取`mao_unica`（也识别`oneway`、`one_way`和`sentido_unico`）。如果为真，只生成沿几何方向的弧段。如果为假，则生成两个方向。每个方向各有一条记录的路网，必须标记为单向。

## 复现与核对

数据和测试位于插件仓库[github.com/d-camargo/desire_lines](https://github.com/d-camargo/desire_lines)中：路网在`test/data/sioux_falls`，测试在`test/test_sioux_falls_ue.py`。测试以300次迭代运行FW、以500次迭代运行MSA，并与参考解比较，FW的容差为最大误差2 %、平均误差0.5 %、TSTT 0.5 %。如果代码改动使结果变差，测试就会失败。这就是把基准当作合约来用。

## 下一步

Sioux Falls是一个实验室。下一步是让同一个引擎在GisBR提供的真实路网上运行，该路网在[关于交通网络与分配的文章](/zh/2026/10/17/gisbr-transport-networks-routing-assignment.html)中有说明。这是下一篇文章的主题。

0.7.1版本可在GitHub上的插件仓库获取，[文档](https://desirelines.dcamargo.com.br)介绍了该面板。

## 参考文献

- Wardrop, J. G. (1952). Some theoretical aspects of road traffic research. *Proceedings of the Institution of Civil Engineers*, Part II, 1, 325-378.
- Beckmann, M., McGuire, C. B., Winsten, C. B. (1956). *Studies in the Economics of Transportation*. Yale University Press.
- Frank, M., Wolfe, P. (1956). An algorithm for quadratic programming. *Naval Research Logistics Quarterly*, 3, 95-110.
- LeBlanc, L. J., Morlok, E. K., Pierskalla, W. P. (1975). An efficient approach to solving the road network equilibrium traffic assignment problem. *Transportation Research*, 9, 309-318.
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley.
- Bar-Gera, H. *Transportation Network Test Problems* (TNTP). 仓库 [bstabler/TransportationNetworks](https://github.com/bstabler/TransportationNetworks)，SiouxFalls文件夹。
