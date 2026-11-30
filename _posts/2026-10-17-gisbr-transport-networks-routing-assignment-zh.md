---
layout: post
title: "GisBR：在QGIS中直接用于路径计算和交通分配的交通网络"
lang: zh
ref: gisbr-redes-transporte-roteamento-alocacao
category: "交通运输工程"
image: /assets/images/posts/gisbr-redes-transporte.webp
permalink: /zh/2026/10/17/gisbr-transport-networks-routing-assignment.html
---

建立交通网络模型时，惯常的做法是下载DNIT（巴西联邦公路管理机构）的SNV（国家公路系统）、各州DER（州公路局）的shapefile，再加一份OSM提取数据。每一份数据格式不同，坐标系不同，彼此没有任何共同节点。只有重投影并拼接完成之后才能做路径计算，而且还留有一个风险：在米纳斯吉拉斯州，DNIT的945个路段中有414个标记为`PLA`，即规划中的公路，会算出虚假路线。

![金色线条组成的路网，左侧是零散的路段，右侧是带有光流的连通网络](/assets/images/posts/gisbr-redes-transporte.webp)

## 建模之前的工作

路径计算和交通分配以图为前提：弧段终止于节点，相邻弧段共用节点，并带有速度和长度属性。原始数据并不是这样到来的。每个数据源有自己的几何、自己的CRS（坐标参考系）和自己的分段标准，本该相接的线端点之间相隔几米，并没有接上。

还有重复的问题。在孔塔任（Contagem），DNIT重复记录了重合联邦公路的几何：BR-040和BR-135沿23.5公里重叠出现。如果不加处理就放进模型，同一段路面会被计算两次。采集、重投影和拓扑清理占去任何网络项目的第一阶段，而这时连第一条路线都还没算出来。

GisBR是我开发的QGIS插件，负责这个阶段。下面几节说明它替代了每一个手工步骤的哪些内容。

## 一个市，一个面板，一个GeoPackage

GisBR只依赖PyQGIS和Python标准库运行，不需要`pip install`。流程从诊断面板开始：我选择州，选择市（或区域范围），勾选需要的数据源，然后点击**Carregar selecionadas**（加载所选项）。所有结果以SIRGAS 2000（EPSG:4674）输出，保存在一个GeoPackage中。

数据源按九个主题轴组织。交通网络位于轴**1. Transportes**（交通），这也是本文的主题；其他轴遵循同样的流程，无需单独下载。另外还有都市圈模式，包含IBGE（巴西国家统计局）目录中的84个都市圈（RM），适用于研究范围超过一个市的情况。

关键在于哪些事情不再需要做：要访问的网站清单、要转换的格式，以及逐图层搭建的QGIS工程。

## 具有真实拓扑的OSM路网

OSM路网导入时，way已经在共用的`node_id`处拆分成弧段，也就是OSM本身已经记录的拓扑。`osm_links`和`osm_nodes`图层带有`arc_id`、`from_node`和`to_node`、连通分量以及节点度。用于建模的字段有`maxspeed`、`velocidade_kmh`和`comprimento_m`。这正是图所需要的，中间不需要任何构建步骤。

路网可以是机动车网络或步行网络，加载在后台运行，带有进度条和取消按钮。对于都市圈，OSM路网来自预先构建的数据库，带有sha256校验和本地缓存。

