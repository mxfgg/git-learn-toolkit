# 贡献指南

欢迎参与本项目！通过贡献代码来实践 GitHub 协作流程。

## 提交规范

提交信息使用以下前缀（学习 Conventional Commits 规范）：

- `feat:` 新功能，如 `feat: 新增单位换算功能`
- `fix:` 修复 Bug，如 `fix: 修复计算器除零错误`
- `docs:` 文档变更，如 `docs: 更新 README 示例`
- `test:` 测试相关，如 `test: 补充密码生成器边界测试`
- `refactor:` 重构，如 `refactor: 简化 stat 函数`

## 协作流程

1. Fork 本仓库
2. 新建分支：`git checkout -b feature/你的功能名`
3. 编写代码并补充测试
4. 确保测试通过：`python -m unittest discover -s tests`
5. 提交并推送：`git push origin feature/你的功能名`
6. 在 GitHub 发起 Pull Request
7. 等待 CI 通过与 Code Review

## 新增功能建议

- 单位换算（温度、长度、重量）
- 字符串反转 / 统计
- 简易 BMI 计算器
- 文件去重工具

## Issue 规范

- Bug 报告请附上复现步骤与期望结果
- 功能建议请说明使用场景
