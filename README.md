# 年度歌单工作台

一套可直接嵌入其他网页的年度歌单订单工作台前端：查看订单状态、筛选与搜索、预览成图、展开曲目、打开文件，并适配桌面与手机。

- 仓库：<https://github.com/Haoo-7/annual-playlist-workbench>（建议保持 Private）
- 内置演示页：打开仓库根目录的 `index.html`
- 演示数据全部为虚构样单，图片也是仓库内的演示素材。

## 最快接入：iframe

```html
<iframe
  src="/path/to/annual-playlist-workbench/index.html"
  title="年度歌单工作台"
  style="width:100%;height:900px;border:0"
></iframe>
```

完整示例见 [`embed-example.html`](embed-example.html)。如果目标站点是同一仓库，也可以把 `index.html` 放到自己的静态目录，或直接复制页面结构与样式。私有仓库没有可供外部直接嵌入的 GitHub Pages 地址；请把静态文件部署到你自己的受控站点，或通过私有仓库的子模块/构建流程引入。

## 源码结构

```text
index.html                 可直接部署的完整演示页
src/workbench.html         HTML、CSS、JS 所在的页面模板
demo/demo-data.json        脱敏演示数据
demo/assets/               演示图片、占位编辑器与演示 ZIP
scripts/build.py           将模板与演示数据合成为 index.html
embed-example.html         iframe 接入示例
```

重新生成演示页：

```bash
python scripts/build.py
```

## 并入现有网页

页面是一个自包含的单文件前端，不依赖框架或第三方 CDN。`src/workbench.html` 中有两个占位符：

- `__WORKBENCH_DATA__`：订单工作台数据，结构可参考 `demo/demo-data.json`。
- `__WORKBENCH_TOKEN__`：本机操作模式的临时令牌；纯展示站点保持为空即可。

若目标网站已经有自己的数据层，可以让后端输出同结构 JSON，再替换页面里的 `workbench-data` 内容。核心数据包括：

- `orders[]`：订单号、年份、品牌、版式、状态、曲目、步骤与文件链接。
- `paths`：`preview`、`editor`、`tracklist`、`delivery` 等文件入口。
- `next` 与 `primary_action`：下一步说明和主操作按钮。
- `actions_enabled`：是否为本地服务操作模式；公开静态站点设为 `false`。

## 交互能力

公开静态版本支持：

- 订单搜索、状态/版式筛选
- 预览图灯箱、键盘关闭与焦点恢复
- 曲目列表展开
- 文件打开与路径复制

演示页是静态前端。工作室里的「确认当前校样」「生成交付包」和直接打开系统目录依赖本机服务，不属于这个前端仓库；接入时可在自己的后端实现对应接口。

## 数据与隐私

- 仓库不包含真实订单、客户图片、确认记录、原始接单表或本机绝对路径。
- 演示歌曲来自项目自带的虚构样例，演示图片由虚构样单导出并压缩为 WebP。
- 页面本身不上传数据，也没有统计、广告或外部字体请求。

## 部署与权限

仓库根目录的 `index.html` 可由任意受控静态服务器托管。GitHub Pages 即使发布，对访问者也只是只读展示，不能修改仓库；它真正需要注意的是页面和源码是否允许被查看。

当前建议仓库保持 Private，不启用公开 GitHub Pages。需要嵌入另一网页时，可由同一组织的私有仓库通过子模块/构建步骤引用，或只把需要的静态文件部署到已有登录保护的网站目录。若以后明确要公开演示，再单独启用 Pages；届时任何知道地址的人都能查看页面与仓库源码，但仍不能提交修改。
