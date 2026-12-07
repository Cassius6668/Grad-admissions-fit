# Grad Admissions Fit｜留学定校·项目匹配

**One university. Your background. A shortlist you can explain.**

想申一所学校，却不知道该选哪些项目？告诉 Codex 你的背景和目标院校，它会从学校官网找项目，把能申什么、匹配在哪、难度有多大分开回答。

**[Quick start / 快速开始](#quick-start--快速开始)** · **[Georgia Tech demo / 示例](#sample-output--示例)** · **[Scoring rubric / 评分口径](.agents/skills/grad-admissions-fit/references/rubric.md)**

### What you get / 你会拿到什么

- **A university-wide search within your scope.** 从官方目录和院系页面找同方向、相邻方向和容易漏掉的跨院项目，说明为什么纳入或排除。
- **A ranked, sourced shortlist.** 每个项目分别给出资格状态、匹配分或区间、冲刺/匹配定位、置信度和关键差距。
- **A decision you can revisit.** 固定评分口径；同一份证据快照可复算。保存两次输入，即可对比项目增减、评分依据和档位变化。

### Quick start / 快速开始

Clone or download this repository and open its root in Codex. Codex discovers the included repository-local skill. Python 3.9+ runs the scorer; a web-enabled Codex session is needed for fresh research. No API key or social-media connector is required.

**中文**

> 用 $grad-admissions-fit 帮我扫一遍佐治亚理工的线下硕士。我是机械工程本科，GPA 3.66/4，学过微积分、线代、概率和 Python，做过仿真及图像分类项目。目标是计算建模和应用机器学习。找出适合我的项目，逐项给匹配分、录取定位、官方证据和最大短板。

**English**

> Use $grad-admissions-fit to scan Georgia Tech's on-campus master's programs. I'm a mechanical engineering student with a 3.66/4.0 GPA, math and programming coursework, and projects in simulation and image classification. I want computational modeling and applied ML. Rank the options and explain my eligibility, fit, and biggest gaps.

For a sharper answer, add your intake, original GPA scale, relevant courses and grades, test section scores, project ownership, career goals, and hard constraints. Don't put identifiable application files in a public repository.

### Sample output / 示例

Excerpt from the [fictional Georgia Tech demo](examples/georgia-tech.json); not a real applicant assessment or a complete catalog scan.

| Program | Fit / 100 | Eligibility | Admissions assessment |
| --- | ---: | --- | --- |
| Computational Science and Engineering | 81.25 | English evidence pending | Eligibility pending |
| Analytics | 75 | Test/English evidence pending | Eligibility pending |
| Operations Research | 61.25 | Test/English evidence pending | Eligibility pending |

**81.25 is a rubric score, not an 81.25% chance of admission.** Official cohort evidence carries the weight. Xiaohongshu, Zhihu, 一亩三分地, Reddit, and GradCafe reports can illustrate a pathway, not establish a cutoff. Missing evidence stays missing.

### Reproduce / 复算与测试

```sh
python3 .agents/skills/grad-admissions-fit/scripts/score.py examples/georgia-tech.json
python3 -m unittest discover -s tests -v
```

To audit a changed recommendation, run `compare.py` from the same scripts folder with the previous and current JSON files. Keep both files in an ignored local directory such as `private/`.

The agent still interprets the applicant and the sources. The offline scorer makes validation, calculation, ranking, and rating rules repeatable **for the same inputs**; it cannot guarantee that independent research runs find the same facts. Report stale or conflicting sources via GitHub Issues using public URLs and a synthetic profile.

Licensed under [MIT](LICENSE).

**Search keywords:** graduate admissions, grad school shortlist, master's program fit, admissions profile, Codex skill, 留学选校, 定校定项目, 研究生申请, 录取画像, 冲刺匹配。
