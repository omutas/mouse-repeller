# Mouse Repeller

Turns your computer or phone into a high-pitched sound player that aims to bother mice at night. Mice can hear the sound. Most adults can't.

It is free, needs no account, and collects nothing.

> **Please read this first:** sound alone probably won't solve a mouse problem. The research is weak, and mice tend to get used to it within days. Use it as an extra next to [traps and sealed gaps](#what-really-gets-rid-of-mice).

<img src="docs/screenshot.png" alt="The Mouse Repeller page, with test buttons, a timer and a Start button" width="380">

## Start here

**The quickest way:** open **<https://omutas.github.io/mouse-repeller/>** on the device you want to use, then skip to step 3.

**Or download it**, which also works without internet:

1. At the top of this page on GitHub, click the green **Code** button, then **Download ZIP**.
2. Open the downloaded ZIP file, then double-click **index.html** in the folder. It opens in your web browser. (On Windows, right-click the ZIP and choose **Extract All** first.)
3. Click **Play a normal beep**. If you hear it, your speakers work. Set the volume to about 70%.
4. Get everyone in the room and click **Test the high sound for 5 seconds**. Hearing nothing is normal. If someone hears it, set **Pitch** to **Higher** and test again.
5. Choose how long it should run and click **Start**. Leave the page open.

To stop it, click **Stop** or close the page.

## Is it safe for my family and pets?

- **Children, teenagers and some young adults** may hear it. Don't use it if it bothers anyone.
- **Dogs, cats, hamsters, guinea pigs and other pets** very likely hear it. Don't run it in a room they can't leave.
- Don't put the speaker next to anyone's head, even if they can't hear it.

## Getting ready for the night

On every device:

- Put it **in the room where you see mice**. Walls and furniture block this sound.
- Keep it **plugged in**, and keep a laptop's **lid open**.
- Turn on **Do Not Disturb**. The volume is up, so notifications would be loud.
- Use **built-in or wired speakers**. Bluetooth usually removes sounds this high.
- Turn off **automatic sleep** for the night. You can turn the screen brightness down.

