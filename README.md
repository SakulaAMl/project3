# 个人博客（Django Project 3）

一个用 Django 写的个人博客网站：首页介绍博主并按日期列出全部文章，访客无需登录即可阅读；登录用户可以发布新文章，只有作者本人可以编辑自己的文章。

## 功能

- **首页**：显示博主介绍（显示名、写作主题、简介），按发布时间从新到旧列出全部文章，每篇显示标题、摘要、日期和作者。
- **文章详情**：所有人可见，显示标题、发布时间、作者和正文。
- **新增文章**：登录后可用，保存时作者自动设为当前登录用户。
- **编辑文章**：登录后可用，表单预填原文；保存后更新同一篇文章。**只有作者本人**能打开编辑页并保存，其他登录用户访问会得到 403 页面，修改不会生效。
- **登录 / 退出**：使用 Django 内置认证视图；退出登录采用 POST 表单。
- **Admin 后台**：可在 `/admin/` 管理文章和用户。

## 页面路由

| 路径 | 说明 | 权限 |
| --- | --- | --- |
| `/` | 首页（作者介绍 + 文章列表） | 公开 |
| `/post/<id>/` | 文章详情 | 公开 |
| `/post/new/` | 新建文章 | 需登录 |
| `/post/<id>/edit/` | 编辑文章 | 需登录且是作者本人，否则 403 |
| `/accounts/login/` | 登录 | 公开 |
| `/accounts/logout/` | 退出登录（POST） | 已登录 |
| `/admin/` | Django 管理后台 | 超级用户 |

## 数据模型

`blogs.models.BlogPost`：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `title` | `CharField(max_length=200)` | 文章标题 |
| `text` | `TextField` | 文章正文 |
| `date_added` | `DateTimeField(auto_now_add=True)` | 创建时间，自动写入 |
| `owner` | `ForeignKey(User, on_delete=CASCADE)` | 作者，关联到用户 |

默认排序为 `-date_added`（最新在前）。

## 权限规则

| 谁 | 做什么 | 结果 |
| --- | --- | --- |
| 游客 | 打开首页、阅读文章 | 正常显示 |
| 游客 | 访问新增 / 编辑页面 | 跳转到登录页 |
| 作者（mina） | 发布文章，再修改标题 | 作者记为 mina；修改后是同一篇、总数不变 |
| 其他登录用户（kai） | 阅读 mina 的文章 | 正常显示，但页面不显示编辑按钮 |
| 其他登录用户（kai） | 直接访问 mina 文章的编辑地址 | 返回 403「无权修改」，文章内容不变 |

权限检查写在 `blogs/views.py` 的 `post_edit` 里：取出文章后、处理表单之前先比较 `post.owner` 与 `request.user`。

## 本地运行

环境：Python 3.12 及以上（本机为 Python 3.14），Django 6.1.4。

```powershell
# 在项目目录 project3-blog 下执行
python -m pip install -r requirements.txt

# 建表
python manage.py migrate

# 方式一：一键生成演示账号和两篇示例文章（可重复执行）
python manage.py seed_demo

# 方式二：按作业要求手动准备（任选其一）
# python manage.py createsuperuser
# 然后进入 /admin/ 创建两个用户和两篇短文

# 启动
python manage.py runserver
```

浏览器打开 <http://127.0.0.1:8000/>，后台在 <http://127.0.0.1:8000/admin/>。也可以直接双击 `start.bat`。

### 演示账号

`python manage.py seed_demo` 会创建：

| 用户名 | 密码 | 身份 |
| --- | --- | --- |
| `mina` | `mina123456` | 超级用户（作者） |
| `kai` | `kai123456` | 普通用户（用于验证不能编辑别人的文章） |

> 以上仅用于本地课程演示，如果要公开部署请修改密码。

`seed_demo` 同时会创建两篇示例文章（《开学第一周：为什么我决定开始写博客》《Django 入门笔记：从请求到页面》）。如果账号或文章已存在，命令不会重复创建，也不会重置密码。

### 按作业要求在 Admin 手动准备数据

1. `python manage.py createsuperuser` 创建超级用户（例如 `mina`）。
2. 登录 `/admin/` → 添加用户 `kai`（不要勾选 Staff / Superuser）。
3. 登录 `/admin/` → Blog posts → Add blog post，填写 `title`、`text`，`owner` 选择作者后保存，重复添加两篇短文。

## 修改首页介绍

首页和页头的显示名、写作主题、简介都在 `blogs/profile.py` 的 `PROFILE` 字典里，改成自己的信息即可；头像会自动取名字的第一个字。

## 运行测试

```powershell
python manage.py test blogs
```

共 15 个测试，覆盖：公开首页与详情、游客跳转登录、作者新增（owner 自动绑定）与编辑（同一篇文章）、其他用户访问编辑返回 403 且文章不变、页面不显示他人文章的编辑按钮、日期排序、登录退出流程。

## 项目结构

```text
project3-blog/
├── manage.py
├── requirements.txt
├── start.bat
├── .gitignore
├── README.md
├── Blog/                       # 项目配置
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── blogs/                      # 博客应用
│   ├── models.py               # BlogPost 模型
│   ├── admin.py                # 后台注册
│   ├── forms.py                # 新增 / 编辑共用表单
│   ├── views.py                # 首页、详情、新增、编辑（含权限检查）
│   ├── urls.py
│   ├── tests.py                # 自动化测试
│   ├── profile.py              # 首页作者资料
│   ├── context_processors.py   # 让所有模板可用 profile
│   ├── management/commands/seed_demo.py
│   ├── migrations/0001_initial.py
│   └── static/blogs/style.css
└── templates/
    ├── base.html
    ├── blogs/
    │   ├── index.html
    │   ├── post_detail.html
    │   ├── post_form.html
    │   └── 403.html
    └── registration/login.html
```

## 报告证据截图

`docs/evidence/` 下已放好三张可直接用于 PDF 报告的截图（公开首页、作者成功编辑、其他账号编辑被拒），每张的登录状态、操作步骤和建议图注见 `docs/evidence/README.md`。

## 提交前说明

- `db.sqlite3` 已加入 `.gitignore`，不提交数据库；老师 / 助教 clone 后按「本地运行」执行 `pip install`、`migrate`、`seed_demo`（或手动在 admin 里建数据）即可复现。
- 如果仓库设为私有，请把老师助教的 GitHub 账号加为协作者（Read 权限即可）。
- 推送到 GitHub 前可在 GitHub 上新建空仓库，随后在本目录执行 `git init`、`git add .`、`git commit`、`git branch -M main`、`git remote add origin <仓库地址>`、`git push -u origin main`。