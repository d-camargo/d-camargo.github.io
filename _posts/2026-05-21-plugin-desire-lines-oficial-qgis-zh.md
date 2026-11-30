---
layout: post
title: "Desire Lines插件已进入QGIS官方插件仓库"
lang: zh
ref: plugin-desire-lines-oficial-qgis
category: "交通运输工程"
permalink: /zh/2026/05/21/plugin-desire-lines-oficial-qgis.html
image: /assets/images/desire_lines_flow_map.png
---

Desire Lines插件现已收录于QGIS官方插件仓库。通过审核后，用户可以直接在软件的插件管理器中安装，不必再下载外部文件。

![使用Desire Lines生成的流量图](/assets/images/desire_lines_flow_map.png)

## 版本更新

此次进入官方仓库，同时带来了插件的几项技术改进：

* **缺陷修复：** 初始版本中反馈的问题已经解决。
* **稳定性：** 内部调整提升了流量几何要素的渲染性能。

## 功能：期望线

Desire Lines面向城市交通、物流和空间分析领域中使用出行矩阵的从业者。该工具把表格数据转换为可视化的几何要素，连接起点与终点。

需要说明的是，插件生成的是**直线形式的期望线（desire lines）**，而不是基于路网的路径。它展示流量的大小与方向，表示区域内的出行意向。这种抽象方式适用于交通需求分析、迁移模式和货物分布的研究。

## 参考资料

为了帮助读者深入理解流量分析的实践与理论，我在Medium上发表了两篇详细的文章：

1. [**你知道什么是O-D矩阵吗？**](https://medium.com/@eng.diegocamargo/você-sabe-o-que-é-uma-matriz-o-d-7b66a922018d)：介绍起讫点（Origem-Destino，O-D）矩阵的基本概念及其在规划中的作用。
2. [**在QGIS中使用DesireLines制作流量图**](https://medium.com/@eng.diegocamargo/mapa-de-fluxo-no-qgis-com-desirelines-49591953c173)：逐步演示如何用这款工具生成流量图。

## 如何安装

在QGIS中，打开菜单**插件 > 管理并安装插件**，搜索**Desire Lines**，然后点击安装。

如需了解更多信息或反馈问题，请访问[QGIS插件仓库中的插件官方页面](https://plugins.qgis.org/plugins/desire_lines/)。