Where to find the settings (names vary a little between versions, so use the search box in your settings if you don't see them):

| Device | Turn off automatic sleep | Do Not Disturb |
| --- | --- | --- |
| **Windows 11** | Settings → System → Power & battery → **Screen, sleep, & hibernate timeouts** → set sleep to **Never** | Press **Windows + N**, then click the bell icon |
| **Windows 10** | Settings → System → Power & sleep → set Sleep to **Never** | Settings → System → Focus assist → **Alarms only** |
| **Mac laptop** | System Settings → Battery → Options → **Prevent automatic sleeping on power adapter when the display is off** | Control Center (top right of the screen) → Focus → **Do Not Disturb** |
| **Mac desktop** | System Settings → Energy (then Options, if you see it) → **Prevent automatic sleeping when the display is off** | Same as above |
| **Linux** (Ubuntu and similar) | Settings → Power → turn off **Automatic Suspend** | Settings → Notifications → **Do Not Disturb** |
| **Chromebook** | Settings → Device → Power → While charging → **Keep display on** | Click the clock and look for **Do Not Disturb** |
| **Android** | Settings → Display → Screen timeout → longest option | Swipe down → **Do Not Disturb** |
| **iPhone, iPad** | Settings → Display & Brightness → Auto-Lock → **Never** | Control Center → Focus → **Do Not Disturb** |

**On phones and tablets,** use the online link above and keep the page on the screen, because locking the phone can stop the sound. On an iPhone, also turn silent mode off.

Remember to change these settings back afterwards.

## Get help from an AI assistant

If you get stuck, copy everything in this box into ChatGPT, Claude, Gemini or another assistant. Fill in the first two lines.

```text
My device: [for example: Windows 11 laptop, MacBook, Android phone]
My problem: [for example: I haven't started yet / I can't find the file / I'm not sure it's playing]

Help me use Mouse Repeller, a free web page that plays 19-22 kHz sound to bother mice.
Project: https://github.com/omutas/mouse-repeller
Online version: https://omutas.github.io/mouse-repeller/
I have no technical experience.

How it works:
- It is one file, index.html, that opens in a normal web browser. Nothing needs installing.
- It has these buttons: "Play a normal beep", "Test the high sound for 5 seconds", and "Start"/"Stop".
  It also has menus for how long to run and for the pitch.
- The page can't change my volume or my sleep settings. I have to do that myself.
- The device must stay awake and plugged in, with the page open and a laptop's lid open.
- Bluetooth speakers usually can't play sound this high. Built-in or wired speakers are better.
- Hearing nothing during the high sound test is normal for most adults.

How to help me:
1. Give me one step at a time, in plain words, and wait for me to say it worked.
2. Start with the normal beep, then the 5-second test with everyone at home in the room.
3. Ask whether children or pets live here. They may hear the sound. If it bothers them, tell me to stop.
4. Help me turn off automatic sleep and turn on Do Not Disturb for my exact device.
   Remind me to change them back later.
5. Don't ask me to install other software or turn off antivirus or other security features.
6. If you can control my computer, ask me before you change any setting.
7. Be honest that the sound may not work. Help me set snap traps and seal gaps of 6 mm (1/4 inch)
   or more as the main solution.
```

## Common problems

**I don't hear anything when I press Start.** That's normal. If you hear the normal beep, your speakers work.

**How can I be sure the high sound is playing?** Install a free "spectrum analyzer" app on another phone and hold it near the speaker. You should see activity between 19 and 22 kHz.

**I hear clicking or a faint whistle.** Lower the volume, or set **Pitch** to **Higher**. Some small speakers distort at high volume.

**It stopped during the night.** The device probably went to sleep or restarted for an update. Check the sleep settings above.

**It says "Paused by your device".** A call or another app interrupted the sound. Press **Stop**, then **Start**.

## Optional: the Mac script

`mouse_repeller.py` does the same job on a Mac without a browser. It also sets the volume for you, keeps the Mac awake, and puts the volume back when it stops. If you're not comfortable with Terminal, use the web page instead.

1. Download and open the ZIP as described above.
2. Open the **Terminal** app (press Command + Space, type `Terminal`, press Return).
3. Paste this line and press Return. It assumes the folder is in Downloads.

   ```
   cd ~/Downloads/mouse-repeller-main
   ```

4. Run the 5-second test:

   ```
   python3 mouse_repeller.py --test
   ```

   The first time, your Mac may offer to install Apple's "command line developer tools". The script needs them. Accept, wait for it to finish, and run the line again.

5. Run it for the night. Press Control + C to stop early.

   ```
   python3 mouse_repeller.py
   ```

| Add this | What it does | Normal value |
| --- | --- | --- |
| `--hours 6` | How long it runs | 8 |
| `--volume 60` | Volume, from 0 to 100 | 70 |
| `--low 20000` | Lowest pitch in Hz. Raise it if someone hears the sound | 19000 |
| `--high 21000` | Highest pitch in Hz | 22000 |
| `--any-output` | Allows a monitor or other external speaker | off |

## Does it work?

Nobody has tested this project on mice. This is what research says about dedicated ultrasonic devices, which reach higher pitches than a computer can:

- A [1995 review](https://digitalcommons.unl.edu/nwrcrepellants/34/) by a US government wildlife researcher reports that six commercial devices cut rodent movement by only 30–50%, with no significant effect after 3 to 7 days.
- The [US Federal Trade Commission](https://www.ftc.gov/node/40600) warned more than 60 makers and sellers of these devices in 2001 that their claims need scientific proof.
- [Cornell University's pest management program](https://blogs.cornell.edu/nysipm/2016/08/16/ultrasonic-devices-ultra-ineffective) says there is "no proof that ultrasonic devices really deter pests."
- On the other side, a [2018 study](https://escholarship.org/uc/item/3239b3cj) in one farmhouse caught far fewer mice while a device was on. It was a single house with mostly deer mice, and the device was used together with snap traps.

## What really gets rid of mice

This follows advice from the US Centers for Disease Control and Prevention (CDC):

1. **[Seal gaps](https://www.cdc.gov/healthy-pets/rodent-control/seal-up.html).** Mice fit through a 6 mm (1/4 inch) hole. Fill small holes with steel wool and hold it in place with caulk.
2. **[Set snap traps](https://www.cdc.gov/healthy-pets/rodent-control/trap-up.html)** against walls where you see signs of mice, with a little peanut butter. Keep them away from children and pets. The CDC advises against glue traps and live traps.
3. **Remove food.** Keep food in closed containers and clean up crumbs.
4. **[Clean droppings safely](https://www.cdc.gov/healthy-pets/rodent-control/clean-up.html).** Don't sweep or vacuum them. Wear gloves, wet them with disinfectant, wait 5 minutes, then wipe them up.

If you still see mice after that, call a pest control professional.

## What has been tested

| Where | Result |
| --- | --- |
| Chrome on a MacBook Pro | Works. A microphone recording confirmed the high sound, with almost nothing in the normal hearing range |
| Safari on the same Mac | Safari's engine (WebKit) played the sound correctly in a small test app. The Safari app itself has **not been tested yet** |
| Mac script on the same Mac | Works, checked the same way |
| Windows, Linux, Chromebook, Android, iPhone, iPad | **Not tested yet** |

No full-night run has been tested yet either. If you try it, please [open an issue](https://github.com/omutas/mouse-repeller/issues) and say which device you used and whether it worked.

## License

[MIT](LICENSE). You can use, change and share it freely. It comes with no warranty.

Made by [Codimis](https://codimis.com), an independent studio building games and apps.
