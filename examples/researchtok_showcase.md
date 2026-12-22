<small>← Back to <a href="../README.md"><b>StarTok</b></a> · <a href="../README.zh-CN.md"><b>中文说明</b></a> · Snapshot generated on <code>2026.12.22</code> from real GitHub Stars</small>

# 🧭 Researchtok — 个人科研星标知识图谱与方法论启示

> <small>持续记录与结构化复盘 <a href="https://github.com/Nova-chen151?tab=stars"><code>@Nova-chen151</code></a> 的 GitHub 星标项目，按技术本质划分多板块精细专题，并在每一核心领域沉淀<b>面向自身研究的脉络观察与破局启示</b>。</small>

<small><b>阅读约定</b>：全部表格严格按 <b>仓库最后更新时间</b>（上行 <code>YYYY.MM.DD</code>）倒序排列，下行 <code>藏</code> 为收藏日期；<b>项目名</b>直达项目官网 / 主页（无独立网站时回退至 GitHub 仓库），右侧提供 <b>Paper</b> 与 <b>Repo</b> 快捷按钮；状态区分为 <code>✅ 开源</code> / <code>⏳ 待开源</code> / <code>🚫 不开源</code> / <code>🌐 仅主页</code> / <code>📚 综述·文档</code> / <code>🧩 Skill</code> / <code>📄 模板</code>。本仓库通过 GitHub Actions 每 3 天自动同步更新。</small>

---

## 📊 全景导航

<table width="100%">
<thead><tr>
<th align="left" width="18%" nowrap><small>板块</small></th>
<th align="left" width="32%" nowrap><small>核心领域（点击直达）</small></th>
<th align="left" width="50%"><small>涵盖精细专题一览</small></th>
</tr></thead>
<tbody>
<tr><td align="left" nowrap><small><a href="#p1"><b>一 · 端到端策略</b></a></small></td><td align="left" nowrap><small><a href="#m1-1">1.1 端到端规划器范式演进</a></small></td><td align="left"><small>经典 E2E 与打分器 · 扩散/流匹配单步规划 · 潜在世界模型规划</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m1-2">1.2 VLA / VLM 驾驶基础模型与 Agentic Driving</a></small></td><td align="left"><small>驾驶 VLA 基础模型 · 3D 空间接地、异步快慢推理与安全冲突感知</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m1-3">1.3 闭环强化学习、自博弈与策略后训练</a></small></td><td align="left"><small>3DGS 闭环 RL · 动作忠实推演 · 大规模自博弈涌现</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p2"><b>二 · 交通与对抗</b></a></small></td><td align="left" nowrap><small><a href="#m2-1">2.1 多智能体轨迹预测与运动建模</a></small></td><td align="left"><small>查询中心与意图解耦 · 流匹配预测、变长观测蒸馏与轨迹去噪</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m2-2">2.2 真实感 Sim-Agent 与可控矢量场景生成</a></small></td><td align="left"><small>Token 化自回归 Sim-Agent · 长时程流式生成 · 扩散场景生成 · 流匹配与因果迁移</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m2-3">2.3 对抗性 / 安全关键场景生成与事故分析</a></small></td><td align="left"><small>扩散/流匹配/反向对抗生成 · 责任归因与技能对抗 · 事故理解与轨迹异常检测</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p3"><b>三 · 仿真与基准</b></a></small></td><td align="left" nowrap><small><a href="#m3-1">3.1 闭环仿真引擎（矢量 / 神经渲染 / 具身 Real2Sim）</a></small></td><td align="left"><small>GPU 向量化 2D 引擎 · 宏观/智能体交通仿真 · 3DGS/神经闭环驾驶仿真 · 具身 Real2Sim</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m3-2">3.2 闭环评测基准与 Onsite 挑战赛生态</a></small></td><td align="left"><small>端到端闭环安全与长尾基准 · 世界模型/VLM 评测基准 · Onsite 训测一体与 3D 榜单生态</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m3-3">3.3 自动驾驶、交通交互与全景数据集及工具链</a></small></td><td align="left"><small>多模态驾驶与数字孪生数据 · 无人机交互与路侧协同 · 360° 全景数据</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p4"><b>四 · 驾驶世界与修复</b></a></small></td><td align="left" nowrap><small><a href="#m4-1">4.1 驾驶世界模型与可控视频生成</a></small></td><td align="left"><small>自回归视频世界模型 · 可编程/几何骨架世界 · 多视角可控生成 · 安全关键视频 · 3D/4D 占据高斯世界 · 推理基建</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m4-2">4.2 神经渲染伪影修复、视角补全与驾驶场景编辑</a></small></td><td align="left"><small>3DGS 单步扩散去伪影 · 少步生成式渲染与补全 · 可控车辆插入、极端天气与 Sim2Real</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p5"><b>五 · 视觉几何与3DGS</b></a></small></td><td align="left" nowrap><small><a href="#m5-1">5.1 前馈与流式 3D/4D 视觉几何基础模型</a></small></td><td align="left"><small>VGGT 谱系扩展 · 流式自回归防漂移（3R/Map） · 前馈 4D 动态几何 · 单目深度/VO/3D 感知</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m5-2">5.2 驾驶场景与通用前馈 / 流式 3DGS</a></small></td><td align="left"><small>离线多传感器驾驶 3DGS · 前馈/无位姿 4D 驾驶高斯 · 通用前馈与流式记忆 3DGS</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m5-3">5.3 大规模城市、空地协同与 360° 全景 3DGS</a></small></td><td align="left"><small>城市级大尺度与可分解重建 · 空地跨视角协同 · 360° 全景高斯泼溅</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m5-4">5.4 3DGS 训练渲染加速与在线建图定位</a></small></td><td align="left"><small>3DGS 系统加速与核外训练 · 在线矢量高精建图、主动建图与视觉定位</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p6"><b>六 · 通用世界与城市3D</b></a></small></td><td align="left" nowrap><small><a href="#m6-1">6.1 潜在世界模型与 JEPA 表征预测范式</a></small></td><td align="left"><small>通用视频与自适应 JEPA · 驾驶与具身动作条件潜在世界模型</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m6-2">6.2 通用交互式视频 / 3D 世界模型与物理一致性</a></small></td><td align="left"><small>物理不可穿透与因果对齐 · 3D 记忆与相机控制视频 · 通用交互视频底座 · 无界 3D 高斯与结构化场景生成</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m6-3">6.3 城市/地球级 3D 生成与可编辑 3D 代理世界</a></small></td><td align="left"><small>卫星/单图到城市与地球 3D 世界 · Video ↔ Editable 3D Proxy 双工架构</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p7"><b>七 · 底层方法弹药库</b></a></small></td><td align="left" nowrap><small><a href="#m7-1">7.1 流匹配、单步生成与扩散/视频加速蒸馏</a></small></td><td align="left"><small>视频扩散因果蒸馏加速 · 单步生成范式、Flow-GRPO 对齐与免训练加速</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m7-2">7.2 数据集蒸馏与在线自蒸馏</a></small></td><td align="left"><small>图像/视频数据集蒸馏与终身测试时适应 · 在线策略与交互自蒸馏</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m7-3">7.3 时空交通预测、图基础模型与决策优化</a></small></td><td align="left"><small>时空交通预测与动态图适应 · 通用时间序列 · 图基础模型（GFM） · 预测-优化联合训练</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m7-4">7.4 具身智能、大模型前沿与 Awesome 文献索引</a></small></td><td align="left"><small>具身人形与机器人技能发现 · LLM 测试时训练/安全校准/演化 · 流式多模态 · 领域 Awesome 导航</small></td></tr>
<tr><td align="left" nowrap><small><a href="#p8"><b>八 · AI 科研生产力</b></a></small></td><td align="left" nowrap><small><a href="#m8-1">8.1 自主科研与 Coding / 设计 Agent Skills</a></small></td><td align="left"><small>AutoResearch 自主实验 · Coding Agent 规范与成本控制 · 反 AI 廉价味前端设计</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m8-2">8.2 学术写作、科研绘图、PPT 与 LaTeX 工具</a></small></td><td align="left"><small>顶刊写作与去防御性表达 · 顶刊图表/架构图/海报 · AI PPT 与论文视频化 · LaTeX 模板</small></td></tr>
<tr><td align="left" nowrap></td><td align="left" nowrap><small><a href="#m8-3">8.3 文献追踪翻译、学术主页与通用开发效率</a></small></td><td align="left"><small>每日 arXiv 推荐与双语 PDF 翻译 · 个人学术主页 · 国内科研服务器网络与实用工具</small></td></tr>
</tbody></table>

---

## 🔭 全局洞察：星标演进背后的五大技术浪潮与科研启示

<small>纵观近两年的收藏轨迹，关注重心已非常清晰地勾勒出一张<b>以“闭环测试与生成式仿真”为中心、向上连接策略后训练与 VLA、向下扎根 3D/4D 几何与世界模型、向外延伸至方法论与 AI 科研工具</b>的立体知识版图：</small>

- <small><b>🌊 浪潮一：视觉闭环成为最大主战场——“前馈 4D 重建 × 单步渲染修复 × 驾驶世界模型”正在合流</b>：板块四、板块五与板块六构成了星标库里最密集的增长极。用 <b>VGGT/DGGT 级前馈 4D 重建</b> 解决建图速度、用 <b>Difix3D/Fixer 单步扩散修复</b> 解决偏轨伪影、用 <b>VAST-Sim/CARS 对抗交通控制</b> 驱动背景博弈，是构建下一代 3D 闭环测试平台（如 <code>Onsite3DSG</code>）最具性价比的架构路线。</small>
- <small><b>🎯 浪潮二：评测范式从“画面逼真（FID/FVD）”转向“策略效度与闭环区分度”</b>：<code>BridgeSim</code>、<code>DreamStream</code>、<code>Fail2Drive</code>、<code>NavSafe-∞</code>、<code>BehaviorBench</code>、<code>WorldLens</code>、<code>DrivingGen</code> 与自研 <code>DriveAudit</code> 共同印证：视频生成得好看 ≠ 能忠实评测和暴露规划器缺陷。死磕 <b>“仿真保真度 ↔ 策略排序一致性 ↔ 失效召回率”</b> 审计标准并结合 <code>Onsite</code> 榜单，是高壁垒差异化阵地。</small>
- <small><b>🚀 浪潮三：端到端驾驶进入后训练时代——单步流匹配 + 闭环 RL/自博弈 + 空间接地 VLA 形成新三角</b>：规划头收敛到单步流匹配与打分器（<code>MeanFuser</code>/<code>GoalFlow</code>/<code>VITAL</code>/<code>GTRS</code>/<code>SparseDriveV2</code>），策略优化转向 3DGS/自博弈闭环 RL（<code>RAD</code>/<code>DriveZero</code>/<code>RoXDrive</code>/<code>Argus</code>/<code>spiced_self_play</code>），VLA 聚焦 3D 空间接地与异步推理。策略越强越渴求<b>责任清晰、难度连续可控、行为与视觉双维对抗</b>的场景供给。</small>
- <small><b>🧩 浪潮四：底层方法高度同源——Flow Matching、因果蒸馏、JEPA、TTT 与数据集蒸馏跨赛道通吃</b>：流匹配+少步蒸馏同时赋能规划、轨迹仿真与视频世界模型；TTT 同时引爆公里级 3D 重建（<code>ZipMap</code>/<code>Scal3R</code>）、LLM（<code>In-Place-TTT</code>）和轨迹优化（<code>TOAD</code>）；JEPA 与 Editable 3D Proxy 共同对抗像素算力浪费；数据集蒸馏正迈向视频与终身适应（<code>DOALL</code>/<code>DanceOPD</code>）。保持方法论抽象迁移能力（如 <code>ASCENT</code>、<code>Wander-GFM</code> 跨界复用）能持续产出高辨识度工作。</small>
- <small><b>⚡ 浪潮五：AI Agent Skills 与自主科研流（AutoResearch）正在放大单兵科研杠杆</b>：板块八已覆盖 <b>文献每日精读 → 自主实验演化（<code>autoresearch</code>/<code>CORAL</code>）→ 顶刊写作去防御性润色 → 顶刊绘图/PPT/论文视频化（<code>PaperASTRA</code>）→ 反 AI 廉价味学术主页</b> 全流程。把课题组高频规范固化为 Skill，能把精力真正留给选题眼光与核心洞见。</small>

---

<a id="p1"></a>

## 板块一：🚗 端到端自动驾驶策略（规划、VLA 与闭环强化学习）

<small><i>从确定性规划走向单步流匹配/打分、空间接地 VLA 与闭环 RL/自博弈后训练</i></small>

<a id="m1-1"></a>

### 1.1 端到端规划器范式演进

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>生成头 + 判别评分器成为实时多模态规划的黄金组合</b>：从 <code>UniAD</code>/<code>VAD</code> 到 <code>DiffusionDrive</code> 再到 <code>GoalFlow</code>/<code>Flow-Planner</code>/<code>MeanFuser</code>/<code>VITAL</code>（NFE=1）与 <code>GTRS</code>/<code>SparseDriveV2</code>（“Scoring is All You Need”），趋势已非常明朗——用单步流匹配覆盖多模态分布，再用轻量化评分头锁住安全边界。</small>
> - <small><b>对安全评测的启示</b>：传统均方误差指标对这类“生成+打分”规划器严重失灵，测试场景应当专门诱导<b>打分器误判（多模态歧义博弈）</b>与<b>条件外推崩溃（OOD 几何/语义组合）</b>。</small>

#### 1.1.1 经典端到端架构、多模态评分与实车系统

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://comma.ai/openpilot"><b>openpilot</b></a><br><sub>commaai</sub></small></td><td align="left"><small>开源端到端驾驶辅助系统，支持 300+ 车型，实车部署与工程架构标杆</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.12.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/commaai/openpilot"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://victorvv-1024.github.io/LoopDrive/"><b>LoopDrive</b></a><br><sub>AFARI-Research</sub></small></td><td align="left"><small>采用选择性循环 Transformer（Looped Transformer）的紧凑型端到端驾驶模型</small></td><td align="center" nowrap><small><code>2026.12.07</code><br><sub>藏 2026.12.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.06316"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/AFARI-Research/LoopDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://iamjiyong.github.io/NaviDrive-Page/"><b>NaviDrive</b></a><br><sub>IamJiyong</sub></small></td><td align="left"><small>引入意图特定专家（Intent-Specific Experts）的导航推理端到端驾驶规划器</small></td><td align="center" nowrap><small><code>2026.12.07</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.07032"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/IamJiyong/NaviDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/EoinKenny/CW-Net-Autonomous-Driving"><b>CW-Net-Autonomous-Driving</b></a><br><sub>EoinKenny</sub></small></td><td align="left"><small>将概念瓶颈网络（Concept Bottleneck）部署于真实自动驾驶车辆的可解释规划模型</small></td><td align="center" nowrap><small><code>2026.09.02</code><br><sub>藏 2026.10.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/EoinKenny/CW-Net-Autonomous-Driving"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://valeoai.github.io/driving-on-registers/"><b>DrivoR</b></a><br><sub>valeoai</sub></small></td><td align="left"><small>[CVPR&#x27;26] 在 Register Token 上进行端到端驾驶规划的简洁高效架构（DrivoR）</small></td><td align="center" nowrap><small><code>2026.08.27</code><br><sub>藏 2026.06.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2601.05083"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/valeoai/DrivoR"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/swc-17/SparseDriveV2"><b>SparseDriveV2</b></a><br><sub>swc-17</sub></small></td><td align="left"><small>SparseDriveV2：提出“Scoring is All You Need”的稀疏端到端自动驾驶新范式</small></td><td align="center" nowrap><small><code>2026.06.26</code><br><sub>藏 2026.09.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.29163"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/swc-17/SparseDriveV2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://georgeliu233.github.io/HPP/"><b>HPP</b></a><br><sub>georgeliu233</sub></small></td><td align="left"><small>混合预测与规划一体化耦合的自动驾驶交互决策框架（HPP）</small></td><td align="center" nowrap><small><code>2026.03.22</code><br><sub>藏 2025.08.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://storage.googleapis.com/waymo-uploads/files/research/2024%20Technical%20Reports/2024%20WOD%20Occupancy%20Flow%20Challenge%20-%201st%20Place%20-%20DOPP.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/georgeliu233/HPP"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NVlabs/GTRS"><b>GTRS</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 面向端到端多模态规划的泛化轨迹评分框架（GTRS，NAVSIM 冠军方案核心）</small></td><td align="center" nowrap><small><code>2026.02.09</code><br><sub>藏 2025.07.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.06664"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/GTRS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://hgao-cv.github.io/VADv2/"><b>VAD</b></a><br><sub>hustvl</sub></small></td><td align="left"><small>[ICCV&#x27;23 &amp; ICLR&#x27;26] 全矢量化场景表征的高效端到端自动驾驶经典基线（VAD）</small></td><td align="center" nowrap><small><code>2026.01.31</code><br><sub>藏 2025.07.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2303.12077"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hustvl/VAD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/OpenDriveLab/UniAD"><b>UniAD</b></a><br><sub>OpenDriveLab</sub></small></td><td align="left"><small>[CVPR&#x27;23 Best Paper] 规划导向的端到端自动驾驶开山里程碑（UniAD）</small></td><td align="center" nowrap><small><code>2025.10.29</code><br><sub>藏 2025.08.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2212.10156"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/OpenDriveLab/UniAD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 1.1.2 扩散、流匹配与单步生成式规划器

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://worldbench.github.io/vital"><b>VITAL</b></a><br><sub>worldbench</sub></small></td><td align="left"><small>将视觉运动支架与归一化度量残差结合的单步流式端到端规划模型（NAVSIM v2 EPDMS 91.1）</small></td><td align="center" nowrap><small><code>2026.10.14</code><br><sub>藏 2026.10.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/worldbench/VITAL"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://valeoai.github.io/publications/TOAD/"><b>TOAD</b></a><br><sub>valeoai</sub></small></td><td align="left"><small>面向自动驾驶规划的测试时轨迹优化框架（Test-Time Trajectory Optimization）</small></td><td align="center" nowrap><small><code>2026.09.11</code><br><sub>藏 2026.09.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.07170"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/valeoai/TOAD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/wjl2244/MeanFuser"><b>MeanFuser</b></a><br><sub>wjl2244</sub></small></td><td align="left"><small>[CVPR&#x27;26] 基于 MeanFlow 的单步多模态轨迹生成与自适应重建端到端规划器</small></td><td align="center" nowrap><small><code>2026.05.20</code><br><sub>藏 2026.07.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.20060"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wjl2244/MeanFuser"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/DiffusionAD/Flow-Planner"><b>Flow-Planner</b></a><br><sub>DiffusionAD</sub></small></td><td align="left"><small>[NeurIPS&#x27;25] 基于流匹配与高级交互行为建模的端到端驾驶规划器（Flow-Planner）</small></td><td align="center" nowrap><small><code>2026.04.03</code><br><sub>藏 2026.01.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.11083"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/DiffusionAD/Flow-Planner"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/hustvl/DiffusionDriveV2"><b>DiffusionDriveV2</b></a><br><sub>hustvl</sub></small></td><td align="left"><small>华科提出的强化学习约束截断扩散模型，兼顾端到端规划的多模态性与安全性</small></td><td align="center" nowrap><small><code>2025.12.29</code><br><sub>藏 2026.09.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.07745"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hustvl/DiffusionDriveV2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/hustvl/DiffusionDrive"><b>DiffusionDrive</b></a><br><sub>hustvl</sub></small></td><td align="left"><small>[CVPR&#x27;25 Highlight] 华科截断扩散策略实现实时多模态端到端驾驶的代表作</small></td><td align="center" nowrap><small><code>2025.12.08</code><br><sub>藏 2025.10.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2411.15139"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hustvl/DiffusionDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zebinx.github.io/HomePage-of-GoalFlow/"><b>GoalFlow</b></a><br><sub>YvanYin</sub></small></td><td align="left"><small>目标驱动流匹配（Goal-Driven Flow Matching）高效生成多模态端到端驾驶轨迹</small></td><td align="center" nowrap><small><code>2025.07.14</code><br><sub>藏 2025.11.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.05689"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/YvanYin/GoalFlow"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 1.1.3 潜在世界模型赋能的规划决策

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://xiaomi-research.github.io/drivelaw/"><b>drivelaw</b></a><br><sub>xiaomi-research</sub></small></td><td align="left"><small>[CVPR&#x27;26] 小米在潜在驾驶世界中统一运动规划与视频生成的端到端框架（DriveLaW）</small></td><td align="center" nowrap><small><code>2026.08.24</code><br><sub>藏 2026.04.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.23421"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xiaomi-research/drivelaw"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://sephirex-x.github.io/LatentDriver/"><b>LatentDriver</b></a><br><sub>Sephirex-X</sub></small></td><td align="left"><small>[ICRA&#x27;25] 从潜在世界模型学习多模态概率决策并在 Waymax 达到专家级水平</small></td><td align="center" nowrap><small><code>2025.09.07</code><br><sub>藏 2026.07.06</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2409.15730"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Sephirex-X/LatentDriver"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/BraveGroup/LAW"><b>LAW</b></a><br><sub>BraveGroup</sub></small></td><td align="left"><small>[ICLR&#x27;25] 利用潜在世界模型（Latent World Model）增强端到端自动驾驶规划</small></td><td align="center" nowrap><small><code>2025.06.29</code><br><sub>藏 2026.07.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openreview.net/pdf?id=fd2u60ryG0"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/BraveGroup/LAW"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m1-2"></a>

### 1.2 VLA / VLM 驾驶基础模型与 Agentic Driving

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>VLA 竞争焦点已从“接上大模型”转向“3D 空间接地 + 低延迟异步推理”</b>：<code>Alpamayo 2</code>、<code>Qwen-Drive</code>、<code>OpenDriveVLA</code>、<code>SimLingo</code> 之后，<code>SpaceDrive</code>、<code>AutoVLA-D</code>、<code>AutoMoT</code>、<code>SafeDriveVLA</code>、<code>ReCogDrive</code>、<code>Plan-R1</code> 集中攻关几何一致性、快慢双系统切换和推理-动作一致性。</small>
> - <small><b>潜在突破口</b>：VLA 在视觉语义歧义与遮挡交汇处最容易发生“推理链说得头头是道、动作却撞上去”的图文割裂，这正是长尾安全评测与对抗测试最值得深挖的靶点。</small>

#### 1.2.1 端到端驾驶 VLA 基础模型与语言-动作对齐

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/xiaomi-mlab/DriveVA"><b>DriveVA</b></a><br><sub>xiaomi-mlab</sub></small></td><td align="left"><small>[ECCV&#x27;26] 小米探索视频-动作模型（Video Action Model）作为零样本驾驶策略</small></td><td align="center" nowrap><small><code>2026.10.09</code><br><sub>藏 2026.07.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://link.springer.com/chapter/10.1007/978-3-032-37718-0_19"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xiaomi-mlab/DriveVA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NVlabs/alpamayo2"><b>alpamayo2</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA Alpamayo 2 Super：34B 参数多任务因果链推理自动驾驶开源基础模型</small></td><td align="center" nowrap><small><code>2026.10.07</code><br><sub>藏 2026.08.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/NVlabs/alpamayo2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/QwenLM/Qwen-Drive-1.0"><b>Qwen-Drive-1.0</b></a><br><sub>QwenLM</sub></small></td><td align="left"><small>通义千问开源的自动驾驶视觉-语言基础模型（Qwen-Drive 1.0）</small></td><td align="center" nowrap><small><code>2026.09.03</code><br><sub>藏 2026.10.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.00111"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/QwenLM/Qwen-Drive-1.0"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NVlabs/OmniDrive"><b>OmniDrive</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 融合 3D 感知、推理与规划的端到端 LLM 驾驶智能体</small></td><td align="center" nowrap><small><code>2026.03.03</code><br><sub>藏 2026.08.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2405.01533"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/OmniDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://drivevla.github.io/"><b>OpenDriveVLA</b></a><br><sub>DriveVLA</sub></small></td><td align="left"><small>[AAAI&#x27;26] 面向端到端自动驾驶的开源视觉-语言-动作大模型（OpenDriveVLA）</small></td><td align="center" nowrap><small><code>2026.02.16</code><br><sub>藏 2025.08.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.23463"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/DriveVLA/OpenDriveVLA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.katrinrenz.de/simlingo/"><b>simlingo</b></a><br><sub>RenzKa</sub></small></td><td align="left"><small>[CVPR&#x27;25 Spotlight] 纯视觉闭环驾驶与语言-动作对齐的 VLA 标杆工作（SimLingo）</small></td><td align="center" nowrap><small><code>2025.08.25</code><br><sub>藏 2026.05.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.09594"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/RenzKa/simlingo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 1.2.2 空间几何接地、异步推理与安全冲突感知 VLA

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://jiagengliu02.github.io/AutoAgent0/"><b>AutoAgent0</b></a><br><sub>jiagengliu02</sub></small></td><td align="left"><small>面向安全闭环自动驾驶的 Agentic 运行时框架（Bolei Zhou 组）</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.10.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.18866"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jiagengliu02/AutoAgent0"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://xiaomi-research.github.io/recogdrive/"><b>recogdrive</b></a><br><sub>xiaomi-research</sub></small></td><td align="left"><small>[ICLR&#x27;26] 小米融合 VLM 认知推理与扩散策略强化微调的端到端驾驶框架（ReCogDrive）</small></td><td align="center" nowrap><small><code>2026.12.14</code><br><sub>藏 2026.03.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.08052"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xiaomi-research/recogdrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ShivaTeam/AutoVLA-D"><b>AutoVLA-D</b></a><br><sub>ShivaTeam</sub></small></td><td align="left"><small>[NeurIPS&#x27;26] 从推理过程学习轨迹-几何条件约束的自动驾驶 VLA 模型</small></td><td align="center" nowrap><small><code>2026.12.12</code><br><sub>藏 2026.11.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.12382"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ShivaTeam/AutoVLA-D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://roboworld2026.github.io/track3.html"><b>safedrive-vla</b></a><br><sub>ASGuard-UCI</sub></small></td><td align="left"><small>[CoRL&#x27;26] 基于导航条件世界模型想象的冲突感知安全端到端 VLA 驾驶模型</small></td><td align="center" nowrap><small><code>2026.10.15</code><br><sub>藏 2026.10.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.20609"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ASGuard-UCI/safedrive-vla"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/XiaolongTang23/Plan-R1"><b>Plan-R1</b></a><br><sub>XiaolongTang23</sub></small></td><td align="left"><small>[ICLR&#x27;26] 将安全可行轨迹规划建模为语言推理与强化微调（Plan-R1）</small></td><td align="center" nowrap><small><code>2026.07.26</code><br><sub>藏 2025.08.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.17659"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/XiaolongTang23/Plan-R1"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://automot-website.github.io/"><b>AutoMoT</b></a><br><sub>OscarHuangWind</sub></small></td><td align="left"><small>[ICML&#x27;26] 异步 VLA 作为端到端自动驾驶模型的低延迟架构（AutoMoT）</small></td><td align="center" nowrap><small><code>2026.07.15</code><br><sub>藏 2026.05.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.14851"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/OscarHuangWind/AutoMoT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://autovla.github.io/"><b>AutoVLA</b></a><br><sub>ucla-mobility</sub></small></td><td align="left"><small>[NeurIPS&#x27;25] UCLA 具备自适应快慢推理与 GRPO 强化微调的端到端驾驶 VLA</small></td><td align="center" nowrap><small><code>2026.05.29</code><br><sub>藏 2026.04.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.13757"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ucla-mobility/AutoVLA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zhenghao2519.github.io/SpaceDrive_Page/"><b>SpaceDrive</b></a><br><sub>zhenghao2519</sub></small></td><td align="left"><small>[CVPR&#x27;26] 向 VLM 自动驾驶模型注入显式 3D 空间感知能力的规划框架</small></td><td align="center" nowrap><small><code>2026.05.19</code><br><sub>藏 2026.07.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.10719"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zhenghao2519/SpaceDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://huang-zilin.com/VLM-RL-website/"><b>VLM-RL</b></a><br><sub>zihaosheng</sub></small></td><td align="left"><small>融合视觉-语言模型奖励引导与强化学习的 CARLA 安全驾驶框架（VLM-RL）</small></td><td align="center" nowrap><small><code>2026.02.01</code><br><sub>藏 2025.09.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.15544"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zihaosheng/VLM-RL"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m1-3"></a>

