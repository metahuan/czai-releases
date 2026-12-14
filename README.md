# CZAI 畅智AI — 官方下载 / Official Downloads

[简体中文](#简体中文) · [English](#english)

**[下载 Windows x64 客户端 / Download for Windows x64](https://github.com/metahuan/czai-releases/releases/latest)**

[官网 / Website](https://www.changzhiai.com) · [下载 / Downloads](https://www.changzhiai.com/download) · [文档 / Documentation](https://www.changzhiai.com/docs) · [发版日记 / Changelog](https://www.changzhiai.com/docs/changelog) · [定价 / Pricing](https://www.changzhiai.com/pricing)

## 简体中文

CZAI 是由畅智（广西）云科技开发的一款 AI 智能体数字员工，提供统一的 Windows 桌面客户端。

通过精选组合，将任务目标、业务流程、行业规则、人工确认与交付验收组织为可维护的工作方案。项目上下文记忆、任务协作、文档与表格辅助、浏览器与桌面操作，以及经授权的应用连接器，为任务执行提供支持。实际可用能力取决于已配置的模型、组件、应用授权和会员权益；组合中的流程说明仍需按具体业务验证。

### 下载与安装

1. 打开[最新正式版本](https://github.com/metahuan/czai-releases/releases/latest)，在 **Assets** 中选择 `CZAI-Generic_<版本>_x64-setup.exe`。
2. 保存工作并退出 CZAI，备份重要本地资料，再运行安装程序。
3. 按[入门文档](https://www.changzhiai.com/docs)配置模型、工作区和所需应用授权。

每个正式版本同时提供 `.exe.sha256` 文件。Windows PowerShell 校验命令：

```powershell
Get-FileHash .\CZAI-Generic_<版本>_x64-setup.exe -Algorithm SHA256
```

本仓库提供公开安装包、校验文件和更新说明。GitHub 自动生成的 **Source code** 压缩包包含下载说明与公开发布工具；安装客户端请选择 Assets 中的 `.exe` 文件。

### 版本与帮助

- [历史版本与逐版更新](https://github.com/metahuan/czai-releases/releases)
- [从 v1.0.2 开始的发版日记](https://www.changzhiai.com/docs/changelog)
- [教程与常见问题](https://www.changzhiai.com/docs)
- [会员价格与权益](https://www.changzhiai.com/pricing)：基础版提供免费入口，精选组合及部分扩展能力按套餐开放；第三方商业组合、模型和外部应用费用按对应约定处理。
- [联系与反馈](https://www.changzhiai.com/contact)

## English

**CZAI is an AI agent digital employee developed by 畅智（广西）云科技 (Changzhi (Guangxi) Cloud Technology), delivered through one Windows desktop client.**

Curated workflow collections bring together task goals, business processes, industry rules, human confirmations and delivery acceptance criteria. Project context memory, task collaboration, document and spreadsheet assistance, browser and desktop operations, and authorized application connectors support execution. Available capabilities depend on configured models, components, application permissions and membership rights. Collection workflows require validation for their intended business use.

### Download and install

1. Open the [latest stable release](https://github.com/metahuan/czai-releases/releases/latest) and choose `CZAI-Generic_<version>_x64-setup.exe` under **Assets**.
2. Save your work, exit CZAI and back up important local data before running the installer.
3. Follow the [documentation](https://www.changzhiai.com/docs) to configure your model, workspace and application permissions. Website guides are currently in Chinese.

Each release includes an `.exe.sha256` checksum file. Verify the downloaded installer in Windows PowerShell:

```powershell
Get-FileHash .\CZAI-Generic_<version>_x64-setup.exe -Algorithm SHA256
```

This repository distributes official installers, checksums and release notes. GitHub's automatically generated **Source code** archives contain download documentation and public publishing tools; select the `.exe` asset to install the desktop application.

### Updates, plans and support

- [All releases](https://github.com/metahuan/czai-releases/releases) and [release diary starting with v1.0.2](https://www.changzhiai.com/docs/changelog).
- [Documentation and FAQs](https://www.changzhiai.com/docs) and [contact support](https://www.changzhiai.com/contact).
- [Membership plans](https://www.changzhiai.com/pricing): the Basic plan provides a free entry point. Curated collections and some extensions require an eligible plan. Third-party commercial collections, models and external services may have separate charges.

Installer naming and SHA-256 checksums are identical in both language sections.
