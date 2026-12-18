# Contributing to SYBR-Profiles

Thank you for sharing your Bluetooth remote profile with the **[SYBR](https://github.com/tmeng94/SYBR)** community!

Adding a profile only takes a few minutes and requires **zero coding**. Every JSON file you export from SYBR already omits your personal Bluetooth address and pairing keys, so sharing is completely safe.

---

## Step 1: Capture & Test Your Remote in SYBR

1. On your **M5Stack Cardputer-Adv**, open **SYBR** -> **1. Learn Remote** and pair with your physical remote.
2. Record all buttons you have on the remote (even shortcut buttons like Netflix, YouTube, Guide, Input, etc.).
   - Use unified Title Case / official product names:
     - **Standard buttons:** `Power`, `Up`, `Down`, `Left`, `Right`, `OK`, `Back`, `Home`, `Menu`, `Source`, `Input`, `Guide`, `Info`, `Settings`, `Exit`, `TV`, `Vol Up`, `Vol Down`, `Mute`, `Channel Up`, `Channel Down`, `Play/Pause`, `Rewind`, `Fast Forward`, `0`–`9`.
     - **App shortcuts:** `YouTube`, `Netflix`, `Prime Video`, `Disney+`, `HBO Max`, `U-NEXT`.
   - Follow our **Standard Keymap** so users have muscle-memory across remotes, and make sure **no two buttons share the same key**:
     - `Esc(\`)` -> `Power`, `; . , /` -> `Up`/`Down`/`Left`/`Right`, `Enter` -> `OK`, `Bksp` -> `Back`, `h` -> `Home`, `o` -> `Menu`, `g` -> `Guide`/`TV`, `s` -> `Source`/`Input`, `i` -> `Info`, `=` / `-` -> `Vol Up` / `Vol Down`, `m` -> `Mute`, `Space` -> `Play/Pause`, `]` / `[` -> `Channel Up`/`Fast Forward` and `Channel Down`/`Rewind`, `p` -> `Prime Video`.
     - If your remote has more buttons than keys, leave less-used ones unbound (`OPT`) so they remain available in `[LIST]` mode.
3. **Test the saved profile** in **2. Emulate Remote** with your real TV / streaming box to make sure the buttons work as expected.

---

## Step 2: Copy & Name the File

1. Copy `/sybr/remotes/<name>.json` from your microSD card to your computer.
2. Place it under a lowercase brand folder in `profiles/`:
   ```text
   profiles/<brand>/<Brand>_<DeviceOrLine>_<Model>.json
   ```
   Examples:
   - `profiles/amazon/Amazon_Alexa_Remote_L5B83H.json`
   - `profiles/onn/Onn_AndroidTV_C008.json`
   - `profiles/sony/Sony_Bravia_RMF-TX520U.json`

**Filename & Naming Rules:**
- **Brand folder:** lowercase letters, numbers, `-` or `_` only (`^[a-z0-9_-]+$`).
- **Filename (without `.json`):** **max 32 characters**, using only letters, numbers, `_`, and `-` (`^[A-Za-z0-9_-]+$`, no spaces). *(SYBR trims/sanitizes longer filenames to 32 chars when saving on-device.)*
- **`profileName` inside JSON:** keep it **25 characters or fewer** so it fits cleanly on the Cardputer-Adv's `240×135` screen without being cut off.

---

## Step 3: Add `"metadata"` Inside the JSON

Open the `.json` file in any text editor, update `"profileName"` if needed, and add a `"metadata"` block right after `"reportMap"`. Keep `"reportMap"`, `"inputReports"`, `"pnpId"`, and `"buttons"` untouched!

```json
  "metadata": {
    "brand": "Brand Name",
    "name": "Full Remote Product Name",
    "description": "Short description of the remote and any special features",
    "manufacturer": "Actual OEM/ODM manufacturer if printed (optional)",
    "model": "Model number printed on remote",
    "compatibleDevices": [
      "Streaming Stick / TV Model 1",
      "Streaming Stick / TV Model 2"
    ],
    "pairingInstructions": "How to put the real remote into pairing mode (optional)",
    "regulatory": {
      "fccId": "XXXX-YYYY",
      "ic": "XXXXX-YYYY",
      "giteki": "XXX-XXXXXX"
    },
    "contributor": "your-github-username"
  },
```

### Where do I find Model & Regulatory IDs?
Open the **battery cover** on the back of your physical remote (or check the back label). You will usually see:
- **Model No.:** e.g., `L5B83H`, `C008`, `R37023B`, `TR-401`
- **FCC ID:** US wireless ID (usually starts with grantee code, e.g., `2AN7U-5463`)
- **IC:** Industry Canada / ISED ID (e.g., `23445-5463`)
- **Giteki (`〒` mark):** Japan Radio Law certification (e.g., `201-180360`, or `[R]` / `[T]` numbers)
- **KC:** South Korea (`R-C-...`), **ANATEL:** Brazil, **IFETEL:** Mexico

*(Only `brand`, `name`, and `model` are strictly required in `metadata` — fill in whatever regulatory markings you can read on your remote!)*

---

## Step 4: Validate Your Profile (Optional Locally, Automatic on GitHub)

If you have Python 3 installed, run our validator from the root of `SYBR-Profiles`:

```bash
python scripts/validate_profiles.py
```

The script checks JSON syntax, size limits (`<= 32 KB` for internal Flash safety), filename & `profileName` length, required SYBR fields, exact key labels, **duplicate keybindings**, and ensures no private MAC/pairing keys exist. GitHub Actions also runs this automatically on every Pull Request.

---

## Step 5: Submit a Pull Request

### Option A: Directly in Browser (No Git Needed!)
1. Click into the [`profiles/`](profiles) folder on GitHub (or create/open your brand folder), click **Add file -> Upload files**, and upload your edited `.json`.
2. Create or update `profiles/<brand>/README.md` with the remote's **Button & Key Mapping** table, and add your brand/profile to [`profiles/README.md`](profiles/README.md) and root [`README.md`](README.md).
3. Open the Pull Request and mention which TV / streaming device you tested it on.

### Option B: Using Git CLI
```bash
git checkout -b add-<brand>-<model>
# Add profiles/<brand>/<File>.json, update profiles/<brand>/README.md, profiles/README.md, and README.md
python scripts/validate_profiles.py
git add profiles/ README.md
git commit -m "feat(profiles): add <Brand> <Remote Name> (<Model>)"
git push -u origin add-<brand>-<model>
```

### Pull Request Checklist
- [ ] Tested pressing and releasing buttons with SYBR on a real device (or verified capture in Learn Mode)
- [ ] Unified button names (`Power`, `OK`, `Vol Up`, `Channel Up`, etc.) with zero duplicate keybindings
- [ ] Filename stem is `<= 32` chars (`[A-Za-z0-9_-]`) under `profiles/<lowercase-brand>/`
- [ ] `"profileName"` is clean and `<= 25` chars
- [ ] `"metadata"` includes at least `brand`, `name`, and `model`
- [ ] `python scripts/validate_profiles.py` passes with 0 errors
- [ ] Added button mapping table to `profiles/<brand>/README.md` and indexed in [`profiles/README.md`](profiles/README.md) + [`README.md`](README.md)
