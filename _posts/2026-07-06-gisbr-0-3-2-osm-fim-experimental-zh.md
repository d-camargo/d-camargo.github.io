---
layout: post
title: "GisBR 0.3.2：OSM路网下载与实验标签的结束"
lang: zh
ref: gisbr-0-3-2-osm-fim-experimental
category: "地理信息处理"
image: /assets/images/posts/gisbr-osm-belem.webp
permalink: /zh/2026/07/06/gisbr-0-3-2-osm-fim-experimental.html
---

大约两年前，我与亚利桑那州立大学的Xuesong (Simon) Zhou教授交流过。他是[osm2gmns](https://github.com/jiawlu/OSM2GMNS)的作者之一，这个工具可以把OpenStreetMap数据转换成可直接用于建模的交通网络。两年后，那套链路与节点的机制来到了我的插件中：GisBR 0.3.2版本可以直接从OSM下载巴西任何一个市的路网。同时，这也是在QGIS官方插件库中首个不再带有**实验**标签的发布版本。

![GisBR从OpenStreetMap下载的路网，叠加在贝伦（Belém, PA）的市界上，显示于QGIS中](/assets/images/posts/gisbr-osm-belem.webp)

## 缺失的数据源：交通网络

GisBR的市级诊断已经汇集了8个方面的29个官方数据源（交通、市政排水与卫生设施、人口、环境、教育、医疗、城市和行政区划），全部写入本地的GeoPackage。一个市的几乎所有内容都能绘制出来，唯独缺少它的街道。对于从事交通规划的人来说，这是很难解释的缺失。

0.3.2版本补上了这一空缺。插件查询OpenStreetMap的Overpass API，下载所选市的道路，并构建两个具有基本拓扑的图层：**链路**（路段）和**节点**（路段之间的连接点）。这不是一堆零散几何图形的堆砌，而是交通建模意义上的网络。

> **提示：** 道路数据来自OpenStreetMap，这是一个由志愿制图者共同维护的协作式地图数据库。各个市的覆盖范围和详细程度不尽相同：本地社区活跃的地方，路网内容丰富；不活跃的地方，可能缺少道路或属性。用于分析之前，请先检查结果。

这一构建机制的来源是明确的。Jiawei Lu和Zhou教授的osm2gmns把OSM提取的数据转换成GMNS（General Modeling Network Specification，通用建模网络规范）格式的网络，这是建模社区逐渐采用的开放规范，用节点文件和链路文件来描述网络。GisBR在QGIS内部应用了同样的逻辑：结果不是CSV，而是诊断GeoPackage中的图层，采用SIRGAS 2000坐标系（EPSG:4674），可以直接配合插件的55个处理算法使用。

其行为遵循已有的WFS和ArcGIS数据源的规则：如果图层已经在GeoPackage中，就跳过下载。想要重新下载的用户，勾选“更新已下载的数据”复选框即可。这样不会因疏忽而向Overpass重复发送请求，而这类用法恰恰会耗尽公共服务器的配额。

## 一直没有生效的超时参数

在这项工作中出现了本次发布中最让人恼火的bug，而它并不在新代码里。构建Overpass查询的函数会接收每个数据源可配置的超时值，但这个值在传递过程中丢失，从未应用到请求上。服务器状态好的那天，它能正常运行；状态差的那天，就会超时。

0.3.2版本补全了这条传递链，顺带让错误处理也更准确：网络错误按网络错误报告，无法解析为有效JSON的响应则抛出专门的异常（`OverpassError`），附带可读的提示信息，而不是在面板中间出现一段难以理解的traceback。

## Windows的SSL问题

从0.3.0版本起，部分Windows用户在加载IPEA元数据时遇到SSL证书错误。Linux上没有这个问题，而在Windows版QGIS中，证书链验证会失败。0.3.2的解决办法是：插件内置了IPEA服务器的证书链（`core/certs/ipea_chain.pem`），当系统默认验证失败时使用安全的回退方案。不需要关闭证书验证，也不需要用户修改QGIS的配置。

这是阻止我去掉实验标签的最后一项。把一个在多数QGIS用户所用的平台上会出错的插件升级为正式版，说不通。

0.3.2版本已经可以在QGIS官方插件库中获取（现在无需再启用实验性插件选项）。代码采用GPL-3.0许可，位于[GitHub](https://github.com/d-camargo/gisbr)。如果你所在市的路网看起来不对劲，请提交issue：巴西各地的OSM路网质量参差不齐，真实案例正是校准这个工具的依据。
