# 项目三实验报告（Overleaf 版）

本目录是按 SZU 实验报告模板填写的个人博客项目报告，已经放入三张证据截图和一张页面流程图。

## 文件说明

- `main.tex`：报告正文（基于 SZU 实验报告模板）
- `figs/flow.png`：页面流程图（图 1）
- `figs/evidence_home.png`：证据图 1，公开首页（图 2）
- `figs/evidence_edit.png`：证据图 2，作者编辑成功（图 3）
- `figs/evidence_403.png`：证据图 3，其他账号编辑被拒（图 4）
- `make_flowchart.py`：生成流程图的脚本（可选，不改图就不需要）
- `project3-report-overleaf.zip`：可直接上传到 Overleaf 的压缩包（包含 `main.tex` 和 `figs/`）

## 在 Overleaf 中使用

1. 打开 Overleaf 首页，选择 **New Project → Upload Project**，上传 `project3-report-overleaf.zip`。
2. 打开项目后，在左上角 **Menu** 里把 **Compiler** 改成 **XeLaTeX**（模板使用了中文宏包，必须用 XeLaTeX）。
3. 点击 **Recompile**，即可生成 PDF。
4. 交作业前请把封面上的 **报告人、学号** 填上（在 `main.tex` 第 64–72 行附近），若实验时间需要具体日期也一并修改。

## 报告结构

按照模板的五个部分撰写，并对应作业要求：

| 模板部分 | 内容 |
| --- | --- |
| Objectives | 实验目标：Django 个人博客的页面、模型、表单与权限要求 |
| Overview | 总体方案、页面流程图（图 1）、路由与权限表（表 1） |
| Implementations | 模型、表单、视图、模板与样式、自动化测试、个人贡献 |
| Results | 三张证据图（图 2、图 3、图 4）与 15 个测试通过结果 |
| Discussion | 权限检查位置、调试问题、不足与改进、总结 |

## 小提示

- 不要修改 `figs/` 下的文件名，`main.tex` 里已经按这些名字引用；如果换成自己重截的图，直接覆盖同名文件即可。
- 如果第一次编译提示图片找不到，确认 Overleaf 项目里 `figs` 文件夹和图片都在，并且编译器是 XeLaTeX。