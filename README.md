# SYBR-Profiles

Community-contributed Bluetooth remote profiles for **[SYBR](https://github.com/tmeng94/SYBR)** (*Save Your Bluetooth Remotes*) on the **M5Stack Cardputer-Adv**.

---

## How to Use a Profile

1. **Download** the `.json` file for your remote from [`profiles/`](profiles) below.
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

| Brand | Model | Remote Name | Buttons | Compatible Devices | Profile File |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Amazon** | `L5B83H` | Alexa Voice Remote (2nd Gen) | 15 | Fire TV Stick (2nd Gen / 4K), Fire TV Cube (1st & 2nd Gen), Fire TV (3rd Gen) | [`Amazon_Alexa_Remote_L5B83H.json`](profiles/amazon/Amazon_Alexa_Remote_L5B83H.json) |
| **LEONET** | `TR-401` | LEONET Life Stick Remote (BBM) | 18 | LEONET Life Stick (`TS-401`, 2022) | [`LEONET_LifeStick_TR-401.json`](profiles/leonet/LEONET_LifeStick_TR-401.json) |
| **onn.** | `C008` | onn. Android TV Voice Remote (Ohsung) | 21 | onn. Android TV UHD / FHD Streaming Devices | [`Onn_AndroidTV_C008.json`](profiles/onn/Onn_AndroidTV_C008.json) |
| **TiVo** | `R37023B` | TiVo Stream 4K Voice Remote (*Creek*) | 30 | TiVo Stream 4K | [`TiVo_Stream_4K_R37023B.json`](profiles/tivo/TiVo_Stream_4K_R37023B.json) |

---

## Contributing Your Remote

Captured a Bluetooth remote that isn't listed here yet — or added missing buttons to an existing one? We welcome community Pull Requests!

See **[CONTRIBUTING.md](CONTRIBUTING.md)** for step-by-step instructions (no coding experience required).

---

## License

Licensed under the [MIT License](LICENSE). Copyright (c) 2026 Te Meng.
