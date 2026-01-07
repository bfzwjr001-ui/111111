# GitHub Actions 自动打包与部署指南

## 1. 准备工作

### 1.1 仓库设置
1. 将代码推送到 GitHub 仓库
2. 确保仓库设置：
   - Settings -> Actions -> General -> Workflow permissions
   - 选择 "Read and write permissions"
   - 勾选 "Allow GitHub Actions to create and approve pull requests"

### 1.2 必要文件
确保项目中包含以下文件：
- `.github/workflows/build.yml`
- `requirements.txt`
- `demo_app.py`
- `config.json`
- `models/` 目录及模型文件
- `data/` 目录及数据文件

## 2. GitHub Actions 工作流程

### 2.1 触发条件
工作流程将在以下情况下自动触发：
- 推送到 main 分支
- 创建针对 main 分支的 Pull Request
- 发布新版本

### 2.2 构建流程
1. 设置 Windows 环境
2. 安装 Python 3.7/3.8/3.9
3. 安装项目依赖
4. 使用 PyInstaller 打包
5. 上传构建产物
6. 创建发布版本

## 3. 使用说明

### 3.1 获取打包后的程序
1. 访问仓库的 Releases 页面
2. 下载最新的 `package.zip`
3. 解压后运行 `demo_app.exe`

### 3.2 构建产物
每个版本会生成以下文件：
- `content-moderator-3.7/3.8/3.9`：不同Python版本的exe文件
- `package.zip`：完整打包文件，包含所有依赖
- `CHANGELOG.md`：版本更新日志

## 4. 注意事项

1. 首次使用可能需要等待较长时间，因为需要下载依赖
2. 确保项目中的所有依赖都已在 requirements.txt 中声明
3. 如果添加新的数据文件或模型，需要更新 build.yml 中的 `--add-data` 参数
4. 发布版本时会自动创建更新日志和版本号
5. 建议在重大更新前先在 PR 中测试构建过程

## 5. 故障排除

### 5.1 常见问题
1. 构建失败：检查 requirements.txt 是否包含所有必要的依赖
2. 运行错误：确保所有数据文件和模型文件都正确打包
3. 权限问题：检查仓库的 Actions 权限设置

### 5.2 调试方法
1. 查看 Actions 页面的构建日志
2. 下载构建产物进行本地测试
3. 使用 GitHub 提供的调试功能

## 6. 最佳实践

1. 定期更新依赖版本
2. 保持 requirements.txt 和实际依赖同步
3. 重大更新前先在测试分支验证
4. 为每个版本编写详细的更新说明
5. 保留必要的历史版本