### 1.3 闭环强化学习、自博弈与策略后训练

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>自动驾驶正式进入“闭环 RL 后训练时代”</b>：<code>RAD</code>、<code>GSDrive</code>、<code>DriveZero</code>、<code>RoXDrive</code>、<code>CRAFT</code> 与自博弈三剑客（<code>Argus</code>、<code>spiced_self_play</code>、<code>gigapixel</code>）表明，纯模仿学习的天花板只能靠闭环交互试错打破，且“大规模自博弈 + 少量人类先验”就能涌现类人博弈智能。</small>
> - <small><b>对场景生成的直接拉动</b>：策略越强，常规日志越快饱和，后训练阶段反而极度稀缺能持续暴露策略弱点的<b>高保真对抗场景与动态课程学习环境</b>。</small>

#### 1.3.1 3DGS 与动作忠实闭环强化学习

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://hgao-cv.github.io/RAD-2/"><b>RAD</b></a><br><sub>hustvl</sub></small></td><td align="left"><small>[NeurIPS&#x27;25 &amp; TPAMI] 华科基于大规模 3DGS 闭环环境强化学习训练端到端驾驶策略标杆</small></td><td align="center" nowrap><small><code>2026.12.05</code><br><sub>藏 2026.07.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.15308"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hustvl/RAD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://xiaomiautol3.github.io/DriveZero/"><b>DriveZero</b></a><br><sub>XiaomiAutoL3</sub></small></td><td align="left"><small>小米汽车 L3 团队探索超越人类驾驶示范的端到端强化学习驾驶策略</small></td><td align="center" nowrap><small><code>2026.10.26</code><br><sub>藏 2026.09.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.06055"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/XiaomiAutoL3/DriveZero"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://hongbin98.github.io/RoXDrive/"><b>RoXDrive</b></a><br><sub>Hongbin98</sub></small></td><td align="left"><small>通过动作忠实（Action-Faithful）推演进行端到端自动驾驶闭环强化学习</small></td><td align="center" nowrap><small><code>2026.09.30</code><br><sub>藏 2026.10.10</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.36851"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Hongbin98/RoXDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://currychen77.github.io/CRAFT/"><b>CraftPolicy</b></a><br><sub>CurryChen77</sub></small></td><td align="left"><small>[NeurIPS&#x27;26] 从反事实场景到交互式强化微调的驾驶策略优化框架（CRAFT）</small></td><td align="center" nowrap><small><code>2026.09.25</code><br><sub>藏 2026.05.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.04470"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/CurryChen77/CraftPolicy"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ZionGo6/GSDrive"><b>GSDrive</b></a><br><sub>ZionGo6</sub></small></td><td align="left"><small>在 3DGS 闭环环境中通过多模态轨迹探测强化端到端驾驶策略</small></td><td align="center" nowrap><small><code>2026.08.17</code><br><sub>藏 2026.09.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.28111"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ZionGo6/GSDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 1.3.2 大规模自博弈（Self-Play）驾驶策略

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://montrealrobotics.ca/gigapixel"><b>gigapixel</b></a><br><sub>montrealrobotics</sub></small></td><td align="left"><small>[CoRL&#x27;26] 规模化自博弈（Scaling Self-Play）训练端到端驾驶策略前沿研究</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.06.18</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.19641"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/montrealrobotics/gigapixel"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://valeoai.github.io/Argus/"><b>Argus</b></a><br><sub>valeoai</sub></small></td><td align="left"><small>从光栅化相机自博弈（Self-Play）迁移至真实相机端到端驾驶的强化学习框架</small></td><td align="center" nowrap><small><code>2026.12.10</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.37876"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/valeoai/Argus"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://spiced-self-play.com/"><b>spiced_self_play</b></a><br><sub>Emerge-Lab</sub></small></td><td align="left"><small>证明“大规模自博弈 + 少量人类数据”即可涌现类人驾驶智能的强化学习研究</small></td><td align="center" nowrap><small><code>2026.06.19</code><br><sub>藏 2026.07.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.19370"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Emerge-Lab/spiced_self_play"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p2"></a>

## 板块二：🚦 交通行为建模、仿真智能体与对抗安全测试

<small><i>覆盖轨迹预测、真实感 Sim-Agent、可控矢量场景生成、对抗安全关键测试与事故因果分析</i></small>

<a id="m2-1"></a>

### 2.1 多智能体轨迹预测与运动建模

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>轨迹预测的研究重心正转向真实部署鲁棒性与生成式统一</b>：在 <code>QCNet</code>/<code>HPNet</code>/<code>DeMo</code> 之后，<code>PRF</code>、<code>TaPD</code> 解决真实场景中观测长度不固定/缺失痛点，<code>NDPNet</code> 区分近处感知与远处推理，<code>TrajFlow</code> 用流匹配取代多头离散回归。</small>
> - <small><b>可复用资产</b>：变长观测渐进蒸馏（<code>TaPD</code>/<code>PRF</code>）与社会力-粒子滤波去噪（<code>SFPF_denoise</code>）可直接反哺密集交通轨迹重建（<code>TrajBridge</code>）和长尾交互清洗。</small>

