# 开关持久化真机修复报告（120Hz）

分支：`motionx120-experimental`。基线：`b3ddf24`。

## 证据

- 120Hz UI 与 MotionX runtime 使用同一 domain/key 和 `kCFPreferencesCurrentUser/kCFPreferencesAnyHost`，但 Root.plist 的 defaults 元数据可能导致旧值覆盖。
- `getPreferenceValue:` 对未处理键返回 `nil`，会使 PSSwitch 重载时退回默认假状态。

## 修复与验证

- 移除 120Hz Root.plist 的 `defaults` 元数据，避免 view reload/default domain 回写覆盖权威存储。
- Root controller 未处理键 getter 改为返回 specifier default 或 `@NO`。
- 保持 120Hz UI/runtime 的明确 CFPreferences scope；失败路径恢复 previous 值并提示用户。
- `python3 tests/switch_persistence.py`：PASS（当前测试只覆盖仍保留的偏好设置）。
- `git diff --check`：PASS
- 未能在 iSH 上运行 Apple Foundation/Theos 原生编译；需由 macOS CI 完成 Rootless/RootHide 构建。

## 真机诊断

若 120Hz 设置值为 true 而 runtime 为 false，分别在设置进程和 SpringBoard 用 CFPreferences 同一 current-user/any-host scope 读取 `system120HzEnabled`；检查 cfprefsd/domain host 及 SpringBoard reload 日志。此环境无法确认具体设备 daemon 是否覆盖文件。
