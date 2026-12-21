"""生成报告用的页面流程图（figs/flow.png）。运行：python make_flowchart.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

INK = "#1F2E29"
GREEN = "#2F5D50"
GREEN_DARK = "#224C43"
CREAM = "#F7F2E8"
CARD = "#FFFDF8"
BORDER = "#D6CCBC"
RED_FILL = "#F6E4E0"
RED_EDGE = "#9B4A3F"

fig, ax = plt.subplots(figsize=(12, 7.2), dpi=220)
fig.patch.set_facecolor(CREAM)
ax.set_facecolor(CREAM)
ax.set_xlim(0, 12)
ax.set_ylim(0.15, 7.35)
ax.axis("off")


def box(cx, cy, w, h, title, sub="", fill=CARD, edge=BORDER, title_color=INK,
        sub_color="#4B5B54", title_size=13.5, sub_size=10.5, lw=1.5):
    patch = FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.14",
        linewidth=lw, edgecolor=edge, facecolor=fill, zorder=2,
    )
    ax.add_patch(patch)
    if sub:
        n_lines = sub.count("\n") + 1
        if n_lines == 1:
            ty, sy = cy + 0.24, cy - 0.12
        elif n_lines == 2:
            ty, sy = cy + 0.34, cy - 0.10
        else:
            ty, sy = cy + 0.50, cy - 0.22
        ax.text(cx, ty, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color, zorder=3)
        ax.text(cx, sy, sub, ha="center", va="center",
                fontsize=sub_size, color=sub_color, linespacing=1.4, zorder=3)
    else:
        ax.text(cx, cy, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color, zorder=3)


def arrow(p0, p1, color=GREEN, lw=1.7, rad=0.0, style="-|>", ls="-"):
    arr = FancyArrowPatch(
        p0, p1, arrowstyle=style, mutation_scale=14, linewidth=lw,
        color=color, connectionstyle=f"arc3,rad={rad}", linestyle=ls,
        shrinkA=2, shrinkB=2, zorder=1,
    )
    ax.add_patch(arr)


# 分组标题
box(1.8, 6.95, 3.0, 0.44, "游客（未登录）", fill="#E4ECE8", edge="#C3D2CB",
    title_color=GREEN_DARK, title_size=12.5)
box(8.45, 6.95, 5.8, 0.44, "登录用户（mina 是作者，kai 是另一账号）",
    fill=GREEN_DARK, edge=GREEN_DARK, title_color="white", title_size=12.5)

# 左侧：游客
box(1.8, 5.95, 3.0, 1.05, "游客访问首页 /",
    "博主介绍\n+ 按日期从新到旧的文章列表")
box(1.8, 4.42, 3.0, 1.05, "文章详情 /post/<id>/",
    "只能阅读\n看不到“写文章 / 编辑”按钮")
box(1.8, 2.95, 3.0, 1.15, "访问新增 / 编辑地址",
    "被重定向到登录页\n/accounts/login/")

arrow((1.8, 5.425), (1.8, 4.945))
ax.text(1.90, 5.18, "点击文章", fontsize=9.5, color="#66756E", ha="left", va="center")
arrow((1.8, 3.895), (1.8, 3.525))
ax.text(1.90, 3.71, "尝试发布 / 修改", fontsize=9.5, color="#66756E", ha="left", va="center")

# 首页 -> 登录页
arrow((3.30, 5.95), (5.55, 5.95))
ax.text(4.42, 6.12, "点击“登录”", fontsize=9.5, color="#66756E", ha="center", va="bottom")

# 右侧：登录后
box(8.45, 5.95, 5.8, 1.00, "登录页 /accounts/login/",
    "输入账号和密码 → 登录成功回到首页")
box(8.45, 4.62, 5.8, 1.15, "写文章 /post/new/ → 保存",
    "作者 owner 自动设为当前登录用户\n跳转到文章详情，提示“文章已发布。”")
box(8.45, 3.30, 5.8, 1.05, "编辑文章 /post/<id>/edit/",
    "处理表单之前先检查：当前用户是不是这篇文章的作者？")
box(10.0, 1.55, 3.25, 1.55, "是：保存修改",
    "仍是同一篇文章\n提示“文章已保存。”\n见结果图 3")
box(6.25, 1.55, 3.45, 1.55, "否：返回 403",
    "显示“无权修改这篇文章”\n文章内容不变\n见结果图 4",
    fill=RED_FILL, edge=RED_EDGE, title_color="#7A2F27", sub_color="#6E3A34")

arrow((8.45, 5.45), (8.45, 5.195))
arrow((8.45, 4.045), (8.45, 3.825))

arrow((7.1, 2.775), (6.45, 2.325))
ax.text(6.52, 2.53, "不是作者", fontsize=9.5, color="#7A2F27", ha="right", va="center")
arrow((9.8, 2.775), (10.0, 2.325))
ax.text(10.05, 2.55, "是作者", fontsize=9.5, color=GREEN, ha="left", va="center")

out = Path(__file__).resolve().parent / "figs" / "flow.png"
fig.savefig(out, bbox_inches="tight", pad_inches=0.10, facecolor=CREAM)
print("saved", out)