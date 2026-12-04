# Underwater ROV Strobe (`LASET` Deep Unit — `600 bar / 6000 m`)

Complete hardware schematics, KiCad 10 PCB projects, custom component libraries, and engineering documentation for the **`LASET` Deep Unit** underwater ROV LED strobe (`600 bar` pressure housing, remote oil-compensated LED matrix).

> **Current Status (`2026-11-30`):**
> * **Main Board** (`esquematicos/retangular deep/main/`): **187 components**, **0 ERC errors/warnings**, all footprints verified & imported (`F8`) onto `buck.kicad_pcb` (**ready for component placement & routing**).
> * **Capacitor Bank Board** (`esquematicos/retangular deep/banco/bank/`): **20 components** (`19 × 1000 µF / 50 V` + `J_BANK1`), **0 ERC errors/warnings**, all footprints verified & imported (`F8`) onto `bank.kicad_pcb` (**ready for component placement & routing**).
> * **LED Matrix Board** (`esquematicos/retangular deep/LEDS/`): **32 components** (`16 × XFLC20` `4 × 4S`, `J_LED_IN1`, `4 × 22 µF / 50 V`, `TH_LED1`, `5` status/blink LEDs), **0 ERC errors/warnings**, **0 schematic parity issues** on `LEDS.kicad_pcb` (**unrouted, ready for PCB layout**).

---

## 1. Repository Map (Where Everything Lives)

| Path | Description |
| :--- | :--- |
| [`esquematicos/retangular deep/main/`](esquematicos/retangular%20deep/main/) | **Main PCB KiCad 10 project** (`buck.kicad_pro`, `buck.kicad_sch`, `buck.kicad_pcb`, `buck_schematic.pdf`, `fp-lib-table`, `sym-lib-table`) — consolidates input protection, `LM51770` buck-boost charger, `5 V` + `3.3 V` aux power, `STM32G491` MCU, CAN / RS-485 / optical trigger, and the **4-channel linear LED driver** |
| [`esquematicos/retangular deep/banco/bank/`](esquematicos/retangular%20deep/banco/bank/) | **Capacitor Bank PCB KiCad 10 project** (`bank.kicad_pro`, `bank.kicad_sch`, `bank.kicad_pcb`, `bank_schematic.pdf`) — `19 mF` pulse-energy storage bank (`19 × 1000 µF / 50 V`) + `J_BANK1` power interconnect |
| [`esquematicos/retangular deep/LEDS/`](esquematicos/retangular%20deep/LEDS/) | **16-LED Matrix KiCad 10 project** (`LEDS.kicad_pro`, `LEDS.kicad_sch`, `LEDS.kicad_pcb`, `LEDS_schematic.pdf`, `fp-lib-table`, `sym-lib-table`) — `4 × 4S` Cree `XFLC20`, `J_LED_IN1`, `4 × 22 µF` MLCCs, `TH_LED1` (`10k NTC`), and `BANK+` / channel blink LEDs |
| [`LIB_LM517701DCPR/`](LIB_LM517701DCPR/), [`LIB_NVMFS6H836NLT1G/`](LIB_NVMFS6H836NLT1G/), [`LIB_SMCJ60A/`](LIB_SMCJ60A/), [`LIB_XFLC20/`](LIB_XFLC20/) | Custom symbol/footprint libraries (`IC1`, `M1`–`M4`, `Q3_1`–`Q3_4`, `TVS1`, and `XFLC20` `Ø35 mm` COB), pre-linked via portable `${KIPRJMOD}` project tables in `main/` and `LEDS/` |
| [`XLamp-XFLC.pdf`](XLamp-XFLC.pdf) | Cree LED `XLamp XFLCxx` family datasheet (`CLD-DS375 REV 2A`, covering `XFLC05`–`XFLC20`) |
| [`LASET_Deep_Unit_Project_Guide.pdf`](LASET_Deep_Unit_Project_Guide.pdf) | **Start here!** Printable end-to-end handover guide covering architecture, schematic blocks, connector pinouts, BOM alerts, and PCB layout rules |
| [`Main_and_Bank_Footprints_Assignment_Guide.pdf`](Main_and_Bank_Footprints_Assignment_Guide.pdf) | Verified 1-to-1 footprint & BOM checklist for all `187` Main + `20` Bank components |
| [`main-1.pdf`](main-1.pdf) | Full theoretical power calculations, thermal/SOA analysis, pressure cylinder mechanics, and LTspice sizing report *(in Portuguese)* |
| [`PCB_Cylinder_Options_Comparison.pdf`](PCB_Cylinder_Options_Comparison.pdf) & [`ARCHITECTURE_AND_PCB_NOTES.md`](ARCHITECTURE_AND_PCB_NOTES.md) | Why we consolidated the 4-channel driver onto the Main board (`retangular deep`) inside the `Ø100 mm` ID tube (`Option C`) |
| [`Modelo_LaSET-4-1.pdf`](Modelo_LaSET-4-1.pdf) | Initial requirements & optical/mechanical design specification |

