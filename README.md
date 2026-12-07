# Grad Admissions Fit｜留学定校·项目匹配

**One university. Your background. A shortlist you can explain.**

想申一所学校，却不知道该选哪些项目？附上成绩单和简历，告诉 Codex 你的目标院校。它会根据你的课程、成绩和经历，从学校官网筛出值得考虑的项目。

**[Quick start / 快速开始](#quick-start--快速开始)** · **[Georgia Tech demo / 示例](#sample-output--示例)** · **[Scoring rubric / 评分口径](.agents/skills/grad-admissions-fit/references/rubric.md)**

### What you get / 你会拿到什么

1. **找到这所学校适合你的项目。** 根据你的成绩单、简历和目标方向，筛查学校的官方项目目录，列出申请范围内符合你背景的项目，说明它们为什么适合你，以及有没有先修课等硬门槛。<br>Find programs at your target university that fit your background and goals, including options you might have missed.
2. **知道哪些值得申、哪些值得冲。** 结合学校公布的要求和公开录取数据，把项目分成**保底、匹配、冲刺、彩票**，帮你决定申请名额怎么分配。有可靠依据时给出个人录取概率区间，资料不足就直说。<br>Build your shortlist by sorting programs into safety, match, reach, and lottery tiers, with estimated admission chances when the evidence supports them.

### Quick start / 快速开始

Clone or download this repository and open its root in Codex. Codex discovers the included repository-local skill. Python 3.9+ runs the scorer; a web-enabled Codex session is needed for fresh research. No API key or social-media connector is required.

#### Materials / 先准备材料

**完整评估必附成绩单和简历，已出分的语言考试也请附成绩报告。** 附件只放在当前 Codex 对话，不要提交到公开仓库。可遮盖姓名、学号、证件号和联系方式，保留学校、专业、课程及分数。

| 类别 / Category | 提交什么 / What to provide |
| --- | --- |
| **硬背景 / Academic background & test scores** | 附学校成绩单，强烈建议包含**课程名称、各科成绩、累计 GPA／平均分和原始分制**。提供学校、专业、学位和毕业时间；TOEFL／IELTS 填总分和单项，已出分附报告。GRE **可选**，已考可填单项并附报告；未考、待出分或符合豁免条件请注明。<br>Attach your transcript, preferably with **course titles, individual grades, cumulative GPA or average, and original grading scale**. State your institution, major, degree and graduation date. Give English test totals and subscores and attach the score report when available. GRE is optional; include section scores if taken. Mark pending, not taken, or exempt as applicable. |
| **软背景 / Research & experience** | 附简历（CV／résumé），在简历集中写清**科研与项目、实习与工作、论文发表、竞赛与奖项**。优先写你负责什么、用了什么方法、做出了什么结果；没有的项目可标「无」。<br>Attach a CV covering **research and projects, internships and work, publications, and competitions or awards**. Highlight your role, methods and outcomes. Say “none” where applicable. |
| **可选补充 / Optional context** | 可附一份 SOP 或 PS，帮助模型理解申请动机、转专业逻辑和职业目标；不用于替代成绩单或简历。<br>Optionally attach one SOP or personal statement to explain motivation, a field change, or career goals. It does not replace the transcript or CV. |

#### Prompt templates / 提示词模板

**中文**

```text
用 $grad-admissions-fit 评估我适合申请这所大学的哪些项目，并先阅读附件。

目标院校：[学校全名，例如 Georgia Tech]
入学季及范围：[例如 Fall 2027，线下硕士]
目标方向及限制：[方向、职业目标；预算／学制等硬性限制，没有则写无]

硬背景
- 本科院校／专业／学位／毕业时间：[填写]
- 累计 GPA 或平均分／原始分制：[填写，如 3.66/4.00]
- 成绩单：[附件名]；相关课程及成绩：[填写或注明见成绩单]
- 语言成绩：[考试、总分和单项、附件名；或未考／待出分／豁免]
- GRE（可选）：[总分、单项、附件名；或未提供]

软背景
- 个人简历：[附件名]
- 科研、项目、实习、论文、竞赛及奖项：[见简历；简历未覆盖的内容在此补充]
- SOP／PS（可选）：[附件名，或无]

输出：项目｜申请档位｜估计个人录取概率，并附主要官方依据。
```

**English**

```text
Use $grad-admissions-fit to find suitable programs at this university.
Read the attached materials first.

Target university: [full name, e.g. Georgia Tech]
Intake and scope: [e.g. Fall 2027, on-campus master's]
Target fields and constraints: [interests, career goals, budget or duration limits]

Academic background and test scores
- Undergraduate institution / major / degree / graduation date: [fill in]
- Cumulative GPA or average / original grading scale: [e.g. 3.66/4.00]
- Transcript: [filename]; relevant courses and grades: [list or refer to transcript]
- English test: [test, total and subscores, filename; or pending / not taken / exempt]
- GRE (optional): [total, section scores, filename; or not provided]

Research and experience
- CV / resume: [filename]
- Research, projects, internships, publications and awards: [see CV; add omissions here]
- SOP or personal statement (optional): [filename or none]

Output: Program | Application tier | Estimated personal admission chance.
Include the main official sources.
```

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
