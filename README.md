# 随身文件 · PocketFiles Android

面向自建 [FileBrowser Quantum](https://github.com/gtsteffaniak/filebrowser) 的非官方原生 Android 客户端，使用 Kotlin 和 Jetpack Compose 开发。支持 Android 8.0 及以上系统。

[下载最新正式版](https://github.com/icryelf/PocketFiles-Android/releases/latest)

## 使用

1. 安装正式版 APK，填写服务根地址，例如 `https://files.example.com`。公网访问请使用 HTTPS。
2. 使用普通账号和密码登录，选择存储源。支持子路径部署，兼容传统 File Browser 服务。
3. 使用星标收藏常用目录。通过文件菜单下载、分享、重命名或删除。上传遇到重名会停止。
4. 下载保存在应用专用目录。通过传输页的“保存到…”导出到其他位置。卸载前请导出需要保留的文件。

密码仅在勾选“记住密码”并成功登录后使用 Android Keystore 加密保存在手机上。客户端暂不支持网页验证码、动态口令或单点登录。

## 应用更新

默认在打开应用时检查 [GitHub 最新正式版](https://github.com/icryelf/PocketFiles-Android/releases/latest/download/version.json)，自动检查间隔为 24 小时。点击右上角的更新按钮可以随时检查，亦可切换至自定义清单。更新请求使用独立的网络客户端，不会附加文件服务的登录凭据。

发现更新后，点击“下载更新”。客户端会检查安装包大小、SHA-256、包名、版本号和实际签名。通过校验后点击“安装更新”，按系统提示授权并确认安装。仅接受与当前应用签名一致、版本号更高的安装包。

## 发布流程

此仓库用于发布已签名安装包。每次发布由维护者创建草稿并上传 APK，再运行 Release 工作流。GitHub Actions 校验安装包的签名证书、包名、版本及对齐，生成 version.json，确认版本递增后将草稿发布为最新正式版。签名私钥保留在维护者本地。

维护者先更新 CHANGELOG.md 并推送至 main，创建形如 v0.6.0 的发布草稿，将签名安装包命名为 PocketFiles-0.6.0.apk 上传。随后在 Actions 中运行 Release，输入草稿的数字 ID。已发布的版本不会被工作流覆盖。
