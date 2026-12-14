#!/usr/bin/env python3
"""Regression gate: Insulation is absent, independent thermal features remain."""
import argparse
from pathlib import Path
import plistlib

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--staged', type=Path)
args = parser.parse_args()

source = ROOT
if args.staged:
    source = args.staged
payload = source / 'InsulationPayload'
assert not payload.exists(), payload
makefile = (ROOT / 'Makefile').read_text()
assert 'InsulationPayload' not in makefile
controller = (ROOT / 'sbcpuprefs/SBCPUPrefsRootListController.m').read_text()
for token in ('Insulation', 'insulation', 'thermalPowerMode', 'thermalPreventDimmingEnabled',
              'thermalSuppressNotificationsEnabled', 'thermalDisablePocketSunlightEnabled',
              'thermalSunlightLockedEnabled', 'cpuMinPowerValue', 'thermalPuppetValue'):
    assert token not in controller, token
root = plistlib.loads((ROOT / 'sbcpuprefs/Resources/Root.plist').read_bytes())
keys = {item.get('key') for item in root['items']}
assert not keys.intersection({'thermalPowerMode', 'thermalPreventDimmingEnabled',
    'thermalSuppressNotificationsEnabled', 'thermalDisablePocketSunlightEnabled',
    'thermalSunlightLockedEnabled', 'cpuMinPowerValue', 'thermalPuppetValue'})
# Independent battery-temperature and smart thermal stop-charge features stay present.
power = (ROOT / 'SBCPUChargePowerSource.m').read_text()
engine = (ROOT / 'SBCPUChargeEngine.m').read_text()
tweak = (ROOT / 'Tweak.xm').read_text()
assert 'read_battery_temperature' in power and 'getBatteryTemperatureInternal' in tweak
assert 'smartThermalChargeEnable' in tweak and 'gCfg.smartThermalEnabled' in engine
advanced = plistlib.loads((ROOT / 'sbcpuprefs/Resources/Advanced.plist').read_bytes())
assert any(item.get('key') == 'showBatteryTemperature' for item in advanced['items'])
charging = plistlib.loads((ROOT / 'sbcpuprefs/Resources/ChargingLimit.plist').read_bytes())
assert any(item.get('key') == 'smartThermalChargeEnable' for item in charging['items'])
if args.staged:
    for rel in ('Library/MobileSubstrate/DynamicLibraries/insulation.dylib',
                'Library/MobileSubstrate/DynamicLibraries/insulation.plist',
                'Library/ControlCenter/Bundles/InsulationCC.bundle', 'usr/bin/insulationctl'):
        assert not (args.staged / rel).exists(), rel
print('PASS: Insulation absent; battery temperature and smart thermal charging retained')
