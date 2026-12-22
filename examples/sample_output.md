# 🧭 StarTok — Sample Generated Knowledge Map

> <small>Example output automatically rendered by <a href="https://github.com/Nova-chen151/StarTok">StarTok</a> — compact HTML tables, zero ugly line breaks, automatic Website + Paper/arXiv + Repo buttons, and pending code-release tracking.</small>

<small><b>Reading Guide</b>: Tables are strictly sorted by <b>last repo push</b> (top <code>YYYY.MM.DD</code>), with <code>★</code> showing your star date; <b>Project name</b> links to the official website/project page (falling back to GitHub); right column provides <b>Paper</b> &amp; <b>Repo</b> quick buttons; status distinguishes <code>✅ Open</code> / <code>⏳ Pending</code> / <code>🚫 Closed</code> / <code>🌐 Web Only</code> / <code>📚 List·Docs</code> / <code>🧩 Skill</code> / <code>📄 Template</code>.</small>

---

## 📊 Knowledge Map Overview

<table width="100%">
<thead><tr>
<th align="left" width="18%" nowrap><small>Pillar</small></th>
<th align="left" width="32%" nowrap><small>Domain Module</small></th>
<th align="left" width="50%"><small>Fine-Grained Topics</small></th>
</tr></thead><tbody>
<tr>
<td align="left" nowrap><small><a href="#p1"><b>I · 3D Vision &amp; World Models</b></a></small></td>
<td align="left" nowrap><small><a href="#m1-1">1.1 Feed-Forward 3D/4D Geometry</a></small></td>
<td align="left"><small>VGGT &amp; Streaming 3D Reconstruction · Feed-Forward 4DGS</small></td>
</tr>
<tr>
<td align="left" nowrap></td>
<td align="left" nowrap><small><a href="#m1-2">1.2 Latent &amp; Video World Models</a></small></td>
<td align="left"><small>JEPA Representation Models · Interactive Video World Models</small></td>
</tr>
</tbody></table>

---

<a id="p1"></a>

## Pillar I: 🧊 3D Vision & World Models

<small><i>Feed-forward visual geometry, streaming reconstruction, and latent/video world models</i></small>

<a id="m1-1"></a>

### 1.1 Feed-Forward 3D/4D Geometry

> <small><b>💡 Domain Takeaways</b></small>
> - <small><b>Feed-forward geometry models are replacing slow per-scene optimization</b>: Combining <code>VGGT</code>-style geometric priors with streaming token memory brings urban/dynamic 4D reconstruction down to seconds.</small>
> - <small><b>Watchlist leverage</b>: Several frontier papers start as README-only placeholders; tracking their <code>pushedAt</code> dates automatically surfaces the day weights and code drop.</small>

#### 1.1.1 VGGT & Streaming 3D Reconstruction

<table width="100%">
<thead><tr>
<th align="left" width="20%" nowrap><small>Project</small></th>
<th align="left" width="51%"><small>Highlights</small></th>
<th align="center" width="12%" nowrap><small>Updated / Starred</small></th>
<th align="center" width="8%" nowrap><small>Status</small></th>
<th align="center" width="9%" nowrap><small>Links</small></th>
</tr></thead>
<tbody>
<tr>
<td align="left"><small><a href="https://wang-pengfei.github.io/WorldMirror3_page/"><b>WorldMirror-3</b></a><br><sub>Wang-pengfei</sub></small></td>
<td align="left"><small>Scalable 3D reconstruction from unordered images and streaming video (WorldMirror 3 &amp; Delta3R)</small></td>
<td align="center" nowrap><small><code>2026.12.21</code><br><sub>★ 2026.12.21</sub></small></td>
<td align="center" nowrap><small>⏳ Pending</small></td>
<td align="center" nowrap><a href="https://arxiv.org/abs/2612.30758"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/Wang-pengfei/WorldMirror-3"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td>
</tr>
<tr>
<td align="left"><small><a href="https://cvlab-kaist.github.io/ReMemSplat"><b>ReMemSplat</b></a><br><sub>cvlab-kaist</sub></small></td>
<td align="left"><small>Feed-forward long-sequence streaming 3D Gaussian Splatting with token memory retrieval</small></td>
<td align="center" nowrap><small><code>2026.12.15</code><br><sub>★ 2026.12.22</sub></small></td>
<td align="center" nowrap><small>✅ Open</small></td>
<td align="center" nowrap><a href="https://arxiv.org/abs/2612.17335"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/cvlab-kaist/ReMemSplat"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td>
</tr>
<tr>
<td align="left"><small><a href="https://vgg-t.github.io/"><b>vggt</b></a><br><sub>facebookresearch</sub></small></td>
<td align="left"><small>[CVPR'25 Best Paper] Visual Geometry Grounded Transformer predicting cameras, depth, and 3D point maps in one pass</small></td>
<td align="center" nowrap><small><code>2026.08.15</code><br><sub>★ 2026.02.08</sub></small></td>
<td align="center" nowrap><small>✅ Open</small></td>
<td align="center" nowrap><a href="https://arxiv.org/abs/2503.11651"><img src="https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white" height="18" alt="Paper"></a><br><a href="https://github.com/facebookresearch/vggt"><img src="https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white" height="18" alt="Repo"></a></td>
</tr>
</tbody>
</table>
