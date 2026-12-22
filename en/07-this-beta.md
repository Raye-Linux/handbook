# Known issues

<a id="known-1"></a>
In FL Studio, Raye ASIO stays at 44.1 kHz even if you select 48 kHz.

<a id="known-2"></a>
TikTok LIVE Studio still needs testing on a physical graphics card. Use OBS
Studio to stream for now.

<a id="known-3"></a>
If your PC previously failed to display Ukrainian, open Settings → Time &
language → Language once after updating.

<a id="known-4"></a>
With Secure Boot, if you miss the blue key enrollment screen, use the new code
shown at the next startup. The code from Setup has expired.

<a id="known-5"></a>
In a virtual machine with VirtIO GPU, the screen can stay black after sleep.
Save your work and shut the machine down before you leave it.

## Other limitations

**Older AMD cards can start at a low resolution.** Some RX 400 and 500
series cards show a low resolution with low frame rates on some PCs. When
the desktop fails to show twice in a row, Raye switches to a simpler display
mode by itself, which helps some cards but not all. If it happens to you,
say so in #bugs on Discord: the team is still working on it.

**No Raye kernel with NVIDIA's driver.** NVIDIA's prebuilt modules only
load on the standard kernel, so Settings does not offer the Raye kernel on
a PC that uses them, and says why.

**The Graphics Card panel is new.** Its fan curve and power limit have been
checked on test data, not yet on every generation of AMD card. Restore
defaults puts the card back the way it came.

**Not every Windows program runs.** Apps built only for the Microsoft Store
cannot run at all. Programs that also exist for Raye (Discord, Steam) are
better installed from the Raye Store.

**Alarms ring only while the PC is on.** Clock cannot wake the PC from
sleep yet: an alarm missed while it slept shows as missed when it wakes.
