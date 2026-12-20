# NCLR 2.0.1 IPA 目录修复（非官方）

[上游问题记录 #74](https://github.com/NativeCraftLauncherRust/NCLR/issues/74) · [原项目及官方发布页](https://github.com/NativeCraftLauncherRust/NCLR/releases)

仅针对一份尾部截断的本地副本，无法判断截断发生在哪个环节。优先从上游下载完整的官方版本。此工具仅修复 ZIP 目录，不修改应用代码、不签名，也不能验证原始程序来源。安装前请备份世界存档。

## 使用

Python 3.8+，无需额外依赖。输出文件名不能已经存在。

    python3 repair.py NCLR-V2.0.1-unsigned.ipa repaired.ipa

输入 SHA-256 必须为 2ad8707d513652a15c657db54754f2cee1ac1a4030b1d52a4705a892f6e986f8。其他文件会被拒绝，请勿移除校验。脚本补齐第 283 项并重建其余 87 项和 ZIP 目录尾记录。恢复后的 370 项通过 CRC 校验。输出 SHA-256 见 SHA256SUMS。已在一台 iPad 上通过 SideStore 安装，未测试所有功能。

NCLR 及其素材归原项目及相应权利人所有。本仓库不代表上游。
