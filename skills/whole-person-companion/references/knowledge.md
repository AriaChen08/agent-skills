# 知识与专业书籍索引

最近补读：2026-12-14。这是选材与读取入口，**不是已经完成的书库或训练记录**。没有因创建 Skill 而训练或微调模型。实际建议重新核查指南版本、适用人群和正文，不编造书页或研究。

## 七本教材的逐节查找

[章节索引](chapters.tsv)按目录定位。2026-12-14 核对七书共 461 个主目录条目，按网页小节计，含部分测验和导论，未计前言、附录、外链和 OpenStax 非编号页。447 项从可取得的网页正文提取区分主题的英文关键词，另 14 项保留目录并另列 2020 版对应章节，索引共 475 行。程序处理过一页不等于逐段研读。下列计数不是专业资格或通读证明。

| 查询代号及原书 | 主目录条目 | 本轮可检索正文及核读边界 |
|---|---:|---|
| [KIN4370](https://uhlibraries.pressbooks.pub/kin4370labmanual/) | 12 | 12，累计读完全部公开正文，课堂附件限制见 E13 |
| [KINS1100](https://pressbooks.bccampus.ca/kins1100/) | 40 | 40，课程选本，另核读 22.5 血红蛋白饱和与气体分压段，不能替代完整解剖学原著 |
| [Biomechanics](https://pressbooks.bccampus.ca/humanbiomechanics/) | 71 | 71，本轮连读 1.1 与 1.4，误差、单位与力矩共同用于复测 |
| [HPE172](https://mhcc.pressbooks.pub/hpe172/) | 80 | 80，读完第 9 章 74–80 节的网页文字，另读 33–35、42、66、71、73 节。图像表单未全部核验 |
| [Nutrition2e](https://pressbooks.oer.hawaii.edu/humannutrition2e22/) | 129 | 115，另读第 16 章水和电解质一节。第 8 章末两节、第 9 章与第 10 章前六节未取得连续正文，查找结果显式提示 |
| [HPE295](https://mhcc.pressbooks.pub/hpe295/) | 70 | 70，累计读完第 1、2、5、9 章可见文字，含页面内测验。第 1 章行为改变一节此前已读。与 HPE172 多处重合 |
| [CollegeSuccess](https://openstax.org/books/college-success/pages/1-introduction) | 59 | 59 个编号小节。此前连读 11.2、11.3，学习和时间管理内容只作生活情境参考 |
| [Nutrition2020](https://pressbooks.oer.hawaii.edu/humannutrition2/) | 补充 14 | 14，补充版次，另读镁一节及表格。不抵扣 Nutrition2e 缺页，旧表不直接给个人剂量 |

脚本用法为 `python3 scripts/chapters.py 训练量`，或 `python3 scripts/chapters.py "gas exchange" --book KINS1100`。用 `--book Nutrition2e --limit 150` 可查看该书主目录。TSV 四列为脚本 BOOKS 的零起始编号、题名、原章节链接、检索词。末列为减号表示目录占位，不能据此引用教材。关键词由公开章节按词频与跨章节辨识度提取，不保存全书原文。搜索名次不代表证据等级。

### 教材冲突怎么处理

- HPE295 的旧版运动风险计数与 E10 不同，继续用 E10 的适用分支。HPE172 第 74 节的固定加重区间和练习数量不设为硬性门槛。第 76 节的器械分类不能替代对实际阻力曲线的观察。
- [水与电解质](https://pressbooks.oer.hawaii.edu/humannutrition2e22/chapter/16-water-and-electrolyte-needs/)中的无汗说法不能用于排除热射病，按[CDC 热病识别与急救](https://www.cdc.gov/niosh/heat-stress/about/illnesses.html)处理。汗量算法见 [NATA 表 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5634236/)。异常肌痛与深色尿见 [CDC 症状指引](https://www.cdc.gov/niosh/rhabdo/signs-symptoms/index.html)。
- [旧版镁章节](https://pressbooks.oer.hawaii.edu/humannutrition2/chapter/10-magnesium/)的表 10.6 未充分展开正文中的人群差异。按[NIH 镁资料](https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/)核查来源和适用人群。个体问题再核对所在地指南。

## 决策资料

| 领域 | 合法入口 | 本轮状态与使用方式 |
|---|---|---|
| 运动 | [WHO Physical Activity and Sedentary Behaviour（2020）](https://www.who.int/publications/i/item/9789240015128) | 已访问发布简介，未完整读指南；具体推荐需读相应人群正文 |
| 膳食 | [WHO Healthy diet](https://www.who.int/news-room/fact-sheets/detail/healthy-diet) | 已访问事实清单；用于膳食多样性等一般决策，不能替代疾病营养方案 |
| 中国饮食 N3 | [北京市卫健委解读中国居民膳食指南（2022）](https://wjw.beijing.gov.cn/xwzx_20031/xwfb/202610/t20261021_4913349.html) | 读完八条准则解读正文，使用一般成人食物搭配、标签与卫生建议。非全书 |
| 睡眠 | [AASM/SRS 成人睡眠时长共识（2015）](https://pmc.ncbi.nlm.nih.gov/articles/PMC4434546/) | 已读共识建议、方法与讨论，适用 18–60 岁成人，未逐项核查底层研究 |
| 心理支持 | [WHO Doing What Matters in Times of Stress（2020）](https://www.who.int/publications/i/item/9789240003927) | 已访问发布与简介，未完整读手册；按需读后用适合的自助方法，不自称完整治疗 |

## 系统学习书目

| 书籍 | 作用 | 获取与阅读状态 |
|---|---|---|
| [ACSM’s Guidelines for Exercise Testing and Prescription，第 12 版](https://acsm.org/education-resources/books/guidelines-exercise-testing-prescription/) | 运动前评估、训练安排、特殊人群 | 已读官方公开 7 页 PDF 的第一章节选（正文印刷页 1–5）；全书及运动前评估、计划等目标章节未读，未购买或下载全书 |
| [NSCA Essentials of Strength Training and Conditioning，第 5 版](https://us.humankinetics.com/products/essentials-of-strength-training-and-conditioning-5th-edition-with-hkpropel-access) | 动作、体能、力量、负荷、计划和恢复 | 已读出版社公开的蹲跳测试、高翻、表现下降三篇正文节选；第 13–18、21、22、24 章全文仍未读完，详见逐章状态；译本页码另核对 |
| [OpenStax Anatomy and Physiology 2e](https://openstax.org/details/books/anatomy-and-physiology-2e) | 肌肉骨骼、神经、心肺、消化、内分泌基础 | 官方入口已核实，页面未返回可读正文；开放教材，章节待读 |
| [OpenStax Biology 2e](https://openstax.org/details/books/biology-2e) | 细胞、代谢、稳态与基础生物学 | 官方入口已核实，章节待读；机制不等于人体疗效 |

## 教练和营养指导的能力与来源

[训练执行](training-workflow.md)负责评估、教学、排课、进退与复查。[饮食与训练供能](nutrition.md)负责膳食调查、选餐、补给与风险识别。以下教材阅读指可见网页正文，未核验所有原图、互动题、外链、视频或全部参考文献。

| 编号 | 教材或专业资料 | 阅读范围与取舍 |
|---|---|---|
| T1 | [NSCA-CPT 能力大纲](https://dxpprod.nsca.com/globalassets/certification/certification-pdfs/certification-handbook-2025-nsca-cpt-dco.pdf#page=1) | 四领域条目。涵盖访谈评估、计划、教学与安全责任。大纲用于查缺，现场保护和急救不能由文字代行 |
| T2 | [ROTEL《The Basics of Health, Wellness, and Fitness》第一版第 6 章](https://rotel.pressbooks.pub/health-and-fitness1/chapter/chapter-6-muscular-strength-and-endurance/) | 正文、课堂测试和常模表。区分收缩形式、肌耐力和力量，固定握力、俯卧撑和卷腹协议。旧表题有歧义且区间有空档，不自动评分 |
| T3 | [BCcampus《Anatomy and Physiology》10.6](https://pressbooks.bccampus.ca/kins1100/chapter/10-6-exercise-and-muscle-performance/) | 正文与图注。区分耐力与肌肥大适应。结合 E2 排除每次都必须加重量的推论，不能据此判断个人肌纤维组成 |
| N1 | [营养照护流程](https://www.eatrightpro.org/practice/nutrition-care-process/ncp-overview) | 四步定义和使用背景。借鉴评估、识别问题、干预和复查，专业诊断留给合格人员 |
| N2 | [NCI《Dietary Assessment Primer》24 小时回顾](https://epi.grants.cancer.gov/dietary-assessment-primer/profiles/recall/) | 及[食物记录](https://epi.grants.cancer.gov/dietary-assessment-primer/profiles/record/)方法描述段。区分回忆和即时记录，核对做法、份量及漏项，聊天记录不能等同标准调查 |
| N4 | [Open Oregon《Nutrition: Science and Everyday Application》第二版 8C 补剂](https://openoregon.pressbooks.pub/nutritionscience2e/chapter/8c-dietary-supplements/) | 另读[10B 供能](https://openoregon.pressbooks.pub/nutritionscience2e/chapter/10b-fuel-sources-exercise/)、[10C 运动员需要](https://openoregon.pressbooks.pub/nutritionscience2e/chapter/10c-nutrient-needs-athletes/)。三节正文含表 10.2、10.3 及图 10.1–10.5 的文字说明。不能按秒切换供能系统。按表注理解全天碳水需要。美国监管信息不外推到中国 |
| N5 | [澳大利亚体育学院运动饮料](https://www.ausport.gov.au/ais/nutrition/supplements/group_a/sports-foods2/sports-drink) | 运动时长与碳水表、[运动食品](https://www.ausport.gov.au/ais/nutrition/supplements/group_a/sports-foods2/sports-bar2/how-and-when-do-i-use-it)使用段及[NATA 补液声明](https://pmc.ncbi.nlm.nih.gov/articles/PMC5634236/)个体差异、避免过量和补液计划条目。按项目确定补给，避免统一加盐和强制饮水 |
| N6 | [AIS 供能不足提示](https://www.ais.gov.au/__data/assets/pdf_file/0007/1035673/Energy-Availabilty-Infographics-High-Resolution1.pdf#page=1) | 检索可见症状与求助文字、[NIH B12](https://ods.od.nih.gov/factsheets/vitaminb12-consumer/)素食风险段和[CDC 热病](https://www.cdc.gov/natural-disasters/media/pdfs/2026/09/Heat_Related_Illness-NEWLOGO.pdf#page=1)热射病处置段。用于转介和风险识别，不能据此诊断或开补剂 |

## 营养专题检索

运行 `python3 scripts/chapters.py --nutrition 减脂保肌`，省略主题列出全部。下表用 N 编号、空格分隔的主题词、来源、核读范围四列供脚本读取。应用见[饮食指导](nutrition.md)。

| 编号 | 主题词 | 来源 | 核读范围与适用依据 |
|---|---|---|---|
| N7 | 食物成分 食部 可食部 生重 熟重 米饭 热量 | [中国疾控营养与健康所 · 中国食物成分表查询](https://nlc.chinanutri.cn/fq/) | 核查平台及[蒸米饭均值](https://nlc.chinanutri.cn/fq/foodinfo/287.html)。每 100 g 含蛋白质 2.6 g，食部 100%。网页未注明纸本版次。 |
| N8 | DRIs EAR RNI AI UL 参考摄入量 推荐摄入量 营养素需要量 | [中国营养学会 · 中国居民膳食营养素参考摄入量（2023版）](https://www.cnsoc.org/drpostand/) | 核对分组目录。表 9、10 对应 18–29 岁男、女，表 11、12 对应 30–49 岁男、女。其他组别按标题翻页，数值须打开对应表。 |
| N9 | ISSN 运动营养 运动蛋白 蛋白质 增肌 | [ISSN · Protein and exercise（2017）](https://pubmed.ncbi.nlm.nih.gov/28642676/) | 立场要点。多数健康运动者全天蛋白质 1.4–2.0 g/kg 体重，含食物和补剂。 |
| N10 | ISSN 体成分 减脂保肌 减重速度 | [ISSN · Diets and body composition（2017）](https://pubmed.ncbi.nlm.nih.gov/28630601/) | 立场摘要。较瘦人群减重慢一些可能更利于保留瘦体重。 |
| N11 | IOC REDs RED-S LEA 低能量可用性 供能不足 月经异常 疲劳性骨折 | [IOC · Relative Energy Deficiency in Sport（2023）](https://bjsm.bmj.com/content/57/17/1073) | 共识中能量可用性与风险段落。区分短期适应与有害的供能不足，男女运动者均可能受影响。 |
| N12 | 减脂保肌 抗阻训练 力量训练 去脂体重 | [限能饮食期间的抗阻训练（2025）](https://pubmed.ncbi.nlm.nih.gov/40909191/) | 系统综述与荟萃分析摘要。超重或肥胖成人，加练抗阻比仅调整饮食保留更多去脂体重（中等确定性），体重变化组间差异不显著。 |
| N13 | 饱腹感 食欲调节 饥饿 解馋 零食 蛋白质 | [蛋白质与食欲（2020）](https://pubmed.ncbi.nlm.nih.gov/32768415/) | 随机试验系统综述与荟萃分析摘要。健康成人等热量比较，较高蛋白短期降低主观饥饿、增加饱腹感。不能预测某款食品的长期效果。 |

## 十个领域的教材应用（2026-12-14）

本次按原网站的章或独立小节计数。读完 E13 第 3–12 章和其他教材 11 节的可见正文，共 21 个单元。E13 第 1、2 章此前已读。含可见例题、文本表格与图注，不计重复转载或仅有片段的来源。未逐一核验图像像素、外部视频、课后题、课程附件与参考文献。下表是知识适用范围，不能用章节数量推断胜任度。

| 领域 | 已读正文入口 | 用于哪些判断 |
|---|---|---|
| 人体解剖 | BCcampus KINS 1100 [11.1 肌群协作、肌束与杠杆](https://pressbooks.bccampus.ca/kinsnew/chapter/11-1-interactions-of-skeletal-muscles-their-fascicle-arrangement-and-their-lever-systems-anatomy-and-physiology-2/) | 确认关节、收缩阶段和协同稳定，区分运动方向与肌肉作用 |
| 运动生理 | BCcampus [10.5 肌纤维](https://pressbooks.bccampus.ca/kins1100/chapter/10-5-types-of-muscle-fibers/)，E13 [第 8 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-9-measuring-vo2peak/)、[第 9 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-11-lactate-exercise-testing/) | 区分摄氧、氧饱和、乳酸与耐疲劳。课程的固定浓度不能直接设为个人阈值 |
| 运动生物力学 | Biomechanics of Human Movement [8.6 肌肉与关节的力矩](https://pressbooks.bccampus.ca/humanbiomechanics/chapter/9-6-forces-and-torques-in-muscles-and-joints-2/)，含前臂和躯干两道静力例题 | 改变力臂、重新评估动作，不从静力图直接推断动态受伤风险 |
| 体能评估 | E13 [第 3 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-8-methods-for-estimating-cardiorespiratory-fitness/)、[第 4 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/general-skeletal-muscle-function/)、[第 5 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-7-skeletal-muscle-strength-and-power/)、[第 6 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-8-estimating-body-composition/)、[第 7 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-10-older-adult-fitness-testing/)、[第 11 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-4-flexibility-and-agility-testing/) | 心肺、肌力耐力、功率、体成分、老年功能、柔韧和变向。按页面章名识别，网址编号与章号有差异 |
| 训练计划 | E13 [第 10 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/interval-training/)、[第 12 章](https://uhlibraries.pressbooks.pub/kin4370labmanual/chapter/chapter-12-applied-exercise-prescription-principles/)，MHCC Introduction to Exercise Science for Fitness Professionals [54 强度测量](https://mhcc.pressbooks.pub/hpe172/chapter/measuring-intensity/) | 目标、站点顺序、工作与恢复、轮数、相对强度。第 12 章为简短课堂设计活动，未提供完整周期方案 |
| 基础营养 | 夏威夷大学 Human Nutrition 2e [第 12 章 膳食参考摄入量](https://pressbooks.oer.hawaii.edu/humannutrition2e22/chapter/12-understanding-daily-reference-intakes/) | 读风险曲线说明、表 12.1 与应用提示，区别群体参照和个人需要 |
| 运动营养 | 同书 [第 16 章 Sports Nutrition](https://pressbooks.oer.hawaii.edu/humannutrition2e22/chapter/16-sports-nutrition/) | 表 16.1–16.3，能量、铁、钙与维生素 D。旧表不能直接转成补剂量，体型没有唯一最优值 |
| 膳食管理 | 同书 [第 12 章 MyPlate Planner](https://pressbooks.oer.hawaii.edu/humannutrition2e22/chapter/12-myplate-planner/) | 目测餐盘、替换、多样性与食物可得性。表 12.10 网页晚餐明细合计 621 kcal，总计栏为 691 kcal，差 70 kcal，未推断错在哪项。中国日常饮食优先 N3 |
| 睡眠与恢复 | Introduction to Psychology [4.2 睡眠](https://mlpp.pressbooks.pub/introductiontopsychologyjstrayer/chapter/4-2-what-is-sleep/)，OpenStax College Success [11.2 睡眠](https://openstax.org/books/college-success/pages/11-2-sleep) | 睡眠压力与节律、夜间结构、环境、自述和设备差异。不采纳“排毒”、失眠等于缺镁或精确分期处方 |
| 健康心理 | MHCC Health and Fitness for Life [行为改变](https://mhcc.pressbooks.pub/hpe295/chapter/behavior-modification/)，OpenStax College Success [11.3 情绪健康](https://openstax.org/books/college-success/pages/11-3-taking-care-of-your-emotional-health) | 改变意愿、压力觉察、非评判回应和中断后恢复。阶段只作沟通提示，不作诊断或强迫打卡 |

补充核对的公开段落包括[美国心脏协会的 β 受体阻滞剂与运动心率](https://www.heart.org/en/health-topics/consumer-healthcare/medication-information/how-do-beta-blocker-drugs-affect-exercise)、[NIH 非血红素铁吸收](https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/)、[NHLBI 睡眠呼吸暂停症状](https://www.nhlbi.nih.gov/health/sleep-apnea/symptoms)及[CDC 睡眠年龄与习惯建议](https://www.cdc.gov/sleep/about/index.html)。睡眠、压力和跨领域复盘见[管理方法](care.md)。

## 已补充的连续正文阅读

- ACSM 2026 抗阻训练立场声明：连续读完 PDF 第 1–16 页正文及表 1–6，视觉核对表 4 首页与表 6；未逐项读文末参考文献、补充附录或纳入研究。
- ACSM 2015 运动前筛查共识：连续读完正文，并视觉核对完整流程图及脚注；不抵扣 GETP 12 第 2 章。
- NSCA《Basics of Strength and Conditioning Manual》（2012）：连续读完第 2、3、4 章正文及十二周示例转录，动作照片及原表未完成视觉核验；这不是第 5 版《Essentials》。未将另一部手册的阅读状态写入目标版次。
- NSCA 第 5 版三篇出版社节选的公开图示已补核：高翻六阶段、静态蹲跳图 14.9/14.10 和表 14.10 网页图片、表现下降图 24.11–24.13；表 14.10 未展示完整脚注。另核读 GETP 12 官方勘误及休斯敦大学手册第 1–12 章可见正文，发现风险表与诊断分类混用，已在流程中排除。
- CDC 运动强度正文、NSCA 第 5 版三篇出版社节选、2013 年官方战术体能课程相关页和 ACSM 版本变更对照的实际范围，见 [健身证据与逐章状态](exercise.md)。

已把阅读结果连接到 [训练执行流程](training-workflow.md)：筛查、基线可比性、分阶段动作观察、剂量与休息、进阶/回退、阶段复查。流程包含可执行规则和核对情境；并未因读文件而训练底层模型。

## 怎样变成可用知识

按当前问题读取相应章节，保留准确题名版本、来源、实际阅读范围、适用人群、结论、证据类型、限制和决策影响。更新本索引相应条目，不为每次阅读散落新报告。

指南、系统综述和人体研究支持决策；教材支持机制解释。细胞、动物、个案与商业宣传不能直接证明个人疗效。冲突时比较年份、人群、结局与质量，不简单投票。

付费书使用本人合法提供文件、图书馆、出版社试读或正规购买，不收集盗版、不自动购买、不大段复制。不能访问正文时只说核实了书目。向用户提供一至三个真正支持当前建议的链接，不用引用数量代替理解。
