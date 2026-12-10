# Obsidian Skills 中文化档案

同步上游后先读本档案，再处理新增或变更内容。

## 项目定位

- 上游项目：`kepano/obsidian-skills`
- 中文 fork：`oldwinter/obsidian-skills`
- 当前同步上游 commit：`9c9560a870fd490b0e1a847f2c8401a50e2d931d`
- 主要安装面：Claude Code、ChatGPT/Codex、Antigravity、Cursor、Hermes、Kiro、Muse、Grok Bot、skills CLI
- 中文 runtime 入口：`plugins/obsidian/skills/*/SKILL.md`（当前 7 个：obsidian-markdown、obsidian-bases、json-canvas、obsidian-cli、obsidian-headless、defuddle、knap）

## 中文化目标

让中文用户可以直接使用 Obsidian Flavored Markdown、Bases、JSON Canvas、Obsidian CLI、Obsidian Headless、Defuddle 和 Knap skill。wikilink、embed、callout、property、filter、formula、CLI 参数、JSON Canvas schema、URL 和文件扩展名保持原样；每个 runtime 入口的中文导读与技术正文共同生效。

## 安装与交付

```text
/plugin marketplace add oldwinter/obsidian-skills
/plugin install obsidian@obsidian-skills
```

或运行：

```bash
npx skills add https://github.com/oldwinter/obsidian-skills --full-depth
```

安装后 runtime 实际读取中文 fork 的 `plugins/obsidian/skills/*/SKILL.md`。上游官方目录链接仍指向英文上游，不是本 fork 的交付入口。

## 翻译边界

- 翻译：每个 `SKILL.md` 的中文执行导读、README 中文安装说明和 Knap 的用户可见描述。
- 保持上游英文：技能正文、命令、参数、配置键、schema、JSON 键名、路径、URL、测试断言和插件 manifest 字段。
- 已知例外：Defuddle 的上游命令现在只教 `--md`；JSON Canvas ID 按上游要求使用 16 位十六进制字符串；颜色示例保留上游的 `#FF0000`。插件关键词额外列出每个 runtime skill 名称，供中文目录校验使用。

## 同步后检查

- `git diff --check`
- `rg -n '^(<<<<<<<|=======|>>>>>>>)$' .`
- Claude marketplace/plugin JSON 校验：每个 `plugins/obsidian/skills/<name>/` 必须出现在插件 `plugin.json` 与根 `marketplace.json` 的 description 或 keywords
- 翻译档案与 README 的 skill 名单、数量必须与 `plugins/obsidian/skills/` 目录一致，不要再写过时的固定个数
- `python3 -m unittest discover -s tests -p 'test_*.py' -v`
- 全部 runtime skill 的 frontmatter、内部 references 和 schema 示例保持可解析
