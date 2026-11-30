---
layout: post
title: "Desire Lines 0.3.2：葡萄牙语界面与QGIS 4.x（Qt6）兼容"
lang: zh
ref: desire-lines-pt-br-qt6-qgis4
category: "交通运输工程"
image: /assets/images/desire_lines_flow_map.png
permalink: /zh/2026/07/14/desire-lines-pt-br-qt6-qgis4.html
---

Desire Lines插件有两项更新，决定了谁可以使用它，以及可以在哪个版本上使用。界面现已翻译成葡萄牙语，同一个安装包也能同时在QGIS 3.x和QGIS 4.x中运行，而QGIS 4.x的图形库已从Qt5迁移到Qt6。

![Desire Lines流量图](/assets/images/desire_lines_flow_map.png)

## 葡萄牙语界面

界面中的42条文本（标签、错误信息、字段提示）已翻译成巴西葡萄牙语。无需任何设置：插件会跟随QGIS自身的语言设置。已经在用葡萄牙语版QGIS的用户，会自动看到葡萄牙语的Desire Lines；习惯英语的用户仍然看到原来的英文界面，也不必在菜单里寻找额外的选项。

## 兼容QGIS 4.x（Qt6）

QGIS 4把图形库从Qt5换成了Qt6，依赖PyQt非作用域枚举（即引用图形库常量的旧写法）的插件因此会出错。Desire Lines已改用作用域写法，在两个Qt版本下都能工作，原先固定加载PyQt5的图形资源文件也已删除。

最终只需维护一份源代码，它在QGIS 3.44（Qt5）和QGIS 4.2（Qt6）上都通过了测试套件，不必为每个版本单独打包。

## 打包方面的改动

下面两项修正不显眼，但对通过官方插件库安装的用户有实际影响：

* **翻译文件现在真正进入了安装包。** 编译后的翻译文件（`.qm`）此前被误排除在版本控制之外，因此已发布的zip包里从来没有葡萄牙语界面，尽管文本早已翻译完成。
* **安装包从约14 MB缩减到约200 KB。** 示例文件夹（圣保罗都市圈RMSP的演示数据）和自动化测试已从发布的zip中移出，需要复现的用户仍可在GitHub仓库中找到它们。

## 如何更新

在QGIS中打开**插件 > 管理并安装插件**，找到**Desire Lines**，应用可用的更新即可。首次安装的用户通过同一路径找到插件，装到的已是0.3.2版本。

如需关注开发进度或反馈问题，源代码位于[Desire Lines的GitHub官方仓库](https://github.com/d-camargo/desire_lines)。