---

## 2. How the Hardware Works (End-to-End Architecture)

The underwater ROV strobe separates **slow average battery charging** (`~35 W` continuous) from **high-current millisecond light pulses** (`~500 W` / `~20.2 A` during `≤ 1 ms` flashes) using a `19 mF` electrolytic capacitor bank inside a dry `7075-T6` aluminum cylinder (`Ø100 mm` ID, `600 bar` rated), feeding an external oil-filled `4 × 4S` `XFLC20` LED matrix.

```text
ROV Tether (10-60 V DC, CAN, RS-485, TRIG)
   │
   ▼  J1 (Molex Micro-Fit 1x8)
┌──────────────────────────────────────────────────────────────────────────────┐
│ MAIN PCB (esquematicos/retangular deep/main/)  — 187 Components              │
│                                                                              │
│  [1. Input Protection] CB61F15A-TR1 (15A/125VDC) -> Q_REV1 (IRF5210S)        │
│                        -> TVS1 (SMCJ60A) + Cbulk1 (100uF) + Cin1..3          │
│                                                                              │
│  [2. Buck-Boost Charger] IC1 (LM517701DCPR, 410 kHz) + M1..M4 + L2 (10 uH)   │
│                          -> Rcs1 (4 mΩ) -> RISNS1 (25 mΩ, 2.0A CC / 29.1V CV)│
│                                                                              │
│  [3. Aux Rails] VOUT_SW -> U_5V1 (LM5164DDA, 5.00 V) -> U_3V3 (3.3 V LDO)    │
│                                                                              │
│  [4. Hardware Trigger] TRIG_A/B -> U_TRIG1 (THVD1450V) -> U_SCHMITT1         │
│                        -> ~1 ms RC limiter (C_PULSE1/R_PULSE1/D_PULSE1)      │
│                        -> U_AND1 -> FLASH_FIRE (bypasses MCU!)               │
│                                                                              │
│  [5. MCU & Comms] U_MCU1 (STM32G491CCTx, 24 MHz HSE, J_SWD1, 6 status LEDs)  │
│                   U_CAN1 (TJA1051T-3) + U_RS485 (THVD1450V) + VSET/EN1..EN4  │
│                                                                              │
│  [6. 4-Ch Linear LED Drivers] U_CH_AND1 (SN74LVC08ADR) -> U_CH_SW1 (ADG734)  │
│                               -> U_OP1/U_OP2 (TLV9062) + Q3_1..4 + R_S1..4   │
└──────────────┬───────────────────────────────────────────┬───────────────────┘
               │ J_BANK1 (2x3 Header: BANK+ / GND)         │ J_LED_OUT1 (1x8 Molex)
               ▼                                           ▼
┌─────────────────────────────────────────┐   ┌─────────────────────────────────────────────────────┐
│ BANK PCB (.../banco/bank/) — 20 Parts   │   │ LED Matrix (.../LEDS/) — 32 Parts                   │
│  CB1..CB19 (19 x 1000 uF / 50 V, 19 mF) │   │  4x 4S XFLC20 + 4x 22uF MLCC + TH_LED1 + 5 LEDs     │
└─────────────────────────────────────────┘   └─────────────────────────────────────────────────────┘
```

