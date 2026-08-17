# Hardware Interview Coach

面向电子硬件岗位的 Codex Skill，用于面试准备、文字复盘、项目深挖、模拟追问、技术回答评价、薄弱点管理和复习计划生成。

它不会替你编造项目经历，也不提供面试中的实时代答。所有评价会尽量区分：技术原理错误、计算错误、工程遗漏、项目证据不足和表达问题。

## 能力范围

覆盖以下电子硬件方向：

- 模拟电路与电路基础
- 数字电路与常见接口
- 电源电子与电源树
- MCU 与嵌入式硬件
- PCB、信号完整性与电源完整性
- EMC、ESD、接地与保护
- 射频、无线与天线
- FPGA 与数字逻辑
- 半导体器件与元器件选型
- 测试、测量与硬件调试
- 生产、可靠性与认证
- 系统架构、需求分解与工程权衡

Skill 会根据问题按需加载相关领域，不会在每次对话中同时加载全部知识模块。

## 适用平台

独立 Skill 可在支持本地 Skill 的 Codex 桌面端、Codex CLI 和 IDE 扩展中使用。Codex 支持显式调用和根据 Skill 描述自动触发。详见 [OpenAI 官方 Skill 文档](https://learn.chatgpt.com/docs/build-skills)。

本仓库当前按“独立 Skill”发布，适合 GitHub 分享、个人安装和团队仓库使用。如果未来希望通过统一目录面向更多 ChatGPT/Codex 用户分发，官方建议再将 Skill 封装为 Plugin；这不会改变当前核心工作流。

## 安装

### 方法一：使用 Skill Installer

仓库发布到 GitHub 后，在 Codex 中输入：

```text
使用 $skill-installer 安装：
https://github.com/yyq0822/Hardware-Interview-Coach/tree/main/hardware-interview-coach
```

该地址指向本仓库中的 Skill 子目录。

### 方法二：个人手动安装

```bash
git clone https://github.com/yyq0822/Hardware-Interview-Coach.git /tmp/hardware-interview-coach-repo
mkdir -p ~/.agents/skills
cp -R /tmp/hardware-interview-coach-repo/hardware-interview-coach ~/.agents/skills/
```

`~/.agents/skills` 是官方文档推荐的用户级 Skill 目录。Codex 通常会自动发现新 Skill；如果没有出现，重启 Codex。

### 方法三：仅在某个项目中使用

在目标 Git 仓库根目录执行：

```bash
mkdir -p .agents/skills
cp -R /path/to/hardware-interview-coach .agents/skills/
```

项目中的 Codex 会从当前目录向仓库根目录扫描 `.agents/skills`。

## 如何调用

### 显式调用

推荐在重要任务中明确写出 Skill 名称：

```text
使用 $hardware-interview-coach 根据我的简历建立电子硬件面试档案。
```

在 Codex CLI 或 IDE 中，也可以输入 `/skills` 查看 Skill，或输入 `$` 选择它。

### 自动触发

当请求明确涉及硬件面试、硬件简历分析、PCB、电源、模拟电路、MCU、射频、FPGA、EMC 或硬件调试复盘时，Codex也可能自动选择本 Skill。

如果希望稳定使用指定流程，仍建议显式写出 `$hardware-interview-coach`。

## 推荐的首次使用流程

### 第一步：选择个人数据工作目录

进入一个只用于个人求职资料的目录，再告诉 Agent：

```text
使用 $hardware-interview-coach。
请在当前目录初始化我的个人面试档案。
简历文件是 /绝对路径/我的简历.pdf。
创建任何文件前先告诉我将写入哪些内容。
```

在获得授权后，Skill 会把结构化数据放在当前工作目录的 `.interview-coach/` 中，而不是写入 Skill 安装目录。

### 第二步：核对项目事实

```text
请根据简历整理我的硬件项目事实。
把内容分成：已证实事实、尚未证实的表述、需要我补充的信息。
不要推测我没有提供的技术参数和个人贡献。
```

建议优先补充：

- 自己负责的具体部分
- 系统框图和关键器件
- 输入、输出、速率、电流、功耗等边界条件
- 器件或拓扑选型依据
- PCB 层叠和关键布局约束
- 实际遇到的故障及排查过程
- 使用的测试仪器、测点和测试条件
- 项目结果及其测量依据

### 第三步：添加目标岗位

```text
使用 $hardware-interview-coach 分析下面的硬件工程师 JD。
结合我的面试档案找出强匹配、部分匹配、缺失和未知能力，
然后生成未来三天的准备计划。

JD：
……
```

## 七种使用模式

### 1. 简历与项目档案

```text
使用 $hardware-interview-coach 分析我的简历。
提取硬件技能、芯片、接口、仪器、项目经历和量化成果，
并找出最容易被面试官深入追问的五处内容。
```

### 2. 面试前准备

```text
使用 $hardware-interview-coach，结合这份 JD 和我的简历，
预测技术一面最可能出现的 15 个问题。
按基础原理、设计、计算、调试和项目深挖分类。
```

### 3. 面试后文字复盘

```text
使用 $hardware-interview-coach 复盘下面的面试总结。
先拆分问题、回答和追问，让我确认后再做完整分析。
分析结束后生成薄弱点和可执行的复习任务。

面试总结：
……
```

推荐的记录格式：

```text
公司/岗位：
日期/轮次：

面试问题：
我的回答：
面试官追问：
我的补充回答：
我认为没答好的地方：

整体感受：
```

不按模板填写也可以，Skill 会尝试从自然语言中拆题。

### 4. 针对薄弱点复习

```text
使用 $hardware-interview-coach，根据我最近的面试记录，
安排一份 90 分钟复习计划。
优先处理重复出现、与当前岗位高度相关的问题。
每项任务必须包含完成标准。
```

### 5. 模拟面试

```text
使用 $hardware-interview-coach 对我进行一次 30 分钟模拟面试。
目标是初中级电子硬件工程师，重点考察电源、PCB 和调试。
一次只问一道题，不要提前告诉我答案，结束后统一评价。
```

### 6. 项目压力面试

```text
使用 $hardware-interview-coach 深挖我的 TinySDR 项目。
从需求、架构、器件选型、参数计算、原理图、PCB、调试、
测试验证、可靠性和重新设计依次追问。
重点确认哪些工作是我亲自完成的。
```

### 7. 单项知识检查

```text
使用 $hardware-interview-coach 评价我的回答是否正确：

问题：为什么高速信号跨分割平面会带来问题？
我的回答：……

请区分原理问题、工程遗漏和表达问题，并给出下一道追问。
```

## 如何保存面试记录

只在对话中复盘，不代表面试内容已经长期保存。要让 Skill 在以后查询和统计这些问题，需要明确授权它把记录写入当前工作目录的 `.interview-coach/`。

### 1. 发出保存指令

每次面试后可以直接使用：

```text
使用 $hardware-interview-coach 复盘并保存这次面试。

公司：XXX
岗位：电子硬件工程师
日期：2026-08-17
轮次：技术一面
结果：等待中
使用的简历版本：当前版本

面试总结：
……

请先拆分问题、我的回答和面试官追问，让我确认；
确认后再分析，并将原始记录和结构化结果保存到当前目录的
.interview-coach/interviews/。
```

如果只想保存题目、不进行完整评价，可以使用：

```text
使用 $hardware-interview-coach，把下面的问题保存到我的面试记录中。
只整理问题、回答、追问和所属领域，暂时不生成复习计划。

面试内容：
……
```

### 2. 确认自动拆题结果

自由文本可能混合多个问题和追问。Skill 应先展示识别结果，例如：

```text
识别到 3 道主问题：

1. 为什么选择这个 Buck？
   - 追问：电感值如何确定？
2. Buck 的 PCB 关键回路是什么？
3. 如何验证电源设计？

请确认、修改、合并或拆分后再保存。
```

确认时可以直接回复：

```text
第 1、2 题正确；第 3 题实际是两个问题，
请拆成“如何测量纹波”和“如何进行负载瞬态测试”，然后保存。
```

未经确认的自动拆题结果不应直接成为正式历史记录。

### 3. 保存位置和文件命名

建议每场面试保存两个文件：

```text
.interview-coach/interviews/
├── 2026-08-17-公司名-电子硬件工程师-技术一面.md
└── 2026-08-17-公司名-电子硬件工程师-技术一面.json
```

- Markdown 保存用户原始总结和方便阅读的复盘报告。
- JSON 保存结构化问题，供后续搜索、统计和生成复习计划。
- 新面试创建新文件，不覆盖过去的面试记录。
- 同一问题在不同面试中再次出现时，分别保存每次记录，再通过领域、主题和薄弱点关联。

### 4. 每场面试保存的内容

建议至少包含：

- 公司和岗位
- 面试日期和轮次
- 面试结果
- 使用的简历版本和 JD 引用（如果有）
- 用户提交的原始面试总结
- 每道主问题
- 用户当时的回答
- 面试官追问和补充回答
- 所属硬件领域
- 问题类型
- 用户确认状态
- 关联的薄弱点
- 关联的复习任务

结构化记录示例：

```json
{
  "id": "interview-20260817-company-round1",
  "company": "公司名称",
  "role": "电子硬件工程师",
  "date": "2026-08-17",
  "round": "技术一面",
  "result": "pending",
  "resumeVersion": "当前版本",
  "questions": [
    {
      "id": "q-001",
      "question": "为什么选择这个 Buck？",
      "answer": "因为效率高",
      "followUps": [
        {
          "question": "电感值如何确定？",
          "answer": "按照经验选择"
        }
      ],
      "domains": ["power-electronics"],
      "type": "selection",
      "sourceEvidence": "原始面试文本中的对应片段",
      "confirmed": true
    }
  ],
  "weaknessRefs": [
    "power-electronics:inductor-selection"
  ],
  "reviewTaskRefs": [
    "task-buck-inductor-calculation"
  ]
}
```

用户没有提供的信息应留空或标记为 `待补充`，不能由 Skill 自动编造。

### 5. 保存后的查询方式

```text
使用 $hardware-interview-coach，列出我所有面试中被问过的电源问题。
```

```text
找出至少出现过两次的问题或薄弱点，并按出现次数排序。
```

```text
比较最近三次面试中同类问题的回答，判断我是否有改善。
```

```text
根据所有历史记录生成一份去重后的个人硬件面试题库，
但保留每个问题出现过的公司、日期和轮次。
```

### 6. 修改或删除记录

修改时明确指定目标文件或面试信息：

```text
使用 $hardware-interview-coach，修改 2026-08-17 的技术一面记录：
第 2 题的回答应改为“……”。修改前先展示将要变更的内容。
```

删除时也应先确认准确范围：

```text
使用 $hardware-interview-coach，删除 2026-08-17 的技术一面记录。
先列出将删除的文件和受影响的薄弱点、复习任务，不要直接删除。
```

面试记录可能包含公司信息和个人经历。不要把 `.interview-coach/` 提交到公开 GitHub 仓库；本仓库的 `.gitignore` 已默认排除该目录。

## 典型输出

每道复盘题通常包含：

```text
问题 / 所属领域 / 问题类型 / 考察意图
回答摘要
技术判断 / 工程判断 / 表达判断
优点与原文证据
主要不足与原文证据
待确认事实
改进回答框架
建议追问
复习任务与完成标准
```

Skill 不会因为缺少参数而编造完整项目答案。缺失内容会显示为：

```text
[待补充：输入电压范围]
[待补充：最大负载电流]
[待补充：测试条件和测量方法]
```

## 个人数据结构

用户授权保存后，个人数据默认位于工作目录：

```text
.interview-coach/
├── profile/
│   ├── resume-structured.json
│   ├── project-facts.json
│   └── target-roles.json
├── jobs/
├── interviews/
├── weaknesses/
│   └── weaknesses.json
├── reviews/
│   ├── tasks.json
│   └── index.md
└── answer-library/
```

`.interview-coach/` 可能包含敏感的简历和面试信息。本仓库已经在 `.gitignore` 中排除该目录，但发布前仍应运行 `git status`，确认没有个人数据被提交。

## 附带脚本

这些脚本只依赖 Python 标准库，属于可选的确定性工具。

### 校验个人记录

```bash
python3 hardware-interview-coach/scripts/validate_records.py \
  --root /path/to/workspace/.interview-coach
```

### 合并一个已确认的薄弱点事件

```bash
python3 hardware-interview-coach/scripts/update_weaknesses.py \
  --store /path/to/workspace/.interview-coach/weaknesses/weaknesses.json \
  --event /path/to/confirmed-weakness-event.json
```

### 重新生成复习索引

```bash
python3 hardware-interview-coach/scripts/generate_review_index.py \
  --root /path/to/workspace/.interview-coach
```

一般情况下不需要手动运行这些脚本，Agent 会在获得文件写入授权后按需调用。

## 隐私与使用边界

- 不要把真实简历、面试记录、API Key 或公司保密资料提交到公开仓库。
- 使用外部模型服务时，必要的文本可能会发送给相应服务；请根据自己的隐私要求选择环境。
- Skill 不应把“团队完成”改写成“个人完成”。
- 未提供的指标、芯片参数和测试结果只能作为待补充信息。
- 本 Skill 用于面试前准备和面试后复盘，不用于面试中的隐蔽实时辅助。

## 仓库结构

```text
hardware-interview-coach/
├── README.md
├── .gitignore
└── hardware-interview-coach/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    ├── assets/
    └── scripts/
```

README 等发布文档位于仓库根目录，不混入运行时 Skill 文件夹。

## 发布到 GitHub

创建空的 GitHub 仓库后，在本目录执行：

```bash
git init
git add README.md .gitignore hardware-interview-coach
git commit -m "Initial release of hardware interview coach skill"
git branch -M main
git remote add origin https://github.com/yyq0822/Hardware-Interview-Coach.git
git push -u origin main
```

发布前检查：

1. 用 `git status` 和 `git diff --cached` 检查提交内容。
2. 确认没有 `.interview-coach/`、简历、JD 或面试记录。
3. 选择并添加合适的开源许可证；当前目录未预设许可证。
4. 在新的 Codex 环境中从 GitHub 安装并做一次复盘测试。

## 常见问题

### Skill 没有自动出现怎么办？

先输入 `/skills` 或 `$hardware-interview-coach` 检查。如果仍未出现，确认目录中直接包含 `SKILL.md`，然后重启 Codex。

### 为什么没有直接给出完整的项目答案？

Skill 会把个人项目中的未知信息标为待补充，避免生成不真实的经历和数据。补充实际参数后，再让它生成最终回答。

### 可以只练一个方向吗？

可以。例如指定“只进行电源与模拟电路模拟面试”，Skill 只会加载相关领域参考。

### 可以用于非硬件岗位吗？

它可以处理硬件相关的嵌入式、FPGA 和系统岗位，但不适合作为纯软件算法或通用求职面试 Skill。
