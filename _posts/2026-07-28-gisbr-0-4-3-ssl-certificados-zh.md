---
layout: post
title: "GisBR 0.4.3：为全新安装的Windows/OSGeo4W补齐SSL证书"
lang: zh
ref: gisbr-0-4-3-ssl-certificados
category: "地理信息处理"
image: /assets/images/posts/gisbr-ssl-certificados.webp
permalink: /zh/2026/07/28/gisbr-0-4-3-ssl-certificados.html
---

有人通过OSGeo4W全新安装了QGIS，打开GisBR，尝试下载任意一个官方图层，得到的提示是`unable to find issuer certificate`。原因与网络连接和服务器稳定性无关，出在刚装好的Windows不认识这条SSL信任链。0.4.3版本补上了这个缺口，它是自0.3.2以来的第三项基础设施修复，三项都值得交代一下。

![证书链在地图图层上闭合](/assets/images/posts/gisbr-ssl-certificados.webp)

## 两项低调的修复：0.4.0与0.4.1

0.3.2版本发布时已去掉实验标签，其后又有两个版本，因为都是针对性的小修复，没有单独写文章。0.4.0明确声明兼容QGIS 4.x。0.4.1修复了一个更隐蔽的bug：查找缓存目录时使用了不带作用域的枚举`QStandardPaths.CacheLocation`，这在PyQt6中会出错，导致市列表加载失败，并提示笼统的“geobr目录不可用”。Overpass网络错误检查也有同样的问题。修复办法是给枚举加上正确的作用域，同时让目录错误信息显示真实的异常，并让缓存路径在失败时回退到内置的离线CSV，而不是直接中止。

## 只覆盖了一部分场景的SSL

从0.3.0起，GisBR就内置了IPEA（巴西应用经济研究所）的证书链，用来绕过Windows上的SSL故障，但这套注入逻辑绑定在geobr下载器上。当插件自己的HTTPS数据源只有IPEA时，这样做合情合理。问题在于，市级诊断现在查询的服务多得多：来自SICAR、ANA/SNIRH、INDE、SGB和IBAMA等机构的WFS与ArcGIS REST服务、OSM的Overpass API，以及卫星底图。在全新的OSGeo4W安装中，系统里没有较旧系统逐年积累的根证书，这些服务都可能报出同样的证书链错误，而它们都没有IPEA那样的回退机制。

0.4.3把这部分逻辑移到单一模块`core/ssl_support.py`，对WFS、ArcGIS REST和Overpass连接器使用同样的证书注入，XYZ底图所用的默认SSL配置也一并处理。插件现在内置了GitHub镜像、SICAR、ANA/SNIRH、INDE、SGB、IBAMA、Overpass和卫星底图所用的自签名根证书，全部集中在一处，不再散落在代码各处。

需要说明的是，这些证书作为额外的信任锚点加入，验证本身一项都没有放宽。插件只是开始识别刚装好的Windows尚不认识的证书链。如果请求仍然失败，错误信息现在会包含出错的主机和原始异常，而不再是笼统的“连接错误”提示。

0.4.3已上架QGIS官方插件库。代码采用GPL-3.0许可，位于[GitHub](https://github.com/d-camargo/gisbr)。如果你在新电脑上安装GisBR后，某个服务仍然报证书错误，请提交issue并注明出错的主机：很可能是该模块里还缺少某个根证书。
