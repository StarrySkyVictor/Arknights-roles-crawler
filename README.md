# 🎯 明日方舟干员数据爬取脚本（Playwright版）

本项目使用 [Playwright](https://playwright.dev/python/) 实现自动化爬取 [PRTS Wiki](https://prts.wiki/w/干员一览) 中的干员数据，并将结果保存为结构化数据（例如 Pandas DataFrame），以六星干员为例。

---

## 🚀 功能介绍

- 自动打开 PRTS 干员页面  
- 自动选择过滤条件  
- 自动识别干员数量（`class="long-container"` 元素数）  
- 提取干员基本信息（姓名、职业、种族、生命值、攻击、防御、获取方式、标签等）  
- 输出为 `DataFrame`，可进一步保存为 `.xlsx` 文件

---

## 📦 环境配置

### 1️⃣ 安装依赖

```bash
pip install playwright pandas
