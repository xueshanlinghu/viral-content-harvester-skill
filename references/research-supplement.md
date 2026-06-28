# 选题补充搜索

## 目标

选题确认后，不要立刻生成平台文案。先生成选题卡，再围绕已确认选题做一次互联网补充搜索，找到更多来源、事实、观点和可写角度，再让用户确认补充资料。

这个阶段解决的问题是：热点日报只提供线索，文章需要更完整的信息支撑。

## 依赖

使用 tavily-search skill 做搜索。参考：https://github.com/tavily-ai/skills/blob/main/skills/tavily-search/SKILL.md

如果 Tavily 搜索能力不可用，先安装：

```text
安装 skill：https://raw.githubusercontent.com/tavily-ai/skills/main/skills/tavily-search/SKILL.md
```

Tavily API Key 使用 `.env` 保存。复制当前 skill 目录的 `.env.example` 为 `.env`，写入：

```text
TAVILY_API_KEY=你的 Tavily API Key
```

API Key 获取地址：https://app.tavily.com/home

## 运行前检查

开始搜索前必须检查：

- 当前 skill 目录是否存在 `.env`
- `.env` 中是否存在 `TAVILY_API_KEY`
- `TAVILY_API_KEY` 的值是否非空

如果任一条件不满足，停止当前阶段，提醒用户：

```text
请先复制 .env.example 为 .env，并在 .env 中填写 TAVILY_API_KEY。
Tavily API Key 获取地址：https://app.tavily.com/home
```

不要在缺少 key 的情况下继续搜索，也不要改用其他搜索方式。

## 搜索流程

### 生成搜索词

根据选题生成 3 到 5 个搜索词：

- 中文关键词
- 英文关键词
- 官方来源关键词
- 竞品或相关产品关键词
- 用户关心的问题关键词

例子：选题是 GPT-5.6 Sol 预览，可以搜索：

- `GPT-5.6 Sol OpenAI preview`
- `OpenAI GPT-5.6 Sol`
- `GPT-5.6 Sol model release`
- `OpenAI new model preview`
- `GPT-5.6 Sol 中文 解读`

### 搜索来源选择

优先选择：

- 官方博客
- 官方文档
- GitHub Release
- 权威媒体
- 研究报告
- 行业博客
- 有明确作者和出处的分析文章

少用：

- 无来源的二手转述
- 标题党聚合页
- 只复制其他网站内容的页面

### 搜索结果整理

每个候选来源整理：

- 标题
- 来源名称
- 链接
- 关键摘要
- 能补充原始热点的地方
- 适合放进文章的角度

## 输出文件

在当前选题的发布包目录下生成：

```text
00-素材卡.md
00-补充资料卡.md
```

同时在选题池中生成：

```text
爆款选题卡.md
```

## 输出模板：补充资料卡

```markdown
# 补充资料卡

## 已确认选题

……

## 搜索关键词

- ……
- ……

## 关键补充来源

| 来源 | 链接 | 补充价值 |
| --- | --- | --- |
| …… | …… | …… |

## 新增事实或观点

- ……
- ……

## 可写角度补充

- ……
- ……

## 适合进入观点素材卡的素材

- ……
- ……
```

## 阶段结束

完成补充资料卡后，先返回摘要并等待用户确认。不要直接进入平台文案写作。
