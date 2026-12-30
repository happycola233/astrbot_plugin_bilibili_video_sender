<h1 align="center">
  <img src="docs/logo.svg" width="96" height="96" alt="抱着场记板的奶黄兔"><br>
  B 站视频发送
</h1>

<p align="center">
  <strong>把 B 站链接和小程序卡片转成 QQ 里能直接播放的视频。</strong><br>
  不想每次分享都自动下载？开启「群聊里只在 @ 我时解析」，想看时再回复卡片并 @ 机器人。
</p>

<p align="center">
  <a href="#安装">安装</a> ·
  <a href="#要装哪些插件">搭配</a> ·
  <a href="#配置">配置</a> ·
  <a href="#功能">功能</a> ·
  <a href="#登录-b-站">登录</a> ·
  <a href="#常见问题">排查</a>
</p>

用 **aiocqhttp** 接好 QQ，确认 AstrBot 能运行 **ffmpeg**，从[仓库](https://github.com/happycola233/astrbot_plugin_bilibili_video_sender)安装插件。默认收到链接就会处理，无需对话模型。[安装步骤](#安装)

<p align="center">
  <a href="https://www.bilibili.com/video/BV1Ny421Y7Up/"><img src="docs/video-example.svg" width="100%" alt="群友分享影视飓风的 Vision Pro 短视频链接，泡泡发回一条时长 49 秒的 QQ 视频。点击查看 B 站原视频。"></a>
</p>

<p align="center"><sub>分享效果示意 · 影视飓风的 <a href="https://www.bilibili.com/video/BV1Ny421Y7Up/">【动态视频】提了两台Vision Pro后，我们决定整个活…</a> · 49 秒</sub></p>

## 要装哪些插件

这套 [AstrBot](https://github.com/AstrBotDevs/AstrBot) 插件可以单独装，也能一起用。

| 想做什么 | 选哪个插件 |
| --- | --- |
| QQ 用 aiocqhttp 和 SnowLuma，希望没人 @ 时机器人也能接话 | [读空气](https://github.com/happycola233/astrbot_plugin_read_the_room) · 让模型判断什么时候回、回谁，还能记住群友、画群报 |
| 已经有对话模型，想让机器人学群友的口吻 | [表达学习](https://github.com/happycola233/astrbot_plugin_expression_learner) · 从指定的 QQ 群学说话方式，回复时挑几条作参考。嵌入模型可选 |
| 用 OpenAI Responses 接入 GPT，想联网搜索又保留插件工具 | [GPT 联网](https://github.com/happycola233/astrbot_plugin_gpt_web) · 让两类工具一起用。其他支持工具调用的模型也能读网页 |
| QQ 用 aiocqhttp，想把 B 站分享变成能直接播放的视频 | **B 站视频发送**（本页） · 处理链接和小程序卡片。需要 ffmpeg，无需对话模型 |
| 在 QQ 里画几版插画，或发照片让机器人改图 | [聊天生图](https://github.com/happycola233/astrbot_plugin_chat_painter) · 按编号继续改图。需要 AstrBot 4.30.5+、SnowLuma 和图片服务。[搭配说明](#能把视频截图改成插画吗) |

**只想自动发视频**，单装这个插件即可。可以先用游客模式，不用配置模型或登录 B 站。想让群里少刷视频，可以[设置为只响应带 @ 的消息](#群里怎么发链接和卡片)。

**机器人平时也参与聊天**，建议保留「拦下解析过的消息」。搭配 [读空气](https://github.com/happycola233/astrbot_plugin_read_the_room) 时，它会在接管的聊天里记下这条消息已经由视频插件处理，避免再接话。希望其他插件也能处理同一条消息时，再考虑关掉拦截。

### 能把视频截图改成插画吗

可以。先装好 **[聊天生图](https://github.com/happycola233/astrbot_plugin_chat_painter)** 并开启改图。自己从视频里截一帧，把截图和「画成水彩」放在同一条 QQ 消息里发给机器人。B 站视频发送不会自动截帧或调用绘图服务。

## 安装

1. 在 AstrBot 里用 **aiocqhttp（OneBot v11）** 接好 QQ。测试使用 SnowLuma。
2. 确认运行 AstrBot 的环境能执行 `ffmpeg`，它负责合并画面和声音。AstrBot 的 Docker 镜像已自带。
3. 在 AstrBot WebUI 的「插件」页从 GitHub 仓库安装。

   ```text
   https://github.com/happycola233/astrbot_plugin_bilibili_video_sender
   ```

4. 私聊机器人，发一条你有权分享的短视频链接。收到能直接播放的视频后，再按需要调整群聊设置。

> **分开部署时先看路径**　视频保存在 `data/plugin_data/astrbot_plugin_bilibili_video_sender/downloads/`。机器人把本地文件路径交给协议端，协议端要能在同一路径读到这个文件。分开用 Docker 容器时，可把同一份数据目录只读挂到协议端，例如 `./data:/AstrBot/data:ro`。请按你的实际路径调整。

## 配置

| 设置 | 默认值 | 什么时候改 |
| --- | --- | --- |
| 清晰度 | 1080P 高清 | 指定想要的上限。实际画质还取决于视频和账号权限 |
| 视频大小上限（MB） | 500 | 上传带宽有限时调小，插件会尝试降低画质 |
| 视频时长上限（分钟） | 10 | 超过就跳过，填 `0` 不限制时长 |
| 群聊里只在 @ 我时解析 | 关 | 开启后，把 @ 机器人和链接一起发，或引用卡片并 @ 机器人 |
| 拦下解析过的消息 | 开 | 开启时，识别出视频后停止后续消息处理 |
| 解析 QQ 小程序卡片 | 开 | 关闭后，直接分享和引用的卡片都不解析 |
| 开始下载时的提示 | 给消息贴表情 | 也可以选「发一条文字」或「不提示」 |
| 贴的表情 ID | 76（赞） | 可换成 124（OK）、66（爱心）或 147（棒棒糖） |

### 群里怎么发链接和卡片

如果希望平时分享视频时机器人保持安静，打开「群聊里只在 @ 我时解析」，保留「解析 QQ 小程序卡片」。

- **手里有链接**　在 QQ 里 @ 机器人，粘贴视频链接，一起发送。
- **群里已经有卡片**　长按那张 B 站小程序卡片，选「回复」，在回复里 @ 机器人，直接发送。任何群友都能这样做，不用再写指令。

单独发一条 @ 不会下载之前的卡片。引用卡片时，如果自己又贴了视频链接，机器人会下载新链接里的视频。引用普通文字链接、合并转发都不会触发下载。

关闭「群聊里只在 @ 我时解析」后，群里直接发链接或卡片就会下载。私聊始终不用 @。

## 功能

- **识别链接**：认得 `bilibili.com/video/BV…`、`av…`、`m.bilibili.com`、`b23.tv` 和 `bili2233.cn` 短链接，带不带 `https://` 都行。也认得手机 B 站分享出来的小程序卡片。
- **分 P**　链接带 `?p=2` 时下第 2 P，不带或超出范围时下第 1 P。要同时指定清晰度，用 `?p=2&qn=116`。如果链接已有参数，用 `&` 追加。
- **清晰度**：
  - 配置里选想要的最高清晰度。在链接后面加 `?qn=116`，可以单独指定这一条。
  - 视频没有这个清晰度、账号拿不到时，自动用低一档的。如果是链接里指定的清晰度，会说明原因。
  - 不登录最高 720P，登录后最高 1080P，1080P+、1080P60、4K 要大会员。
  - 同一清晰度有多种编码时，优先 H.264，兼容性最好。
- **大小上限**：
  - 下载前按码率估算大小，超过上限就降清晰度，并在聊天里说明从哪一档降到哪一档。
  - 最低一档也超过时不下载，回一句提示。
- **时长上限**：超过的视频不下载。
- **拦下消息**：开关，默认开启。带视频链接的这条消息到此为止，不再交给 AI 和其他插件，机器人不会对着一条链接莫名其妙地接话。
- **提示**：开始下载时给消息贴个表情，也可以改成发文字或不提示。私聊没法贴表情，会改成发文字。

## 登录 B 站

管理员私聊机器人发 `/b站登录`，机器人回一张二维码，用 B 站 App 扫码确认即可。

- 登录信息保存在 `data/plugin_data/astrbot_plugin_bilibili_video_sender/auth.json`。这个文件等同于账号登录凭据，不要发给别人。
- 插件每天检查一次是否需要续期，需要时按 B 站网页端的流程自动续期。
- 登录失效或续期失败时，私聊通知 AstrBot 管理员，并改按游客下载。
- `/b站状态` 查看当前登录的账号和是否大会员。
- `/b站退出` 退出登录：先调用 B 站网页端的退出接口，让这份登录在 B 站那边作废，再删掉保存的登录，改按游客下载。B 站没确认退出时（比如登录本来就失效了），本地的登录照样删掉，并提示去 B 站 App 的登录设备管理里把这台设备踢下线。

这三个指令只有 AstrBot 管理员能用，`/b站登录` 还必须私聊。登录信息不会因为重启 AstrBot、重建容器或更新插件而丢失；卸载插件时勾选删除插件数据才会删掉。

## 常见问题

| 现象 | 先检查 |
| --- | --- |
| 私聊能发，群里没动静 | 确认 @ 的是机器人。分享卡片后要[回复那张卡片](#群里怎么发链接和卡片)，单独 @ 不会触发 |
| 已下载，发出去却失败 | 协议端是否能按 AstrBot 提供的路径读到文件。分容器部署看[安装](#安装) |
| 选了 1080P，收到的却是 720P | 用 `/b站状态` 查看登录情况，再检查片源画质和大小上限 |
| 想让 AI 聊视频，结果只收到了视频 | 默认开启拦截。关闭后能让消息继续传给其他插件，但发送视频本身不会让模型理解视频内容 |

## 说明

插件由 [MaiBot](https://github.com/Mai-with-u/MaiBot) 的 [bilibili_video_sender_plugin](https://github.com/happycola233/bilibili_video_sender_plugin) 重写而来，原插件也负责把 B 站链接转成聊天视频。

- 不登录时，DASH 格式只给 480P，接口文档里的 `try_look` 参数已经不起作用。插件会另外请求一次 720P 的普通 MP4，所以游客也有 720P。
- 下载地址的线路顺序沿用 [BiliTools](https://github.com/happycola233/BiliTools)：B 站自家镜像优先，第三方 PCDN 节点放最后。
- 发送超时（协议端 180 秒没回应）时，视频可能还在上传，文件会保留一小时再删。
- 接口用法参考 [bilibili-API-collect](https://github.com/SocialSisterYi/bilibili-API-collect)。

## 许可证

MIT，见 `LICENSE`。
