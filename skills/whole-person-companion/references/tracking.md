# 记录与隐私

默认不保存个人健康信息。对话、Health 连接、本地日志、心理长期记忆、自动化提醒各有范围，不互相替代授权。

选择本地记录后，先明确字段、日期范围、用途和位置，展示拟保存内容；明确同意后才执行 `consent on`，其后按约定保存，不反复确认同样授权。超范围信息仍需确认。心理长期记忆保持逐条确认。

默认目录：macOS 为 `~/Library/Application Support/WholePersonCompanion/health.sqlite3`，其他系统为 `~/.local/share/whole-person-companion/health.sqlite3`。状态/查询不会创建目录。新建专用目录权限 0700、数据库 0600，**未加密**；自定义路径不改现有父目录权限。备份、云盘、聊天和终端可能留有副本，删除本库不等于删除这些副本。

不要把健康信息放进 Skill、README、ClearProject 任务或快照、Git、测试。测试仅合成数据及临时目录。隐私 JSON 经 stdin 输入，不放命令参数。`--store` 仅用于本人选定位置或隔离测试，不悄悄改到项目中。

## 命令

在 Skill 目录下运行，或使用脚本绝对路径：

```sh
python3 scripts/health_log.py status
python3 scripts/health_log.py consent on
python3 scripts/health_log.py put --date YYYY-MM-DD < /本人确认的输入.json
python3 scripts/health_log.py list --start YYYY-MM-DD --end YYYY-MM-DD
python3 scripts/health_log.py summary --start YYYY-MM-DD --end YYYY-MM-DD
python3 scripts/health_log.py delete --date YYYY-MM-DD
python3 scripts/health_log.py consent off
python3 scripts/health_log.py purge
```

输入结构示意（非本人数据）：

```json
{"timezone":"Asia/Shanghai","source":"self-report","sleep_hours":7.5,"exercise_minutes":30,"energy":3}
```

必填有效 IANA `timezone` 与 `source`。可选：`sleep_hours` 0–24、`exercise_minutes` 0–1440、`steps` 非负整数、`weight_kg` 正数、`energy`/`mood`/`stress` 1–5 整数、`nutrition_note`/`training_note` 简短原话；`observed_at` 可为带偏移 ISO 时间。缺失是未知，不填零。source 标签由本人或工具给出，程序不验证真实性。

每日一条确认后的快照；再次 `put` **替换整日内容**，不是追加、合并或去重。更正前读旧值，展示合并后的完整记录，保留仍有效字段。可用 `field_sources` 为实际存在的数值或文字字段标注来源；餐食和运动各自保留来源。工具不保存每个字段的原始采样序列或完整多源沿革，不当作原始医疗数据库；复杂源数据继续在 Health 中查询。

`summary` 含首尾日期，输出记录天数和逐项样本数/均值，不诊断、不推断因果、不定热量目标。每次查询最多 366 天。

`consent off` 停止写入但保留旧数据，仍能按要求查看删除；`delete` 删除指定日；`purge` 删除数据库、SQLite 日志文件与同意状态，再写必须重启授权。完整删除前停止其他本工具写入进程，不并行执行 purge 与写入。不承诺安全擦除硬盘、备份或对话。成功后才告知完成。

复盘先回应眼下困难，可选睡眠、精力、饮食感受、运动与压力；能从获准来源读到的不用重复问。拒绝保存不影响支持；记录增加焦虑时减少频率、改文字或停止，不追求连续天数。


## 扩展记录字段

本地工具已支持以下字段；支持保存不代表已从手表同步。只保存本人已授权的类别，不为填满表格扩大读取范围。

| 内容 | 字段与约定 |
|---|---|
| 餐食 `meals` | 非空列表，每条必填 `description`（含食物与份量描述）、`source`、`estimated` 布尔值；可选带偏移 ISO `time`、`note`、`energy_kcal`、`protein_g`、`carbohydrate_g`、`fat_g`、`fiber_g` |
| 运动 `workouts` | 非空列表，每条必填 `type`、`source`、`duration_minutes`；可选带偏移 ISO `time`、`note`、`distance_km`、`active_energy_kcal` |
| 心率与恢复 | `resting_heart_rate_bpm`、`hrv_sdnn_ms`；HRV 明确使用 SDNN 毫秒，不能混入 RMSSD 或厂商恢复评分 |
| 夜间指标 | `respiratory_rate_per_min`、`oxygen_saturation_percent`（0–100 百分数）、`wrist_temperature_deviation_c`（相对基线摄氏度变化，可为负；不是体温） |
| 活动 | `active_energy_kcal`、`resting_energy_kcal`、`distance_km`、`stand_minutes`（分钟，不是站立小时/圆环小时数） |
| 心肺适能 | `vo2_max_ml_kg_min`，来自符合条件的设备估计，不是实验室直接测量 |
| 字段来源 | `field_sources` 将本条实际存在的数值/文字字段映射到简短来源标签；无标签时回退到本条 `source` |

每日数值含义须统一：能量/距离/活动时间为本地日去重累计；静息心率、心肺适能采用来源给出的当日代表值；HRV、呼吸频率、血氧、温度变化使用明确窗口的来源汇总。无法确认汇总语义时不写入日数值，保留在 Health 中查询。窗口和观察时间按工具结果解释，不能将单个采样伪装成全日平均。

`summary` 的各项 mean 是已记录每日快照的等权均值，不是原始样本按时长加权结果。餐食和运动仅统计条目数，不将不完整餐食自动求全天总摄入，也不把运动条目与手表全天消耗相加。更正或追加一餐时先读取整日快照，再保留已有餐食、运动及仍有效指标后替换，不能把当天其他记录覆盖掉。

睡眠分期、睡眠区间、心率采样与心电原始序列目前通过 Health 按需读取，本地库未提供对应专门结构；本版也未实现自动采集或后台同步。
