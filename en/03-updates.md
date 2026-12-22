# Updates

Raye keeps itself up to date without getting in your way.

- **Security fixes** install on their own, in the background.
- **Other updates** download when it is a good moment: plugged in, on a
  connection that is not metered, no game running. Most then install
  right away, while you work, with nothing to restart.
- A few, security fixes included, need a restart: the kernel, drivers,
  firmware and the desktop itself, because the running system keeps them
  loaded. Each one is marked **Restart required**, and they install when
  you choose **Update and restart** in Start, or **Restart now** in the
  notification or in Settings.
- Before each update, Raye keeps a **snapshot of the system**. If an
  update causes trouble, **Settings → System → Recovery** takes the system
  back to before it.

Everything shows in **Settings → Raye Update**: what is waiting, the last
check, and **Install now** when nothing needs a restart, so you do not
have to wait for the next good moment.

<a id="channels"></a>
## Choosing a channel

**Settings → Raye Update → Raye Insider** decides how early you get new things:

- **Stable**: tested updates for every day. This is the recommended channel.
- **Public Beta**: new features a few weeks early. Open to everyone.
- **Beta**: features while they are being finished. Expect small problems.
- **Dev**: every change as soon as it is made. Things can break.

Beta and Dev need a Raye account that was accepted: sign in under
**Settings → Accounts**, then apply on rayelinux.com. You can go back to
Stable whenever you like. Nothing is taken away: the newer versions you have
stay until Stable catches up.

## Pausing updates

In **Settings → Raye Update**, pick **1 to 5 weeks**, then **Pause**. While
paused nothing is checked or downloaded, except security fixes, which
keep coming. **Resume updates** ends the pause whenever you like.

## Optional packages for x86-64-v3 processors

The amd64v3 packages are off by default. On a PC running the Raye kernel,
enabling them also installs the Raye v3 kernel. It starts first on the next
boot. The generic kernel stays in the boot menu.

**Warning! After the switch, this disk requires an x86-64-v3 processor. It will
no longer boot on a PC or virtual machine without that support. Disabling the
option stops new amd64v3 installations and leaves existing packages in place.
If in doubt, leave it off.**

The next update downloads about 750 MB and reinstalls around 1,500 packages. Check compatibility with `/usr/libexec/raye-apt-v3 status`. If your processor supports it and you accept these limits, run `sudo /usr/libexec/raye-apt-v3 enable --yes`.
