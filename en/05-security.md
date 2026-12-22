# Security: encryption, recovery key, startup

## Sign-in and recovery

In Raye Setup, choose a PIN or a password for sign-in and set up your security
questions. To change your choices later, open Settings → Accounts → Sign-in
options.

Use your PIN to sign in or unlock the screen. Your password still works, and
sudo still requires it. If you forget your PIN or password, follow the link on
the sign-in or lock screen. Answer the questions you set up to choose a new
PIN or password.

An encrypted disk has its own password. Keep its recovery key in a safe place
too.

## The encrypted disk

If you ticked **Encrypt the system** when installing, the whole disk is
encrypted: a stolen computer gives nothing away without the password.

On most recent computers the **security chip** (TPM) opens the disk by
itself at startup, and you sign in with your PIN or password. If the chip
does not answer (firmware update, disk moved to another computer), the
startup screen asks for the disk password.

## The recovery key

Installing creates a **recovery key**: eight groups of six digits, shown by the
window that opens the first time you sign in. Raye keeps it in
**.local/share/raye/recovery-key**, in your home folder. It opens the disk if
you forget its password: type it instead of the password at startup.

**Write it down** on paper or in a password manager, keep it somewhere
other than the computer, then **delete the file**. **Settings → Privacy &
security → Device security** reminds you while the file is there.

## If the computer crashes

The screen turns violet and shows the Raye eye: your files are safe and the
computer restarts by itself after 30 seconds.

## The Raye kernel (optional)

**Settings → Drivers → Raye kernel** offers the same kernel with the Raye
crash screen. With Secure Boot, the Raye key has to be enrolled once: at
the restart a blue screen shows. Press a key **within 10 seconds**, choose
**Enroll MOK**, **Continue**, **Yes**, type the six-digit code Settings
showed, then **Reboot**. The original kernel stays installed as a fallback.

### "bad shim lock signature" at startup

With Secure Boot on, a startup that stops on `error: bad shim lock
signature` / `you need to load the kernel first` means the firmware does
not know the Raye key: the Raye kernel is signed, but its key has to be
enrolled once (a MOK). It happens when Secure Boot was off while the
Raye kernel was set up and is turned on afterwards, or when the firmware's
keys were reset.

1. Restart, open the firmware setup and turn Secure Boot **off**.
2. Start Raye, open **Settings → Drivers → Raye kernel** and enroll the
   key as described above (or, in a terminal:
   `sudo mokutil --import /usr/share/raye/kernel/raye-boot.der`, choose a
   one-time password, restart, then **Enroll MOK** and type that password).
3. Restart once more, turn Secure Boot back **on**.

From now on Raye keeps Ubuntu's signed kernel as a fallback until the key
is really enrolled. The key (public part) is also at
https://dl.rayelinux.com/keys/raye-boot.der ; the kernel and its modules are always
signed, so nothing needs to be left unsigned.

## Broadcom Wi-Fi cards

Some older laptops have a Broadcom Wi-Fi card that only works with Broadcom's
own closed driver. When a computer has such a card, Raye installs that driver
by itself. Cards that the free drivers run well are left alone.

This driver has a limit: some of the processor protections of the kernel do
not cover Broadcom's code. The rest of the system keeps them. To avoid the
driver, use a USB Wi-Fi adapter or a network cable, and remove it with
`sudo apt remove linux-modules-broadcom-wl-raye`.

## Starting Windows

If Windows is installed alongside, **Restart to Windows** in the menu
restarts straight into it, once.

## Root and sudo

Changes to the whole system (installing for everyone, the firewall, the
start-up menu) run as **root**, the system account. Raye asks first: a
window names the program and asks for a password.

- A **sudo user** types their own password. The account made when
  installing is one.
- A **standard user** cannot make these changes alone: the window asks
  for the password of a sudo user of the PC.

**Settings → Accounts → Other users → Account type** switches between
the two.
