# bcm5974-haptic

Force Touch click feedback for the MacBookPro12,1 (Early 2015, 13") trackpad,
from [Haptic-Slope](https://github.com/SzucsLevente/Haptic-Slope) (version 0.2).

`build.sh` installs it as a DKMS module (`/usr/src/bcm5974-haptic-0.2`), so it
is rebuilt for every new kernel. `60-bcm5974-haptic.rules` moves only that
trackpad from `bcm5974` to `bcm5974_haptic`; every other Mac trackpad, and this
one when the module is missing, stays with `bcm5974`.

System Settings > Trackpad & Mouse > Click feedback switches the presets
through `/usr/lib/slope/slope-haptic` (pkexec, `org.slope.haptic`).

`haptic-slope-v0.2.patch` is the same set of fixes for the Haptic-Slope repo
itself, plus its emulator tests (`test/`). Apply it there with
`git am haptic-slope-v0.2.patch`.
