# 5.09+mem7 — Insulation integration removal

基线：`829c7e3862df88f6c274359bb0f82a6825f3971c`（mem6）。本分支只移除 Insulation 0.1.38.1 集成：随包 payload（`insulation.dylib`、注入 plist、InsulationCC、`insulationctl`）、对应 Makefile staging、根偏好中的 Insulation 开关/CPU 模式、专属偏好读写/通知/模式弹窗，以及仅用于证明该集成的测试和说明。包版本更新为 `5.09+mem7`。

明确保留：电池温度采样与显示、纯文字/浮窗/状态栏温度选项、智能热停充电策略及温度阈值、充电控制、session thermal statistics、其他温度界面和提示。以上实现不在此变更差异中。

验证由 CI workflow 完成 Rootless 与 RootHide 构建、包内容和偏好导航检查、Mach-O slices、CodeDirectory page hashes 与 SHA256。此文档不代表 CI 或发布包验证已通过；只在 CI 成功后填写交付信息。