### Subsystem Breakdown

| Block | Key Components | Electrical Specs & Role |
| :--- | :--- | :--- |
| **1. Input & Protection** | `J1`, `CB61F15A-TR1` (`F1`), `Q_REV1` (`IRF5210S`), `D_REV1` (`12 V`), `R_REV1` (`100 kΩ`), `TVS1` (`SMCJ60A`), `Cbulk1` (`100 µF/100 V`), `Cin1`–`Cin3` (`3 × 4.7 µF/100 V`), `C_VIN_HF1` (`100 nF/100 V`) | Accepts `10–60 V DC` (`12/24/48 V` ROVs). `15 A / 125 V DC` ceramic SMD fuse protects against shorts; high-side P-MOSFET (`Q_REV1`) blocks reverse polarity up to `-100 V` with Zener-clamped `|V_GS| = 12 V`; `SMCJ60A` clamps inductive hot-plug surges downstream of `Q_REV1`. |
| **2. Buck-Boost Charger** | `IC1` (`LM517701DCPR`), `M1`–`M4` (`NVMFS6H836NLT1G`, `80 V`), `L2` (`10 µH` `XAL1010`), `Rcs1` (`4 mΩ`), `RISNS1` (`25 mΩ`), `Cout1_1..2` (`2 × 68 µF/50 V`), `Cout2_1..3` (`3 × 15 µF/100 V`) | `410 kHz` 4-switch synchronous buck-boost (`R_Rt1 = 73.2 kΩ`). Recharges the bank in **`2.0 A` Constant-Current** mode (via `RISNS1`) up to **`29.11 V` Constant-Voltage** (`R_FBT1 = 158 kΩ`, `R_FBB1 = 5.62 kΩ`). UVLO divider `R_UV1` (`16.9 kΩ`, **`0805`**) / `R_UV2` (`2.67 kΩ`) sets `~9.4 V` / `8.5 V`. Four `NetTie_2` bridges isolate Kelvin sense pairs (`NT_CSA1`, `NT_CSB1`, `NT_ISNSP1`, `NT_ISNSN1`) and anchor `AGND` $\leftrightarrow$ `GND` at one star point (`NT_GND1`). Snubbers (`R_SNB1..2` / `C_SNB1..2`) are marked `DNP` as layout placeholders. |
| **3. Capacitor Bank (`bank`)** | `CB1`–`CB19` (`19 × 1000 µF / 50 V` `EEU-FR1H102`), `J_BANK1` (`2×3`) | `19 mF` low-ESR storage bank supplying up to `20.2 A` (`4 × 5.04 A`) for `≤ 1 ms` flashes with `< 1.5 V` droop, keeping battery draw smooth (`0.6–3.6 A` avg). |
| **4. Auxiliary Power Rails** | `U_5V1` (`LM5164DDA`), `L_5V1` (`47 µH` `LPS5030`), `U_3V3` (`TLV75533PDBV`) | Taps `VOUT_SW` (upstream of `RISNS1`, so logic draw doesn't eat into bank CC current) to generate **`5.00 V`** (`R_FBT_5V1 = 174 kΩ`, `R_FBB_5V1 = 54.9 kΩ`) for op-amps & bus transceivers, followed by a `3.3 V` LDO (`U_3V3`) for the STM32 and CMOS logic. |
| **5. Optical Trigger Limiter** | `U_TRIG1` (`THVD1450V`), `U_SCHMITT1` (`74LVC1G17`), `C_PULSE1` (`100 nF`), `R_PULSE1` (`15 kΩ`), `D_PULSE1` (`BAT54WS`), `U_AND1` (`74LVC1G08`) | Differential `TRIG_A/B` trigger travels **strictly through hardware** (never delayed by MCU software/CAN) and is capped at **`~1 ms` max** by the RC differentiator + `BAT54WS` clamp + `U_AND1` (`FLASH_FIRE`), preventing LED burnout even if the camera trigger gets stuck high. Listen-only default (`R_PP1 = 10 kΩ` pull-down on `DE`), with `PA8`/`PA9` available for master trigger mode. |
| **6. 4-Ch LED Current Sinks** | `U_CH_AND1` (`SN74LVC08ADR`), `U_CH_SW1` (`ADG734`), `R_VSET_T1`/`B1` (`121 kΩ`/`10 kΩ`), `U_OP1`/`U_OP2` (`TLV9062`), `Q3_1`–`Q3_4` (`NVMFS6H836NLT1G`), `R_S1`–`R_S4` (`50 mΩ`, `2512`), `C_OUT_CH1`–`4` (`22 µF / 50 V X7R`) | `DAC` `VSET` (`0–3.3 V`) is divided `÷13.1` to `VREF_CH` (`0–0.252 V`). When `FLASH_FIRE` AND channel enable `EN1`–`EN4` are both high, `ADG734` switches `OP_INk+` to `VREF_CH`; each `TLV9062` + `Q3_k` linear sink regulates **`I_LED,k = VREF_CH / 50 mΩ`** (`5.04 A` max per channel). Outside flashes, `R_PD1`–`R_PD4` (`100 kΩ`) hold `OP_INk+` at `0 V`. |
| **7. MCU, Comms & LEDs** | `U_MCU1` (`STM32G491CCTx`), `Y_MCU1` (`24 MHz`), `J_SWD1`, `U_CAN1` (`TJA1051T-3`), `U_RS485` (`THVD1450V`), `JP_CAN1`/`JP_RS1`/`JP_TRG1`, `LED_*` | Sets current (`VSET`) & active channels (`EN1`–`EN4`), monitors `ADC_VIN`, `ADC_VBANK`, `nFLT`, `NTC_SENSE` (board), and `NTC_LED` (oil head), and reports telemetry over `5 V` CAN/RS-485 (`3.3 V VIO`) with jumper-selectable `120 Ω` terminations. |

---

## 3. Connector Pinouts & STM32G491 Pin Map

### Connectors (`Main` & `Bank`)
* **`J1` (`Molex_Micro-Fit_3.0_43650-0815_1x08` — ROV Input Bulkhead):**
  `1: GND` | `2: V_BAT_RAW (to fuse)` | `3: CAN_H` | `4: CAN_L` | `5: RS485_B` | `6: RS485_A` | `7: TRIG_B` | `8: TRIG_A`
* **`J_LED_OUT1` (`main`) ↔ `J_LED_IN1` (`LEDS`) (`Molex_Micro-Fit_3.0_43650-0815_1x08`):**
  `1: BANK+` | `2: BANK+` | `3: LED1-` | `4: LED2-` | `5: LED3-` | `6: LED4-` | `7: NTC_LED` | `8: GND`
  *(On the `LEDS` board: `4 × 4S` `XFLC20` (`6500 K`), `C_LED1`–`4` (`22 µF/50 V`), `TH_LED1` (`10 kΩ NTC`), `D_BANK1` (`RED`, `15 kΩ`), and `D_CH1`–`4` (`GREEN`, `10 kΩ`) blink LEDs across each chain).*
* **`J_BANK1` (`PinHeader_2x03_P2.54mm_Vertical` — Main ↔ Bank Interconnect):**
  `1, 3, 5: BANK+` | `2, 4, 6: GND`
* **`J_SWD1` (`PinHeader_1x04_P2.54mm_Vertical` — ST-Link Debug):**
  `1: +3.3V` | `2: SWDIO` | `3: SWCLK` | `4: GND`

### STM32G491CCTx (`U_MCU1`) Pin Map & Status LEDs
* **ADC / Analog:** `PA0` (`ADC_VIN`, `÷20.14`), `PA1` (`ADC_VBANK`, `÷13.43`), `PA2` (`NTC_SENSE` PCB), `PA3` (`NTC_LED` remote), `PA4` (`DAC1_OUT1` $\to$ `VSET`), `PA5` (`nFLT` from `LM51770` with `10 kΩ` pull-up)
* **LED Indicators (`LED_*`):** `PA6` (`LED_HB1` Blue), `PA7` (`LED_ACT1` Yellow), `PB0` (`LED_ERR1` Red), plus hardware indicators `LED_3V3` (Green on `+3.3V`), `LED_FLASH1` (Yellow on `FLASH_FIRE`), `LED_BANK1` (Red on `BANK+` via `15 kΩ` `0805` — stays lit whenever bank holds `> ~2 V`)
* **Comms / Trigger / Channels:** `PA11/PA12` (`CAN_RX/TX`), `PB10/PB11/PB12` (`RS485_TX/RX/DE`), `PA8/PA9` (`TRIG_TX / TRIG_DIR`), `PB4/PB5/PB6/PB7` (`EN1`–`EN4`), `PA13/PA14` (`SWDIO/SWCLK`), `PF0/PF1` (`24 MHz HSE`), `PB8` (`BOOT0` pulled down via `10 kΩ` `R_boot0`)

---

## 4. Opening the Project in KiCad 10 (Zero Extra Setup)

1. Custom libraries (`LM517701DCPR`, `NVMFS6H836NLT1G`, `SMCJ60A`, `LIB_XFLC20`) are registered automatically via **project-specific tables** in [`main/fp-lib-table`](esquematicos/retangular%20deep/main/fp-lib-table), [`main/sym-lib-table`](esquematicos/retangular%20deep/main/sym-lib-table), [`LEDS/fp-lib-table`](esquematicos/retangular%20deep/LEDS/fp-lib-table), and [`LEDS/sym-lib-table`](esquematicos/retangular%20deep/LEDS/sym-lib-table) using `${KIPRJMOD}/../../../LIB_*` relative paths — **do not move `esquematicos/` away from `LIB_*` without updating those paths**.
2. Open [`esquematicos/retangular deep/main/buck.kicad_pro`](esquematicos/retangular%20deep/main/buck.kicad_pro), [`esquematicos/retangular deep/banco/bank/bank.kicad_pro`](esquematicos/retangular%20deep/banco/bank/bank.kicad_pro), and [`esquematicos/retangular deep/LEDS/LEDS.kicad_pro`](esquematicos/retangular%20deep/LEDS/LEDS.kicad_pro) in **KiCad 10**.
3. All three schematics pass ERC with **0 errors/warnings** and have been synced (`F8`) into `buck.kicad_pcb` (`187` footprints, `147` nets), `bank.kicad_pcb` (`20` footprints, `2` nets), and `LEDS.kicad_pcb` (`32` footprints, `19` nets, `0` parity issues — unrouted).

---

## 5. Critical BOM & PCB Layout Notes Before Fabrication

### BOM / Purchasing Cautions
1. **Input Fuse (`CB61F15A-TR1`, originally `F1`):**
   * *Note:* The schematic reference designator was edited to `CB61F15A-TR1` (Value `15A / 125V`). Order **Eaton Bussmann `CB61F15A-TR1`** (`15 A / 125 V DC`, `2410` SMD, footprint `Fuse_Littelfuse-NANO2-451_453`). Do **not** substitute Littelfuse `0453015` (`65 V` max) or `154x` OMNI-BLOK (`10 A` max).
2. **`D_PULSE1` (Value `BAT54`, footprint `D_SOD-323`):** Order the **2-pin SOD-323** part (**`BAT54WS`** or `1N4148WS`), **not** standard `BAT54` (which is SOT-23 3-pin).
3. **`TVS1` (`SMCJ60A`):** Unidirectional TVS (`60 V` standoff). [`DIONM7959X262N.kicad_mod`](LIB_SMCJ60A/SMCJ60A/SMCJ60A/DIONM7959X262N.kicad_mod) was fixed to include a left **`[` cathode silkscreen bar around Pad `1` (`Vin`)** — verify diode band matches Pad `1` during assembly.
4. **`U_RS485` & `U_TRIG1` (Value `THVD1450V`, footprint `MSOP-10_3x3mm_P0.5mm`):** Before BOM order, verify your exact 10-pin VSSOP/MSOP TI MPN pinout matches `1=VIO, 2=RO, 3=~RE, 4=DE, 5=DI, 6=GND, 7=NC, 8=A, 9=B, 10=VCC` (standard `THVD1450` is 8-pin without `VIO`).
5. **`Q_REV1` (`IRF5210S`, `TO-263-2`):** Footprint assumes a cropped middle pin-2 tab (`1=G`, `2=D` tab, `3=S`).
6. **Capacitor Voltage Ratings:** `Cin1..3`, `Cbulk1`, `C_VIN_HF1`, `Cout2_1..3` must be **`100 V`**; `C_OUT_CH1..4`, `Cout1_1..2`, `CIN1..2_5V1`, `CBias1`, `CB1..19` must be **`50 V`** X7R / polymer / low-ESR electrolytic.

### PCB Layout & Routing Rules (`buck.kicad_pcb` & `bank.kicad_pcb`)
* **Enclosure Geometry:** Fits inside a `Ø100 mm` ID `7075-T6` aluminum tube (`~75 mm` PCB width allows `> 40 mm` vertical chord clearance for `25 mm`-tall `CB1`–`CB19` caps on `bank.kicad_pcb` and `10 mm`-tall `L2` / `Cbulk1` on `buck.kicad_pcb`; keep `Q3_1`–`Q3_4` thermally coupled via dense thermal vias + electrically insulating thermal pad to the aluminum heatsink/tube wall because Q3 drain tabs sit at `LEDk-`, **not** `GND`).
* **Switching Loop & Grounding:** Keep `M1`–`M4` + `Cin1..3` + `Cout2_1..3` + `L2` tight with short wide polygons; route `IC1` `AGND` components on a quiet island tied to `GND`/`PGND` **only** at `NT_GND1`.
* **Kelvin Sensing:** Route `NT_CSA1`/`NT_CSB1` (`Rcs1` `4 mΩ`) and `NT_ISNSP1`/`NT_ISNSN1` (`RISNS1` `25 mΩ`) as tight differential pairs directly to the inner resistor pads, and tap `VSNS_1`–`VSNS_4` cleanly from the Kelvin side of `R_S1`–`R_S4` (`50 mΩ`).
* **High-Current Copper (`2 oz / 70 µm` recommended):** Use wide copper pours (not thin necked traces) into `CB61F15A-TR1` (`F1`), `Q_REV1`, `Vin`, `BANK+`, `LED1-`–`LED4-`, and `GND`, plus thermal via arrays under `U_5V1` (`EP`), `IC1` (`Pin 39 EP` $\to$ `AGND`), `M1`–`M4`, and `Q3_1`–`Q3_4`.
* **Signal Integrity:** Keep `U_MCU1`, `Y_MCU1`, and `ADG734`/`TLV9062` away from `SW1`/`SW2` and `L2`; keep `J1` (`43650-0815`), `J_LED_OUT1` (`43650-0815`), and `J_BANK1` accessible at board ends with clearance for mating plugs.
