---
layout: post
title: "SIG-Bus：从操作界面到PDF报告"
lang: zh
ref: sig-bus-usabilidade-relatorio
category: "交通运输工程"
image: /assets/images/posts/sigbus01/1.png
permalink: /zh/2026/06/26/sig-bus-usability-report.html
---

SIG-Bus的界面是有意保持克制的：每个按钮对应分析流程的一个步骤，没有任何字段会索要插件自己可以推导出来的信息。结果是一个操作很少、顺序分明的面板。

![QGIS中SIG-Bus的数据输入界面](/assets/images/posts/sigbus01/1.png)

上图是数据输入界面，GTFS文件和需求文件都在这里导入。示例使用的是贝洛奥里藏特（Belo Horizonte）市的数据，可通过以下链接获取：

1. [GTFS](https://dados.pbh.gov.br/dataset/gtfs)
2. [各站点需求](https://dados.pbh.gov.br/dataset/estimativa-de-embarque-nos-pontos-de-parada-anterior)

当已经存在包含全部图层的QGIS项目时，使用**Reconectar GeoPackage**（重新连接GeoPackage）按钮，只需重新连接到插件即可重建筛选条件。

## 分为两个选项卡的结构

界面分为**数据输入**和**分析**两个选项卡。这样划分反映了工作中真实存在的不对称：准备数据每次分析只做一次；筛选线路、分配需求和导出，则是用户反复循环、直到得到所需范围的环节。

**数据输入**选项卡有依次执行的三个操作：

1. **验证GTFS：** 校验feed，必要时合成`calendar.txt`。许多feed没有常规格式的这个文件，而是采用例外模式（`calendar_dates`），逐一登记每个运营日期。插件会识别这种情况，并根据实际运营日期生成一份每周日历，保存为`gtfs_corrigido.zip`。
2. **加载GTFS：** 把文件转换为GeoPackage（`feed.gpkg`），并将图层添加到项目中。加载在后台线程（`QgsTask`）中运行，避免读取`stop_times.txt`时界面卡死，贝洛奥里藏特feed中的这个文件有136 MB。
3. **导入需求CSV：** 导入BHTrans的SIU系统按站点统计的上车数据，存入第二个GeoPackage（`sigt.gpkg`）。

选择GeoPackage作为存储格式是经过考虑的。与临时图层或shapefile不同，`.gpkg`可以在不同会话之间保留，并能用任何SQLite工具查看，这简化了调试，也让数据可以被其他系统使用。

![QGIS中SIG-Bus的分析界面](/assets/images/posts/sigbus01/2.png)

**分析**选项卡集中了处理步骤：选择线路、设定时段、分配需求和生成报告。

## 筛选与分配

在**分析**选项卡中，用户输入线路的`route_short_name`（例如`101`），并选择时间范围（全天或具体某一小时，0时至23时）。确认后，三项操作并行进行：

- 通过子集筛选，在`shapes`图层中高亮显示该线路的走向。
- 在`dados_demanda`图层中，将需求筛选为该线路的数据。
- 在后台构建`horarios_paradas`图层：它合并`stop_times`、`trips`和`stops`，显示该线路所有班次的发车和到达时间。

![地图显示针对所选线路筛选后的需求点](/assets/images/posts/sigbus01/3.png)

在上面的地图中，只有所选线路的上车点保持可见，位于高亮显示的线路走向之上。

**Alocar Demanda**（分配需求）会生成`tramos_demanda`图层：每一对相邻站点对应一个路段，包含`embarques`、`passageiros_acum`和`n_viagens`字段。载客量按累加方式计算：第*i*站的上车人数加到之前各站的总数上。由于SIU的CSV只记录上车，不记录下车，结果是**实际载客量的上限**，适合用来比较同一条线路的不同路段，并识别客流量最大的路段。

![应用需求分配之后的插件窗口](/assets/images/posts/sigbus01/4.png)

一个值得注意的实现细节：SIU的点位没有`stop_id`。与GTFS站点的关联通过地理邻近性完成，但候选集仅限于所选线路和方向的**主导shape**上的站点，这样可以避免空间连接捕获到同一走廊内平行线路的站点。

![放大线路走向：线宽随各路段累积载客量增大](/assets/images/posts/sigbus01/5.png)

渐变符号系统会自动应用。放大到线路走向后，一眼就能读懂：每个路段的线宽随累积载客量增大，因此该线路载客最多的位置清晰可见。

## PDF报告

**Gerar Relatório**（生成报告）按钮会导出A4横向的PDF，每个方向一页。每页包含三个要素：

- **载客量地图：** 按`passageiros_acum`渐变显示的符号系统，叠加在线路走向上。
- **聚类地图：** 对上车站点进行K-means聚类，由QGIS的`native:kmeansclustering`生成，按聚类设置符号。
- **条形图：** 各站点的上车人数，直接使用`QPainter`和`QImage`绘制。QGIS的标准安装中没有matplotlib，所以图表由Qt的图形API生成。

报告使用QGIS原生的打印API `QgsPrintLayout`。这一选择使其与插件的其余部分保持一致（没有外部依赖），并整合项目中已经渲染好的地图，包括比例尺和符号系统。

---

[本系列的上一篇文章](https://www.dcamargo.com.br/zh/2026/06/16/sig-bus-gtfs-demand-qgis.html)详细介绍了需求分配模型和数据结构方面的决策。下一部分将介绍Diagrama de Blocos（区块图），即插件中的车队分配工具。

代码仓库位于[GitHub](https://github.com/d-camargo/sig-bus)。用于复现分析的贝洛奥里藏特GTFS feed位于`docs/gtfsfiles.zip`。
