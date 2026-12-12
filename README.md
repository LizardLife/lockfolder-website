# LockFolder 官网 · 中英文静态网站

## 1. 文件说明
- `index.html` / `privacy.html` / `support.html` / `terms.html`：英文首页、隐私政策、技术支持、使用协议。
- `zh/`：对应四个简体中文页面；导航语言切换直接跳转对应页面，不依赖 JavaScript。
- `assets/style.css`：响应式、浅色及系统深色模式。
- `assets/logo.svg`：临时网站标志，正式 Logo 确定后替换。
- `assets/home-preview.webp`：已确认首页设计图的压缩预览，不是实际 App 截图。
- `configure.py`：本地辅助脚本，仅替换真实开发者姓名、邮箱、生效日期及可选商店链接；不上传数据。
- `.nojekyll`：GitHub Pages 静态部署辅助文件。

## 2. 本地预览
在 Mac 终端进入解压目录，执行 `python3 -m http.server 8080`，浏览器访问 `http://localhost:8080/`。也可双击 index.html 直接查看。无需 npm、数据库、后端或第三方前端依赖。

## 3. 上架前配置（必做）
使用文本编辑器填写所有 `DEVELOPER_NAME_PENDING`、`EFFECTIVE_DATE_PENDING`、`CONTACT_START` 区块，或者用辅助脚本一次性填写真实信息。例如命令结构如下（请将引号里的中文说明替换成自己的真实值，不要原样运行）：

```bash
python3 configure.py --developer '真实开发者姓名' --email '真实支持邮箱' --effective-date 'YYYY-MM-DD'
```

如已有真实 App Store 页面，可同时传入 `--app-store-url`。如果暂未上架，保留 Coming to the App Store 文案，不要编造商店链接。脚本不会自动将草案改成正式法律文本，开发者/日期占位只替换一次，后续可手动编辑或从干净副本重新生成。

发布前逐条确认：
- 核对实际文件加密、原文件保留、Face ID、备份/恢复、删除、购买、第三方 SDK 和任何网络请求；把两种语言中所有“计划/正在开发/草案”文案更新为真实发布状态，并删除草案提示。不要宣称未经验证的安全性。
- 根据实际托管服务商补充网站日志、隐私政策链接、数据处理及保留情况；根据支持邮箱服务和业务实际明确支持资料保留期限、适用法律基础、必要的地区隐私披露和权利行使方式。不要简单把网站不接入追踪脚本等同于服务商不记录数据。
- 测试支持邮箱可收信，网站无需登录即可访问；隐私政策和技术支持页提供真实、有效的联系方式。应用内提供隐私政策入口。
- 若使用苹果标准 EULA，网站条款是补充使用说明，不是替代标准 EULA。若要采用自定义 EULA，另行核对 App Store Connect 的配置要求及适用法律。
- 首版不在网页写死价格或免费文件数量，避免后续变更不一致；正式价格以 App Store 为准。
- 法律文本为草案，不是法律审查结论。全球发布前按实际发行地区及处理行为确认相关合规要求。

## 4. GitHub Pages 免费部署
1. 创建公开仓库，例如 `lockfolder-website`（不要上传 App 源码、密钥或用户文件）。
2. 将网站 HTML、`zh/`、`assets/` 及 `.nojekyll` 上传至仓库根目录。README 和 configure.py 可保留在本地，不必发布。
3. 仓库 Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save。
4. 打开 Pages 显示的真实 HTTPS 地址并检查所有中英文页面。

官方文档：https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

也可将相同静态文件部署到 Cloudflare Pages 等服务，不需要构建命令。面向中国大陆发行时，务必测试国内网络可访问性；免费托管不保证各地区可达。

## 5. App Store Connect 填写（示例，非真实地址）
假设真实官网根地址为 `https://YOUR-ACCOUNT.github.io/lockfolder-website/`：

| 字段 | 英文 | 简体中文 |
|---|---|---|
| Marketing URL（选填） | 根地址 | 根地址 + zh/ |
| Support URL（必填） | 根地址 + support.html | 根地址 + zh/support.html |
| Privacy Policy URL（必填） | 根地址 + privacy.html | 根地址 + zh/privacy.html |
| 使用协议（网站链接） | 根地址 + terms.html | 根地址 + zh/terms.html |

隐私政策网址是否按本地化配置以当前后台为准。如后台只允许一个政策网址，可填英文页面，页面有显眼的简体中文入口。

苹果官方说明：
- https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy/
- https://developer.apple.com/app-store/review/
- https://developer.apple.com/app-store/app-privacy-details/

## 6. 版本与维护
此版本基于 LockFolder 现有产品规划，尚未部署、未连接实际 App，未验证实际数据处理及正式发布合规。后续可在同一个站点增加其他独立开发产品的子目录。
