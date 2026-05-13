# 欢迎使用 Opencode with RTK Token Optimization

本项目已配置 RTK (Rust Token Killer) 来帮助您在使用 Opencode 时显著减少 token 消耗！

## 🚀 快速开始

在与 Opencode 交互时，只需在命令前添加 `rtk` 前缀：

```bash
# 传统方式（高 token 消耗）
git status
npm test
cargo build

# RTK 优化方式（低 token 消耗 - 节省 60-90%）
rtk git status
rtk npm test
rtk cargo build
```

## 📋 可用优化命令

查看 `CLAUDE.md` 获取完整的 RTK 命令列表和典型节省率：
- **构建 & 编译**: 80-90% 节省
- **测试**: 60-99% 节省  
- **Git 操作**: 59-80% 节省
- **文件 & 搜索**: 60-75% 节省
- **等等...**

## ⚙️ 配置状态

✅ RTK 已安装: `C:\Users\luck\.local\bin\rtk.exe`
✅ 项目配置已初始化
✅ 本地过滤器已信任

## 💡 提示

- 即使不确定某个命令是否有专门的 RTK 过滤器，使用 `rtk` 前缀也是安全的
- 在命令链中（如 `&&` 操作），确保每个命令都有 `rtk` 前缀
- 使用 `rtk gain` 查看您的 token 节省统计

开始使用 `rtk` 前缀，让您的开发工作流更加高效！