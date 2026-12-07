# Grad Admissions Fit｜留学定校·项目匹配

**One university. Your background. A shortlist you can explain.**

想申一所学校，却不知道该选哪些项目？告诉 Codex 你的背景和目标院校，它会从学校官网找项目，把能申什么、匹配在哪、难度有多大分开回答。

**[Quick start / 快速开始](#quick-start--快速开始)** · **[Georgia Tech demo / 示例](#sample-output--示例)** · **[Scoring rubric / 评分口径](.agents/skills/grad-admissions-fit/references/rubric.md)**

### What you get / 你会拿到什么

- **A university-wide search within your scope.** 从官方目录和院系页面找同方向、相邻方向和容易漏掉的跨院项目，说明为什么纳入或排除。
- **A shortlist you can act on.** 项目、保底／匹配／冲刺／彩票，以及根据公开证据估计的个人录取概率。没有可靠依据就标「暂无可靠估计」。
- **A decision you can revisit.** 固定评分口径；同一份证据快照可复算。保存两次输入，即可对比项目增减、评分依据和档位变化。

### Quick start / 快速开始

Clone or download this repository and open its root in Codex. Codex discovers the included repository-local skill. Python 3.9+ runs the scorer; a web-enabled Codex session is needed for fresh research. No API key or social-media connector is required.

**中文**

> 用 $grad-admissions-fit 帮我筛一遍佐治亚理工的线下硕士。我是机械工程本科，GPA 3.66/4，学过微积分、线代、概率和 Python，做过仿真及图像分类项目。目标是计算建模和应用机器学习。给我项目名、申请档位和估计录取概率，并附主要官方依据。

**English**

> Use $grad-admissions-fit to scan Georgia Tech's on-campus master's programs. I'm a mechanical engineering student with a 3.66/4.0 GPA, math and programming coursework, and projects in simulation and image classification. I want computational modeling and applied ML. Show each program, its application tier, and my estimated chance of admission, with key official sources.

For a sharper answer, add your intake, original GPA scale, relevant courses and grades, test section scores, project ownership, career goals, and hard constraints. Don't put identifiable application files in a public repository.

### Sample output / 示例

**目标院校：** 佐治亚理工（Georgia Tech），Fall 2027 线下硕士。

**申请人背景（虚构）：** 机械工程本科，GPA 3.66/4.00，修过微积分、线性代数和概率，使用过 Python、C++，做过数值仿真和医学图像分类项目。读研想做计算建模和应用机器学习。示例假定标化和语言材料满足所列项目要求。

| 项目 / Program | 档位 / Tier | 估计录取概率 / Estimated chance |
| --- | --- | --- |
| MS Computational Science and Engineering | 冲刺 / Reach | 20–40% |
| MS Analytics | 冲刺 / Reach | 15–30% |
| MS Operations Research | 冲刺（暂定） / Provisional reach | 暂无可靠估计 / Not enough evidence |

**免责声明：** 上表的数字和判断仅演示输出格式，并非对佐治亚理工的实际估计。正式报告里的概率是在满足申请要求前提下、根据公开证据给出的个人判断区间，**不是学校公布的整体录取率，也不是录取保证**。官方证据不足时宁可不报数字，社媒案例不能充当录取率或个人概率依据。

### Reproduce / 复算与测试

```sh
python3 .agents/skills/grad-admissions-fit/scripts/score.py examples/georgia-tech.json
python3 -m unittest discover -s tests -v
```

The [regression fixture](examples/georgia-tech.json) leaves some applicant requirements unverified and does not generate the mock percentages above. To audit a changed recommendation, run `compare.py` from the same scripts folder with the previous and current JSON files. Keep both files in an ignored local directory such as `private/`.

The agent still interprets the applicant and the sources. The offline scorer makes validation, calculation, ranking, and rating rules repeatable **for the same inputs**; it cannot guarantee that independent research runs find the same facts. Report stale or conflicting sources via GitHub Issues using public URLs and a synthetic profile.

Licensed under [MIT](LICENSE).

**Search keywords:** graduate admissions, grad school shortlist, master's program fit, admissions profile, Codex skill, 留学选校, 定校定项目, 研究生申请, 录取画像, 冲刺匹配。