#### 2.1.1 查询中心与意图解耦运动预测

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/LogosIntelligenceLab/DeMo"><b>DeMo</b></a><br><sub>LogosIntelligenceLab</sub></small></td><td align="left"><small>[NeurIPS&#x27;24] 将轨迹预测解耦为方向意图与动态状态的运动预测框架（DeMo）</small></td><td align="center" nowrap><small><code>2026.10.24</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2410.05982"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LogosIntelligenceLab/DeMo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/HuaHu-yizhou/NDPNet"><b>NDPNet</b></a><br><sub>HuaHu-yizhou</sub></small></td><td align="left"><small>[CVPR&#x27;26] 近处精细感知与远处因果推理结合的连贯长时程轨迹预测（NDPNet）</small></td><td align="center" nowrap><small><code>2026.07.25</code><br><sub>藏 2026.03.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HuaHu-yizhou/NDPNet"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/XiaolongTang23/HPNet"><b>HPNet</b></a><br><sub>XiaolongTang23</sub></small></td><td align="left"><small>[CVPR&#x27;24] 融合历史预测注意力实现时序连贯动态轨迹预测的代表作（HPNet）</small></td><td align="center" nowrap><small><code>2024.12.09</code><br><sub>藏 2024.11.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2404.06351"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/XiaolongTang23/HPNet"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/jchengai/forecast-mae"><b>forecast-mae</b></a><br><sub>jchengai</sub></small></td><td align="left"><small>[ICCV&#x27;23] 基于掩码自编码器（MAE）的轨迹预测自监督预训练经典框架</small></td><td align="center" nowrap><small><code>2023.12.19</code><br><sub>藏 2026.07.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2308.09882"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jchengai/forecast-mae"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zikangzhou.github.io/"><b>QCNet</b></a><br><sub>ZikangZhou</sub></small></td><td align="left"><small>[CVPR&#x27;23] 查询中心（Query-Centric）多智能体轨迹预测里程碑基线（QCNet）</small></td><td align="center" nowrap><small><code>2023.10.10</code><br><sub>藏 2026.03.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openaccess.thecvf.com/content/CVPR2023/papers/Zhou_Query-Centric_Trajectory_Prediction_CVPR_2023_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ZikangZhou/QCNet"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 2.1.2 流匹配预测、变长观测自适应蒸馏与轨迹去噪

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/zhouhao94/TaPD"><b>TaPD</b></a><br><sub>zhouhao94</sub></small></td><td align="left"><small>时序自适应渐进蒸馏（TaPD），解决观测长度变化下的轨迹预测泛化问题</small></td><td align="center" nowrap><small><code>2026.09.22</code><br><sub>藏 2026.08.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2507.17342"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zhouhao94/TaPD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/zhouhao94/PRF"><b>PRF</b></a><br><sub>zhouhao94</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 渐进回顾式学习（PRF），攻克变长历史观测下的轨迹预测难题</small></td><td align="center" nowrap><small><code>2026.04.10</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.10597"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zhouhao94/PRF"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://traj-flow.github.io/"><b>TrajFlow</b></a><br><sub>DSL-Lab</sub></small></td><td align="left"><small>[IROS&#x27;25] 基于流匹配（Flow Matching）的高效多模态轨迹预测模型</small></td><td align="center" nowrap><small><code>2025.12.24</code><br><sub>藏 2026.03.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.08541"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/DSL-Lab/TrajFlow"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/zhangcun-yan/SFPF_denoise"><b>SFPF_denoise</b></a><br><sub>zhangcun-yan</sub></small></td><td align="left"><small>融合社会力模型与粒子滤波的共享空间非机动车轨迹高分辨率去噪重建</small></td><td align="center" nowrap><small><code>2023.06.06</code><br><sub>藏 2026.03.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/zhangcun-yan/SFPF_denoise"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m2-2"></a>

### 2.2 真实感 Sim-Agent 与可控矢量场景生成

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>Sim-Agent 正在两条主干上竞速</b>：一条是 <code>SMART</code> → <code>TrajTok</code> → <code>CAT-K</code>/<code>RIFT</code> → <code>SceneStreamer</code>/<code>InfGen</code>/<code>RosettaSim</code> 的“离散 Token 自回归 + 闭环 SFT/GRPO”路线；另一条是 <code>VBD</code>/<code>SIM-CDPT</code>/<code>TrajBridge</code>/<code>Flow-ERD</code>/<code>VectorWorld</code> 的“连续扩散/流匹配 + 蒸馏”路线。</small>
> - <small><b>极具价值的研究组合</b>：借鉴 <code>Flow-ERD</code>（流匹配 + 熵正则蒸馏）与 <code>ScenarioControl</code>（VLM 可控矢量潜空间），将连续流的平滑物理特性、因果迁移泛化（<code>SIM-CDPT</code>）与自然语言意图控制结合，可同时解决离散 Token 抖动和长尾可控性不足两大痛点。</small>

#### 2.2.1 Token 化自回归与闭环微调 Sim-Agent

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/bob020416/ecosim"><b>ecosim</b></a><br><sub>bob020416</sub></small></td><td align="left"><small>面向可控交通仿真的数据高效微调框架（ECoSim）</small></td><td align="center" nowrap><small><code>2026.10.16</code><br><sub>藏 2026.07.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/bob020416/ecosim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Thinklab-SJTU/TrajTok"><b>TrajTok</b></a><br><sub>Thinklab-SJTU</sub></small></td><td align="left"><small>[ICLR&#x27;26 / WOSAC&#x27;25 冠军] 深度探究交通行为生成中最优轨迹 Tokenizer 设计（上海交大）</small></td><td align="center" nowrap><small><code>2026.07.27</code><br><sub>藏 2026.07.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openreview.net/pdf?id=Zvy2agYouY"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Thinklab-SJTU/TrajTok"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://longzhong-lin.github.io/unimm-webpage"><b>UniMM</b></a><br><sub>Longzhong-Lin</sub></small></td><td align="left"><small>[TPAMI&#x27;26] 统一混合模型框架实现高保真多智能体闭环交通仿真（UniMM）</small></td><td align="center" nowrap><small><code>2026.06.18</code><br><sub>藏 2026.06.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://doi.org/10.1109/TPAMI.2026.3700402"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Longzhong-Lin/UniMM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://currychen77.github.io/RIFT/"><b>RIFT</b></a><br><sub>CurryChen77</sub></small></td><td align="left"><small>利用组相对强化微调（GRPO/RFT）实现逼真且可控的闭环交通仿真（RIFT）</small></td><td align="center" nowrap><small><code>2026.03.02</code><br><sub>藏 2026.05.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.03344"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/CurryChen77/RIFT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://smart-motion.github.io/smart/"><b>SMART</b></a><br><sub>rainmaker22</sub></small></td><td align="left"><small>[NeurIPS&#x27;24] Next-Token Prediction 可扩展实时多智能体交通行为生成开创性工作（SMART）</small></td><td align="center" nowrap><small><code>2025.09.30</code><br><sub>藏 2025.05.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2405.15677"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/rainmaker22/SMART"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zhejz.github.io/catk/"><b>catk</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>[CVPR&#x27;25 Oral] NVIDIA 对 Token 化交通模型进行闭环监督微调的 SOTA Sim-Agent（CAT-K）</small></td><td align="center" nowrap><small><code>2025.04.04</code><br><sub>藏 2025.05.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.05334"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/catk"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 2.2.2 长时程交错 / 流式场景与交通流生成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://sephirex-x.github.io/rosettasim/"><b>RosettaSim</b></a><br><sub>Sephirex-X</sub></small></td><td align="left"><small>[ECCV&#x27;26] 基于结构化自回归建模的长时程多智能体交通仿真模型</small></td><td align="center" nowrap><small><code>2026.08.30</code><br><sub>藏 2026.07.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.31209"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Sephirex-X/RosettaSim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://jiangchaokang.github.io/VectorWorld/"><b>VectorWorld</b></a><br><sub>jiangchaokang</sub></small></td><td align="left"><small>博世×剑桥：基于矢量图扩散流的高效流式交通世界模型（VectorWorld）</small></td><td align="center" nowrap><small><code>2026.06.23</code><br><sub>藏 2026.03.20</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.17652"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jiangchaokang/VectorWorld"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://vail-ucla.github.io/scenestreamer/"><b>SceneStreamer</b></a><br><sub>VAIL-UCLA</sub></small></td><td align="left"><small>[ICLR&#x27;26] 将连续交通场景生成建模为 Next Token Group Prediction 的流式场景模型</small></td><td align="center" nowrap><small><code>2026.03.19</code><br><sub>藏 2026.12.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.23316"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/VAIL-UCLA/SceneStreamer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://orangesodahub.github.io/InfGen/"><b>InfGen</b></a><br><sub>OrangeSodahub</sub></small></td><td align="left"><small>[ICCV&#x27;25] 交错自回归运动与场景生成，实现无限长时程动态交通仿真（InfGen）</small></td><td align="center" nowrap><small><code>2025.08.27</code><br><sub>藏 2025.09.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.17213"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/OrangeSodahub/InfGen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/HorizonRobotics/GUMP"><b>GUMP</b></a><br><sub>HorizonRobotics</sub></small></td><td align="left"><small>[ECCV&#x27;24] 地平线出品的可扩展生成式多智能体交通仿真与运动规划统一模型</small></td><td align="center" nowrap><small><code>2024.10.30</code><br><sub>藏 2026.10.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2407.02797"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HorizonRobotics/GUMP"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 2.2.3 扩散与结构引导矢量场景生成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://princeton-computational-imaging.github.io/scenario-dreamer/"><b>scenario-dreamer</b></a><br><sub>princeton-computational-imaging</sub></small></td><td align="left"><small>[CVPR&#x27;25] 基于矢量化潜在扩散生成多样驾驶仿真环境的标杆工作（Scenario Dreamer）</small></td><td align="center" nowrap><small><code>2026.12.11</code><br><sub>藏 2026.01.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.22496"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/princeton-computational-imaging/scenario-dreamer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://princeton-computational-imaging.github.io/ScenarioControl/"><b>ScenarioControl</b></a><br><sub>princeton-computational-imaging</sub></small></td><td align="left"><small>[ECCV&#x27;26] 视觉-语言可控的矢量化潜在交通场景生成框架（Princeton）</small></td><td align="center" nowrap><small><code>2026.12.10</code><br><sub>藏 2026.04.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.17147"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/princeton-computational-imaging/ScenarioControl"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://openlongtail.github.io/"><b>OpenLongTail</b></a><br><sub>phai-lab</sub></small></td><td align="left"><small>面向长尾自动驾驶交通数据的生成式规模化扩展框架（OpenLongTail）</small></td><td align="center" nowrap><small><code>2026.10.09</code><br><sub>藏 2026.07.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.09655"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/phai-lab/OpenLongTail"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://sites.google.com/view/versatile-behavior-diffusion"><b>VBD</b></a><br><sub>SafeRoboticsLab</sub></small></td><td align="left"><small>[T-ITS] 基于通用行为扩散模型的可泛化交通智能体仿真与博弈预测（VBD）</small></td><td align="center" nowrap><small><code>2025.12.05</code><br><sub>藏 2025.02.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2404.02524"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/SafeRoboticsLab/VBD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/HenryLHH/CCDiff"><b>CCDiff</b></a><br><sub>HenryLHH</sub></small></td><td align="left"><small>结构引导扩散框架，用于长尾可控交通场景生成（CCDiff）</small></td><td align="center" nowrap><small><code>2025.11.13</code><br><sub>藏 2025.10.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.17920"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HenryLHH/CCDiff"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Kargichauhan/SceneDiffuser"><b>SceneDiffuser</b></a><br><sub>Kargichauhan</sub></small></td><td align="left"><small>面向城市尺度交通仿真的扩散生成世界模型实现（SceneDiffuser）</small></td><td align="center" nowrap><small><code>2025.09.05</code><br><sub>藏 2026.02.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Kargichauhan/SceneDiffuser"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/autonomousvision/sledge"><b>sledge</b></a><br><sub>autonomousvision</sub></small></td><td align="left"><small>[ECCV&#x27;24] 结合矢量生成模型与规则交通的驾驶仿真环境合成框架（SLEDGE）</small></td><td align="center" nowrap><small><code>2025.07.14</code><br><sub>藏 2026.03.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2403.17933"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/autonomousvision/sledge"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://metadriverse.github.io/trafficgen/"><b>trafficgen</b></a><br><sub>metadriverse</sub></small></td><td align="left"><small>[ICRA&#x27;23] 学习生成多样化、逼真初始布局与交通流的场景生成经典基线（TrafficGen）</small></td><td align="center" nowrap><small><code>2024.07.30</code><br><sub>藏 2026.03.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2210.06609"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/metadriverse/trafficgen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 2.2.4 流匹配、因果模式迁移与多智能体轨迹重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/simCDPT.github.io/"><b>simCDPT.github.io</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜SIM-CDPT（AAAI&#x27;26）因果驾驶模式迁移交通仿真论文项目主页</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.09.05</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/simCDPT.github.io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://seulbinhwang.github.io/flow-erd-project-page/"><b>flow-erd</b></a><br><sub>naver</sub></small></td><td align="left"><small>[RA-L / ICRA&#x27;27] 结合流匹配与熵正则蒸馏的逼真且多样化多智能体交通仿真模型</small></td><td align="center" nowrap><small><code>2026.12.04</code><br><sub>藏 2026.12.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.06957"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/naver/flow-erd"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/TrajBridge"><b>TrajBridge</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜基于未来约束条件流桥（Conditional Flow Bridge）的密集交通多智能体轨迹重建</small></td><td align="center" nowrap><small><code>2026.11.26</code><br><sub>藏 2026.10.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/TrajBridge"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/simCDPT.github.io/"><b>SIM-CDPT</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[AAAI&#x27;26] 基于扩散蒸馏迁移因果驾驶模式的可泛化多智能体交通仿真（SIM-CDPT）</small></td><td align="center" nowrap><small><code>2026.03.30</code><br><sub>藏 2026.04.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://doi.org/10.1609/aaai.v40i1.36970"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Nova-chen151/SIM-CDPT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m2-3"></a>

### 2.3 对抗性 / 安全关键场景生成与事故分析

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>对抗生成正从“只求撞上”进化到“责任清晰 + 难度连续可调 + 真实事故接地”</b>：<code>CARS</code> 强调责任归因、<code>SAGE</code> 用测试时偏好对齐调控对抗强度、<code>COSTER</code> 用碰撞快照时间反向生成合理前因、<code>CrashDojo</code>/<code>CompoSIA</code> 把对抗推进到真实事故与视觉世界层。这与我们的 <code>VAST-Sim</code>（从逼真到对抗连续谱）高度共鸣。</small>
> - <small><b>“异常检测 ↔ 对抗生成”双向闭环</b>：<code>FlowMatchingTrajectoryAnomaly</code> 的流形偏离度可作为对抗生成的自然度护栏；而 <code>CAViAR</code>/<code>NuRisk</code>/<code>Reconstruct100CarNDSData</code> 则为生成逼真安全关键用例提供了真实因果先验。</small>

#### 2.3.1 扩散、流匹配与碰撞反推对抗场景生成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/VAST-Sim/"><b>VAST-Sim</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜基于 Flow Matching 与 Mamba 的从逼真到对抗的多样化交通场景生成框架，面向端到端驾驶闭环测试</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.11.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/VAST-Sim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://kelisbu.github.io/CCFM_project/"><b>CCFM</b></a><br><sub>KELISBU</sub></small></td><td align="left"><small>碰撞约束流匹配（Collision-Constrained Flow Matching）用于安全关键场景生成</small></td><td align="center" nowrap><small><code>2026.11.27</code><br><sub>藏 2026.07.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/XXXX.XXXXX"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/KELISBU/CCFM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://yifever20002.github.io/CompoSIA/"><b>CompoSIA</b></a><br><sub>Yifever20002</sub></small></td><td align="left"><small>[ECCV&#x27;26] 通过解耦控制组合驾驶世界以生成逼真对抗测试场景（CompoSIA）</small></td><td align="center" nowrap><small><code>2026.08.04</code><br><sub>藏 2026.04.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.12864"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Yifever20002/CompoSIA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/anonym-121/COSTER_"><b>COSTER_</b></a><br><sub>anonym-121</sub></small></td><td align="left"><small>碰撞快照引导的时间反向（Time-Reversed）安全关键交通场景生成框架</small></td><td align="center" nowrap><small><code>2026.06.26</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/anonym-121/COSTER_"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://metadriverse.github.io/adv-bmt/"><b>Adv-BMT</b></a><br><sub>Yuxin45</sub></small></td><td align="left"><small>基于双向运动 Transformer（BMT）的安全关键对抗交通场景生成</small></td><td align="center" nowrap><small><code>2025.11.18</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.09485"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Yuxin45/Adv-BMT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/jxmmy7777/safe-sim"><b>safe-sim</b></a><br><sub>jxmmy7777</sub></small></td><td align="left"><small>SAFE-SIM：基于扩散可控对抗智能体的安全关键闭环交通仿真经典方法</small></td><td align="center" nowrap><small><code>2025.05.01</code><br><sub>藏 2026.10.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2401.00391"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jxmmy7777/safe-sim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nv-tlabs.github.io/STRIVE/"><b>STRIVE</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>[CVPR&#x27;22] NVIDIA 基于学习交通先验（VAE）生成易发事故对抗驾驶场景的奠基工作</small></td><td align="center" nowrap><small><code>2024.11.11</code><br><sub>藏 2026.09.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/nv-tlabs/STRIVE"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 2.3.2 责任归因、偏好对齐与闭环技能对抗

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://crashdojo.github.io"><b>CrashDojo</b></a><br><sub>HaoyunT</sub></small></td><td align="left"><small>基于真实事故数据构建的世界模型框架，用于自动驾驶规划器的闭环安全压力测试</small></td><td align="center" nowrap><small><code>2026.11.22</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/HaoyunT/CrashDojo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/zqzqz/AdvTrajectoryPrediction"><b>AdvTrajectoryPrediction</b></a><br><sub>zqzqz</sub></small></td><td align="left"><small>[CVPR&#x27;22] 轨迹预测模型对抗鲁棒性攻击与防御经典基线</small></td><td align="center" nowrap><small><code>2026.10.08</code><br><sub>藏 2026.10.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2201.05057"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zqzqz/AdvTrajectoryPrediction"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/QiyuRuan/ScenePilot"><b>ScenePilot</b></a><br><sub>QiyuRuan</sub></small></td><td align="left"><small>基于 SafeBench/CARLA 的可控边界驱动安全关键驾驶场景生成框架</small></td><td align="center" nowrap><small><code>2026.07.03</code><br><sub>藏 2026.06.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/QiyuRuan/ScenePilot"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://tongnie.github.io/SAGE/"><b>SAGE</b></a><br><sub>tongnie</sub></small></td><td align="left"><small>通过测试时偏好对齐（Test-Time Preference Alignment）实现可转向对抗场景生成</small></td><td align="center" nowrap><small><code>2026.06.14</code><br><sub>藏 2026.06.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openreview.net/forum?id=lYNsZdKn5R"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/tongnie/SAGE"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://robosafe-lab.github.io/CARS"><b>CARS-code</b></a><br><sub>RoboSafe-Lab</sub></small></td><td align="left"><small>生成具备明确责任归因（Responsibility-Attributed）的对抗测试场景框架（CARS）</small></td><td align="center" nowrap><small><code>2026.05.14</code><br><sub>藏 2026.05.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.13751"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/RoboSafe-Lab/CARS-code"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://navars.xyz/seal/"><b>SEAL</b></a><br><sub>cmubig</sub></small></td><td align="left"><small>CMU 基于技能赋能对抗智能体学习的闭环安全关键交通场景生成（SEAL）</small></td><td align="center" nowrap><small><code>2025.04.16</code><br><sub>藏 2026.04.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2409.10320"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cmubig/SEAL"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://metadriverse.github.io/cat/"><b>cat</b></a><br><sub>metadriverse</sub></small></td><td align="left"><small>[CoRL&#x27;23] 闭环对抗训练（CAT）提升端到端自动驾驶策略长尾安全性经典工作</small></td><td align="center" nowrap><small><code>2024.11.11</code><br><sub>藏 2026.04.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openreview.net/pdf?id=VtJqMs9ig20"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/metadriverse/cat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 2.3.3 交通事故视频理解、因果归因、重建与异常检测

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/nec-labs-ma/CAViAR"><b>CAViAR</b></a><br><sub>nec-labs-ma</sub></small></td><td align="left"><small>人工标注的行车记录仪事故视频数据集，专注 VLM 细粒度因果理解与事故责任推理</small></td><td align="center" nowrap><small><code>2026.09.02</code><br><sub>藏 2026.09.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.03848"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nec-labs-ma/CAViAR"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://anonymous-research-icra2026.github.io/Nurisk/"><b>NuRisk</b></a><br><sub>TUM-AVS</sub></small></td><td align="left"><small>[ICRA&#x27;26] 面向自动驾驶智能体级风险评估的视觉问答（VQA）安全基准数据集</small></td><td align="center" nowrap><small><code>2026.05.28</code><br><sub>藏 2026.03.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.25944"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/TUM-AVS/NuRisk"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://accidentbench.github.io/"><b>ACCIDENT</b></a><br><sub>accidentbench</sub></small></td><td align="left"><small>面向交通监控视频的车辆事故检测基准数据集</small></td><td align="center" nowrap><small><code>2026.05.07</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/accidentbench/ACCIDENT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://antonioalgaida.github.io/"><b>FlowMatchingTrajectoryAnomaly</b></a><br><sub>AntonioAlgaida</sub></small></td><td align="left"><small>基于流形感知条件流匹配的 Waymo 自动驾驶无监督轨迹异常检测</small></td><td align="center" nowrap><small><code>2026.02.20</code><br><sub>藏 2026.03.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.17586"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/AntonioAlgaida/FlowMatchingTrajectoryAnomaly"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Yiru-Jiao/Reconstruct100CarNDSData"><b>Reconstruct100CarNDSData</b></a><br><sub>Yiru-Jiao</sub></small></td><td align="left"><small>从 100-Car 自然驾驶雷达数据中重建事故与近碰撞 BEV 车辆轨迹的工具库</small></td><td align="center" nowrap><small><code>2024.12.01</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://doi.org/10.15787/VTT1/CEU6RB"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Yiru-Jiao/Reconstruct100CarNDSData"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p3"></a>

## 板块三：🎮 闭环仿真平台、评测基准与数据集

<small><i>从 GPU 百万 FPS 矢量仿真到 3DGS/神经闭环仿真，以及策略效度评测基准、Onsite 生态与多模态数据底座</i></small>

<a id="m3-1"></a>

### 3.1 闭环仿真引擎（矢量 / 神经渲染 / 具身 Real2Sim）

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>双层仿真架构已成行业共识</b>：高速矢量层（<code>GPUDrive</code> 百万 FPS / <code>Waymax</code> / <code>MetaDrive</code> / <code>SceneFactory</code>）负责海量策略探索与对抗算法快迭代；视觉闭环层（<code>AlpaSim</code> / <code>HUGSIM</code> / <code>DriveArena</code> / <code>StreetWorld</code> / <code>SimScale</code> / <code>BridgeSim</code> / <code>DreamStream</code>）负责面向真实相机输入的策略评测与后训练。</small>
> - <small><b>跨界亮点——Agentic Real2Sim</b>：<code>unsplat</code>（AI Agent 将 3DGS 转为带逐物体物理的 Blender/Isaac 场景）和 <code>Video2World</code>（Coding Agent 从视频自动写交互物理环境）把视觉重建与物理仿真打通，极有潜力迁移到 3D 自动驾驶场景自动化构建（如 <code>Onsite3DSG</code>）。</small>

#### 3.1.1 GPU 向量化与轻量化 2D 驾驶仿真器

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://metadriverse.github.io/metadrive/"><b>metadrive</b></a><br><sub>metadriverse</sub></small></td><td align="left"><small>轻量级、可组合、跨场景的开源自动驾驶强化学习与闭环研究仿真器（MetaDrive）</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.01.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2109.12674"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/metadriverse/metadrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/OpenGigaflow/OpenGigaflow"><b>OpenGigaflow</b></a><br><sub>OpenGigaflow</sub></small></td><td align="left"><small>开源多智能体强化学习大规模驾驶仿真器</small></td><td align="center" nowrap><small><code>2026.12.16</code><br><sub>藏 2026.12.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2502.03349"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/OpenGigaflow/OpenGigaflow"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/SmallWorldLab/SceneFactory"><b>SceneFactory</b></a><br><sub>SmallWorldLab</sub></small></td><td align="left"><small>基于 NVIDIA Isaac 的 GPU 向量化程序场景构建与物理多智能体驾驶仿真平台</small></td><td align="center" nowrap><small><code>2026.11.06</code><br><sub>藏 2026.05.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/SmallWorldLab/SceneFactory"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/RLuke22/gpudrive-scenario-dreamer"><b>gpudrive-scenario-dreamer</b></a><br><sub>RLuke22</sub></small></td><td align="left"><small>将 Scenario Dreamer 生成场景无缝接入 GPUDrive 高速仿真器的适配桥接项目</small></td><td align="center" nowrap><small><code>2026.01.12</code><br><sub>藏 2026.03.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2408.01584"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/RLuke22/gpudrive-scenario-dreamer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/valeoai/ScenarioMax"><b>ScenarioMax</b></a><br><sub>valeoai</sub></small></td><td align="left"><small>扩展 ScenarioNet 以统一兼容 Waymax / V-Max 与 GPUDrive 格式的数据仿真桥接库</small></td><td align="center" nowrap><small><code>2025.12.10</code><br><sub>藏 2025.04.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/valeoai/ScenarioMax"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Emerge-Lab/gpudrive"><b>gpudrive</b></a><br><sub>Emerge-Lab</sub></small></td><td align="left"><small>C++/GPU 百万 FPS 级极速数据驱动多智能体驾驶强化学习仿真器（GPUDrive）</small></td><td align="center" nowrap><small><code>2025.12.01</code><br><sub>藏 2026.05.06</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2408.01584"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Emerge-Lab/gpudrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://waymo-research.github.io/waymax/docs/"><b>waymax</b></a><br><sub>waymo-research</sub></small></td><td align="left"><small>Waymo 开源的基于 JAX/TPU/GPU 硬件加速的数据驱动自动驾驶闭环仿真器（Waymax）</small></td><td align="center" nowrap><small><code>2025.10.23</code><br><sub>藏 2025.03.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2310.08710"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/waymo-research/waymax"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/pimpale/mdt"><b>mdt</b></a><br><sub>pimpale</sub></small></td><td align="left"><small>基于 MetaDrive 仿真环境的自动驾驶强化学习实战 Notebook 教程</small></td><td align="center" nowrap><small><code>2023.10.22</code><br><sub>藏 2026.01.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/pimpale/mdt"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/metadriverse/metadrive-benchmark"><b>metadrive-benchmark</b></a><br><sub>metadriverse</sub></small></td><td align="left"><small>MetaDrive 环境下单/多智能体强化学习（IPPO/CoPO 等）系统评测结果库</small></td><td align="center" nowrap><small><code>2022.10.25</code><br><sub>藏 2026.01.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/metadriverse/metadrive-benchmark"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.1.2 宏观交通、生成式智能体与模块化仿真平台

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://visionpilot-project.github.io/visionpilot-page/"><b>VisionPilot</b></a><br><sub>visionpilot-project</sub></small></td><td align="left"><small>基于 BeamNG.tech 与 Foxglove 的开源模块化视觉自动驾驶仿真与控制平台</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.08.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/visionpilot-project/VisionPilot"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Traffic-Alpha/TranSimHub"><b>TranSimHub</b></a><br><sub>Traffic-Alpha</sub></small></td><td align="left"><small>轻量级 Python 交通系统仿真与控制库，面向智慧城市与宏观/微观交通仿真</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.12.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.15365"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Traffic-Alpha/TranSimHub"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/qiliuchn/gatsim"><b>gatsim</b></a><br><sub>qiliuchn</sub></small></td><td align="left"><small>基于大语言模型生成式智能体的城市出行行为与微观交通仿真平台（GATSim）</small></td><td align="center" nowrap><small><code>2026.07.30</code><br><sub>藏 2026.04.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2304.03442"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/qiliuchn/gatsim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/jida-traffic/TESSNG_SecondaryDev"><b>TESSNG_SecondaryDev</b></a><br><sub>jida-traffic</sub></small></td><td align="left"><small>国产微观交通仿真软件 TESS NG 二次开发文档（Onsite 仿真底座相关）</small></td><td align="center" nowrap><small><code>2026.05.28</code><br><sub>藏 2025.09.22</sub></small></td><td align="center" nowrap><small>📚 文档</small></td><td align="center" nowrap><a href="https://github.com/jida-traffic/TESSNG_SecondaryDev"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.1.3 神经渲染 / 3DGS 与生成式闭环驾驶仿真平台

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://opendrivelab.com/SimScale/"><b>SimScale</b></a><br><sub>OpenDriveLab</sub></small></td><td align="left"><small>[CVPR&#x27;26 Oral] 验证大规模真实世界闭环仿真数据 Scaling Law 与联合训练（SimScale）</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.01.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2511.23369"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/OpenDriveLab/SimScale"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NVlabs/alpasim"><b>alpasim</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 开源神经重建闭环自动驾驶仿真平台，专为端到端 AV 策略开发评测打造（AlpaSim）</small></td><td align="center" nowrap><small><code>2026.12.15</code><br><sub>藏 2026.01.06</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/NVlabs/alpasim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://vail-ucla.github.io/BridgeSim/"><b>BridgeSim</b></a><br><sub>VAIL-UCLA</sub></small></td><td align="left"><small>[CoRL&#x27;26] 系统揭示并弥合端到端自动驾驶开环-闭环（OL-CL）评测鸿沟的仿真平台</small></td><td align="center" nowrap><small><code>2026.11.21</code><br><sub>藏 2026.04.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.10856"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/VAIL-UCLA/BridgeSim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/VAIL-UCLA/DreamStream"><b>DreamStream</b></a><br><sub>VAIL-UCLA</sub></small></td><td align="left"><small>[CoRL&#x27;26] 面向端到端驾驶的策略导向生成式闭环仿真框架（UCLA VAIL）</small></td><td align="center" nowrap><small><code>2026.11.09</code><br><sub>藏 2026.11.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.26792"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/VAIL-UCLA/DreamStream"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zju3dv.github.io/StreetWorld/"><b>StreetWorld</b></a><br><sub>zju3dv</sub></small></td><td align="left"><small>浙大 3DV 出品的高逼真闭环自动驾驶评测仿真器（StreetWorld）</small></td><td align="center" nowrap><small><code>2026.11.05</code><br><sub>藏 2026.10.31</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/zju3dv/StreetWorld"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ast-fortiss-tum/cam2sim"><b>cam2sim</b></a><br><sub>ast-fortiss-tum</sub></small></td><td align="left"><small>将真实车载相机视频自动神经重建为闭环自动驾驶仿真环境的完整管线</small></td><td align="center" nowrap><small><code>2026.07.23</code><br><sub>藏 2026.09.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/ast-fortiss-tum/cam2sim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://xdimlab.github.io/HUGSIM/"><b>HUGSIM</b></a><br><sub>hyzhou404</sub></small></td><td align="left"><small>基于 3DGS 的实时、照片级真实感闭环自动驾驶仿真器代表作（HUGSIM）</small></td><td align="center" nowrap><small><code>2025.11.08</code><br><sub>藏 2025.06.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.01718"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hyzhou404/HUGSIM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://pjlab-adg.github.io/DriveArena/"><b>DriveArena</b></a><br><sub>PJLab-ADG</sub></small></td><td align="left"><small>[ICCV&#x27;25] 上海 AI Lab 开源的首批高保真闭环生成式自动驾驶仿真平台（DriveArena）</small></td><td align="center" nowrap><small><code>2025.09.17</code><br><sub>藏 2025.06.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2409.04003"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/PJLab-ADG/DriveArena"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/GimpelZhang/GaussianRPG"><b>GaussianRPG</b></a><br><sub>GimpelZhang</sub></small></td><td align="left"><small>结合 3DGS 与 ROS2 的开源自动驾驶闭环仿真游乐场 Demo（GaussianRPG）</small></td><td align="center" nowrap><small><code>2025.01.11</code><br><sub>藏 2025.08.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2401.01339"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/GimpelZhang/GaussianRPG"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/carlinds/unisim"><b>unisim</b></a><br><sub>carlinds</sub></small></td><td align="left"><small>神经闭环传感器仿真器 UniSim 的经典开源社区复现实现</small></td><td align="center" nowrap><small><code>2024.04.29</code><br><sub>藏 2026.06.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openaccess.thecvf.com/content/CVPR2023/papers/Yang_UniSim_A_Neural_Closed-Loop_Sensor_Simulator_CVPR_2023_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/carlinds/unisim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.1.4 具身智能与 Agentic Real2Sim 仿真引擎

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://spatialrt.com"><b>SpatialRT</b></a><br><sub>xkqin</sub></small></td><td align="left"><small>提速超 200 倍的高逼真具身智能神经仿真加速引擎</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.12.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.14607"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xkqin/SpatialRT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/bhqanhuit/unsplat"><b>unsplat</b></a><br><sub>bhqanhuit</sub></small></td><td align="left"><small>Real2Sim 桥梁：AI Agent 将 3DGS 重建结果自动转为带逐物体物理属性的 Blender/Isaac Sim 可控场景</small></td><td align="center" nowrap><small><code>2026.12.13</code><br><sub>藏 2026.12.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/bhqanhuit/unsplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://aetherlabsai.github.io/Video2World/"><b>Video2World</b></a><br><sub>AetherLabsAI</sub></small></td><td align="left"><small>从软件工程视角评测 Coding Agent 将具身视频自动重建为交互仿真世界的基准</small></td><td align="center" nowrap><small><code>2026.11.04</code><br><sub>藏 2026.10.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.04432"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/AetherLabsAI/Video2World"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://simworld.org/"><b>SimWorld</b></a><br><sub>SimWorld-AI</sub></small></td><td align="left"><small>面向物理与社会双世界智能体的开放式高逼真通用仿真平台（SimWorld）</small></td><td align="center" nowrap><small><code>2026.06.26</code><br><sub>藏 2026.07.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://simworld.org/assets/white_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/SimWorld-AI/SimWorld"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gsplayground.github.io"><b>gs_playground</b></a><br><sub>discoverse-dev</sub></small></td><td align="left"><small>[RSS&#x27;26] 高吞吐、照片级真实感的 3DGS 视觉机器人学习仿真平台</small></td><td align="center" nowrap><small><code>2026.06.11</code><br><sub>藏 2026.10.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.25459"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/discoverse-dev/gs_playground"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m3-2"></a>

### 3.2 闭环评测基准与 Onsite 挑战赛生态

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>评测对象正从“只测规划器”扩展为“审计仿真器与世界模型本身”</b>：规划端已有 <code>NAVSIM</code>、<code>Fail2Drive</code>、<code>Tail2Drive</code>、<code>NavSafe-∞</code>、<code>Odyssey</code>、<code>BehaviorBench</code>、<code>Ego2Flow</code>；而生成场景/世界模型评测（<code>WorldLens</code>、<code>DrivingGen</code>、<code>DriveRoll</code>）及自研 <code>DriveAudit</code> 正在补上最关键的一环——<b>检验生成场景是否真的具备“暴露策略缺陷与保持排序一致”的测试效度</b>。</small>
> - <small><b>自动化出题与多模态推理成为新趋势</b>：<code>PlannerForge</code>（用 LLM Agent 自动构造压力测试场景）和 <code>nuReasoning</code>/<code>VLArena</code> 预示着静态固定评测集将逐步向“动态自适应红队评测”演进。</small>

#### 3.2.1 端到端规划闭环、长尾泛化与交通流影响基准

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://valeoai.github.io/tail2drive/"><b>tail2drive</b></a><br><sub>valeoai</sub></small></td><td align="left"><small>面向 CARLA 的协作式长尾驾驶评测基准（Tail2Drive），聚焦罕见危险场景</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.12.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.29206"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/valeoai/tail2drive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://navsafe-vail.github.io/"><b>NavSafe-infty</b></a><br><sub>VAIL-UCLA</sub></small></td><td align="left"><small>高逼真环境下的自动驾驶闭环安全长尾评测基准（NavSafe-∞）</small></td><td align="center" nowrap><small><code>2026.12.14</code><br><sub>藏 2026.10.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.26618"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/VAIL-UCLA/NavSafe-infty"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Fisher-007/Ego2Flow"><b>Ego2Flow</b></a><br><sub>Fisher-007</sub></small></td><td align="left"><small>在真实路网蒸馏地图上评测自动驾驶策略对宏观交通流影响的基准（Ego2Flow）</small></td><td align="center" nowrap><small><code>2026.11.21</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.17720"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Fisher-007/Ego2Flow"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/boschresearch/behavior-bench"><b>behavior-bench</b></a><br><sub>boschresearch</sub></small></td><td align="left"><small>[NeurIPS&#x27;26] 博世超越自博弈与规模化的自动驾驶行为泛化评测基准（BehaviorBench）</small></td><td align="center" nowrap><small><code>2026.11.06</code><br><sub>藏 2026.05.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.10034"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/boschresearch/behavior-bench"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://snu-adr.github.io/Odyssey-Page/"><b>Odyssey</b></a><br><sub>SNU-ADR</sub></small></td><td align="left"><small>带显式导航路线的长时程真实世界闭环驾驶评测基准（Odyssey）</small></td><td align="center" nowrap><small><code>2026.10.07</code><br><sub>藏 2026.11.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.06469"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/SNU-ADR/Odyssey"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/bob020416/HetroD-Challenge-v1.0-Evaluation"><b>HetroD-Challenge-v1.0-Evaluation</b></a><br><sub>bob020416</sub></small></td><td align="left"><small>基于 WOSAC 高速指标后端的 HetroD 异构交通挑战赛离线评测套件</small></td><td align="center" nowrap><small><code>2026.09.07</code><br><sub>藏 2026.08.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/bob020416/HetroD-Challenge-v1.0-Evaluation"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://simonger.github.io/fail2drive/"><b>fail2drive</b></a><br><sub>autonomousvision</sub></small></td><td align="left"><small>面向自动驾驶闭环泛化能力与失效模式暴露的评测基准（Fail2Drive）</small></td><td align="center" nowrap><small><code>2026.08.24</code><br><sub>藏 2026.05.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.08535"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/autonomousvision/fail2drive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/VDIGPKU/HiDrive"><b>HiDrive</b></a><br><sub>VDIGPKU</sub></small></td><td align="left"><small>北大提出的高阶自动驾驶闭环评测基准（HiDrive）</small></td><td align="center" nowrap><small><code>2026.07.28</code><br><sub>藏 2026.05.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.09972"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/VDIGPKU/HiDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/autonomousvision/navsim"><b>navsim</b></a><br><sub>autonomousvision</sub></small></td><td align="left"><small>[NeurIPS&#x27;24 &amp; CoRL&#x27;25] 端到端规划最具影响力的数据驱动伪闭环评测基准（NAVSIM）</small></td><td align="center" nowrap><small><code>2025.10.27</code><br><sub>藏 2025.07.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.04218"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/autonomousvision/navsim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.2.2 世界模型、生成场景与 VLM 推理评测基准

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/DriveAudit/"><b>DriveAudit</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[ICLR&#x27;27] 超越视觉逼真度：从下游驾驶策略测试有效性维度基准评测生成场景（DriveAudit）</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.11.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/DriveAudit"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.nuscenes.org/nureasoning"><b>nureasoning-devkit</b></a><br><sub>nureasoning</sub></small></td><td align="left"><small>Motional × UCLA 推出的长尾自动驾驶多模态推理评测基准开发套件（nuReasoning）</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.09.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.31572"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nureasoning/nureasoning-devkit"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://360mm-team.github.io/360CityArena/"><b>360CityArena</b></a><br><sub>360MM-Team</sub></small></td><td align="left"><small>[ECCV&#x27;26] 面向具身智能体的高逼真 360° 虚拟城市导航评测基准</small></td><td align="center" nowrap><small><code>2026.10.20</code><br><sub>藏 2026.08.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/360MM-Team/360CityArena"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://tum-avs.github.io/PlannerForge/"><b>PlannerForge</b></a><br><sub>TUM-AVS</sub></small></td><td align="left"><small>[EMNLP&#x27;26] 使用 LLM Agent 自动化生成测试场景以评测运动规划器的框架</small></td><td align="center" nowrap><small><code>2026.09.09</code><br><sub>藏 2026.09.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.08965"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/TUM-AVS/PlannerForge"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/krauwu/DriveRoll"><b>DriveRoll</b></a><br><sub>krauwu</sub></small></td><td align="left"><small>模块化多视角驾驶视频生成与闭环生成式仿真统一评测栈（DriveRoll）</small></td><td align="center" nowrap><small><code>2026.06.25</code><br><sub>藏 2026.07.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/krauwu/DriveRoll"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://drivinggen-bench.github.io/"><b>DrivingGen</b></a><br><sub>youngzhou1999</sub></small></td><td align="left"><small>[ICLR&#x27;26] 自动驾驶生成式视频世界模型综合评测基准（DrivingGen）</small></td><td align="center" nowrap><small><code>2026.03.13</code><br><sub>藏 2026.05.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2601.01528"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/youngzhou1999/DrivingGen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://worldbench.github.io/worldlens"><b>WorldLens</b></a><br><sub>worldbench</sub></small></td><td align="left"><small>[CVPR&#x27;26 Oral] 面向真实世界驾驶世界模型的全谱系（含人类偏好）评测基准（WorldLens）</small></td><td align="center" nowrap><small><code>2026.01.18</code><br><sub>藏 2026.02.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://worldbench.github.io/assets_common/papers/worldlens.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/worldbench/WorldLens"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/hzjian123/VLArena"><b>VLArena</b></a><br><sub>hzjian123</sub></small></td><td align="left"><small>面向端到端 VLM 自动驾驶智能体的闭环评测平台（VLArena）</small></td><td align="center" nowrap><small><code>2025.03.08</code><br><sub>藏 2025.08.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/hzjian123/VLArena"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.2.3 Onsite（TOPS 挑战赛）评测工具与虚实融合基线

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/Onsite3DSG-Benchmark.github.io/"><b>Onsite3DSG-Benchmark.github.io</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[Onsite 2027] Onsite 3D 场景生成挑战赛官方排行榜与基准主页</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.11.02</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite3DSG-Benchmark.github.io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/costomPage?menuId=307"><b>Onsite_UT2SG_Testing</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[Onsite 2026] Onsite 训测一体场景生成赛道官方评测工具</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.08.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_UT2SG_Testing"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/costomPage?menuId=307"><b>Onsite_Data-driven_Baseline</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[Onsite 2026] Onsite 训测一体场景生成挑战赛官方数据驱动基线</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.07.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_Data-driven_Baseline"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/rankingList3"><b>Onsite_rule_driven_model</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[Onsite 2025] Onsite 场景智能生成赛道规则驱动示例基线模型</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2025.07.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_rule_driven_model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/rankingList3"><b>Onsite_Ego_Testing</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[Onsite 2025] Onsite 场景智能生成赛道主车评测工具</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2026.04.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_Ego_Testing"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/VP-AutoTest-BV-Controller"><b>VP-AutoTest-BV-Controller</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜[Onsite 2025] 虚实融合自动驾驶实车测试背景车二次开发控制框架</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2026.04.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/VP-AutoTest-BV-Controller"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/yangyh408/onsite-structured-test"><b>onsite-structured-test</b></a><br><sub>yangyh408</sub></small></td><td align="left"><small>Onsite 结构化测试核心工具，支持回放、片段交互与连续双向交互测试</small></td><td align="center" nowrap><small><code>2025.04.16</code><br><sub>藏 2025.08.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/yangyh408/onsite-structured-test"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m3-3"></a>

### 3.3 自动驾驶、交通交互与全景数据集及工具链

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>数据标准化与异构视角互补</b>：<code>py123d</code> 统一了多套主流 AD 数据集接口，可显著降低跨基准复现成本；<code>InterHub</code>、<code>SinD</code>、<code>DroneTrafficTools</code> 与 <code>TUMTraf</code> 提供了上帝视角/路侧无遮挡的高密度交互轨迹，与车载视角形成天然互补。</small>
> - <small><b>360° 全景与数字孪生数据崛起</b>：<code>DrivIng</code>（完整数字孪生集成）与 <code>Dur360BEV</code>/<code>Holo360D</code> 为全景 3DGS 与低成本城市建图提供了理想评测基座。</small>

#### 3.3.1 统一多模态驾驶数据集与数字孪生底座

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://kesai.eu/py123d/"><b>py123d</b></a><br><sub>kesai-labs</sub></small></td><td align="left"><small>统一多模态自动驾驶异构数据集接口与传感器数据读取的 Python 基础库（123D）</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.05.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/kesai-labs/py123d"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="http://torc-ai.github.io/TruckDrive"><b>TruckDrive</b></a><br><sub>torc-ai</sub></small></td><td align="left"><small>Torc 开源的长距离高速公路自动驾驶卡车数据集（TruckDrive）</small></td><td align="center" nowrap><small><code>2026.09.04</code><br><sub>藏 2026.07.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://torc-ai.github.io/TruckDrive/static/TruckDriveMain.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/torc-ai/TruckDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/kimhyeongbok/korean-road-infrastructure-dataset"><b>korean-road-infrastructure-dataset</b></a><br><sub>kimhyeongbok</sub></small></td><td align="left"><small>KRID：韩国全国范围大规模道路基础设施与设施识别数据集</small></td><td align="center" nowrap><small><code>2026.05.10</code><br><sub>藏 2026.12.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/kimhyeongbok/korean-road-infrastructure-dataset"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/cvims/DrivIng"><b>DrivIng</b></a><br><sub>cvims</sub></small></td><td align="left"><small>深度集成完整数字孪生模型的大规模多模态自动驾驶数据集（DrivIng）</small></td><td align="center" nowrap><small><code>2026.02.11</code><br><sub>藏 2026.01.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2601.15260"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cvims/DrivIng"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/gurkirt/road-dataset"><b>road-dataset</b></a><br><sub>gurkirt</sub></small></td><td align="left"><small>[TPAMI] ROAD 道路事件感知数据集下载与预处理套件，用于智能体-动作-位置联合理解</small></td><td align="center" nowrap><small><code>2024.09.27</code><br><sub>藏 2026.12.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2102.11585"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/gurkirt/road-dataset"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/salmank255/Road-waymo-dataset"><b>Road-waymo-dataset</b></a><br><sub>salmank255</sub></small></td><td align="left"><small>ROAD-Waymo 道路事件感知数据集（ROAD++ 挑战赛）下载与预处理工具</small></td><td align="center" nowrap><small><code>2023.09.14</code><br><sub>藏 2026.12.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/salmank255/Road-waymo-dataset"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.3.2 无人机航拍交互与路侧协同感知数据集及标注工具

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/SOTIF-AVLab/SinD"><b>SinD</b></a><br><sub>SOTIF-AVLab</sub></small></td><td align="left"><small>清华大学开源的中国信号交叉口无人机航拍异构交通交互轨迹数据集（SinD）</small></td><td align="center" nowrap><small><code>2026.08.09</code><br><sub>藏 2026.07.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.16943"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/SOTIF-AVLab/SinD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/HCIS-Lab/DroneTrafficTools"><b>DroneTrafficTools</b></a><br><sub>HCIS-Lab</sub></small></td><td align="left"><small>将无人机航拍交通数据集（如 highD/inD 等）转为标准化格式的综合工具链</small></td><td align="center" nowrap><small><code>2026.08.03</code><br><sub>藏 2026.08.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.03447"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HCIS-Lab/DroneTrafficTools"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/zxc-tju/InterHub"><b>InterHub</b></a><br><sub>zxc-tju</sub></small></td><td align="left"><small>同济大学开源的高密度驾驶交互自然轨迹数据集与交互提取工具箱（InterHub）</small></td><td align="center" nowrap><small><code>2026.06.21</code><br><sub>藏 2025.03.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://www.nature.com/articles/s41597-025-05344-7"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zxc-tju/InterHub"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://innovation-mobility.com/tumtraf-dataset"><b>tum-traffic-dataset-dev-kit</b></a><br><sub>tum-traffic-dataset</sub></small></td><td align="left"><small>TUMTraf 路侧多传感器协同感知与交通数据集官方开发套件</small></td><td align="center" nowrap><small><code>2026.04.24</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2403.01316"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/tum-traffic-dataset/tum-traffic-dataset-dev-kit"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/walzimmer/3d-bat"><b>3d-bat</b></a><br><sub>walzimmer</sub></small></td><td align="left"><small>经典开源 3D 点云与图像联合边界框标注工具（3D-BAT）</small></td><td align="center" nowrap><small><code>2024.03.07</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://ieeexplore.ieee.org/document/8814071"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/walzimmer/3d-bat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 3.3.3 360° 全景驾驶与连续轨迹重建数据集

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://jou719.github.io/Holo360D_homepage/"><b>Holo360D</b></a><br><sub>Jou719</sub></small></td><td align="left"><small>带连续轨迹的大规模真实全景 360° 3D 重建数据集（Holo360D）</small></td><td align="center" nowrap><small><code>2026.07.04</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.22482"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Jou719/Holo360D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Tom-E-Durham/Dur360BEV"><b>Dur360BEV</b></a><br><sub>Tom-E-Durham</sub></small></td><td align="left"><small>[ICRA&#x27;25] 真实世界单目 360° 全景相机自动驾驶 BEV 建图数据集与基准</small></td><td align="center" nowrap><small><code>2026.02.02</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.00675"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Tom-E-Durham/Dur360BEV"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p4"></a>

## 板块四：🌍 驾驶世界模型与神经渲染修复编辑

<small><i>自回归/可控驾驶视频世界模型、3D/4D 占据与高斯世界模型，以及打通闭环最后一公里的单步渲染修复与场景编辑</i></small>

<a id="m4-1"></a>

### 4.1 驾驶世界模型与可控视频生成

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>纯视频扩散正在向“3D 几何锚定 + 视频扩散渲染”快速收敛</b>：纯视频自回归（<code>Vista</code>/<code>Epona</code>/<code>HorizonDrive</code>/<code>OmniDreams</code>）长程易失真；而引入 3D 占据栅格、点云骨架或 4D 高斯作为中间表征（<code>UniScene</code>/<code>GenieDrive</code>/<code>WorldSplat</code>/<code>GaussianDWM</code>/<code>DiST-4D</code>/<code>Point-as-Skeleton</code>/<code>InfiniCube</code>）大幅提升了多视角几何一致性与动作可控性。</small>
> - <small><b>风险可控与极端物理一致视频生成成为高壁垒新赛道</b>：<code>Challenger</code>、<code>SafeMVDrive</code>、<code>RiskMV-DPO</code>、<code>PhyGenesis</code> 专攻危险轨迹下的防穿模与真实碰撞物理表现——与我们的 <code>VAST-Sim</code>/<code>DriveAudit</code> 结合，可构建从矢量对抗到视觉视频对抗的全链路。</small>
> - <small><b>算力与延迟仍是落地瓶颈</b>：<code>FlashDreams</code>、<code>WorldEngine</code>、<code>Cosmos-Drive-Dreams</code> 明确释放信号——谁能结合第 7.1 节的视频扩散蒸馏把多视角世界模型压到实时帧率，谁就能拿下闭环视觉 RL 的门票。</small>

#### 4.1.1 自回归与扩散驱动驾驶视频世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://linghaictl.github.io/DriveForge"><b>DriveForge</b></a><br><sub>linghaiCTL</sub></small></td><td align="left"><small>开源多相机驾驶视频合成与实时仿真基础框架（DriveForge）</small></td><td align="center" nowrap><small><code>2026.12.04</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.03708"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/linghaiCTL/DriveForge"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/sil/projects/omnidreams-blog/"><b>omni-dreams</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>NVIDIA 面向自动驾驶仿真的实时照片级视频生成世界模型（OmniDreams）</small></td><td align="center" nowrap><small><code>2026.10.02</code><br><sub>藏 2026.06.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.03159"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/omni-dreams"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/shilojeyaraj/driving-world-model"><b>driving-world-model</b></a><br><sub>shilojeyaraj</sub></small></td><td align="left"><small>从零手写 PyTorch Dreamer 风格可微驾驶世界模型与 Model-Based RL 教学实现</small></td><td align="center" nowrap><small><code>2026.09.13</code><br><sub>藏 2026.06.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/shilojeyaraj/driving-world-model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zcliangyue.github.io/HorizonDrive/"><b>HorizonDrive</b></a><br><sub>zcliangyue</sub></small></td><td align="left"><small>具备自校正机制的自回归长时程驾驶仿真世界模型（HorizonDrive）</small></td><td align="center" nowrap><small><code>2026.08.24</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.11596"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zcliangyue/HorizonDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://arlo0o.github.io/OmniNWM/"><b>OmniNWM</b></a><br><sub>Ma-Zhuang</sub></small></td><td align="left"><small>[ECCV&#x27;26] 全知导航世界模型（OmniNWM），统一驾驶视觉生成、导航与占据预测</small></td><td align="center" nowrap><small><code>2026.06.18</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.18313"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Ma-Zhuang/OmniNWM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/JiaweiXu8/EponaV2"><b>EponaV2</b></a><br><sub>JiaweiXu8</sub></small></td><td align="left"><small>具备全面未来推理能力的升级版自回归扩散驾驶世界模型（EponaV2）</small></td><td align="center" nowrap><small><code>2026.05.14</code><br><sub>藏 2026.07.02</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://github.com/JiaweiXu8/EponaV2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://kevin-thu.github.io/Epona/"><b>Epona</b></a><br><sub>Kevin-thu</sub></small></td><td align="left"><small>[ICCV&#x27;25] 清华开源的自回归扩散驾驶世界模型，实现轨迹与视频联合长时推演（Epona）</small></td><td align="center" nowrap><small><code>2025.07.22</code><br><sub>藏 2026.04.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.24113"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Kevin-thu/Epona"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://opendrivelab.com/Vista"><b>Vista</b></a><br><sub>OpenDriveLab</sub></small></td><td align="left"><small>[NeurIPS&#x27;24] 上海 AI Lab 开源的高泛化性自动驾驶视频世界模型标杆（Vista）</small></td><td align="center" nowrap><small><code>2025.07.02</code><br><sub>藏 2026.06.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2405.17398"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/OpenDriveLab/Vista"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.1.2 Agentic / 可编程与几何骨架驾驶世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://anonymous-results.github.io/videos-anonymous/index.html"><b>point-as-skeleton</b></a><br><sub>krauwu</sub></small></td><td align="left"><small>以累积点云作为几何骨架增强自回归多视角生成，实现闭环驾驶仿真（PAS）</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.07.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.06516"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/krauwu/point-as-skeleton"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://young-tianyi.github.io/driveverse/"><b>driveverse</b></a><br><sub>young-tianyi</sub></small></td><td align="left"><small>Agentic 驾驶世界模型框架，统一可控生成、闭环仿真与评测</small></td><td align="center" nowrap><small><code>2026.12.11</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.17071"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/young-tianyi/driveverse"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/niconielsen32/open-reality-view"><b>open-reality-view</b></a><br><sub>niconielsen32</sub></small></td><td align="left"><small>环视相机因果流式 3D 驾驶世界模型复现项目，支持自由虚拟视角实时渲染</small></td><td align="center" nowrap><small><code>2026.12.11</code><br><sub>藏 2026.12.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/niconielsen32/open-reality-view"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://seoul-drive-model.github.io/"><b>seoul-drive-model</b></a><br><sub>naver-ai</sub></small></td><td align="left"><small>NAVER 将真实城市街道转化为可编程驾驶世界的世界模型（Seoul Drive Model）</small></td><td align="center" nowrap><small><code>2026.12.08</code><br><sub>藏 2026.12.08</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.11222"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/naver-ai/seoul-drive-model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.1.3 多视角可控驾驶视频与跨模态传感器合成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://minseop-kwak.github.io/DriveBlox/"><b>DriveBlox</b></a><br><sub>minseop-kwak</sub></small></td><td align="left"><small>基于积木代码世界与实例级记忆的可控驾驶视频生成框架</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.12.05</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.04169"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/minseop-kwak/DriveBlox"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://shanpoyang654.github.io/InstaDrive/page.html"><b>InstaDrive</b></a><br><sub>shanpoyang654</sub></small></td><td align="left"><small>[ICCV&#x27;25] 实例感知的驾驶世界模型，提升长视频多车辆一致性与逼真度（InstaDrive）</small></td><td align="center" nowrap><small><code>2025.10.07</code><br><sub>藏 2026.04.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://www.researchgate.net/publication/394053515_InstaDrive_Instance-Aware_Driving_World_Models_for_Realistic_and_Consistent_Video_Generation"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/shanpoyang654/InstaDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gaoruiyuan.com/magicdrive-v2/"><b>MagicDrive-V2</b></a><br><sub>flymin</sub></small></td><td align="left"><small>[ICCV&#x27;25] 支持自适应控制的高分辨率长时程自动驾驶多视角视频生成</small></td><td align="center" nowrap><small><code>2025.06.26</code><br><sub>藏 2025.09.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2411.13807"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/flymin/MagicDrive-V2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gaoruiyuan.com/magicdrive/"><b>MagicDrive</b></a><br><sub>cure-lab</sub></small></td><td align="left"><small>[ICLR&#x27;24] 3D 几何精确控制的多视角自动驾驶街景生成开创性工作（MagicDrive）</small></td><td align="center" nowrap><small><code>2025.04.21</code><br><sub>藏 2025.10.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2310.02601"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cure-lab/MagicDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://drivedreamer2.github.io"><b>DriveDreamer2</b></a><br><sub>f1yfisher</sub></small></td><td align="left"><small>[AAAI&#x27;25] LLM 增强的多样化可控自动驾驶视频生成世界模型（DriveDreamer-2）</small></td><td align="center" nowrap><small><code>2025.03.26</code><br><sub>藏 2026.04.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2403.06845"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/f1yfisher/DriveDreamer2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/yichen928/X-Drive"><b>X-Drive</b></a><br><sub>yichen928</sub></small></td><td align="left"><small>[ICLR&#x27;25] 跨模态（点云+多视角图像）几何一致的多传感器驾驶数据合成（X-Drive）</small></td><td align="center" nowrap><small><code>2025.03.12</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2411.01123"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/yichen928/X-Drive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://panacea-ad.github.io/"><b>panacea</b></a><br><sub>wenyuqing</sub></small></td><td align="left"><small>[CVPR&#x27;24] 全景多视角可控自动驾驶视频生成代表工作（Panacea）</small></td><td align="center" nowrap><small><code>2024.08.15</code><br><sub>藏 2026.07.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2408.07605"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wenyuqing/panacea"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.1.4 安全关键、物理挑战与风险可控驾驶视频生成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/venshow-w/RiskMV-DPO"><b>RiskMV-DPO</b></a><br><sub>venshow-w</sub></small></td><td align="left"><small>[CVPR&#x27;26] 基于 DPO 对齐的风险可控多视角驾驶扩散视频场景生成</small></td><td align="center" nowrap><small><code>2026.06.05</code><br><sub>藏 2026.09.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/venshow-w/RiskMV-DPO"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zhoujiawei3.github.io/SafeMVDrive/"><b>SafeMVDrive</b></a><br><sub>zhoujiawei3</sub></small></td><td align="left"><small>[ICML&#x27;26] 真实域多视角安全关键对抗驾驶视频生成框架（SafeMVDrive）</small></td><td align="center" nowrap><small><code>2026.05.02</code><br><sub>藏 2025.10.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.17727"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zhoujiawei3/SafeMVDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://wm-research.github.io/PhyGenesis/"><b>PhyGenesis</b></a><br><sub>wm-research</sub></small></td><td align="left"><small>面向高难度挑战轨迹下保持物理一致性的驾驶视频世界模型（PhyGenesis）</small></td><td align="center" nowrap><small><code>2026.04.04</code><br><sub>藏 2026.04.03</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.24506"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wm-research/PhyGenesis"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://pixtella.github.io/Challenger/"><b>Challenger</b></a><br><sub>Pixtella</sub></small></td><td align="left"><small>[CoRLW&#x27;25 Oral / IASEAI&#x27;26] 低成本、物理合理的对抗性驾驶视频生成框架（Challenger）</small></td><td align="center" nowrap><small><code>2026.01.02</code><br><sub>藏 2026.04.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.15880"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Pixtella/Challenger"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.1.5 3D/4D 占据栅格与高斯驱动的驾驶世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/dtc111111/GaussianDWM"><b>GaussianDWM</b></a><br><sub>dtc111111</sub></small></td><td align="left"><small>[CVPR&#x27;26] 统一场景理解与多模态生成的 3D 高斯驾驶世界模型（GaussianDWM）</small></td><td align="center" nowrap><small><code>2026.06.13</code><br><sub>藏 2026.06.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.23180"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/dtc111111/GaussianDWM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://arlo0o.github.io/uniscene/"><b>UniScene-Unified-Occupancy-centric-Driving-Scene-Generation</b></a><br><sub>Arlo0o</sub></small></td><td align="left"><small>[CVPR&#x27;25 &amp; TPAMI&#x27;26] 以 3D 占据栅格为核心的多模态统一驾驶场景生成标杆（UniScene）</small></td><td align="center" nowrap><small><code>2026.05.24</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.05435"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Arlo0o/UniScene-Unified-Occupancy-centric-Driving-Scene-Generation"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://huster-yzy.github.io/geniedrive_project_page/"><b>GenieDrive</b></a><br><sub>Huster-YZY</sub></small></td><td align="left"><small>[CVPR&#x27;26] 4D 占据栅格引导视频生成的物理感知驾驶世界模型（GenieDrive）</small></td><td align="center" nowrap><small><code>2026.05.18</code><br><sub>藏 2026.05.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.12751"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Huster-YZY/GenieDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://x-scene.github.io/"><b>X-Scene</b></a><br><sub>yuyang-cloud</sub></small></td><td align="left"><small>[NeurIPS&#x27;25] 高保真、灵活可控的大规模自动驾驶 3D/多视角场景生成框架（X-Scene）</small></td><td align="center" nowrap><small><code>2026.05.09</code><br><sub>藏 2026.04.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.13558"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/yuyang-cloud/X-Scene"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://wm-research.github.io/worldsplat/"><b>worldsplat</b></a><br><sub>xiaomi-research</sub></small></td><td align="left"><small>[ICLR&#x27;26] 小米高斯中心前馈 4D 驾驶场景生成模型（WorldSplat）</small></td><td align="center" nowrap><small><code>2026.03.31</code><br><sub>藏 2026.04.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.23402"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xiaomi-research/worldsplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://dk-liang.github.io/UniFuture/"><b>UniFuture</b></a><br><sub>dk-liang</sub></small></td><td align="left"><small>[ICRA&#x27;26] 统一未来帧生成与 3D 场景感知的 4D 驾驶世界模型（UniFuture）</small></td><td align="center" nowrap><small><code>2026.02.26</code><br><sub>藏 2026.03.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.13587"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/dk-liang/UniFuture"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/toronto-ai/infinicube/"><b>InfiniCube</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>[ICCV&#x27;25] NVIDIA 基于世界引导视频模型的无界可控动态 3D 驾驶场景生成</small></td><td align="center" nowrap><small><code>2026.01.23</code><br><sub>藏 2026.07.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.03934"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/InfiniCube"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gaoruiyuan.com/magicdrive3d/"><b>MagicDrive3D</b></a><br><sub>flymin</sub></small></td><td align="left"><small>支持任意视角渲染的 3D 可控街景生成框架（MagicDrive3D）</small></td><td align="center" nowrap><small><code>2025.12.02</code><br><sub>藏 2026.06.25</sub></small></td><td align="center" nowrap><small>🚫 不开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2405.14475"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/flymin/MagicDrive3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://royalmelon0505.github.io/DiST-4D/"><b>dist4d</b></a><br><sub>royalmelon0505</sub></small></td><td align="left"><small>[ICCV&#x27;25] 结合度量深度的时空解耦扩散 4D 驾驶场景生成模型（DiST-4D）</small></td><td align="center" nowrap><small><code>2025.08.12</code><br><sub>藏 2026.02.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/royalmelon0505/dist4d"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://pointscoder.github.io/DreamDrive/"><b>DreamDrive</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 基于街景图像的可控生成式 4D 驾驶场景建模框架（DreamDrive）</small></td><td align="center" nowrap><small><code>2025.06.10</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/NVlabs/DreamDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.1.6 世界模型推理引擎、开源底座与规模化数据管线

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://opendrivelab.com/WorldEngine/"><b>WorldEngine</b></a><br><sub>OpenDriveLab</sub></small></td><td align="left"><small>上海 AI Lab 面向自动驾驶后训练时代的世界模型闭环仿真与数据引擎（WorldEngine）</small></td><td align="center" nowrap><small><code>2026.12.04</code><br><sub>藏 2026.04.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/OpenDriveLab/WorldEngine"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nvidia.github.io/flashdreams/"><b>flashdreams</b></a><br><sub>NVIDIA</sub></small></td><td align="left"><small>NVIDIA 高性能交互式自回归视频与世界模型推理服务加速库（FlashDreams）</small></td><td align="center" nowrap><small><code>2026.12.04</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/NVIDIA/flashdreams"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/dir/cosmos-transfer1"><b>cosmos-transfer1</b></a><br><sub>nvidia-cosmos</sub></small></td><td align="left"><small>NVIDIA 世界到世界风格/模态迁移模型，弥合仿真与真实世界的感知域差</small></td><td align="center" nowrap><small><code>2026.10.15</code><br><sub>藏 2025.12.31</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.14492"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nvidia-cosmos/cosmos-transfer1"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/toronto-ai/cosmos_drive_dreams"><b>Cosmos-Drive-Dreams</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>NVIDIA 基于 Cosmos 世界基础模型规模化合成多样驾驶训练数据管线</small></td><td align="center" nowrap><small><code>2026.03.10</code><br><sub>藏 2025.12.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/nv-tlabs/Cosmos-Drive-Dreams/blob/main/assets/_arxiv__cosmos_drive_dream_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/Cosmos-Drive-Dreams"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/SenseTime-FVG/OpenDWM"><b>OpenDWM</b></a><br><sub>SenseTime-FVG</sub></small></td><td align="left"><small>商汤开源的驾驶世界模型全流程训练、推理、评测代码库与预训练权重（OpenDWM）</small></td><td align="center" nowrap><small><code>2025.06.19</code><br><sub>藏 2026.02.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/SenseTime-FVG/OpenDWM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m4-2"></a>

### 4.2 神经渲染伪影修复、视角补全与驾驶场景编辑

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>单步扩散修复（Difix3D / Fixer）彻底激活了 3DGS 闭环仿真</b>：<code>Difix3D+</code> → <code>NVIDIA Fixer</code>、<code>ArtiFixer</code>、<code>FixAnything</code>、<code>ReconDreamer</code>/<code>ReconDreamer-RL</code>、<code>SPVC</code> 解决了 3DGS 自车偏离原轨迹后空洞/拉丝伪影这一致命短板，使 3DGS 渲染画质足以直接喂给视觉端到端规划器甚至跑闭环 RL。</small>
> - <small><b>未解决的科研 Gap（值得深挖）</b>：现有 Fixer 多侧重视觉指标（PSNR/FID），在长时程闭环 rollout 时可能出现跨帧闪烁，或用扩散先验“脑补篡改”红绿灯/远距离车辆/车道线等安全关键要素——<b>设计“感知-规划语义保真”的时序一致渲染修复器</b>，极具顶会潜力。</small>
> - <small><b>反事实视觉编辑工具箱已成型</b>：<code>DriveWeaver</code>（插车）+ <code>WeatherEdit</code>/<code>WeatherCrafter</code>（极端天气）+ <code>FrozenDrive</code>（文本增广）可与轨迹对抗生成器无缝拼接，实现“行为对抗 + 视觉域对抗”双重压力测试。</small>

#### 4.2.1 3DGS / NeRF 单步扩散伪影修复与在线增强

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/sil/projects/artifixer/"><b>ArtiFixer</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>NVIDIA 利用自回归扩散模型修复并外推扩展 3D 场景重建质量（ArtiFixer）</small></td><td align="center" nowrap><small><code>2026.12.03</code><br><sub>藏 2026.06.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://research.nvidia.com/labs/sil/projects/artifixer/assets/paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/ArtiFixer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://li00147.github.io/SPVC-Project-Page/"><b>SPVC</b></a><br><sub>Li00147</sub></small></td><td align="left"><small>结构化全景视频修复（SPVC），解决跨数据集驾驶场景渲染域差与伪影</small></td><td align="center" nowrap><small><code>2026.09.14</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.17420"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Li00147/SPVC"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://fix-anything.github.io"><b>fix-anything</b></a><br><sub>kvuong2711</sub></small></td><td align="left"><small>[ECCV&#x27;26] 利用视频生成先验实现 3D 一致的新视角渲染伪影修复</small></td><td align="center" nowrap><small><code>2026.08.25</code><br><sub>藏 2026.09.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.23549"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/kvuong2711/fix-anything"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/toronto-ai/difix3d/"><b>Fixer</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>NVIDIA 单步扩散渲染修复模型，高效去除自动驾驶/机器人 3D 重建新视角伪影</small></td><td align="center" nowrap><small><code>2026.07.30</code><br><sub>藏 2026.12.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.01774"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/Fixer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://recondreamer.github.io/"><b>ReconDreamer</b></a><br><sub>GigaAI-research</sub></small></td><td align="left"><small>[CVPR&#x27;25] 通过在线扩散修复驱动世界模型辅助大规模驾驶场景重建（ReconDreamer）</small></td><td align="center" nowrap><small><code>2026.06.11</code><br><sub>藏 2026.06.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2411.19548"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/GigaAI-research/ReconDreamer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/GigaAI-research/ReconDreamer-RL"><b>ReconDreamer-RL</b></a><br><sub>GigaAI-research</sub></small></td><td align="left"><small>借助扩散式驾驶场景重建与伪影修复显著增强自动驾驶闭环强化学习训练</small></td><td align="center" nowrap><small><code>2025.11.03</code><br><sub>藏 2026.09.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2508.08170"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/GigaAI-research/ReconDreamer-RL"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/toronto-ai/difix3d/"><b>Difix3d-3dgs-demo</b></a><br><sub>ligaoqi2</sub></small></td><td align="left"><small>基于 Difix3D+ 提升 3DGS 新视角渲染逼真度的上手实操 Demo</small></td><td align="center" nowrap><small><code>2025.07.14</code><br><sub>藏 2026.02.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/ligaoqi2/Difix3d-3dgs-demo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/toronto-ai/difix3d/"><b>Difix3D</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>[CVPR&#x27;25 Oral / Best Paper Finalist] NVIDIA 单步扩散修复 3DGS/NeRF 渲染伪影的开创性工作</small></td><td align="center" nowrap><small><code>2025.06.28</code><br><sub>藏 2026.02.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.01774"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/Difix3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.2.2 几何约束少步生成式渲染与场景视角补全

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://xujiayi777.github.io/DriveRender/"><b>DriveRender</b></a><br><sub>XUjiayi777</sub></small></td><td align="left"><small>几何约束的少步生成式渲染器，用于高质量驾驶场景视角合成与增强</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.12.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.40556"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/XUjiayi777/DriveRender"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://enderfga.cn/SolarRenderer"><b>SolarRenderer</b></a><br><sub>Enderfga</sub></small></td><td align="left"><small>基于少步生成式参考的神经场景渲染器（SolarRenderer）</small></td><td align="center" nowrap><small><code>2026.12.09</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.28630"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Enderfga/SolarRenderer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zx-yin.github.io/3dfixer/"><b>3D-Fixer</b></a><br><sub>HorizonRobotics</sub></small></td><td align="left"><small>[CVPR&#x27;26] 地平线单图 3D 场景粗到细原位补全修复模型，服务数字孪生</small></td><td align="center" nowrap><small><code>2026.11.26</code><br><sub>藏 2026.08.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.04406"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HorizonRobotics/3D-Fixer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://frame-crafter.github.io/"><b>FrameCrafter</b></a><br><sub>szqwu</sub></small></td><td align="left"><small>[ECCV&#x27;26] 将新视角合成建模为视频补全任务的生成渲染框架</small></td><td align="center" nowrap><small><code>2026.09.19</code><br><sub>藏 2026.10.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.08500"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/szqwu/FrameCrafter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 4.2.3 可控驾驶场景编辑、目标插入、Sim2Real 与天气合成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://luhanwen67.github.io/CrossTimeEdit-release/"><b>CrossTimeEdit-release</b></a><br><sub>LuHanwen67</sub></small></td><td align="left"><small>跨越十年的跨视角历史街景数据集与奖励引导街景编辑框架</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.10.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.36616"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LuHanwen67/CrossTimeEdit-release"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/stefanos50/CARLA2Real"><b>CARLA2Real</b></a><br><sub>stefanos50</sub></small></td><td align="left"><small>基于 Intel 真实感增强模型的 CARLA 仿真器实时 Sim2Real 画面逼真化工具</small></td><td align="center" nowrap><small><code>2026.11.15</code><br><sub>藏 2026.08.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://ieeexplore.ieee.org/document/11122908/"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/stefanos50/CARLA2Real"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://frozendriveeccv.github.io/"><b>FrozenDrive</b></a><br><sub>daehyunwe</sub></small></td><td align="left"><small>[ECCV&#x27;26] 基于冻结扩散模型的免训练零样本文字引导驾驶场景生成与数据增强</small></td><td align="center" nowrap><small><code>2026.10.02</code><br><sub>藏 2026.07.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.20110"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/daehyunwe/FrozenDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zju3dv.github.io/street_crafter/"><b>street_crafter</b></a><br><sub>zju3dv</sub></small></td><td align="left"><small>[CVPR&#x27;25] 浙大 3DV 基于可控视频扩散模型的高质量街景新视角合成与补全</small></td><td align="center" nowrap><small><code>2026.09.15</code><br><sub>藏 2026.01.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.13188"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zju3dv/street_crafter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://jumponthemoon.github.io/w-crafter/"><b>WeatherCrafter</b></a><br><sub>Jumponthemoon</sub></small></td><td align="left"><small>[ECCV&#x27;26] 语义感知、物理引导、几何对齐的逼真极端天气驾驶视频合成</small></td><td align="center" nowrap><small><code>2026.08.29</code><br><sub>藏 2026.07.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.29020"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Jumponthemoon/WeatherCrafter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/LogosIntelligenceLab/DriveWeaver"><b>DriveWeaver</b></a><br><sub>LogosIntelligenceLab</sub></small></td><td align="left"><small>[ECCV&#x27;26] 点条件视频修复实现自动驾驶仿真中的可控车辆插入编辑</small></td><td align="center" nowrap><small><code>2026.07.02</code><br><sub>藏 2026.07.14</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2501.13971"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LogosIntelligenceLab/DriveWeaver"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://jumponthemoon.github.io/w-edit"><b>WeatherEdit</b></a><br><sub>Jumponthemoon</sub></small></td><td align="left"><small>[AAAI&#x27;26] 在任意 3D 高斯场景中可控生成雨雪雾等逼真天气效果的编辑框架</small></td><td align="center" nowrap><small><code>2026.03.20</code><br><sub>藏 2026.01.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.20471"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Jumponthemoon/WeatherEdit"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p5"></a>

## 板块五：🧊 3D/4D 视觉几何基础模型与 3DGS 重建系统

<small><i>VGGT/3R 流式几何基础模型、前馈/动态 4D 驾驶高斯重建、大尺度城市空地/全景 3DGS 与训练加速</i></small>

<a id="m5-1"></a>

### 5.1 前馈与流式 3D/4D 视觉几何基础模型

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>前馈视觉几何（VGGT / 3R）正在吃掉传统 SfM / SLAM 管线</b>：<code>VGGT</code> 引爆了端到端几何预测浪潮，而 2026 年的核心攻坚集中在“<b>超长视频流式化与线性复杂度防漂移</b>”——代表方案涵盖分块回环（<code>VGGT-Long</code>）、在线 Token 剪枝（<code>GHOST</code>）、测试时训练 TTT（<code>ZipMap</code>/<code>Scal3R</code>）、稳定几何参考与自校正（<code>Stable3R</code>/<code>SURE-map</code>/<code>LongStream</code>/<code>Drive3R</code>/<code>LingBot-Map 2.0</code>/<code>ABot-Recon</code>）。</small>
> - <small><b>4D 动态解耦是下一步核心壁垒</b>：<code>Any4D</code>、<code>MoRe</code>、<code>Human3R</code>、<code>OpenVO</code> 正将静态几何基础模型推进到含动态车辆与行人的 4D 度量空间，为后续免位姿前馈 4DGS 提供了最强的几何初始化底座。</small>

#### 5.1.1 VGGT 谱系及其大尺度 / 全景 / 世界模型扩展

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://yijingguo-june.github.io/PanoVGGT/"><b>PanoVGGT</b></a><br><sub>YijingGuo-June</sub></small></td><td align="left"><small>[CVPR&#x27;26] 从无序等距柱状全景图像进行全局一致前馈 3D 重建的几何 Transformer</small></td><td align="center" nowrap><small><code>2026.12.05</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://doi.org/10.1177/02783649241261079"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/YijingGuo-June/PanoVGGT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://ruixu15.github.io/vggt-long-plus-plus/"><b>VGGT-Long</b></a><br><sub>DengKaiCQ</sub></small></td><td align="left"><small>通过分块、回环与对齐将 VGGT 扩展至公里级超长车载 RGB 序列重建（VGGT-Long）</small></td><td align="center" nowrap><small><code>2026.12.02</code><br><sub>藏 2026.02.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.41137"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/DengKaiCQ/VGGT-Long"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="http://vggt-omega.github.io/"><b>vggt-omega</b></a><br><sub>facebookresearch</sub></small></td><td align="left"><small>[CVPR&#x27;26 Oral] Meta VGGT 升级版前馈视觉几何基础模型（VGGT-Ω）</small></td><td align="center" nowrap><small><code>2026.09.22</code><br><sub>藏 2026.05.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.15195"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/vggt-omega"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/SimonSun0810/VGGT-World"><b>VGGT-World</b></a><br><sub>SimonSun0810</sub></small></td><td align="left"><small>将 VGGT 几何基础模型改造为自回归 3D 几何世界模型（VGGT-World）</small></td><td align="center" nowrap><small><code>2026.07.13</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.12655"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/SimonSun0810/VGGT-World"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://vgg-t.github.io/"><b>vggt</b></a><br><sub>facebookresearch</sub></small></td><td align="left"><small>[CVPR&#x27;25 Best Paper] Meta 视觉几何基础模型里程碑，单次前馈预测相机/深度/点云（VGGT）</small></td><td align="center" nowrap><small><code>2026.05.19</code><br><sub>藏 2026.02.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://jytime.github.io/data/VGGT_CVPR25.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/vggt"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://Jho-Yonsei.github.io/SwiftVGGT"><b>SwiftVGGT</b></a><br><sub>Jho-Yonsei</sub></small></td><td align="left"><small>[CVPR&#x27;26 Findings] 面向大尺度场景加速与显存优化的可扩展 VGGT（SwiftVGGT）</small></td><td align="center" nowrap><small><code>2025.11.25</code><br><sub>藏 2026.02.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2511.18290"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Jho-Yonsei/SwiftVGGT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.1.2 流式自回归 3D 几何重建与长序列防漂移

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://facebookresearch.github.io/loopmap/"><b>loopmap</b></a><br><sub>facebookresearch</sub></small></td><td align="left"><small>Meta 循环前馈 Transformer 实现端到端 SfM（Structure-from-Motion）重建</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.12.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://facebookresearch.github.io/loopmap/assets/loopmap.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/loopmap"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://wang-pengfei.github.io/WorldMirror3_page/"><b>WorldMirror-3</b></a><br><sub>Wang-pengfei</sub></small></td><td align="left"><small>WorldMirror 3 与 Delta3R 官方实现，支持无序图像与流式视频的大规模高精度 3D 重建</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.12.21</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.30758"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Wang-pengfei/WorldMirror-3"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://technology.robbyant.com/lingbot-map-v2"><b>lingbot-map-v2</b></a><br><sub>Robbyant</sub></small></td><td align="left"><small>LingBot-Map 2.0：支持全局重整（Reconsolidatable）的流式 3D 几何重建模型</small></td><td align="center" nowrap><small><code>2026.12.15</code><br><sub>藏 2026.11.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.36099"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Robbyant/lingbot-map-v2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://amap-cvlab.github.io/ABot-Recon-html/"><b>ABot-Recon</b></a><br><sub>amap-cvlab</sub></small></td><td align="left"><small>高德出品的纯视频输入长时程流式 3D 重建框架，重审局部上下文约束</small></td><td align="center" nowrap><small><code>2026.12.14</code><br><sub>藏 2026.08.31</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.27529"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/amap-cvlab/ABot-Recon"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://venite-xjc.github.io/Stable3R-page/"><b>Stable3R</b></a><br><sub>venite-xjc</sub></small></td><td align="left"><small>[NeurIPS&#x27;26] 基于稳定几何参考的流式 3D 重建框架，抑制长程几何漂移</small></td><td align="center" nowrap><small><code>2026.12.03</code><br><sub>藏 2026.12.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openreview.net/forum?id=A2C5edhRjI#discussion"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/venite-xjc/Stable3R"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://silence-ai423.github.io/Drive3R/"><b>Drive3R</b></a><br><sub>AutoLab-SAI-SJTU</sub></small></td><td align="left"><small>面向自动驾驶的分块流式几何基础模型（上海交大 AutoLab），兼顾实时性与几何精度</small></td><td align="center" nowrap><small><code>2026.10.14</code><br><sub>藏 2026.12.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.15112"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/AutoLab-SAI-SJTU/Drive3R"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/lokiniuniu/GHOST"><b>GHOST</b></a><br><sub>lokiniuniu</sub></small></td><td align="left"><small>[NeurIPS&#x27;26] 几何分层在线流式 Token 剪枝，加速长序列 3D 重建（上海交大）</small></td><td align="center" nowrap><small><code>2026.09.27</code><br><sub>藏 2026.10.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.15852"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/lokiniuniu/GHOST"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://mingkai-liu.github.io/projects/sure-map/"><b>SURE-map</b></a><br><sub>RCL-Robotics</sub></small></td><td align="left"><small>具备自校正能力的流式视觉几何基础模型，显著减轻长距离建图漂移</small></td><td align="center" nowrap><small><code>2026.09.22</code><br><sub>藏 2026.09.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.15795"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/RCL-Robotics/SURE-map"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zju3dv.github.io/scal3r"><b>Scal3R</b></a><br><sub>zju3dv</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 基于可扩展测试时训练（TTT）的大规模城市场景 3D 重建</small></td><td align="center" nowrap><small><code>2026.09.15</code><br><sub>藏 2026.04.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.08542"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zju3dv/Scal3R"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://haian-jin.github.io/ZipMap/"><b>ZipMap</b></a><br><sub>Haian-Jin</sub></small></td><td align="left"><small>[CVPR&#x27;26] 借助 Test-Time Training 实现线性时间复杂度的有状态流式 3D 重建</small></td><td align="center" nowrap><small><code>2026.06.11</code><br><sub>藏 2026.10.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.04385"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Haian-Jin/ZipMap"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://3dagentworld.github.io/longstream/"><b>LongStream</b></a><br><sub>3DAgentWorld</sub></small></td><td align="left"><small>[CVPR&#x27;26] 长序列流式自回归视觉几何模型，解决长视频 3D 重建中的漂移与显存瓶颈</small></td><td align="center" nowrap><small><code>2026.06.03</code><br><sub>藏 2026.12.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.13172"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/3DAgentWorld/LongStream"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.1.3 前馈 4D 动态几何与人体-场景联合重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://pkqbajng.github.io/ViGeo/"><b>ViGeo</b></a><br><sub>aigc3d</sub></small></td><td align="left"><small>面向时序一致视频几何估计的前馈视觉基础模型（ViGeo）</small></td><td align="center" nowrap><small><code>2026.10.15</code><br><sub>藏 2026.07.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.30060"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/aigc3d/ViGeo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://hellexf.github.io/MoRe/"><b>MoRe</b></a><br><sub>HellexF</sub></small></td><td align="left"><small>[CVPR&#x27;26] 运动感知的前馈 4D 动态几何重建 Transformer（MoRe）</small></td><td align="center" nowrap><small><code>2026.04.21</code><br><sub>藏 2026.08.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.05078"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HellexF/MoRe"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://any-4d.github.io/"><b>Any4D</b></a><br><sub>Any-4D</sub></small></td><td align="left"><small>统一的度量尺度前馈 4D 场景重建基础模型（Any4D）</small></td><td align="center" nowrap><small><code>2026.04.17</code><br><sub>藏 2026.08.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.10935"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Any-4D/Any4D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://fanegg.github.io/Human3R/"><b>Human3R</b></a><br><sub>fanegg</sub></small></td><td align="left"><small>[ICLR&#x27;26] 统一 4D 人体与场景联合重建的前馈几何模型（Human3R）</small></td><td align="center" nowrap><small><code>2025.12.30</code><br><sub>藏 2026.07.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.06219"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/fanegg/Human3R"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.1.4 单目/全景深度估计、视觉里程计与几何感知

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://buaa-colalab.github.io/geoup_page"><b>GeoUP</b></a><br><sub>buaa-colalab</sub></small></td><td align="left"><small>几何先验驱动的自动驾驶统一 3D 感知框架（北航 CoLaLab）</small></td><td align="center" nowrap><small><code>2026.09.03</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.13147"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/buaa-colalab/GeoUP"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://wzzheng.net/DVGT"><b>DVGT</b></a><br><sub>wzzheng</sub></small></td><td align="left"><small>[CVPR&#x27;26] 面向自动驾驶场景的视觉几何 Transformer（DVGT）</small></td><td align="center" nowrap><small><code>2026.06.10</code><br><sub>藏 2026.11.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.00813"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wzzheng/DVGT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/wzzheng/IVGT"><b>IVGT</b></a><br><sub>wzzheng</sub></small></td><td align="left"><small>隐式视觉几何 Transformer（IVGT），用于前馈式神经场景几何表征</small></td><td align="center" nowrap><small><code>2026.05.27</code><br><sub>藏 2026.05.16</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.16258"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wzzheng/IVGT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://openvo.github.io/"><b>OpenVO</b></a><br><sub>PhucNDA</sub></small></td><td align="left"><small>[CVPR&#x27;26] 具备时序动态感知能力的开放世界视觉里程计（Visual Odometry）</small></td><td align="center" nowrap><small><code>2026.05.23</code><br><sub>藏 2026.10.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.19035"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/PhucNDA/OpenVO"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://depth-any-in-any-dir.github.io"><b>DA-2</b></a><br><sub>EnVision-Research</sub></small></td><td align="left"><small>DA²：面向全景与任意视角方向的通用单目深度估计模型</small></td><td align="center" nowrap><small><code>2026.04.01</code><br><sub>藏 2026.11.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.26618"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/EnVision-Research/DA-2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://videodepthanything.github.io/"><b>Video-Depth-Anything</b></a><br><sub>DepthAnything</sub></small></td><td align="left"><small>[CVPR&#x27;25 Highlight] 超长视频时序一致单目深度估计标杆模型</small></td><td align="center" nowrap><small><code>2025.10.07</code><br><sub>藏 2026.02.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2501.12375"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/DepthAnything/Video-Depth-Anything"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m5-2"></a>

### 5.2 驾驶场景与通用前馈 / 流式 3DGS

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>驾驶 3DGS 正在发生“分钟级优化 → 秒级前馈”的代际跨越</b>：从 <code>DriveStudio</code>/<code>NeuRAD</code>/<code>SplatAD</code> 的精细逐场景优化，到 <code>InstantNuRec</code>/<code>DGGT</code>/<code>ReconDrive</code>/<code>FreeForward4D</code>/<code>Drive2Gauss</code>/<code>IGGLoop</code>/<code>Envision4D</code>/<code>StreetForward</code> 的免标注、无位姿前馈 4DGS，建图成本下降了两个数量级。</small>
> - <small><b>流式记忆与体素/间距归一化解决泛化瓶颈</b>：<code>ReMemSplat</code>（Token 记忆检索）、<code>VolSplat</code>（体素对齐）、<code>SplatAnything</code>（高斯间距归一化）提供了一套极佳的工程参考——面向 <code>Urban-GS</code>/<code>Fast-3DGS</code>，<b>“前馈 4DGS 秒级粗建 + 极速微调精修”</b>有望兼得速度与闭环画质。</small>

#### 5.2.1 离线多传感器（LiDAR+相机）驾驶 3DGS 重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://research.zenseact.com/publications/neurad/"><b>neurad-studio</b></a><br><sub>georghess</sub></small></td><td align="left"><small>[CVPR&#x27;24] 面向自动驾驶多传感器（相机+激光雷达）神经渲染重建标杆（NeuRAD）</small></td><td align="center" nowrap><small><code>2026.11.11</code><br><sub>藏 2026.07.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2311.15260"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/georghess/neurad-studio"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/sungyeonparkk/SIMSplat_"><b>SIMSplat_</b></a><br><sub>sungyeonparkk</sub></small></td><td align="left"><small>面向自动驾驶语言对齐 4D 高斯泼溅与预测性驾驶场景编辑（SIMSplat）</small></td><td align="center" nowrap><small><code>2025.12.03</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://github.com/sungyeonparkk/SIMSplat_"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.zenseact.com/publications/splatad/"><b>splatad</b></a><br><sub>carlinds</sub></small></td><td align="left"><small>支持自动驾驶实时 LiDAR 与环视相机联合渲染的 3DGS 引擎（SplatAD）</small></td><td align="center" nowrap><small><code>2025.10.09</code><br><sub>藏 2026.07.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2411.16816"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/carlinds/splatad"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://ziyc.github.io/omnire/"><b>drivestudio</b></a><br><sub>ziyc</sub></small></td><td align="left"><small>全景城市场景 3DGS 动态重建与自动驾驶闭环仿真开源标杆框架（DriveStudio）</small></td><td align="center" nowrap><small><code>2025.08.27</code><br><sub>藏 2026.02.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2408.16760"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ziyc/drivestudio"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.2.2 前馈与无位姿 4D 动态驾驶场景高斯重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/sil/projects/instant-nurec/"><b>instant-nurec</b></a><br><sub>NVIDIA</sub></small></td><td align="left"><small>NVIDIA 直接从真实驾驶日志前馈式快速重建 3D 高斯场景（InstantNuRec）</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.07.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.14203"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVIDIA/instant-nurec"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://crist-123.github.io/IGGLoop/"><b>IGGLoop</b></a><br><sub>Crist-123</sub></small></td><td align="left"><small>实例级高斯循环 Transformer，用于前馈式 4D 驾驶场景动态重建</small></td><td align="center" nowrap><small><code>2026.12.01</code><br><sub>藏 2026.12.10</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.41178"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Crist-123/IGGLoop"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://max-luo-song.github.io/FreeForward4D/"><b>FreeForward4D</b></a><br><sub>Max-luo-song</sub></small></td><td align="left"><small>免标注的前馈式 4D 驾驶场景动态重建方法</small></td><td align="center" nowrap><small><code>2026.11.25</code><br><sub>藏 2026.11.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.24007"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Max-luo-song/FreeForward4D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zttt04.github.io/Drive2Gauss_page/"><b>Drive2Gauss_</b></a><br><sub>zttt04</sub></small></td><td align="left"><small>单次前馈将多视角 RGB、度量深度与动态光流直接转化为动态 3D 高斯驾驶场景</small></td><td align="center" nowrap><small><code>2026.11.05</code><br><sub>藏 2026.12.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/zttt04/Drive2Gauss_"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://streetforward.github.io/"><b>streetforward</b></a><br><sub>yuzhongruicn</sub></small></td><td align="left"><small>[ECCV&#x27;26] 采用前馈因果注意力的动态街景实时感知与重建模型</small></td><td align="center" nowrap><small><code>2026.08.10</code><br><sub>藏 2026.09.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.19552"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/yuzhongruicn/streetforward"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://maggiesong7.github.io/research/Envision4D/"><b>Envision4D</b></a><br><sub>maggiesong7</sub></small></td><td align="left"><small>基于前馈 4D 高斯泼溅推演自动驾驶未来视觉演化的模型（Envision4D）</small></td><td align="center" nowrap><small><code>2026.06.12</code><br><sub>藏 2026.07.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.10656"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/maggiesong7/Envision4D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/TuojingAI/ReconDrive"><b>ReconDrive</b></a><br><sub>TuojingAI</sub></small></td><td align="left"><small>面向自动驾驶场景的快速前馈 4D 高斯泼溅动态重建框架（ReconDrive）</small></td><td align="center" nowrap><small><code>2026.03.30</code><br><sub>藏 2026.05.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.07552"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/TuojingAI/ReconDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://xiaomi-research.github.io/dggt/"><b>dggt</b></a><br><sub>xiaomi-research</sub></small></td><td align="left"><small>小米开源的无位姿图像前馈式 4D 动态驾驶场景高斯重建 Transformer（DGGT）</small></td><td align="center" nowrap><small><code>2026.01.15</code><br><sub>藏 2026.06.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.03004"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xiaomi-research/dggt"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.2.3 通用前馈与流式记忆 3DGS 重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="http://lhmd.top/volsplat/"><b>VolSplat</b></a><br><sub>ziplab</sub></small></td><td align="left"><small>[ECCV&#x27;26] 基于体素对齐预测重新思考前馈 3DGS 重建几何一致性（VolSplat）</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.07.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.19297"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ziplab/VolSplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zju3dv.github.io/SplatAnything/"><b>InfiniSplat</b></a><br><sub>zju3dv</sub></small></td><td align="left"><small>浙大 3DV 开源的 InfiniSplat 系列前馈式 3D 高斯重建框架</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.08.06</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.08264"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zju3dv/InfiniSplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://cvlab-kaist.github.io/ReMemSplat"><b>ReMemSplat</b></a><br><sub>cvlab-kaist</sub></small></td><td align="left"><small>基于 Token 记忆检索的前馈长序列流式 3DGS 重建框架，面向长时序动态场景</small></td><td align="center" nowrap><small><code>2026.12.15</code><br><sub>藏 2026.12.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.17335"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cvlab-kaist/ReMemSplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.robots.ox.ac.uk/~vgg/research/flash3d/"><b>flash3d</b></a><br><sub>eldar</sub></small></td><td align="left"><small>单张图像即可实时推理的前馈可泛化 3DGS 场景重建模型（Flash3D）</small></td><td align="center" nowrap><small><code>2026.11.25</code><br><sub>藏 2026.07.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2406.04343"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/eldar/flash3d"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/zju3dv/SplatAnything"><b>SplatAnything</b></a><br><sub>zju3dv</sub></small></td><td align="left"><small>通过高斯间距归一化实现任意场景泛化的前馈 3DGS 重建（浙大 3DV）</small></td><td align="center" nowrap><small><code>2026.11.13</code><br><sub>藏 2026.11.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/zju3dv/SplatAnything"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://kyutai.org/blog/2026-04-14-ovie"><b>ovie</b></a><br><sub>kyutai-labs</sub></small></td><td align="left"><small>单目训练即可在野外场景实现单视角新视角合成的轻量化模型（OVIE）</small></td><td align="center" nowrap><small><code>2026.09.29</code><br><sub>藏 2026.06.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.23488"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/kyutai-labs/ovie"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://genwildsplat.github.io/"><b>GenWildSplat</b></a><br><sub>Vinayak-VG</sub></small></td><td align="left"><small>[CVPR&#x27;26] 面向野外非约束稀疏视角图像的可泛化前馈 3DGS 重建</small></td><td align="center" nowrap><small><code>2026.05.03</code><br><sub>藏 2026.05.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.28193"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Vinayak-VG/GenWildSplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://chenguolin.github.io/projects/MoVieS"><b>MoVieS</b></a><br><sub>chenguolin</sub></small></td><td align="left"><small>[CVPR&#x27;26] 1 秒内完成运动感知 4D 动态新视角合成的前馈重建模型</small></td><td align="center" nowrap><small><code>2026.03.19</code><br><sub>藏 2026.09.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2507.10065"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/chenguolin/MoVieS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m5-3"></a>

### 5.3 大规模城市、空地协同与 360° 全景 3DGS

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>突破车载视角局限的两把钥匙：空地融合 + 360° 全景</b>：纯地面采集存在严重高处与遮挡盲区，<code>Urban-GS</code>、<code>Horizon-GS</code>、<code>ProDiG</code>、<code>AerialMegaDepth</code>、<code>Cross-View Splatter</code> 通过无人机/航拍先验补齐全局几何；<code>PanSplat</code>、<code>Splatter-360</code>、<code>PFGS360</code>、<code>GGPS</code> 则用单目全景极大降低采集与标定门槛。</small>
> - <small><b>物体级可分解重建（<code>DecomVoxel</code>/<code>REST3D</code>）是迈向可编辑城市数字孪生的必经之路</b>：只有把背景建筑、路面和动态物体在 3D 空间干净解耦，重建出的城市场景才能支持任意交通流注入与物理交互。</small>

#### 5.3.1 城市级大尺度与可分解 3D 场景重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://jianhengliu.github.io/Projects/SpaRV/"><b>SpaRV</b></a><br><sub>hku-mars</sub></small></td><td align="left"><small>稀疏辐射体素（Sparse Radiance Voxels），用于大规模几何一致的 LiDAR-视觉联合建图与渲染</small></td><td align="center" nowrap><small><code>2026.10.20</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.25665"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hku-mars/SpaRV"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://build-rome.github.io/"><b>BuildRome</b></a><br><sub>Applied-Intuition-Open-Source</sub></small></td><td align="left"><small>Applied Intuition 开源的单图度量级 3D 城市场景网格重建工具</small></td><td align="center" nowrap><small><code>2026.10.10</code><br><sub>藏 2026.10.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.08790"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Applied-Intuition-Open-Source/BuildRome"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://decomvoxel.github.io/DecomVoxel-Webpage/"><b>DecomVoxel</b></a><br><sub>DecomVoxel</sub></small></td><td align="left"><small>[TOG&#x27;26] 结合 3D 原生先验与原位去噪优化的可分解场景重建框架</small></td><td align="center" nowrap><small><code>2026.10.02</code><br><sub>藏 2026.10.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.01914"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/DecomVoxel/DecomVoxel"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://shirleymaxx.github.io/REST3D/"><b>REST3D</b></a><br><sub>ShirleyMaxx</sub></small></td><td align="left"><small>[SIGGRAPH Asia&#x27;26] 从单张图像重建具备物理稳定性的 3D 场景</small></td><td align="center" nowrap><small><code>2026.08.22</code><br><sub>藏 2026.07.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.30338"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ShirleyMaxx/REST3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/wangm-buaa/Urban-GS"><b>Urban-GS</b></a><br><sub>wangm-buaa</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 紧凑且高保真的空地一体化城市 3DGS 重建框架</small></td><td align="center" nowrap><small><code>2026.06.18</code><br><sub>藏 2026.10.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_Urban-GS_A_Unified_3D_Gaussian_Splatting_Framework_for_Compact_and_CVPR_2026_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wangm-buaa/Urban-GS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://m3phist0.github.io/MetroGS/"><b>MetroGS</b></a><br><sub>M3phist0</sub></small></td><td align="left"><small>[CVPR&#x27;26] 面向大规模城市场景的高效、稳定且几何精确的 3DGS 重建</small></td><td align="center" nowrap><small><code>2026.04.15</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2511.19172"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/M3phist0/MetroGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://mixgs.github.io/"><b>MixGS</b></a><br><sub>azhuantou</sub></small></td><td align="left"><small>[NeurIPS&#x27;25] 混合高斯泼溅实现大规模复杂城市场景整体重建</small></td><td align="center" nowrap><small><code>2025.10.28</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.23280"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/azhuantou/MixGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.3.2 空地跨视角协同重建与遥感语义理解

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://nianticspatial.github.io/cross-view-splatter/"><b>cross-view-splatter</b></a><br><sub>nianticspatial</sub></small></td><td align="left"><small>Niantic 基于地理配准图像的前馈跨视角 3DGS 新视角合成模型</small></td><td align="center" nowrap><small><code>2026.12.01</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.19656"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nianticspatial/cross-view-splatter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/rfaulk/DINO_Soars"><b>DINO_Soars</b></a><br><sub>rfaulk</sub></small></td><td align="left"><small>[CVPRW&#x27;26] 基于 DINOv3 的遥感影像开放词汇语义分割，赋能航拍/城市理解</small></td><td align="center" nowrap><small><code>2026.11.03</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.03175"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/rfaulk/DINO_Soars"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/sirsh07/ProDiG"><b>ProDiG</b></a><br><sub>sirsh07</sub></small></td><td align="left"><small>[CVPR&#x27;26 Findings] 渐进式扩散引导的空地协同 3DGS 场景重建</small></td><td align="center" nowrap><small><code>2026.05.29</code><br><sub>藏 2026.10.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/sirsh07/ProDiG"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/SongJiang-WHU/HiDeGS"><b>HiDeGS</b></a><br><sub>SongJiang-WHU</sub></small></td><td align="left"><small>面向无人机多视角航拍重建的高频细节增强 3DGS 方法（武大）</small></td><td align="center" nowrap><small><code>2026.05.21</code><br><sub>藏 2026.07.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/SongJiang-WHU/HiDeGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://aerial-megadepth.github.io/"><b>aerial-megadepth</b></a><br><sub>kvuong2711</sub></small></td><td align="left"><small>[CVPR&#x27;25] 面向空地跨视角几何重建与新视角合成的 AerialMegaDepth 数据与模型</small></td><td align="center" nowrap><small><code>2025.09.05</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2504.13157"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/kvuong2711/aerial-megadepth"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://city-super.github.io/horizon-gs/"><b>HorizonGS</b></a><br><sub>Sage-PhysicalAI</sub></small></td><td align="left"><small>[CVPR&#x27;25] 面向大规模空地融合城市场景的统一 3DGS 重建（Horizon-GS）</small></td><td align="center" nowrap><small><code>2025.07.05</code><br><sub>藏 2026.07.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.01745"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Sage-PhysicalAI/HorizonGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.3.3 360° 全景高斯泼溅与室外分块重建

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://insta360-research-team.github.io/GGPS-Website/"><b>GGPS</b></a><br><sub>Insta360-Research-Team</sub></small></td><td align="left"><small>影石研究院提出的基于几何与梯度分块的室外大尺度全景 3D 重建方法</small></td><td align="center" nowrap><small><code>2026.10.21</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.08769"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Insta360-Research-Team/GGPS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://chengzhag.github.io/publication/pansplat/"><b>PanSplat</b></a><br><sub>chengzhag</sub></small></td><td align="left"><small>[CVPR&#x27;25] 前馈 3DGS 实现 4K 分辨率全景场景合成（PanSplat）</small></td><td align="center" nowrap><small><code>2026.04.19</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.12096"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/chengzhag/PanSplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/zcq15/PFGS360"><b>PFGS360</b></a><br><sub>zcq15</sub></small></td><td align="left"><small>[CVPR&#x27;26] 结合一致深度先验的无位姿（Pose-Free）360° 视频全景高斯泼溅</small></td><td align="center" nowrap><small><code>2026.04.09</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.23324"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zcq15/PFGS360"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://3d-aigc.github.io/Splatter-360/"><b>splatter360</b></a><br><sub>thucz</sub></small></td><td align="left"><small>[CVPR&#x27;25] 面向宽基线全景图像的可泛化 360° 前馈高斯泼溅重建</small></td><td align="center" nowrap><small><code>2025.09.29</code><br><sub>藏 2026.09.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.06250"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/thucz/splatter360"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m5-4"></a>

### 5.4 3DGS 训练渲染加速与在线建图定位

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>系统工程优化直接决定大场景能否在实验室单卡跑通</b>：<code>FastGS</code>（100 秒训练）、<code>FasterGS</code>（负载均衡 CUDA 加速）与 <code>TideGS</code>（SSD+DRAM 分层核外训练）三者结合，使街区级超大规模 3DGS 不再被显存墙卡死。</small>
> - <small><b>生成式在线建图替代昂贵测绘</b>：<code>UniMapGen</code>（自回归拓扑一致城市级矢量地图）与 <code>Driver2Map</code> 展示了用生成模型直接构建闭环仿真所需高精路网的新路径。</small>

#### 5.4.1 3DGS 训练渲染加速、核外系统与全神经渲染

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://sponge-lab.github.io/TideGS"><b>TideGS</b></a><br><sub>sponge-lab</sub></small></td><td align="left"><small>基于 SSD 核外优化与 CPU 内存分层缓存的超大规模 3DGS 训练系统</small></td><td align="center" nowrap><small><code>2026.11.26</code><br><sub>藏 2026.11.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.20150"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/sponge-lab/TideGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/GoogolplexGoodenough/FasterGS"><b>FasterGS</b></a><br><sub>GoogolplexGoodenough</sub></small></td><td align="left"><small>负载均衡的高性能 3DGS 训练与渲染加速实现（C++/CUDA）</small></td><td align="center" nowrap><small><code>2026.09.21</code><br><sub>藏 2026.11.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/GoogolplexGoodenough/FasterGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://szymanowiczs.github.io/lagernvs"><b>lagernvs</b></a><br><sub>facebookresearch</sub></small></td><td align="left"><small>[CVPR&#x27;26] Meta 利用潜在几何表征实现全神经实时新视角合成（LagerNVS）</small></td><td align="center" nowrap><small><code>2026.06.26</code><br><sub>藏 2026.07.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.20176"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/lagernvs"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://fastgs.github.io/"><b>FastGS</b></a><br><sub>fastgs</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 100 秒内完成 3DGS 训练的高效加速方案</small></td><td align="center" nowrap><small><code>2026.03.23</code><br><sub>藏 2026.11.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2511.04283"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/fastgs/FastGS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 5.4.2 在线矢量高精建图、主动建图与视觉地理定位

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/UserBits/Driver2Map"><b>Driver2Map</b></a><br><sub>UserBits</sub></small></td><td align="left"><small>模仿人类驾驶视角的在线高精地图（HD Map）构建方法</small></td><td align="center" nowrap><small><code>2026.12.13</code><br><sub>藏 2026.08.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.01338"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/UserBits/Driver2Map"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/BIT-MSense/UniGeoRS"><b>UniGeoRS</b></a><br><sub>BIT-MSense</sub></small></td><td align="left"><small>统一三视角（卫星/航拍/地面）地理定位评测基准（UniGeoRS）</small></td><td align="center" nowrap><small><code>2026.12.04</code><br><sub>藏 2026.08.11</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Liang_UniGeoRS_A_Unified_Benchmark_for_Tri-view_Geo-Localization_CVPR_2026_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/BIT-MSense/UniGeoRS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://shiyao-li.github.io/magician/"><b>MAGICIAN</b></a><br><sub>shiyao-li</sub></small></td><td align="left"><small>[CVPR&#x27;26 Oral] 利用想象高斯（Imagined Gaussians）指导主动建图的长时程规划</small></td><td align="center" nowrap><small><code>2026.08.29</code><br><sub>藏 2026.09.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.22650"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/shiyao-li/MAGICIAN"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://amap-cvlab.github.io/UniMapGen/"><b>UniMapGen</b></a><br><sub>amap-cvlab</sub></small></td><td align="left"><small>[AAAI&#x27;26 Oral] 多模态自回归生成拓扑一致的城市级矢量化高精地图</small></td><td align="center" nowrap><small><code>2026.08.27</code><br><sub>藏 2026.10.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.22262"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/amap-cvlab/UniMapGen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://loopsplat.github.io/"><b>UniPR-3D</b></a><br><sub>dtc111111</sub></small></td><td align="left"><small>[ECCV&#x27;26] 基于 3D 视觉几何 Transformer 的通用视觉位置识别（VPR）模型</small></td><td align="center" nowrap><small><code>2026.06.20</code><br><sub>藏 2026.08.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2408.10154"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/dtc111111/UniPR-3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p6"></a>

## 板块六：🌌 通用世界模型、JEPA 与城市级 3D 生成

<small><i>潜在表征世界模型（JEPA）、物理约束与 3D 记忆视频世界模型、卫星到城市 3D 生成及可编辑代理世界</i></small>

<a id="m6-1"></a>

### 6.1 潜在世界模型与 JEPA 表征预测范式

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>“抛弃像素重建、在潜在空间推演未来”正在成为决策导向世界模型的高效新范式</b>：<code>V-JEPA 2</code>、<code>LeWorldModel</code>、<code>AdaJEPA</code>、<code>NextLat</code> 与 <code>DeltaTok</code>（一帧一 Token）证明，面向规划与控制的任务并不需要消耗 90% 算力去生成树叶纹理。</small>
> - <small><b>直接启发</b>：<code>Auto-JEPA</code>、<code>Drive-JEPA</code>、<code>Flow-JEPA</code>、<code>Enfold</code> 已把 JEPA 落地到自动驾驶和具身控制——将其用于<b>轻量化闭环策略预演或快速风险预测代理模型</b>，计算开销远低于视频世界模型。</small>

#### 6.1.1 通用视频与紧凑表征 JEPA 世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://jaydenteoh.github.io/blog/2026/nextlat"><b>NextLat</b></a><br><sub>JaydenTeoh</sub></small></td><td align="left"><small>通过下一潜变量预测（Next-Latent Prediction）学习紧凑世界模型的 Transformer</small></td><td align="center" nowrap><small><code>2026.11.21</code><br><sub>藏 2026.07.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2511.05963"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/JaydenTeoh/NextLat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/facebookresearch/vjepa2"><b>vjepa2</b></a><br><sub>facebookresearch</sub></small></td><td align="left"><small>Meta V-JEPA 2 官方代码与模型：面向视频自监督学习与物理世界理解的潜在表征模型</small></td><td align="center" nowrap><small><code>2026.10.29</code><br><sub>藏 2026.10.06</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.09985"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/vjepa2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://agenticlearning.ai/adajepa/"><b>adajepa</b></a><br><sub>agentic-learning-ai-lab</sub></small></td><td align="left"><small>支持测试时自适应（TTA）的自适应潜在世界模型与规划框架（AdaJEPA）</small></td><td align="center" nowrap><small><code>2026.09.09</code><br><sub>藏 2026.07.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.32026"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/agentic-learning-ai-lab/adajepa"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://deltatok.github.io"><b>deltatok</b></a><br><sub>amazon-far</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 一帧即一 Token：基于增量 Token（Delta Tokens）的高效生成式世界建模</small></td><td align="center" nowrap><small><code>2026.07.17</code><br><sub>藏 2026.05.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.04913"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/amazon-far/deltatok"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://le-wm.github.io/"><b>le-wm</b></a><br><sub>lucas-maes</sub></small></td><td align="left"><small>LeWorldModel：直接从像素端到端稳定训练的联合嵌入预测世界模型（JEPA）</small></td><td align="center" nowrap><small><code>2026.05.26</code><br><sub>藏 2026.03.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.19312"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/lucas-maes/le-wm"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 6.1.2 驾驶与具身控制的动作条件潜在世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/linhanwang/Drive-JEPA"><b>Drive-JEPA</b></a><br><sub>linhanwang</sub></small></td><td align="left"><small>结合 Video JEPA 与多模态轨迹蒸馏的端到端自动驾驶表征与规划框架</small></td><td align="center" nowrap><small><code>2026.11.22</code><br><sub>藏 2026.07.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2601.22032"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/linhanwang/Drive-JEPA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/HuoYanchen/Flow-JEPA"><b>Flow-JEPA</b></a><br><sub>HuoYanchen</sub></small></td><td align="left"><small>用 Flow Matching 预测未来视觉表征的动作条件潜在世界模型</small></td><td align="center" nowrap><small><code>2026.10.30</code><br><sub>藏 2026.10.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.29029"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HuoYanchen/Flow-JEPA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zwl666666.github.io/enfold/"><b>enfold</b></a><br><sub>zwl666666</sub></small></td><td align="left"><small>将世界模型想象折叠进预测表征的超高效具身控制框架（Enfold）</small></td><td align="center" nowrap><small><code>2026.08.11</code><br><sub>藏 2026.08.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.26657"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zwl666666/enfold"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NoctYang/Auto-JEPA"><b>Auto-JEPA</b></a><br><sub>NoctYang</sub></small></td><td align="left"><small>面向端到端自动驾驶的连续驾驶意图潜在世界模型（JEPA 范式）</small></td><td align="center" nowrap><small><code>2026.07.24</code><br><sub>藏 2026.08.08</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://github.com/NoctYang/Auto-JEPA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m6-2"></a>

### 6.2 通用交互式视频 / 3D 世界模型与物理一致性

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>通用世界模型的两大死穴正在被逐一攻克</b>：一是<b>物理穿模与因果失真</b>（<code>NoPeWorld</code> 不可穿透约束、<code>ProPhy</code> 物理对齐、<code>FACT</code> 失效感知因果训练）；二是<b>转头就忘的长程空间失忆</b>（<code>EvoWorld</code>/<code>WorldCrafter</code>/<code>LOCI</code>/<code>L3G-World</code>/<code>GAE</code>/<code>GeoState</code> 通过显式/隐式 3D 记忆或高斯记忆保持跨视角一致）。</small>
> - <small><b>3D 原生世界生成迅速成熟</b>：<code>GaussianGPT</code>、<code>SceneRoll</code>、<code>WorldFlow3D</code>、<code>UniForge3D</code>、<code>TRELLIS.2</code> 正在把 3D 场景从“被动重建”推向“像写文本一样自回归/流式无限生成与外推”。</small>

#### 6.2.1 物理不可穿透约束、因果对齐与动力学世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://jwang771.github.io/3dworldsimulator/"><b>3d-world-simulator</b></a><br><sub>jwang771</sub></small></td><td align="left"><small>混合粒子-体素动力学驱动的多模态 3D 物理世界仿真器</small></td><td align="center" nowrap><small><code>2026.11.25</code><br><sub>藏 2026.11.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.04492"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jwang771/3d-world-simulator"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nopeworld.github.io"><b>NoPeWorld</b></a><br><sub>yuhangdai427</sub></small></td><td align="left"><small>教视频世界模型遵守不可穿透物理约束（Non-Penetrating）及配套 NoPeBench 基准</small></td><td align="center" nowrap><small><code>2026.11.23</code><br><sub>藏 2026.11.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.27963"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/yuhangdai427/NoPeWorld"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://fact-wam.github.io/"><b>FACT</b></a><br><sub>Bariona</sub></small></td><td align="left"><small>[CoRL&#x27;26] 面向世界-动作模型（WAM）的失效感知因果训练框架（FACT）</small></td><td align="center" nowrap><small><code>2026.09.15</code><br><sub>藏 2026.08.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.10232"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Bariona/FACT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zijunwa.github.io/prophy/"><b>ProPhy</b></a><br><sub>zijunwa</sub></small></td><td align="left"><small>面向动态世界仿真的渐进式物理规律对齐框架（ProPhy）</small></td><td align="center" nowrap><small><code>2026.04.15</code><br><sub>藏 2026.04.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.05564"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zijunwa/ProPhy"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 6.2.2 3D 空间记忆与精确相机控制视频世界模型

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://jiah-cloud.github.io/GAE.github.io/"><b>GAE-GeometricAutoEncoder</b></a><br><sub>TencentARC</sub></small></td><td align="left"><small>[ICLR&#x27;27] 腾讯 ARC 几何原生潜在空间自编码器，支撑 3D 一致世界生成</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.09.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.24981"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/TencentARC/GAE-GeometricAutoEncoder"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://drexubery.github.io/WorldCrafter/"><b>WorldCrafter</b></a><br><sub>TencentARC</sub></small></td><td align="left"><small>腾讯 ARC 结合隐式 3D 感知记忆的一致性视频世界模型</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.09.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.24984"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/TencentARC/WorldCrafter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://hongchang-liu.github.io/GeoState-project-page/"><b>GeoState</b></a><br><sub>Hongchang-Liu</sub></small></td><td align="left"><small>面向 3D 世界建模的视角解耦几何状态表征学习</small></td><td align="center" nowrap><small><code>2026.10.16</code><br><sub>藏 2026.10.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.22343"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Hongchang-Liu/GeoState"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://xiaji2021.github.io/LOCI/"><b>LOCI</b></a><br><sub>xiaji2021</sub></small></td><td align="left"><small>为流式世界模型引入空间线性记忆（Spatial Linear Memory）的高效长程建模</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2026.10.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.40222"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xiaji2021/LOCI"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/sil/projects/lyra2/"><b>lyra</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>NVIDIA Project Lyra：融合扩散、视频与 3DGS 的开源生成式 3D 世界模型</small></td><td align="center" nowrap><small><code>2026.07.20</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.19296"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/lyra"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/toronto-ai/GEN3C/"><b>GEN3C</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>[CVPR&#x27;25 Highlight] NVIDIA 3D 先验引导、支持精确相机控制的世界一致视频生成</small></td><td align="center" nowrap><small><code>2026.06.15</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.03751"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/GEN3C"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://neoverse-4d.github.io"><b>NeoVerse</b></a><br><sub>IamCreateAI</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 利用野外单目视频增强 4D 世界模型重建与生成能力</small></td><td align="center" nowrap><small><code>2026.05.12</code><br><sub>藏 2026.07.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2601.00393"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/IamCreateAI/NeoVerse"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/JiahaoPlus/EvoWorld"><b>EvoWorld</b></a><br><sub>JiahaoPlus</sub></small></td><td align="left"><small>结合显式 3D 记忆的演化式全景世界生成模型</small></td><td align="center" nowrap><small><code>2026.01.13</code><br><sub>藏 2026.10.30</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.01183"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/JiahaoPlus/EvoWorld"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 6.2.3 通用交互式视频世界模型底座与解耦控制

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://abot-world.amap.com"><b>ABot-World</b></a><br><sub>amap-cvlab</sub></small></td><td align="left"><small>高德 ABot-World 0.5：通过规模化扩展构建可靠物理智能的世界模型</small></td><td align="center" nowrap><small><code>2026.12.14</code><br><sub>藏 2026.08.01</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.05986"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/amap-cvlab/ABot-World"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Astronex-Robotics/Astronex-World"><b>Astronex-World</b></a><br><sub>Astronex-Robotics</sub></small></td><td align="left"><small>基于 Wan2.2-5B 构建的 5B 参数可控机器人/具身视频世界模型基础底座</small></td><td align="center" nowrap><small><code>2026.09.17</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://world.astronex.com.cn/assets/paper/astronex-world-technical-report.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Astronex-Robotics/Astronex-World"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://simchowitzlabpublic.github.io/nano-world-model/"><b>nano-world-model</b></a><br><sub>simchowitzlabpublic</sub></small></td><td align="left"><small>极简开箱即用的 Diffusion Forcing 视频世界模型科研脚手架（Nano World Model）</small></td><td align="center" nowrap><small><code>2026.09.14</code><br><sub>藏 2026.06.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.23993"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/simchowitzlabpublic/nano-world-model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://flexam-project.github.io/"><b>FlexAM</b></a><br><sub>IGL-HKUST</sub></small></td><td align="left"><small>外观与运动灵活解耦的可控视频生成框架（HKUST）</small></td><td align="center" nowrap><small><code>2026.08.17</code><br><sub>藏 2026.09.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.13185"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/IGL-HKUST/FlexAM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://eternalevan.github.io/Astra-project/"><b>Astra</b></a><br><sub>EternalEvan</sub></small></td><td align="left"><small>[ICLR&#x27;26] 基于自回归去噪的通用交互式视频世界模型（Astra）</small></td><td align="center" nowrap><small><code>2026.06.09</code><br><sub>藏 2026.03.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.08931"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/EternalEvan/Astra"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 6.2.4 自回归 / 流式无界 3D 高斯与结构化 3D 场景生成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://cvlab-kaist.github.io/L3G-World/"><b>L3G-World</b></a><br><sub>cvlab-kaist</sub></small></td><td align="left"><small>[ICLR&#x27;27] 基于潜在 3D 高斯记忆的实时无限世界生成模型</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.11.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.40614"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cvlab-kaist/L3G-World"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://leokeber.github.io/projects/SceneRoll/"><b>SceneRoll</b></a><br><sub>LeoKeber</sub></small></td><td align="left"><small>基于 Diffusion Forcing 的稳定无界 3D 高斯场景生成框架（TUM）</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.12.21</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.29054"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LeoKeber/SceneRoll"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://xishuxishu.github.io/uniforge3d-project/"><b>UniForge3D</b></a><br><sub>xibushu</sub></small></td><td align="left"><small>[ICLR&#x27;27] 在共享锚点引导空间中统一 3D 重建与 3D 生成的框架</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.10.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.15357"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/xibushu/UniForge3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nicolasvonluetzow.github.io/GaussianGPT/"><b>GaussianGPT</b></a><br><sub>nicolasvonluetzow</sub></small></td><td align="left"><small>[ECCV&#x27;26 Oral] 完全自回归式的 3D 高斯场景生成、补全与外推统一模型</small></td><td align="center" nowrap><small><code>2026.11.27</code><br><sub>藏 2026.07.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.26661"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nicolasvonluetzow/GaussianGPT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://worldflow3d.com"><b>WorldFlow3D</b></a><br><sub>princeton-computational-imaging</sub></small></td><td align="left"><small>[ECCV&#x27;26] 通过 3D 分布流匹配实现无界 3D 世界生成的框架（Princeton）</small></td><td align="center" nowrap><small><code>2026.10.09</code><br><sub>藏 2026.07.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.29089"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/princeton-computational-imaging/WorldFlow3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://microsoft.github.io/TRELLIS.2"><b>TRELLIS.2</b></a><br><sub>microsoft</sub></small></td><td align="left"><small>微软原生紧凑结构化潜变量（Structured Latents）高质量 3D 资产生成模型</small></td><td align="center" nowrap><small><code>2026.07.10</code><br><sub>藏 2026.08.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.14692"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/microsoft/TRELLIS.2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://mvp-ai-lab.github.io/FreeScale"><b>FreeScale</b></a><br><sub>mvp-ai-lab</sub></small></td><td align="left"><small>[CVPR&#x27;26] 基于确定性感知自由视角生成的 3D 场景尺度扩展方法</small></td><td align="center" nowrap><small><code>2026.05.17</code><br><sub>藏 2026.10.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.10512"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/mvp-ai-lab/FreeScale"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://mengmouxu.github.io/SceneGen"><b>SceneGen</b></a><br><sub>Mengmouxu</sub></small></td><td align="left"><small>[3DV&#x27;26] 单次前馈实现单图 3D 场景级生成的快速框架（SceneGen）</small></td><td align="center" nowrap><small><code>2026.01.12</code><br><sub>藏 2026.06.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2508.15769"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Mengmouxu/SceneGen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m6-3"></a>

### 6.3 城市/地球级 3D 生成与可编辑 3D 代理世界

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>“卫星图 → 街道级 3D 仿真城市”正在打破真实采集数据地理局限</b>：<code>Skyfall-GS</code>、<code>Sat3DGen</code>、<code>Orbit2Ground</code>、<code>Planopolis</code>、<code>EarthCrafter</code>、<code>ABot-Earth-0.5</code>、<code>Seoul World Model</code> 让“在全球任意路口零成本生成 3D 仿真场景”成为可能。</small>
> - <small><b><code>Mundo</code> / <code>ProxyVerse-15K</code> / <code>SpatialCrafter</code> 揭示了下一代仿真最性感的架构——Editable 3D Proxy</b>：先将视频编译为轻量化、可编程编辑的 3D 代理世界执行任意物理/交通交互，再通过条件视频渲染回逼真像素，兼具<b>强物理可控性</b>与<b>逼真视觉泛化</b>。</small>

#### 6.3.1 卫星 / 布局图到城市与地球级 3D 世界生成

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://cvlab-kaist.github.io/Planopolis/"><b>Planopolis</b></a><br><sub>cvlab-kaist</sub></small></td><td align="left"><small>从单张城市布局图生成高逼真 3D 城市场景的生成框架（KAIST）</small></td><td align="center" nowrap><small><code>2026.12.15</code><br><sub>藏 2026.12.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.16851"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cvlab-kaist/Planopolis"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://seoul-world-model.github.io/"><b>seoul-world-model</b></a><br><sub>naver-ai</sub></small></td><td align="left"><small>NAVER 扎根真实大都市街景的可交互城市场景世界模型（Seoul World Model）</small></td><td align="center" nowrap><small><code>2026.11.27</code><br><sub>藏 2026.08.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.15583"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/naver-ai/seoul-world-model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://urbanground.github.io/"><b>UrbanGround</b></a><br><sub>UrbanGround</sub></small></td><td align="left"><small>面向真实尺度城市的局部感知到空间智能体行动（Spatial Agency）研究平台</small></td><td align="center" nowrap><small><code>2026.11.22</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://huggingface.co/papers/2608.27456"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/UrbanGround/UrbanGround"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.wangfaye.cn/paper/urbex"><b>Urbex</b></a><br><sub>AMAP-ML</sub></small></td><td align="left"><small>[NeurIPS&#x27;26] 高德出品的面向城市级 3D 场景的 Agentic 空间定位与理解框架</small></td><td align="center" nowrap><small><code>2026.10.14</code><br><sub>藏 2026.10.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.18356"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/AMAP-ML/Urbex"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://skyfall-gs.jayinnn.dev"><b>Skyfall-GS</b></a><br><sub>jayin92</sub></small></td><td align="left"><small>[ECCV&#x27;26] 从卫星影像合成可自由漫游的沉浸式 3D 城市高斯场景（Skyfall-GS）</small></td><td align="center" nowrap><small><code>2026.09.26</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.15869"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jayin92/Skyfall-GS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://abot-earth.amap.com/"><b>ABot-Earth-0.5</b></a><br><sub>amap-cvlab</sub></small></td><td align="left"><small>高德开源的生成式 3D 地球级地理空间基础模型（ABot-Earth-0.5）</small></td><td align="center" nowrap><small><code>2026.09.14</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://huggingface.co/papers/2606.09967"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/amap-cvlab/ABot-Earth-0.5"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://qianmingduowan.github.io/Sat3DGen_project_page/"><b>Sat3DGen</b></a><br><sub>qianmingduowan</sub></small></td><td align="left"><small>[ICLR&#x27;26] 从单张卫星遥感图像直接生成街道级 3D 城市场景（Sat3DGen）</small></td><td align="center" nowrap><small><code>2026.08.25</code><br><sub>藏 2026.06.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.14984"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/qianmingduowan/Sat3DGen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://pku-vcl-geometry.github.io/Orbit2Ground/"><b>Orbit2Ground</b></a><br><sub>PKU-VCL-Geometry</sub></small></td><td align="left"><small>[CVPR&#x27;26 Findings] 从大倾角卫星遥感影像到地面视角的生成式城市摄影测量重建</small></td><td align="center" nowrap><small><code>2026.06.14</code><br><sub>藏 2026.11.17</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.07527"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/PKU-VCL-Geometry/Orbit2Ground"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://whiteinblue.github.io/earthcrafter/"><b>earthcrafter</b></a><br><sub>alibaba-damo-academy</sub></small></td><td align="left"><small>[AAAI Oral] 阿里达摩院基于双稀疏潜在扩散的可扩展 3D 地球级地理场景生成</small></td><td align="center" nowrap><small><code>2026.03.25</code><br><sub>藏 2026.08.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2507.16535"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/alibaba-damo-academy/earthcrafter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 6.3.2 可编辑 3D 代理世界（Video ↔ Editable 3D Proxy）

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://garfield-kh.github.io/ProxyVerse-15K/"><b>ProxyVerse-15K</b></a><br><sub>Garfield-kh</sub></small></td><td align="left"><small>15K 真实视频配对帧对齐可编辑 3D 代理（Video-to-Proxy / Proxy-to-Video）数据集与基线</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.11.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.36315"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Garfield-kh/ProxyVerse-15K"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://mundo-world-model.github.io/"><b>Mundo</b></a><br><sub>Luo-Yihang</sub></small></td><td align="left"><small>将上下文视图转化为可编辑、可执行 3D 代理世界并渲染视频的可定制世界模型</small></td><td align="center" nowrap><small><code>2026.12.06</code><br><sub>藏 2026.12.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.37932"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Luo-Yihang/Mundo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://fangchuan.github.io/SpatialCrafter"><b>SpatialCrafter</b></a><br><sub>manycore-research</sub></small></td><td align="left"><small>基于生成式 3D 代理的单图世界建模官方实现与数据引擎</small></td><td align="center" nowrap><small><code>2026.11.01</code><br><sub>藏 2026.11.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.27073"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/manycore-research/SpatialCrafter"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p7"></a>

## 板块七：⚡ 底层方法论弹药库（生成加速、蒸馏、时空图、具身与大模型前沿）

<small><i>流匹配/视频扩散蒸馏、数据集蒸馏、时空交通与图基础模型、具身控制、LLM 前沿与领域 Awesome 文献库</i></small>

<a id="m7-1"></a>

### 7.1 流匹配、单步生成与扩散/视频加速蒸馏

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>“预训练生成先验 → 因果蒸馏提速 → 在线 RL 奖励对齐”已成通用三段式配方</b>：<code>FastGen</code>、<code>rCM</code>、<code>TurboDiffusion</code>（100–200× 加速）、<code>CMD</code>（保持教师因果性）、<code>Reward-Forcing</code> 解决了自回归视频生成的速度瓶颈；<code>Flow-GRPO</code>、<code>Shortcut Models</code>、<code>Drifting</code> 则把单步生成与偏好/安全奖励对齐直接引入流匹配。</small>
> - <small><b>高度通用弹药库</b>：这套加速与对齐工具可直接复用到我们的流匹配轨迹生成（<code>VAST-Sim</code>/<code>TrajBridge</code>）、单步规划器与实时驾驶世界模型中。</small>

#### 7.1.1 视频扩散蒸馏与自回归因果加速

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://developer.nvidia.com/blog/accelerating-diffusion-models-with-an-open-plug-and-play-offering/"><b>FastGen</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 统一一致性模型、DMD、流图与流匹配蒸馏的快速扩散生成框架（FastGen）</small></td><td align="center" nowrap><small><code>2026.12.10</code><br><sub>藏 2026.01.28</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/NVlabs/FastGen"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/thu-ml/TurboDiffusion"><b>TurboDiffusion</b></a><br><sub>thu-ml</sub></small></td><td align="left"><small>清华朱军组开源的视频扩散模型 100–200× 推理加速框架（结合 rCM/稀疏注意力）</small></td><td align="center" nowrap><small><code>2026.11.04</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.16093"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/thu-ml/TurboDiffusion"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://hmrishavbandy.github.io/cmd-site/"><b>cmd</b></a><br><sub>nv-tlabs</sub></small></td><td align="left"><small>NVIDIA 上下文匹配蒸馏（CMD）：保持教师因果性的自回归视频扩散蒸馏</small></td><td align="center" nowrap><small><code>2026.09.17</code><br><sub>藏 2026.08.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.13391"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/nv-tlabs/cmd"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/dir/rcm"><b>rcm</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA rCM / Causal-rCM：大规模双向与自回归视频扩散蒸馏统一算法与基础设施</small></td><td align="center" nowrap><small><code>2026.06.25</code><br><sub>藏 2026.09.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2510.08431"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/rcm"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://reward-forcing.github.io/"><b>Reward-Forcing</b></a><br><sub>JaydenLyh</sub></small></td><td align="left"><small>[CVPR&#x27;26 Highlight] 结合奖励分布匹配蒸馏的高效流式视频生成加速方法</small></td><td align="center" nowrap><small><code>2025.12.15</code><br><sub>藏 2026.09.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.04678"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/JaydenLyh/Reward-Forcing"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.1.2 单步生成范式、流匹配 RL 对齐与高效生成底座

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://nvlabs.github.io/Sana/docs/"><b>Sana</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 高效生成式模型与全栈训练/推理引擎，覆盖图像、视频、世界模型与机器人</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.05.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.37711"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/Sana"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/lambertae/drifting"><b>drifting</b></a><br><sub>lambertae</sub></small></td><td align="left"><small>通过 Drifting 机制实现高质量单步生成建模的官方 JAX 代码库</small></td><td align="center" nowrap><small><code>2026.11.22</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.04770"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/lambertae/drifting"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://linlu-qiu.github.io/assets/html/elf_pd.html"><b>ELF</b></a><br><sub>lillian039</sub></small></td><td align="left"><small>嵌入式语言流（Embedded Language Flows）官方 JAX/PyTorch 实现，探索连续流建模语言</small></td><td align="center" nowrap><small><code>2026.11.05</code><br><sub>藏 2026.05.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.10938"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/lillian039/ELF"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://prajwalgatti.github.io/gen2balance"><b>Gen2Balance</b></a><br><sub>prajwalgatti</sub></small></td><td align="left"><small>[ECCV&#x27;26] 利用视频生成式数据均衡缓解长尾动作识别类别不平衡</small></td><td align="center" nowrap><small><code>2026.06.23</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.22416"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/prajwalgatti/Gen2Balance"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gongyeliu.github.io/Flow-GRPO/"><b>flow_grpo</b></a><br><sub>yifan123</sub></small></td><td align="left"><small>[NeurIPS&#x27;25] Flow-GRPO：通过在线强化学习（GRPO）对齐与微调流匹配生成模型</small></td><td align="center" nowrap><small><code>2026.05.07</code><br><sub>藏 2026.10.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.05470"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/yifan123/flow_grpo"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/AlanBaade/LatentForcing"><b>LatentForcing</b></a><br><sub>AlanBaade</sub></small></td><td align="left"><small>重排扩散去噪轨迹以提升像素空间图像生成效率与质量（Latent Forcing）</small></td><td align="center" nowrap><small><code>2026.03.24</code><br><sub>藏 2026.03.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2602.11401"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/AlanBaade/LatentForcing"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/MCG-NJU/PixNerd"><b>PixNerd</b></a><br><sub>MCG-NJU</sub></small></td><td align="left"><small>[ICLR&#x27;26] 像素神经场扩散模型（Pixel Neural Field Diffusion），摆脱 VAE 依赖的像素级生成</small></td><td align="center" nowrap><small><code>2025.12.10</code><br><sub>藏 2026.06.15</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2507.23268"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/MCG-NJU/PixNerd"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://kvfrans.com/shortcut-models/"><b>shortcut-models</b></a><br><sub>kvfrans</sub></small></td><td align="left"><small>伯克利提出的 Shortcut Models：无需复杂蒸馏即可一步/少步生成的扩散新范式</small></td><td align="center" nowrap><small><code>2024.12.05</code><br><sub>藏 2025.09.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2410.12557"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/kvfrans/shortcut-models"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://horseee.github.io/Diffusion_DeepCache/"><b>DeepCache</b></a><br><sub>horseee</sub></small></td><td align="left"><small>[CVPR&#x27;24] 利用去噪步间特征缓存实现免训练扩散模型推理加速（DeepCache）</small></td><td align="center" nowrap><small><code>2024.06.27</code><br><sub>藏 2025.08.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2406.06911"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/horseee/DeepCache"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m7-2"></a>

### 7.2 数据集蒸馏与在线自蒸馏

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>数据集蒸馏正跨界进入视频、生成场与终身测试时适应（CTTA）</b>：从 <code>NCFM</code>（CVPR&#x27;25 满分）、<code>WMDD</code>（Wasserstein 最优传输）到 <code>Latent Video Dataset Distillation</code>、<code>DOALL</code>（一次蒸馏终身适应）、<code>DanceOPD</code>（在线策略生成场蒸馏），信息浓缩的载体已不再局限于静态分类图片。</small>
> - <small><b>蓝海交叉点（呼应 <code>Planner-DD</code> 探索）</b>：自动驾驶日志里 99% 是平庸直行数据，将数据集蒸馏迁移到<b>驾驶轨迹/闭环测试场景浓缩</b>——用极少高信息密度合成场景达到全量训练或评测效果，辨识度极高。</small>

#### 7.2.1 图像与视频数据集蒸馏及终身适应

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/blue-531/DOALL"><b>DOALL</b></a><br><sub>blue-531</sub></small></td><td align="left"><small>[ECCV&#x27;26] 一次蒸馏、终身适应：探索数据集蒸馏赋能持续测试时自适应（CTTA）</small></td><td align="center" nowrap><small><code>2026.06.24</code><br><sub>藏 2026.07.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.20196"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/blue-531/DOALL"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gszfwsb.github.io/NCFM/"><b>NCFM</b></a><br><sub>gszfwsb</sub></small></td><td align="left"><small>[CVPR&#x27;25 Highlight 满分] 基于神经特征函数极小极大视角的数据集蒸馏新标杆（NCFM）</small></td><td align="center" nowrap><small><code>2026.06.03</code><br><sub>藏 2025.04.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2502.20653"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/gszfwsb/NCFM"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Zhang-Jing-Xuan/DD-NU"><b>DD-NU</b></a><br><sub>Zhang-Jing-Xuan</sub></small></td><td align="left"><small>基于无噪声约束生成模型的新型数据集蒸馏方法（2026）</small></td><td align="center" nowrap><small><code>2026.05.17</code><br><sub>藏 2026.10.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Zhang-Jing-Xuan/DD-NU"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://liu-hy.github.io/WMDD/"><b>WMDD</b></a><br><sub>Liu-Hy</sub></small></td><td align="left"><small>[ICCV&#x27;25] 基于 Wasserstein 距离最优传输理论的高效数据集蒸馏方法（WMDD）</small></td><td align="center" nowrap><small><code>2026.03.08</code><br><sub>藏 2025.12.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2311.18531"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Liu-Hy/WMDD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/liningresearch/Latent_Video_Dataset_Distillation"><b>Latent_Video_Dataset_Distillation</b></a><br><sub>liningresearch</sub></small></td><td align="left"><small>在潜在空间实现高效视频数据集蒸馏的官方实现</small></td><td align="center" nowrap><small><code>2025.07.31</code><br><sub>藏 2026.03.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/liningresearch/Latent_Video_Dataset_Distillation"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/vimar-gu/MinimaxDiffusion"><b>MinimaxDiffusion</b></a><br><sub>vimar-gu</sub></small></td><td align="left"><small>[CVPR&#x27;24] 通过极小极大扩散优化提升代表性与多样性的高效数据集蒸馏</small></td><td align="center" nowrap><small><code>2024.03.22</code><br><sub>藏 2025.08.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2311.15529"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/vimar-gu/MinimaxDiffusion"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.2.2 在线策略生成场与交互反馈自蒸馏

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/ZJU-REAL/ComputerSD"><b>ComputerSD</b></a><br><sub>ZJU-REAL</sub></small></td><td align="left"><small>面向 Computer-Use Agent 的实时反馈在线自蒸馏框架</small></td><td align="center" nowrap><small><code>2026.11.22</code><br><sub>藏 2026.10.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.40253"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ZJU-REAL/ComputerSD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://danceopd.github.io"><b>DanceOPD</b></a><br><sub>worldbench</sub></small></td><td align="left"><small>[ICLR&#x27;27] 在线策略生成场蒸馏（On-Policy Generative Field Distillation）</small></td><td align="center" nowrap><small><code>2026.10.04</code><br><sub>藏 2026.07.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.27377"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/worldbench/DanceOPD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m7-3"></a>

### 7.3 时空交通预测、图基础模型与决策优化

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>时空预测与图学习正全面迈向“跨图通用预训练（GFM）+ 长程结构感知”</b>：<code>FlexST</code>、<code>STUNet</code>（路网拓扑统一 Token）、<code>EvoST</code>（传感器图在线演化）与 <code>Wander-GFM</code>（随机游走跨图预训练）、<code>City-Networks</code>（路网长程交互量化）、<code>IM-MPNN</code> 与你的 <code>AGFM</code>/<code>GASGFM</code> 高度同频，核心都是破解图结构的跨场景泛化与长程感受野衰减。</small>
> - <small><b>决策导向学习（Predict-then-Optimize）启发</b>：<code>PyEPO</code> 提醒我们，当预测模块服务于下游规划或交通控制时，直接以<b>下游决策遗憾（Regret）</b>端到端回传梯度，往往比单纯优化预测 MSE 带来更本质的增益。</small>

#### 7.3.1 时空交通预测与动态演化传感器图

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/lixus7/EvoST"><b>EvoST</b></a><br><sub>lixus7</sub></small></td><td align="left"><small>面向动态演化传感器网络的时空交通预测持续适应方法</small></td><td align="center" nowrap><small><code>2026.10.26</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/lixus7/EvoST/blob/HEAD/paper/EvoST_extended.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/lixus7/EvoST"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/jiawenchen10/STHMoE"><b>STHMoE</b></a><br><sub>jiawenchen10</sub></small></td><td align="left"><small>结合超图增强 MoE 与大语言模型的城市时空数据预测框架</small></td><td align="center" nowrap><small><code>2026.09.15</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.15172"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jiawenchen10/STHMoE"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/liuzhouyang/FlexST"><b>FlexST</b></a><br><sub>liuzhouyang</sub></small></td><td align="left"><small>多分辨率多域预训练的通用交通时空预测框架（FlexST）</small></td><td align="center" nowrap><small><code>2026.05.27</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/liuzhouyang/FlexST"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/JimmyChen6/STUNet"><b>STUNet</b></a><br><sub>JimmyChen6</sub></small></td><td align="left"><small>[SIGKDD&#x27;26] 基于路网拓扑统一时空 Token 基底的可泛化交通预测模型</small></td><td align="center" nowrap><small><code>2026.05.19</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/JimmyChen6/STUNet"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.3.2 通用深度时间序列预测基准与新架构

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/XDjiang25/AdaMamba"><b>AdaMamba</b></a><br><sub>XDjiang25</sub></small></td><td align="left"><small>自适应频域门控 Mamba 架构，用于长序列时间序列预测</small></td><td align="center" nowrap><small><code>2026.11.14</code><br><sub>藏 2026.08.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/XDjiang25/AdaMamba"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://decisionintelligence.github.io/OpenTS/leaderboards/#multivariate_forecasting"><b>DUET</b></a><br><sub>decisionintelligence</sub></small></td><td align="left"><small>[KDD&#x27;25 Most Influential Paper] 双重聚类增强的多变量时间序列预测模型（DUET）</small></td><td align="center" nowrap><small><code>2026.05.12</code><br><sub>藏 2025.09.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2412.10859"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/decisionintelligence/DUET"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/thuml/Time-Series-Library"><b>Time-Series-Library</b></a><br><sub>thuml</sub></small></td><td align="left"><small>清华开源的最全深度时间序列预测/分类/异常检测基准模型库（TSLib）</small></td><td align="center" nowrap><small><code>2026.04.18</code><br><sub>藏 2025.09.29</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/thuml/Time-Series-Library"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/syrGitHub/HCAN"><b>HCAN</b></a><br><sub>syrGitHub</sub></small></td><td align="left"><small>引入分层分类辅助任务提升不确定性感知的时间序列预测网络（HCAN）</small></td><td align="center" nowrap><small><code>2024.12.25</code><br><sub>藏 2025.10.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2405.18975"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/syrGitHub/HCAN"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.3.3 图基础模型（GFM）与长程图消息传递

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/louistichelman/wander-gfm"><b>wander-gfm</b></a><br><sub>louistichelman</sub></small></td><td align="left"><small>基于随机游走跨图跨任务泛化的单一预训练图基础模型（Wander GFM）</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.06694"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/louistichelman/wander-gfm"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/LeonResearch/City-Networks"><b>City-Networks</b></a><br><sub>LeonResearch</sub></small></td><td align="left"><small>[ICLR&#x27;26] 量化图机器学习长程交互效应的大规模城市路网图数据集与评测工具</small></td><td align="center" nowrap><small><code>2026.05.05</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2503.09008"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LeonResearch/City-Networks"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/BGU-CS-VIL/IM-MPNN"><b>IM-MPNN</b></a><br><sub>BGU-CS-VIL</sub></small></td><td align="left"><small>[ICML&#x27;25] 提升消息传递图神经网络（MPNN）有效感受野的架构改进</small></td><td align="center" nowrap><small><code>2025.06.11</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2505.23185"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/BGU-CS-VIL/IM-MPNN"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.3.4 端到端预测-优化联合训练、数据估值与生成流搜索

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://khalil-research.github.io/PyEPO"><b>PyEPO</b></a><br><sub>khalil-research</sub></small></td><td align="left"><small>基于 PyTorch 的端到端预测-优化联合训练（Predict-then-Optimize）核心工具库</small></td><td align="center" nowrap><small><code>2026.12.16</code><br><sub>藏 2025.11.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://link.springer.com/article/10.1007/s12532-024-00255-x"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/khalil-research/PyEPO"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/GreatDrake/gfn-pathfinding"><b>gfn-pathfinding</b></a><br><sub>GreatDrake</sub></small></td><td align="left"><small>用生成流网络（GFlowNet）学习多样化最短路径规划的 JAX 实现</small></td><td align="center" nowrap><small><code>2026.05.15</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.01786"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/GreatDrake/gfn-pathfinding"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/mieth-robert/msdro_opf_public"><b>msdro_opf_public</b></a><br><sub>mieth-robert</sub></small></td><td align="left"><small>面向分布鲁棒优化（DRO）与最优潮流的数据估值方法代码实现</small></td><td align="center" nowrap><small><code>2023.05.11</code><br><sub>藏 2025.11.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2305.01775"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/mieth-robert/msdro_opf_public"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m7-4"></a>

### 7.4 具身智能、大模型前沿与 Awesome 文献索引

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>跨领域思想迁移最容易产出高原创度 Idea</b>：<code>ASPIRE</code>（用 Agentic Skill 迭代精炼替代梯度微调做持续学习）、<code>ASCENT</code>（微调期一阶最优安全校准防止安全退化）、<code>In-Place-TTT</code>（长上下文原地测试时训练）、<code>ShinkaEvolve</code>/<code>AutoTTS</code>（开放式算法自主演化）——把其中任意一个机制精准迁移到自动驾驶 VLA 安全微调或闭环测试，都可能成为眼前一亮的新工作。</small>
> - <small><b>精选 Awesome 文献索引 + 科研方法论</b>：覆盖 AD / VLA / 世界模型 / 交通仿真 / 流匹配 / 数据蒸馏的完整文献雷达，适合定期扫描查漏补缺。</small>

#### 7.4.1 具身控制、人形全身追踪与机器人技能发现

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/Motphys/Uni-SuperMimic"><b>Uni-SuperMimic</b></a><br><sub>Motphys</sub></small></td><td align="left"><small>在 UniLab / MuJoCo 生态上独立复现 SuperMimic 的人形全身运动追踪项目</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.11.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.28480"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Motphys/Uni-SuperMimic"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://supermimic.github.io"><b>supermimic</b></a><br><sub>HybridRobotics</sub></small></td><td align="left"><small>基于单一可微世界模型的人形机器人全身运动追踪控制框架</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.11.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.28480"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/HybridRobotics/supermimic"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://jianghanxiao.github.io/pixel-code-policy/"><b>PixelCodePolicy</b></a><br><sub>Jianghanxiao</sub></small></td><td align="left"><small>从演示视频中自动发现简洁可执行视觉运动程序的策略学习框架</small></td><td align="center" nowrap><small><code>2026.12.16</code><br><sub>藏 2026.12.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.40331"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Jianghanxiao/PixelCodePolicy"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/gear/aspire/"><b>ASPIRE</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 机器人持续学习新范式：用 Agentic Skill 迭代精炼替代梯度微调</small></td><td align="center" nowrap><small><code>2026.10.16</code><br><sub>藏 2026.10.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2607.00272"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/ASPIRE"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://research.nvidia.com/labs/dir/cosmos-policy/"><b>cosmos-policy</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>NVIDIA 微调 Cosmos 视频世界基础模型用于视觉运动控制与规划（Cosmos Policy）</small></td><td align="center" nowrap><small><code>2026.01.23</code><br><sub>藏 2026.01.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2601.16163"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/cosmos-policy"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.4.2 大模型前沿：TTT、安全校准、压缩与自主演化

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://sakanaai.github.io/ShinkaEvolve/"><b>ShinkaEvolve</b></a><br><sub>SakanaAI</sub></small></td><td align="left"><small>Sakana AI 开源的样本高效、开放式代码与算法自主演化引擎</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.06.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2509.19349"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/SakanaAI/ShinkaEvolve"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://aka.ms/GeneralAI"><b>unilm</b></a><br><sub>microsoft</sub></small></td><td align="left"><small>微软大规模跨任务跨模态自监督预训练基础模型库（UniLM / LayoutLM 等）</small></td><td align="center" nowrap><small><code>2026.12.16</code><br><sub>藏 2026.07.09</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/microsoft/unilm"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ZJU-LLM-Safety/ASCENT"><b>ASCENT</b></a><br><sub>ZJU-LLM-Safety</sub></small></td><td align="left"><small>微调期间保持安全分量并抑制安全退化更新的一阶最优安全校准方法</small></td><td align="center" nowrap><small><code>2026.10.04</code><br><sub>藏 2026.10.12</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/ZJU-LLM-Safety/ASCENT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://zhengkid.github.io/AutoTTS-web/"><b>AutoTTS</b></a><br><sub>zhengkid</sub></small></td><td align="left"><small>“LLM 改进 LLM”：面向测试时扩展（Test-Time Scaling）的 Agentic 算法自动发现</small></td><td align="center" nowrap><small><code>2026.05.15</code><br><sub>藏 2026.05.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.08083"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/zhengkid/AutoTTS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://seed.bytedance.com/"><b>In-Place-TTT</b></a><br><sub>ByteDance-Seed</sub></small></td><td align="left"><small>字节 Seed 提出的原地测试时训练（In-Place TTT），无缝赋予大模型长上下文在线适应能力</small></td><td align="center" nowrap><small><code>2026.04.21</code><br><sub>藏 2026.09.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://openreview.net/forum?id=dTWfCLSoyl"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/ByteDance-Seed/In-Place-TTT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NVlabs/EoRA"><b>EoRA</b></a><br><sub>NVlabs</sub></small></td><td align="left"><small>[ICLRW&#x27;26] NVIDIA 免微调特征空间低秩近似补偿，修复量化/剪枝大模型精度</small></td><td align="center" nowrap><small><code>2026.04.21</code><br><sub>藏 2026.05.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2410.21271"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/NVlabs/EoRA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.4.3 流式视频多模态交互与视觉推理

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://mcg-nju.github.io/OneStreamer/"><b>OneStreamer</b></a><br><sub>MCG-NJU</sub></small></td><td align="left"><small>[ICLR&#x27;27] 统一流式视频交互中感知、记忆与主动响应的多模态模型</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.10.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.01762"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/MCG-NJU/OneStreamer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://andrewjohngilbert.github.io/RedundEgoExo/"><b>AdaMVS</b></a><br><sub>dx199771</sub></small></td><td align="left"><small>[ECCV&#x27;26] 冗余感知的第一/第三视角融合用于技能熟练度评估</small></td><td align="center" nowrap><small><code>2026.11.26</code><br><sub>藏 2026.10.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2608.25736"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/dx199771/AdaMVS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://vista-research.github.io/"><b>VISTA</b></a><br><sub>joshhhhhan</sub></small></td><td align="left"><small>面向交互式世界多模态视觉推理的评测与执行框架（Visual Harness）</small></td><td align="center" nowrap><small><code>2026.11.05</code><br><sub>藏 2026.10.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.02200"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/joshhhhhan/VISTA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ZYueliang/CMPT-Net"><b>CMPT-Net</b></a><br><sub>ZYueliang</sub></small></td><td align="left"><small>注：原作者当前暂时下架整理代码中（待重新开源后补充定位）</small></td><td align="center" nowrap><small><code>2025.04.12</code><br><sub>藏 2026.05.17</sub></small></td><td align="center" nowrap><small>⏳ 暂下架</small></td><td align="center" nowrap><a href="https://github.com/ZYueliang/CMPT-Net"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 7.4.4 领域 Awesome 综述索引与科研方法论

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/iszhanjiawei/flow_matching_arxiv_daily"><b>flow_matching_arxiv_daily</b></a><br><sub>iszhanjiawei</sub></small></td><td align="left"><small>每日自动追踪更新的 Flow Matching 前沿 arXiv 论文追踪库</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2025.08.25</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/iszhanjiawei/flow_matching_arxiv_daily"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://guang000.github.io/Awesome-Dataset-Distillation/"><b>Awesome-Dataset-Distillation</b></a><br><sub>Guang000</sub></small></td><td align="left"><small>数据集蒸馏领域持续维护的最全论文与开源代码索引库</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2025.06.05</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/Guang000/Awesome-Dataset-Distillation"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://code-as-policies.github.io"><b>awesome-rua-vla-wam</b></a><br><sub>DravenALG</sub></small></td><td align="left"><small>Robot-Use Agents（RUA）、VLA 与世界动作模型（WAM）前沿论文精选索引</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.04.20</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/DravenALG/awesome-rua-vla-wam"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Thinklab-SJTU/Awesome-LLM4AD"><b>Awesome-LLM4AD</b></a><br><sub>Thinklab-SJTU</sub></small></td><td align="left"><small>上海交大持续维护的 LLM/VLM/VLA/世界模型赋能自动驾驶最全综述索引</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2025.08.28</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/Thinklab-SJTU/Awesome-LLM4AD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://worldmodels.github.io/"><b>Awesome-World-Models</b></a><br><sub>knightnemo</sub></small></td><td align="left"><small>世界模型领域一站式文献、代码与综述导航库（Awesome-World-Models）</small></td><td align="center" nowrap><small><code>2026.12.11</code><br><sub>藏 2025.11.04</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/knightnemo/Awesome-World-Models"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://pengsida.notion.site/research-project-b43507ef26d044bd888ac29f4736e116"><b>learning_research</b></a><br><sub>pengsida</sub></small></td><td align="left"><small>浙大彭思达教授开源的研究生科研方法论、选题、实验与论文写作经典指南</small></td><td align="center" nowrap><small><code>2026.10.14</code><br><sub>藏 2025.09.14</sub></small></td><td align="center" nowrap><small>📚 文档</small></td><td align="center" nowrap><a href="https://github.com/pengsida/learning_research"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://safeav.github.io/"><b>Awesome-Traffic-Simulation</b></a><br><sub>zachytong</sub></small></td><td align="left"><small>自动驾驶交通智能体仿真与场景生成领域论文全索引（Awesome-Traffic-Simulation）</small></td><td align="center" nowrap><small><code>2026.06.04</code><br><sub>藏 2026.04.15</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/zachytong/Awesome-Traffic-Simulation"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Jiaaqiliu/Awesome-Training-Ecosystem-for-E2E-AD"><b>Awesome-Training-Ecosystem-for-E2E-AD</b></a><br><sub>Jiaaqiliu</sub></small></td><td align="left"><small>聚焦端到端自动驾驶训练方法与仿真数据生态的系统论文索引</small></td><td align="center" nowrap><small><code>2026.06.03</code><br><sub>藏 2025.12.16</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://github.com/Jiaaqiliu/Awesome-Training-Ecosystem-for-E2E-AD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/JohnsonJiang1996/Awesome-VLA4AD"><b>Awesome-VLA4AD</b></a><br><sub>JohnsonJiang1996</sub></small></td><td align="left"><small>自动驾驶视觉-语言-动作模型（VLA4AD）综述配套持续更新文献库</small></td><td align="center" nowrap><small><code>2025.11.20</code><br><sub>藏 2025.09.15</sub></small></td><td align="center" nowrap><small>📚 综述</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2506.24044"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/JohnsonJiang1996/Awesome-VLA4AD"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

<a id="p8"></a>

## 板块八：🛠️ AI 科研生产力、Agent Skills 与工程效率工具

<small><i>自主科研（AutoResearch）、Coding/设计 Agent Skills、学术写作绘图 PPT 视频化与科研日常效率栈</i></small>

<a id="m8-1"></a>

### 8.1 自主科研与 Coding / 设计 Agent Skills

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>从“手动写代码跑消融”升级为“Agent 自主演化实验闭环”</b>：<code>autoresearch</code> 和 <code>CORAL</code> 验证了 AI 自主改代码、跑单卡实验、打分沉淀知识的可行性，搭配 <code>superpowers</code>/<code>ponytail</code>/<code>TokenEconomizer</code> 可显著压低长程研发的幻觉与 Token 消耗。</small>
> - <small><b>用设计 Skill 根治项目主页的“AI 模板味”</b>：<code>hallmark</code>、<code>impeccable</code>、<code>taste-skill</code>、<code>emilkowalski/skills</code> 通过显式设计准则和浏览器视觉核验，让论文项目主页（Project Page）直接达到顶会最佳展示水准。</small>

#### 8.1.1 自主科研（AutoResearch）与多 Agent 实验演化

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://coral.compounding-intelligence.ai"><b>CORAL</b></a><br><sub>Human-Agent-Society</sub></small></td><td align="left"><small>[COLM&#x27;26] 结合多 Agent 演化、自动评分与共享知识库的开源自主科研平台</small></td><td align="center" nowrap><small><code>2026.10.19</code><br><sub>藏 2026.05.10</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2604.01658"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Human-Agent-Society/CORAL"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/karpathy/autoresearch"><b>autoresearch</b></a><br><sub>karpathy</sub></small></td><td align="left"><small>Karpathy 开源的单卡自主 AI 科研 Agent 范式：自动改代码、跑实验、迭代验证</small></td><td align="center" nowrap><small><code>2026.03.26</code><br><sub>藏 2026.05.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/karpathy/autoresearch"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.1.2 Coding Agent 工程方法论与 Token 成本控制

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://tokeneconomizer.github.io"><b>TokenEconomizer</b></a><br><sub>microsoft</sub></small></td><td align="left"><small>微软出品的基于经验驱动的 Coding Agent 黑盒 Token 成本控制框架</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.11.02</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.22732"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/microsoft/TokenEconomizer"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/obra/superpowers"><b>superpowers</b></a><br><sub>obra</sub></small></td><td align="left"><small>高口碑 Agentic Skills 开发工作流与软件工程方法论框架（Superpowers）</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.05.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/obra/superpowers"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://ponytail.dev"><b>ponytail</b></a><br><sub>DietrichGebert</sub></small></td><td align="left"><small>让 Coding Agent 保持极简架构克制、避免过度工程的 Agent Skill</small></td><td align="center" nowrap><small><code>2026.12.14</code><br><sub>藏 2026.07.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/DietrichGebert/ponytail"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.1.3 反 AI 廉价味前端与交互审美 Skills

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://tasteskill.dev"><b>taste-skill</b></a><br><sub>Leonxlnx</sub></small></td><td align="left"><small>通过艺术指导、参考图与浏览器核验全面提升前端生成品味的 Agent Skill</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Leonxlnx/taste-skill"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://impeccable.style"><b>impeccable</b></a><br><sub>pbakaus</sub></small></td><td align="left"><small>给 Coding Agent 注入专业设计词汇表与审查流程的反 AI 审美疲劳 Skill</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/pbakaus/impeccable"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://aiforui.dev/skills"><b>skills</b></a><br><sub>emilkowalski</sub></small></td><td align="left"><small>面向前端设计师与工程师的动效与交互细节打磨 Agent Skills</small></td><td align="center" nowrap><small><code>2026.12.17</code><br><sub>藏 2026.07.18</sub></small></td><td align="center" nowrap><small>🧩 Skill</small></td><td align="center" nowrap><a href="https://github.com/emilkowalski/skills"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://threeui.com"><b>threeui</b></a><br><sub>MengTo</sub></small></td><td align="left"><small>开源 Three.js / WebGL 交互式 3D UI 组件社区库与完整源码</small></td><td align="center" nowrap><small><code>2026.11.17</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/MengTo/threeui"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.usehallmark.com/"><b>hallmark</b></a><br><sub>Nutlope</sub></small></td><td align="left"><small>反 AI 廉价味（Anti-AI-slop）前端与视觉设计 Agent Skill（适配 Claude Code/Cursor/Codex）</small></td><td align="center" nowrap><small><code>2026.11.11</code><br><sub>藏 2026.11.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nutlope/hallmark"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m8-2"></a>

### 8.2 学术写作、科研绘图、PPT 与 LaTeX 工具

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>把高水平学术表达沉淀为可复用的 Skill 资产</b>：<code>Research-Paper-Writing-Skills</code>、<code>nature-skills</code>、<code>anti-defensive-writing-Skill</code>、<code>Mobility-Manuscripts</code>、<code>ad-safety-research-skills</code> 直接把顶会审稿视角、反防御性写作原则和智能交通术语规范变成自动化审校流水线。</small>
> - <small><b>论文传播力的全栈放大器</b>：从 <code>figures4papers</code> + <code>next-ai-draw-io</code>（主图与架构图），到 <code>ppt-master</code>/<code>PPT-Visual-Replica</code>/<code>cvpr-2026-poster-skill</code>（答辩与海报），再到自研 <code>PaperASTRA</code> + <code>OpenMontage</code>（论文证据溯源与视频化展示），全链路大幅降低高质量科研呈现的时间成本。</small>

#### 8.2.1 学术论文写作、去防御性表达与领域术语 Skills

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://yuan1z0825.github.io/nature-skills/"><b>nature-skills</b></a><br><sub>Yuan1z0825</sub></small></td><td align="left"><small>面向 Nature 级顶刊学术表达润色与科研绘图的 Agent Skill 套装</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.05.13</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Yuan1z0825/nature-skills"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/alnyuan2512137-afk/Mobility-Manuscripts"><b>Mobility-Manuscripts</b></a><br><sub>alnyuan2512137-afk</sub></small></td><td align="left"><small>面向智能交通、车辆工程领域的科研写作与术语一致性修订 Agent Skill</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.12.16</sub></small></td><td align="center" nowrap><small>🧩 Skill</small></td><td align="center" nowrap><a href="https://github.com/alnyuan2512137-afk/Mobility-Manuscripts"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill"><b>anti-defensive-writing-Skill</b></a><br><sub>Adkid-Zephyr</sub></small></td><td align="left"><small>轻量级学术论文写作 Skill，专门诊断并消除论文中的防御性啰嗦表达</small></td><td align="center" nowrap><small><code>2026.11.15</code><br><sub>藏 2026.11.07</sub></small></td><td align="center" nowrap><small>🧩 Skill</small></td><td align="center" nowrap><a href="https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Master-cai/Research-Paper-Writing-Skills"><b>Research-Paper-Writing-Skills</b></a><br><sub>Master-cai</sub></small></td><td align="left"><small>改编自彭思达教授科研写作笔记的 ML/CV/NLP 论文写作 Agent Skill 套件</small></td><td align="center" nowrap><small><code>2026.06.23</code><br><sub>藏 2026.06.07</sub></small></td><td align="center" nowrap><small>🧩 Skill</small></td><td align="center" nowrap><a href="https://github.com/Master-cai/Research-Paper-Writing-Skills"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/RoboSafe-Lab/ad-safety-research-skills"><b>ad-safety-research-skills</b></a><br><sub>RoboSafe-Lab</sub></small></td><td align="left"><small>专为自动驾驶安全研究定制的 Claude Code Agent Skills 合集</small></td><td align="center" nowrap><small><code>2026.03.27</code><br><sub>藏 2026.05.29</sub></small></td><td align="center" nowrap><small>🧩 Skill</small></td><td align="center" nowrap><a href="https://github.com/RoboSafe-Lab/ad-safety-research-skills"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.2.2 顶刊科研绘图、AI 架构图与学术海报

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://next-ai-drawio.jiang.jp/"><b>next-ai-draw-io</b></a><br><sub>DayuanJiang</sub></small></td><td align="left"><small>通过自然语言对话与 MCP 直接生成和编辑 draw.io 学术架构图的效率神器</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.08.07</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/DayuanJiang/next-ai-draw-io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://chenliu-1996.github.io/"><b>figures4papers</b></a><br><sub>ChenLiu-1996</sub></small></td><td align="left"><small>面向 NeurIPS/ICML/Nature 等顶会顶刊的高颜值科研图表 Python 绘图脚本库</small></td><td align="center" nowrap><small><code>2026.11.22</code><br><sub>藏 2026.08.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/ChenLiu-1996/figures4papers"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/yunyiliu/cvpr-2026-poster-skill"><b>cvpr-2026-poster-skill</b></a><br><sub>yunyiliu</sub></small></td><td align="left"><small>面向顶会展示的可复用 CVPR 学术海报自动排版规划 Agent Skill</small></td><td align="center" nowrap><small><code>2026.05.16</code><br><sub>藏 2026.05.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/yunyiliu/cvpr-2026-poster-skill"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.2.3 AI 演示文稿（PPT）与科研视频化引擎

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://hugohe3.github.io/ppt-master-examples/"><b>ppt-master</b></a><br><sub>hugohe3</sub></small></td><td align="left"><small>将文档/主题自动转化为含原生形状、图表、动画与配音的高质量 PowerPoint 工具</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.10.04</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/hugohe3/ppt-master"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://openmontage.video/"><b>OpenMontage</b></a><br><sub>OpenMontageInc</sub></small></td><td align="left"><small>开源 AI Agent 视频制作系统，从脚本、动画到配音剪辑全流程自动化生成演示视频</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.08.05</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/OpenMontageInc/OpenMontage"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Pikapika260214/rw-consulting-ppt"><b>rw-consulting-ppt</b></a><br><sub>Pikapika260214</sub></small></td><td align="left"><small>面向 Codex 的咨询级可编辑 PPT 自动生成 Agent Skill</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.10.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Pikapika260214/rw-consulting-ppt"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://ppt-skill.ningzimu.vip"><b>codex-ppt-skill</b></a><br><sub>ningzimu</sub></small></td><td align="left"><small>基于 GPT-Image-2 的图像化高颜值 PPT 生成 Agent Skill</small></td><td align="center" nowrap><small><code>2026.11.16</code><br><sub>藏 2026.07.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/ningzimu/codex-ppt-skill"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ZhiweiWei-NAMI/PPT-Visual-Replica"><b>PPT-Visual-Replica</b></a><br><sub>ZhiweiWei-NAMI</sub></small></td><td align="left"><small>图像优先工作流：将参考信息图或优秀演示页高精度复刻为可编辑 PPTX</small></td><td align="center" nowrap><small><code>2026.09.16</code><br><sub>藏 2026.05.22</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/ZhiweiWei-NAMI/PPT-Visual-Replica"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/PaperASTRA"><b>PaperASTRA</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜开源科研论文“证据到影像”引擎：投喂论文即可追溯核心论断并生成可视化呈现</small></td><td align="center" nowrap><small><code>2026.08.23</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/PaperASTRA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/GordenSun/GordenSuperPPTSkills"><b>GordenSuperPPTSkills</b></a><br><sub>GordenSun</sub></small></td><td align="left"><small>先生成高质感视觉页面再转为可编辑 PPTX 的 AI 演示文稿 Skill</small></td><td align="center" nowrap><small><code>2026.06.07</code><br><sub>藏 2026.07.25</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/GordenSun/GordenSuperPPTSkills"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.2.4 LaTeX 学位论文、学术报告与投稿模板

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/Tongji-report-latex"><b>Tongji-report-latex</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜同济大学学术报告专用 LaTeX 模板</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.10.07</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Tongji-report-latex"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/Tongji-cover_letter-latex"><b>Tongji-cover_letter-latex</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small>⭐自研｜同济大学学术投稿 Cover Letter 专用 LaTeX 模板</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.09.05</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Tongji-cover_letter-latex"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/CunchuanHuang/Academic-LaTeX"><b>Academic-LaTeX</b></a><br><sub>CunchuanHuang</sub></small></td><td align="left"><small>开源学术 LaTeX 模板合集，覆盖学术简历（CV）、论文与海报</small></td><td align="center" nowrap><small><code>2026.11.10</code><br><sub>藏 2026.12.19</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/CunchuanHuang/Academic-LaTeX"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://trybibby.com/latex-templates"><b>Bibby-AI-Latex-Templates-</b></a><br><sub>BibbyAI</sub></small></td><td align="left"><small>面向 AI 辅助论文写作编辑器的学术 LaTeX 模板合集</small></td><td align="center" nowrap><small><code>2026.01.30</code><br><sub>藏 2026.06.23</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/BibbyAI/Bibby-AI-Latex-Templates-"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/marquistj13/TongjiThesis"><b>TongjiThesis</b></a><br><sub>marquistj13</sub></small></td><td align="left"><small>同济大学硕博士学位论文官方级开源 LaTeX 排版模板</small></td><td align="center" nowrap><small><code>2020.11.02</code><br><sub>藏 2026.06.16</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/marquistj13/TongjiThesis"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

<a id="m8-3"></a>

### 8.3 文献追踪翻译、学术主页与通用开发效率

> <small><b>💡 领域启示（Takeaways）</b></small>
> - <small><b>打造低摩擦的日常科研输入输出底座</b>：<code>zotero-arxiv-daily</code> / <code>Paper-Recommender</code> 解决“每天看什么”，<code>PDFMathTranslate</code> 解决“快速无痛啃英文长文”，<code>HuggingFace-Download-Accelerator</code> + <code>clashctl</code> 解决国内算力机拉权重和配环境的日常卡点。</small>

#### 8.3.1 每日 arXiv 论文追踪与保留排版双语翻译

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://pdf2zh.com"><b>PDFMathTranslate</b></a><br><sub>PDFMathTranslate</sub></small></td><td align="left"><small>[EMNLP&#x27;25 Demo] 完整保留公式与排版的科研 PDF 双语 AI 翻译神器（支持 Zotero/MCP）</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.08.11</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://aclanthology.org/2025.emnlp-demos.71/"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/PDFMathTranslate/PDFMathTranslate"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/TideDra/zotero-arxiv-daily"><b>zotero-arxiv-daily</b></a><br><sub>TideDra</sub></small></td><td align="left"><small>结合个人 Zotero 文献库每日自动精准推荐最新 arXiv 论文的自动化工具</small></td><td align="center" nowrap><small><code>2026.12.01</code><br><sub>藏 2025.07.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/TideDra/zotero-arxiv-daily"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/SimonSun0810/Paper-Recommender"><b>Paper-Recommender</b></a><br><sub>SimonSun0810</sub></small></td><td align="left"><small>GitHub Actions 驱动的 arXiv 每日论文抓取、全文精读总结并自动同步 Notion 工具</small></td><td align="center" nowrap><small><code>2026.08.06</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/SimonSun0810/Paper-Recommender"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.3.2 现代化个人学术主页模板与范例

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://w-r-s.github.io/"><b>w-r-s.github.io</b></a><br><sub>w-r-s</sub></small></td><td align="left"><small>结合 Claude Code 等 AI 工具构建的现代化个人学术主页参考范例</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.12.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/w-r-s/w-r-s.github.io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Anleeno/anleeno-academic"><b>anleeno-academic</b></a><br><sub>Anleeno</sub></small></td><td align="left"><small>基于 React + Vite 的学术主页模板，内置交互式论文预览与 PDF 批注阅读器</small></td><td align="center" nowrap><small><code>2026.12.06</code><br><sub>藏 2026.12.19</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Anleeno/anleeno-academic"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://rayeren.github.io/acad-homepage.github.io/"><b>acad-homepage.github.io</b></a><br><sub>RayeRen</sub></small></td><td align="left"><small>广泛使用的现代化响应式 Jekyll 学术个人主页模板（AcadHomepage）</small></td><td align="center" nowrap><small><code>2026.09.05</code><br><sub>藏 2026.07.16</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/RayeRen/acad-homepage.github.io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

#### 8.3.3 国内算力机下载加速、代理、3D 地图与系统工具

<table width="100%">
<thead>
<tr>
<th align="left" width="20%" nowrap><small>项目</small></th>
<th align="left" width="51%"><small>核心亮点</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="8%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr>
</thead>
<tbody>
<tr><td align="left"><small><a href="https://github.com/microsoft/PowerToys"><b>PowerToys</b></a><br><sub>microsoft</sub></small></td><td align="left"><small>微软官方 Windows 效率增强工具箱（分屏 FancyZones、快捷搜索等）</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.06.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/microsoft/PowerToys"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://arnismc.com"><b>arnis</b></a><br><sub>louis-e</sub></small></td><td align="left"><small>根据 OpenStreetMap 真实地理数据高精细生成任意城市 Minecraft 3D 世界的 Rust 工具</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.07.18</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/louis-e/arnis"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://osirisai.live"><b>osiris</b></a><br><sub>simplifaisoul</sub></small></td><td align="left"><small>开源实时全球开源情报（OSINT）可视化仪表盘平台（类 Palantir 架构参考）</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.10.08</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/simplifaisoul/osiris"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://map.fleet.im"><b>map3d</b></a><br><sub>cartesiancs</sub></small></td><td align="left"><small>基于 React Three Fiber 的城市建筑与道路 3D 交互地图生成工具</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/cartesiancs/map3d"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/nelvko/clashctl"><b>clashctl</b></a><br><sub>nelvko</sub></small></td><td align="left"><small>Linux 服务器端优雅安装与管理 Clash / Mihomo 代理环境的命令行工具</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.04.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/nelvko/clashctl"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/hwanz/SSR-V2ray-Trojan"><b>SSR-V2ray-Trojan</b></a><br><sub>hwanz</sub></small></td><td align="left"><small>持续维护的网络代理线路评测与科学上网工具记录</small></td><td align="center" nowrap><small><code>2026.12.14</code><br><sub>藏 2026.11.08</sub></small></td><td align="center" nowrap><small>📚 文档</small></td><td align="center" nowrap><a href="https://github.com/hwanz/SSR-V2ray-Trojan"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/LetheSec/HuggingFace-Download-Accelerator"><b>HuggingFace-Download-Accelerator</b></a><br><sub>LetheSec</sub></small></td><td align="left"><small>国内科研服务器基于镜像与 hf_transfer 的 HuggingFace 模型/数据高速下载工具</small></td><td align="center" nowrap><small><code>2024.10.12</code><br><sub>藏 2025.06.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/LetheSec/HuggingFace-Download-Accelerator"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody>
</table>

---

## 📎 附录：待开源追踪清单与自研项目速查

### 1. ⏳ 仅 README / 待开源 / 仅主页仓库追踪清单

<small>以下仓库当前尚未释放算法源码（或仅含主页/暂撤），按最后更新时间倒序排列；一旦作者释出代码，定时任务将自动翻转为 <code>✅ 开源</code> 并从此表移出：</small>

<table width="100%">
<thead><tr>
<th align="left" width="22%" nowrap><small>项目</small></th>
<th align="left" width="46%"><small>所属专题</small></th>
<th align="center" width="13%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="10%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr></thead><tbody>
<tr><td align="left"><small><a href="https://montrealrobotics.ca/gigapixel"><b>gigapixel</b></a><br><sub>montrealrobotics</sub></small></td><td align="left"><small><code>1.3.2</code> 大规模自博弈（Self-Play）驾驶策略</small></td><td align="center" nowrap><small><code>2026.12.22</code><br><sub>藏 2026.06.18</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2606.19641"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/montrealrobotics/gigapixel"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://wang-pengfei.github.io/WorldMirror3_page/"><b>WorldMirror-3</b></a><br><sub>Wang-pengfei</sub></small></td><td align="left"><small><code>5.1.2</code> 流式自回归 3D 几何重建与长序列防漂移</small></td><td align="center" nowrap><small><code>2026.12.21</code><br><sub>藏 2026.12.21</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.30758"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Wang-pengfei/WorldMirror-3"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://leokeber.github.io/projects/SceneRoll/"><b>SceneRoll</b></a><br><sub>LeoKeber</sub></small></td><td align="left"><small><code>6.2.4</code> 自回归 / 流式无界 3D 高斯与结构化 3D 场景生成</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.12.21</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.29054"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LeoKeber/SceneRoll"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://minseop-kwak.github.io/DriveBlox/"><b>DriveBlox</b></a><br><sub>minseop-kwak</sub></small></td><td align="left"><small><code>4.1.3</code> 多视角可控驾驶视频与跨模态传感器合成</small></td><td align="center" nowrap><small><code>2026.12.18</code><br><sub>藏 2026.12.05</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.04169"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/minseop-kwak/DriveBlox"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://seoul-drive-model.github.io/"><b>seoul-drive-model</b></a><br><sub>naver-ai</sub></small></td><td align="left"><small><code>4.1.2</code> Agentic / 可编程与几何骨架驾驶世界模型</small></td><td align="center" nowrap><small><code>2026.12.08</code><br><sub>藏 2026.12.08</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2612.11222"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/naver-ai/seoul-drive-model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/BIT-MSense/UniGeoRS"><b>UniGeoRS</b></a><br><sub>BIT-MSense</sub></small></td><td align="left"><small><code>5.4.2</code> 在线矢量高精建图、主动建图与视觉地理定位</small></td><td align="center" nowrap><small><code>2026.12.04</code><br><sub>藏 2026.08.11</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Liang_UniGeoRS_A_Unified_Benchmark_for_Tri-view_Geo-Localization_CVPR_2026_paper.pdf"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/BIT-MSense/UniGeoRS"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://crist-123.github.io/IGGLoop/"><b>IGGLoop</b></a><br><sub>Crist-123</sub></small></td><td align="left"><small><code>5.2.2</code> 前馈与无位姿 4D 动态驾驶场景高斯重建</small></td><td align="center" nowrap><small><code>2026.12.01</code><br><sub>藏 2026.12.10</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2611.41178"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Crist-123/IGGLoop"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://jianhengliu.github.io/Projects/SpaRV/"><b>SpaRV</b></a><br><sub>hku-mars</sub></small></td><td align="left"><small><code>5.3.1</code> 城市级大尺度与可分解 3D 场景重建</small></td><td align="center" nowrap><small><code>2026.10.20</code><br><sub>藏 2026.10.21</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2610.25665"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/hku-mars/SpaRV"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://hongbin98.github.io/RoXDrive/"><b>RoXDrive</b></a><br><sub>Hongbin98</sub></small></td><td align="left"><small><code>1.3.1</code> 3DGS 与动作忠实闭环强化学习</small></td><td align="center" nowrap><small><code>2026.09.30</code><br><sub>藏 2026.10.10</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2609.36851"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Hongbin98/RoXDrive"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://abot-earth.amap.com/"><b>ABot-Earth-0.5</b></a><br><sub>amap-cvlab</sub></small></td><td align="left"><small><code>6.3.1</code> 卫星 / 布局图到城市与地球级 3D 世界生成</small></td><td align="center" nowrap><small><code>2026.09.14</code><br><sub>藏 2026.06.24</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://huggingface.co/papers/2606.09967"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/amap-cvlab/ABot-Earth-0.5"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/NoctYang/Auto-JEPA"><b>Auto-JEPA</b></a><br><sub>NoctYang</sub></small></td><td align="left"><small><code>6.1.2</code> 驾驶与具身控制的动作条件潜在世界模型</small></td><td align="center" nowrap><small><code>2026.07.24</code><br><sub>藏 2026.08.08</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://github.com/NoctYang/Auto-JEPA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/LogosIntelligenceLab/DriveWeaver"><b>DriveWeaver</b></a><br><sub>LogosIntelligenceLab</sub></small></td><td align="left"><small><code>4.2.3</code> 可控驾驶场景编辑、目标插入、Sim2Real 与天气合成</small></td><td align="center" nowrap><small><code>2026.07.02</code><br><sub>藏 2026.07.14</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2501.13971"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/LogosIntelligenceLab/DriveWeaver"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://jiangchaokang.github.io/VectorWorld/"><b>VectorWorld</b></a><br><sub>jiangchaokang</sub></small></td><td align="left"><small><code>2.2.2</code> 长时程交错 / 流式场景与交通流生成</small></td><td align="center" nowrap><small><code>2026.06.23</code><br><sub>藏 2026.03.20</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.17652"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/jiangchaokang/VectorWorld"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://pku-vcl-geometry.github.io/Orbit2Ground/"><b>Orbit2Ground</b></a><br><sub>PKU-VCL-Geometry</sub></small></td><td align="left"><small><code>6.3.1</code> 卫星 / 布局图到城市与地球级 3D 世界生成</small></td><td align="center" nowrap><small><code>2026.06.14</code><br><sub>藏 2026.11.17</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2512.07527"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/PKU-VCL-Geometry/Orbit2Ground"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/wzzheng/IVGT"><b>IVGT</b></a><br><sub>wzzheng</sub></small></td><td align="left"><small><code>5.1.4</code> 单目/全景深度估计、视觉里程计与几何感知</small></td><td align="center" nowrap><small><code>2026.05.27</code><br><sub>藏 2026.05.16</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2605.16258"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wzzheng/IVGT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/JiaweiXu8/EponaV2"><b>EponaV2</b></a><br><sub>JiaweiXu8</sub></small></td><td align="left"><small><code>4.1.1</code> 自回归与扩散驱动驾驶视频世界模型</small></td><td align="center" nowrap><small><code>2026.05.14</code><br><sub>藏 2026.07.02</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://github.com/JiaweiXu8/EponaV2"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://wm-research.github.io/PhyGenesis/"><b>PhyGenesis</b></a><br><sub>wm-research</sub></small></td><td align="left"><small><code>4.1.4</code> 安全关键、物理挑战与风险可控驾驶视频生成</small></td><td align="center" nowrap><small><code>2026.04.04</code><br><sub>藏 2026.04.03</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2603.24506"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/wm-research/PhyGenesis"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/sungyeonparkk/SIMSplat_"><b>SIMSplat_</b></a><br><sub>sungyeonparkk</sub></small></td><td align="left"><small><code>5.2.1</code> 离线多传感器（LiDAR+相机）驾驶 3DGS 重建</small></td><td align="center" nowrap><small><code>2025.12.03</code><br><sub>藏 2026.06.29</sub></small></td><td align="center" nowrap><small>⏳ 待开源</small></td><td align="center" nowrap><a href="https://github.com/sungyeonparkk/SIMSplat_"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://gaoruiyuan.com/magicdrive3d/"><b>MagicDrive3D</b></a><br><sub>flymin</sub></small></td><td align="left"><small><code>4.1.5</code> 3D/4D 占据栅格与高斯驱动的驾驶世界模型</small></td><td align="center" nowrap><small><code>2025.12.02</code><br><sub>藏 2026.06.25</sub></small></td><td align="center" nowrap><small>🚫 不开源</small></td><td align="center" nowrap><a href="https://arxiv.org/abs/2405.14475"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/flymin/MagicDrive3D"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/ZYueliang/CMPT-Net"><b>CMPT-Net</b></a><br><sub>ZYueliang</sub></small></td><td align="left"><small><code>7.4.3</code> 流式视频多模态交互与视觉推理</small></td><td align="center" nowrap><small><code>2025.04.12</code><br><sub>藏 2026.05.17</sub></small></td><td align="center" nowrap><small>⏳ 暂下架</small></td><td align="center" nowrap><a href="https://github.com/ZYueliang/CMPT-Net"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody></table>

### 2. 已星标的自研 / 组内项目速查

<table width="100%">
<thead><tr>
<th align="left" width="21%" nowrap><small>项目</small></th>
<th align="left" width="49%"><small>定位</small></th>
<th align="center" width="12%" nowrap><small>更新 / 收藏</small></th>
<th align="center" width="9%" nowrap><small>状态</small></th>
<th align="center" width="9%" nowrap><small>链接</small></th>
</tr></thead><tbody>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/Tongji-report-latex"><b>Tongji-report-latex</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>8.2.4</code> 同济大学学术报告专用 LaTeX 模板</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.10.07</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Tongji-report-latex"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/Tongji-cover_letter-latex"><b>Tongji-cover_letter-latex</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>8.2.4</code> 同济大学学术投稿 Cover Letter 专用 LaTeX 模板</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.09.05</sub></small></td><td align="center" nowrap><small>📄 模板</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Tongji-cover_letter-latex"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/Onsite3DSG-Benchmark.github.io/"><b>Onsite3DSG-Benchmark.github.io</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.3</code> [Onsite 2027] Onsite 3D 场景生成挑战赛官方排行榜与基准主页</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.11.02</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite3DSG-Benchmark.github.io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/costomPage?menuId=307"><b>Onsite_UT2SG_Testing</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.3</code> [Onsite 2026] Onsite 训测一体场景生成赛道官方评测工具</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.08.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_UT2SG_Testing"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/costomPage?menuId=307"><b>Onsite_Data-driven_Baseline</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.3</code> [Onsite 2026] Onsite 训测一体场景生成挑战赛官方数据驱动基线</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.07.03</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_Data-driven_Baseline"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/simCDPT.github.io/"><b>simCDPT.github.io</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>2.2.4</code> SIM-CDPT（AAAI&#x27;26）因果驾驶模式迁移交通仿真论文项目主页</small></td><td align="center" nowrap><small><code>2026.12.20</code><br><sub>藏 2026.09.05</sub></small></td><td align="center" nowrap><small>🌐 仅主页</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/simCDPT.github.io"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/VAST-Sim/"><b>VAST-Sim</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>2.3.1</code> 基于 Flow Matching 与 Mamba 的从逼真到对抗的多样化交通场景生成框架，面向端到端驾驶闭环测试</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.11.27</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/VAST-Sim"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/DriveAudit/"><b>DriveAudit</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.2</code> [ICLR&#x27;27] 超越视觉逼真度：从下游驾驶策略测试有效性维度基准评测生成场景（DriveAudit）</small></td><td align="center" nowrap><small><code>2026.12.19</code><br><sub>藏 2026.11.26</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/DriveAudit"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/TrajBridge"><b>TrajBridge</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>2.2.4</code> 基于未来约束条件流桥（Conditional Flow Bridge）的密集交通多智能体轨迹重建</small></td><td align="center" nowrap><small><code>2026.11.26</code><br><sub>藏 2026.10.14</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/TrajBridge"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/rankingList3"><b>Onsite_rule_driven_model</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.3</code> [Onsite 2025] Onsite 场景智能生成赛道规则驱动示例基线模型</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2025.07.20</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_rule_driven_model"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://www.onsite.com.cn/#/dist/rankingList3"><b>Onsite_Ego_Testing</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.3</code> [Onsite 2025] Onsite 场景智能生成赛道主车评测工具</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2026.04.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/Onsite_Ego_Testing"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/VP-AutoTest-BV-Controller"><b>VP-AutoTest-BV-Controller</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>3.2.3</code> [Onsite 2025] 虚实融合自动驾驶实车测试背景车二次开发控制框架</small></td><td align="center" nowrap><small><code>2026.10.06</code><br><sub>藏 2026.04.24</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/VP-AutoTest-BV-Controller"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://github.com/Nova-chen151/PaperASTRA"><b>PaperASTRA</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>8.2.3</code> 开源科研论文“证据到影像”引擎：投喂论文即可追溯核心论断并生成可视化呈现</small></td><td align="center" nowrap><small><code>2026.08.23</code><br><sub>藏 2026.08.23</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://github.com/Nova-chen151/PaperASTRA"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
<tr><td align="left"><small><a href="https://nova-chen151.github.io/simCDPT.github.io/"><b>SIM-CDPT</b></a> ⭐<br><sub>Nova-chen151</sub></small></td><td align="left"><small><code>2.2.4</code> [AAAI&#x27;26] 基于扩散蒸馏迁移因果驾驶模式的可泛化多智能体交通仿真（SIM-CDPT）</small></td><td align="center" nowrap><small><code>2026.03.30</code><br><sub>藏 2026.04.17</sub></small></td><td align="center" nowrap><small>✅ 开源</small></td><td align="center" nowrap><a href="https://doi.org/10.1609/aaai.v40i1.36970"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Nova-chen151/SIM-CDPT"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td></tr>
</tbody></table>