[7月关于OSM路网的文章](/zh/2026/07/06/gisbr-0-3-2-osm-fim-experimental.html)介绍过这一图层的第一版。此后拓扑已经重做，[OSM路网指南](https://gisbr.dcamargo.com.br/guias/vias/)详细说明了各个字段。

## 把官方公路和铁路变成可路径计算的网络

城际路网通常最费工夫。从1.2.0版本起，六个官方数据源可以变成可路径计算的网络，每个都有links、nodes、问题和被移除的路段：

- DNIT/SNV
- DER-MG（米纳斯吉拉斯州）
- DER-PR（巴拉那州）
- Siga-GO（戈亚斯州路网）
- 基础设施部（MInfra）铁路
- IBGE BC250（铁路）

BC250的公路不纳入，因为该图层混合了不同的管辖权。

构建网络时，GisBR会应用自动修正：1米以内的端点会合并，10米以内的T形交汇会把目标线打断并把端点接在那里，重合的弧段会合并为一条。孔塔任重复的联邦公路就是这种情形。每一项修正都以`severidade=corrigido`记录，因此不会有任何悄悄发生的改动。

不存在的东西会被移出网络。规划路段（`PLA`，或者状态为规划、研究中、在建的铁路）进入被移除图层，这一下就去掉了在MG会算出虚假路线的414个DNIT路段。DER重复记录的联邦公路，在同时勾选DNIT时也会被移除：在孔塔任的范围内，DER-MG的44个路段中有22个是联邦公路。

有一个限制：官方路网不带交通方向，因此得到的网络是双向的。

## 网络中错误的清单

由真实数据生成的网络是有缺陷的，重要的是在运行模型之前找到它们，而不是在分配结果里才发现。因此GisBR在links和nodes图层旁边还保存一个问题图层（OSM路网中为`osm_problemas`），带有类型和严重程度，可以筛选并在地图上查看。

部分类型如下：`ilha`，与其余部分断开的一组弧段，任何路线都无法到达；`mao_unica_sem_saida`，单行道把流量困住；`ponta_quase_conectada`，两个几乎相接的端点，很可能本该相接；`cruzamento_sem_no`，线相交却没有节点，可能是错误，也可能是一座立交桥。在官方路网中，最后这一类只会被标出，从不修改。

悬挂端点，也就是普通的断头路，不会被列出，因为这在路网中是正常情况。

## 从网络到路径计算和交通分配

网络准备好之后，后续工作取决于具体研究。Desire Lines是我的另一个插件，它有一个**Alocação em rodovias**（公路分配）标签页，基于GisBR获取的DNIT/SNV加DER路网工作，这是一项已声明的依赖。每个方向的通行能力遵循HCM第6版，分配可以选择全有全无或均衡（采用BPR函数的MSA，即连续平均法），服务水平由v/c比得出。重点是公路而不是城市道路，更多细节见[项目页面](/zh/portfolio/desire-lines.html)。

[Logis](/zh/2026/08/26/logis-plugin-qgis-coleta-residuos.html)使用GisBR在Rede Viária（路网）面板中下载的市级路网，来规划垃圾收运路线（TSP和CVRP）。

如果更喜欢脚本，可以通过Processing直接调用OSM路网，使用`gisbr:osm_network`算法，它返回`LINKS`、`NODES`和`PROBLEMAS`：

```python
processing.run("gisbr:osm_network", {
    "CODE": "3118601",   # código IBGE do município
    "REDE": 0,           # 0 = veicular
    "LINKS": "TEMPORARY_OUTPUT",
    "NODES": "TEMPORARY_OUTPUT",
    "PROBLEMAS": "TEMPORARY_OUTPUT",
})
```

关于需求，GisBR使用osm2gmns的判定规则加载OSM的POI（`osm_pois`），`gisbr:export_poi_gmns`算法会写出一个采用osm2gmns和grid2demand布局的`poi.csv`。

## 如何开始

GisBR位于[QGIS官方插件仓库](https://plugins.qgis.org/plugins/gisbr/)。分步说明在[安装](https://gisbr.dcamargo.com.br/instalacao/)页面，代码在[GitHub](https://github.com/d-camargo/gisbr)。

安装之后，打开面板，选择一个市，勾选Transportes轴中的数据源。[交通网络指南](https://gisbr.dcamargo.com.br/guias/redes-transporte/)和[文档](https://gisbr.dcamargo.com.br/)说明了每个图层（指南和文档均为葡萄牙语）。想试用的话，先加载你所在市的路网，然后在做任何其他事情之前先打开问题图层。
