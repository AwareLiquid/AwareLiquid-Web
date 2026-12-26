# web/ — 官网前端（awareliquid.ai）

本目录是官网的完整前端：静态 HTML/CSS/JS/SVG，由 M1 仓库的推理服务
（`serve/server.py`）作为静态文件挂载服务。**官网改动只提交到这里，不要改 M1 仓库。**

## 页面

| 路径 | 内容 |
|---|---|
| `index.html` | 首页 —— 极简产品落地页（hero + demo + footer），类 claude.ai 风格 |
| `research.html` | 研究页 —— 全部技术细节（优势/机制/实测数据/对比/模型阵容） |
| `demo.html` | 全屏演示页 |
| `api.html` / `about.html` | API 文档 / 关于 |
| `privacy.html` / `terms.html` | 法务页 |
| `llms.txt` / `llms-full.txt` | AI crawler 摘要 |

## 部署

由 GitHub Actions 自动部署（`.github/workflows/deploy.yml`）：push 到 `main` 后，workflow 用 `VULTR_SSH_KEY`（repo secret）SSH 到 Vultr 服务器 `45.76.18.203`，依次执行：

1. `cd /root/AwareLiquid-Web && git fetch origin main && git reset --hard origin/main`
2. `rsync` 把 `web/` 同步到 `/root/M1/serve/static/`（排除 `downloads/`）
3. 热修流式空格（`scripts/patch_spacefix.py`）、`docker cp` 进 `mtlnn_sciqa`、重启并健康检查
4. 更新并 reload Caddy（`/root/M1/deploy/Caddyfile`；安装包下载路由由 `scripts/patch_caddy_downloads.py` 维护）
5. 逐页验证线上页面

其它手动工作流：`ops-api.yml`（diag / restart / rebuild / rollback / download / fixroute / recover）、`sync-hypercode-downloads.yml`（把桌面安装包镜像到服务器 `web/downloads/hypercode` 并生成 `SHA256SUMS.txt`）、`site-analytics.yml`、`inspect-site.yml`。

旧的应急手动方式（历史记录）：`cd /root/AwareLiquid-Web && git pull --ff-only origin main && docker restart mtlnn_prod`（当前实际服务容器以 deploy.yml 的 `mtlnn_sciqa` 为准）。

**注意**：若 GitHub Actions 不可用（例如组织计费被锁，workflow 会在启动前失败），push 不会自动部署，需手动执行上述步骤，并以线上抓取结果为准。

## 设计原则

- 首页不呈现技术细节 —— 细节在 `/research` 按需取用
- 双语文案全部走 i18n 键（`I18N` 对象），不许硬编码
- 改动前读 `index.html` 顶部的设计系统注释（editorial monochrome 风格）
