<div align="center">

# 🧭 StarTok

**把杂乱的 GitHub Stars 变成一份每 3 天自动更新、带 AI 精细分类与领域启示的知识图谱——一个 `README.md` 就够了。**

[![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B_零第三方依赖-3776AB?style=flat-square&logo=python&logoColor=white)](.github/scripts/startok.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-每3天自动同步-2088FF?style=flat-square&logo=githubactions&logoColor=white)](.github/workflows/sync-stars.yml)
[![LLM](https://img.shields.io/badge/LLM-任意_OpenAI_兼容接口-10A37F?style=flat-square)](#常用模型接口速查)

[English](README.md) | 简体中文 | [完整真实效果示例](examples/researchtok_showcase.md) | [英文精简示例](examples/sample_output.md)

</div>

---

## ✨ 为什么做 StarTok？

科研党和开发者常常随手 Star 了几百个仓库，最后 90% 都在列表里吃灰：GitHub 自带 Star Lists 全靠手动维护，既不知道当初收藏的“代码 Coming Soon”论文库有没有放代码，也看不出哪些项目仍在高频更新，更难跳出单个仓库看到整个领域的技术脉络。

**StarTok** 用纯 Python 标准库 + GitHub Actions + 任意 OpenAI 兼容大模型（支持 **Google AI Studio 免费 Gemini**），帮你把自己的 GitHub Stars 变成一座**活的科研/技术知识库**：

- **🧠 冷启动自动建体系 + 写启示**：首次运行时自动通读你的全部星标，按你的真实收藏分布设计 **大板块 → 核心领域 → 精细专题** 三级分类，并生成 **全局趋势洞察** 与每个领域的 **💡 领域启示（Takeaways）**。
- **🔄 每 3 天零运维增量同步**：GitHub Actions 定时拉取最新 Stars、移除已取消星标、刷新全部仓库的**最后更新日期**并重排；仅对**新增的几颗星**调用大模型归类，绝不覆盖你手工润色过的笔记与启示。
- **🕵️ 真实源码实检 & 待开源自动蹲守**：直接扫描仓库真实文件树与源码字节数，精准区分 **`✅ 开源`**、**`⏳ 待开源`（仅 README 或空 `__init__.py` 占位）**、**`🌐 仅主页`** 与 **`📚 综述 / 🧩 Skill / 📄 模板`**。一旦作者给占位论文库放出代码，定时任务自动翻转为 `✅ 开源` 并移出待开源追踪表！
- **🔗 官网直链 + Paper / Repo 快捷按钮**：项目名直达官方项目主页（自动解析 `homepageUrl` 与 README 嵌套徽章），末列上下并排提供 **`Paper`**（arXiv / CVF / OpenReview / DOI）与 **`Repo`** 按钮。
- **🎨 紧凑防断行 GitHub 排版**：采用 GitHub 原生支持的紧凑 `<small>` HTML 表格、`nowrap` 锁行、`YYYY.MM.DD` 日期格式与 `18px` 竖排按钮，彻底告别默认 Markdown 表格的碎换行与横向滚动条。
- **🪶 零依赖 & 无 Key 优雅降级**：无需 `pip install` 任何第三方包；即使暂不配 LLM API Key，也能照常完成更新时间排序、开源状态实检、官网/论文链接提取与按语言自动分组。

---

## 👀 渲染效果预览

每个精细专题按 **仓库最后更新时间** 倒序展示，紧凑无断行：

<table width="100%">
<thead><tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr></thead>
<tbody>
<tr>
<td align="left"><small><a href="https://vgg-t.github.io/"><b>vggt</b></a><br><sub>facebookresearch</sub></small></td>
<td align="left"><small>[CVPR'25 Best Paper] Meta 视觉几何基础模型里程碑，单次前馈预测相机、深度与点云</small></td>
<td align="center" nowrap><small><code>2026.08.15</code><br><sub>藏 2026.02.08</sub></small></td>
<td align="center" nowrap><small>✅ 开源</small></td>
<td align="center" nowrap><a href="https://arxiv.org/abs/2503.11651"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/vggt"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td>
</tr>
<tr>
<td align="left"><small><a href="https://wang-pengfei.github.io/WorldMirror3_page/"><b>WorldMirror-3</b></a><br><sub>Wang-pengfei</sub></small></td>
<td align="left"><small>WorldMirror 3 与 Delta3R 官方仓库，支持无序图像与流式视频大规模高精度 3D 重建</small></td>
<td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.12.21</sub></small></td>
<td align="center" nowrap><small>⏳ 待开源</small></td>
<td align="center" nowrap><a href="https://arxiv.org/abs/2612.30758"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Wang-pengfei/WorldMirror-3"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td>
</tr>
</tbody>
</table>

点击查看 **完整真实效果示例** 👉 **[examples/researchtok_showcase.md](examples/researchtok_showcase.md)**（真实星标全量渲染：8 大板块 · 25 个核心领域 · 77 个精细专题 + 全局洞察 + 领域启示 + 待开源追踪清单），也可查看 [英文精简示例](examples/sample_output.md)。

---

## 🚀 3 分钟快速部署

### 第一步：生成你的专属仓库
点击 [`Nova-chen151/StarTok`](https://github.com/Nova-chen151/StarTok) 右上角 **Use this template**（或 **Fork**）创建你自己的仓库（公开或私有仓库均可）。

### 第二步：配置大模型 API（推荐 Google AI Studio 免费 Gemini）
进入你仓库的 **Settings → Secrets and variables → Actions**：

1. 在 **Secrets → New repository secret** 中添加：
   - `LLM_API_KEY`：填入你的 API Key（不填则自动进入无 Key 降级模式）
2. 在 **Variables → New repository variable** 中按需添加 `LLM_BASE_URL` 与 `LLM_MODEL`：

<a id="常用模型接口速查"></a>

<table width="100%">
<thead><tr>
<th align="left" width="24%" nowrap><small>模型服务商</small></th>
<th align="left" width="42%"><small><code>LLM_BASE_URL</code></small></th>
<th align="left" width="34%"><small><code>LLM_MODEL</code>（支持逗号备选降级）</small></th>
</tr></thead>
<tbody>
<tr>
<td align="left" nowrap><small><b>Google AI Studio（免费）</b> ⭐</small></td>
<td align="left"><small><code>https://generativelanguage.googleapis.com/v1beta/openai</code></small></td>
<td align="left"><small><code>gemini-3.8-flash,gemini-3.5-flash-lite</code></small></td>
</tr>
<tr>
<td align="left" nowrap><small><b>OpenAI</b></small></td>
<td align="left"><small><code>https://api.openai.com/v1</code></small></td>
<td align="left"><small><code>gpt-4.1-mini,gpt-4o-mini</code></small></td>
</tr>
<tr>
<td align="left" nowrap><small><b>DeepSeek</b></small></td>
<td align="left"><small><code>https://api.deepseek.com/v1</code></small></td>
<td align="left"><small><code>deepseek-chat</code></small></td>
</tr>
<tr>
<td align="left" nowrap><small><b>硅基流动 SiliconFlow</b></small></td>
<td align="left"><small><code>https://api.siliconflow.cn/v1</code></small></td>
<td align="left"><small><code>Qwen/Qwen2.5-7B-Instruct</code></small></td>
</tr>
<tr>
<td align="left" nowrap><small><b>OpenRouter</b></small></td>
<td align="left"><small><code>https://openrouter.ai/api/v1</code></small></td>
<td align="left"><small><code>google/gemini-2.5-flash</code></small></td>
</tr>
<tr>
<td align="left" nowrap><small><b>高校内网 / 本地 Ollama</b></small></td>
<td align="left"><small><code>http://localhost:11434/v1</code> 或校内网关地址</small></td>
<td align="left"><small>对应平台支持的模型 ID</small></td>
</tr>
</tbody>
</table>

### 第三步：首次一键触发！
1. 打开你仓库的 **Actions** 页面，如提示请点击启用 Workflows。
2. 选择 **StarTok Auto Sync → Run workflow**（可顺手勾选 `test_llm` 检验 Key 连通性）。
3. 等待约 1～2 分钟，你的 `README.md` 就会自动生成专属星标知识图谱，此后每 **3 天（北京时间 10:00）** 自动增量更新！

---

## ⚙️ 可选自定义变量（Variables）

均在仓库 **Settings → Secrets and variables → Actions → Variables** 中按需配置：

| 变量名 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `README_LANG` | `zh` | 输出语言：`zh`（中文）或 `en`（英文） |
| `SORT_BY` | `pushed` | 排序依据：`pushed`（仓库最后更新时间）或 `starred`（收藏时间） |
| `OUTPUT_FILE` | `README.md` | 输出文件路径（如设为 `STARS.md` 可保留独立首页 `README.md`） |
| `TARGET_GITHUB_USER` | *当前仓库所有者* | 可指定同步其他 GitHub 用户的公开 Stars |
| `USER_FOCUS` | *留空* | 填写你的研究/工程方向（如「自动驾驶、世界模型、3DGS」），让领域启示更有针对性 |
| `README_TITLE` | *自动生成* | 自定义生成的知识图谱一级标题 |

---

## 💻 本地运行（适合高校校内 API / 本地 Ollama）

零第三方依赖，直接用 Python 3.10+ 运行：

```bash
# 1. 登录 GitHub CLI（或直接 export GITHUB_TOKEN=ghp_...）
gh auth login

# 2. 首次全量冷启动（自动建分类 + 写启示 + 全量归类）
LLM_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai" \
LLM_MODEL="gemini-3.8-flash" \
LLM_API_KEY="你的API_Key" \
python3 .github/scripts/startok.py --user 你的GitHub用户名 --lang zh --bootstrap

# 3. 后续增量同步（仅调用 LLM 处理新收藏的仓库）
python3 .github/scripts/startok.py

# 4. 手工编辑 .github/data/catalog.json 后离线重新渲染 README
python3 .github/scripts/startok.py --render-only
```

---

## 📄 开源协议

基于 [Apache-2.0 License](LICENSE) 开源，欢迎 Star、Fork 与提 Issue / PR！
