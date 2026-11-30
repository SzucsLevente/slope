"""Force Touch click feedback for the MacBookPro12,1 (Early 2015, 13") trackpad.

Works with the bcm5974_haptic driver (packages/bcm5974-haptic, from
Haptic-Slope).  Changes go through /usr/lib/slope/slope-haptic with pkexec
(org.slope.haptic: no password in your own session).  Light module (no GTK).
"""
import glob
import os
import subprocess

SYSFS = os.environ.get("SLOPE_HAPTIC_SYSFS", "/sys/module/bcm5974_haptic/parameters")
HELPER = "/usr/lib/slope/slope-haptic"

PRESETS = [
    ("factory", "Standard (built in)"),
    ("light", "Light"),
    ("medium", "Medium"),
    ("firm", "Firm"),
    ("off", "Off (silent clicking)"),
]
_STRENGTH = {0x0c0303: "light", 0x170606: "medium", 0x3f0606: "firm"}


def available():
    """True when the trackpad is driven by bcm5974_haptic."""
    if os.environ.get("SLOPE_HAPTIC_SYSFS"):
        return os.path.isdir(SYSFS)
    return bool(glob.glob("/sys/bus/usb/drivers/bcm5974_haptic/*:*"))


def _param(name):
    try:
        with open(os.path.join(SYSFS, name)) as f:
            return int(f.read().strip(), 0)
    except (OSError, ValueError):
        return None


def current():
    """The preset in use now (or "custom" when set by hand with ft-haptic)."""
    mode = _param("haptic_mode")
    if mode in (None, 0):
        return "factory"
    if mode == 2:
        return "off"
    return _STRENGTH.get(_param("down_param"), "custom")


def run(action, preset):
    """action: "apply" (now) or "save" (also after a restart).  Returns an
    error message, or "" when it worked."""
    argv = ["pkexec", HELPER, action, preset]
    if os.environ.get("SLOPE_HAPTIC_SYSFS"):      # tests: a fake sysfs folder, no root needed
        argv = ["sh", HELPER, action, preset]
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=60,
                           stdin=subprocess.DEVNULL,
                           env=dict(os.environ, SLOPE_HAPTIC_SYSFS=SYSFS))
    except (OSError, subprocess.SubprocessError) as e:
        return str(e)
    if r.returncode == 0:
        return ""
    return r.stderr.strip() or "it failed (code %d)" % r.returncode
