# SYBR-Profiles

Community-contributed Bluetooth remote profiles for **[SYBR](https://github.com/tmeng94/SYBR)** (*Save Your Bluetooth Remotes*) on the **M5Stack Cardputer-Adv**.

---

## How to Use a Profile

1. **Browse & Download** a `.json` profile from the **[Brands & Keymaps Index](profiles/README.md)** or the table below.
2. **Copy** the `.json` file to your microSD card inside:
   ```text
   /sybr/remotes/<ProfileName>.json
   ```
3. Insert the microSD card into your **Cardputer-Adv** and launch **SYBR**.
4. Open **2. Emulate Remote**, choose your new profile (`[SD]`), and pair it with your TV or streaming stick in Bluetooth settings.
   - *Optional:* Press **`m`** on SYBR's Profile List to move your favorite profile onto built-in Flash (`[FL]`) so it works even without a microSD card inserted.

> **Privacy & Multi-Device Safety:**
> Every `.json` profile contains only button definitions and hardware layout metadata — **never** your Bluetooth address or pairing keys. SYBR automatically generates a unique private Bluetooth address locally on your Cardputer-Adv for each profile.

---

## Available Remote Profiles

Browse **[profiles/README.md](profiles/README.md)** for the full brand index, or click a **Brand / Button Map** below to see every Cardputer-Adv shortcut key before downloading:

| Brand | Model | Remote Name | Buttons | Compatible Devices | Button Map & Profile |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **[Amazon](profiles/amazon/README.md)** | `L5B83H` | Alexa Voice Remote (2nd Gen) | 15 | Fire TV Stick (2nd Gen / 4K), Fire TV Cube (1st & 2nd Gen), Fire TV (3rd Gen) | [Keymap](profiles/amazon/README.md) · [`JSON`](profiles/amazon/Amazon_Alexa_Remote_L5B83H.json) |
| **[LEONET](profiles/leonet/README.md)** | `TR-401` | LEONET Life Stick Remote (BBM) | 18 | LEONET Life Stick (`TS-401`, 2022) | [Keymap](profiles/leonet/README.md) · [`JSON`](profiles/leonet/LEONET_LifeStick_TR-401.json) |
| **[onn.](profiles/onn/README.md)** | `C008` | onn. Android TV Voice Remote (Ohsung) | 21 | onn. Android TV UHD / FHD Streaming Devices | [Keymap](profiles/onn/README.md) · [`JSON`](profiles/onn/Onn_AndroidTV_C008.json) |
| **[TiVo](profiles/tivo/README.md)** | `R37023B` | TiVo Stream 4K Voice Remote (*Creek*) | 30 | TiVo Stream 4K | [Keymap](profiles/tivo/README.md) · [`JSON`](profiles/tivo/TiVo_Stream_4K_R37023B.json) |

---

## Default Keymap Overview

All profiles follow a unified button naming format (`Power`, `OK`, `Vol Up`, `Channel Up`, etc.) and share consistent core Cardputer-Adv shortcuts — with **zero duplicate key mappings** inside any profile:

- **Power:** `Esc(\`)` · **D-Pad:** `;` (Up), `.` (Dn), `,` (Lt), `/` (Rt) · **OK:** `Enter` · **Back:** `Bksp`
- **Home:** `h` · **Menu:** `o` · **Guide / Live TV:** `g` · **Source / Input:** `s` · **Info:** `i`
- **Volume:** `=` (Up), `-` (Down), `m` (Mute) · **Play/Pause:** `Space` · **Channel / Seek:** `]` / `[`

Check each brand folder's `README.md` (linked above) for streaming-app and model-specific shortcuts, or view all buttons on-device in SYBR's **`[LIST]`** mode (`OPT`).

---

## Contributing Your Remote

Captured a Bluetooth remote that isn't listed here yet — or added missing buttons to an existing one? We welcome community Pull Requests!

See **[CONTRIBUTING.md](CONTRIBUTING.md)** for step-by-step instructions (no coding experience required).

---

## License

Licensed under the [MIT License](LICENSE). Copyright (c) 2026 The SYBR-Profiles Contributors.
