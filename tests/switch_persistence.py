#!/usr/bin/env python3
from pathlib import Path
import plistlib
r=Path(__file__).parents[1]
s=(r/"sbcpuprefs/SBCPUPrefsRootListController.m").read_text()
p=(r/"sbcpuprefs/Resources/Root.plist").read_bytes()
items=plistlib.loads(p)["items"]
keys={x.get("key"):x for x in items if x.get("key")}
assert "system120HzEnabled" not in keys
assert "respringPreserveNativeUnlockEnabled" in keys
assert "CFPreferencesSetValue" in s and "kCFPreferencesCurrentUser" in s
print("retained preference mappings: PASS")
