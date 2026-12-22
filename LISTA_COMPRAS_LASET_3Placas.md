# Lista de Compras Definitiva (BOM) — Projeto LASET (3 Placas • 7,20 A • XHP70.3)

> **100% sincronizada com os 3 esquemáticos e PCBs finais (KiCad 10, `0` erros DRC, `0` erros de paridade):**
> - **Placa 1 — Potência** (`85 × 45 mm`, 4L, **`2 oz`**): **`108` componentes reais** (+ 4 DNP + 20 cobre/furos) — inclui `DTRK`, `ADC_VDRAIN` e compensação da malha de `Q3` (`R_G_Q31 = 100 Ω`, `R_F1 = 1 kΩ`, `C_F1 = 470 pF`)
> - **Placa 2 — Controlo** (`85 × 45 mm`, 2L, **`1 oz`**): **`52` componentes reais** (+ 7 cobre/furos) — inclui `R_VSET_B1 = 11 kΩ`, `DTRK (PA15)` e `ADC_VDRAIN (PB1)`
> - **Placa 3 — LEDs** (`Ø32 mm`, 2L, **`2 oz`**): **`11` componentes reais** (+ 2 furos M2) — 6 vias térmicas em `D1_3`
> - **Total consolidado nas 3 PCBs:** **`171` componentes reais** agrupados em **`87` linhas únicas de MPN**.
> - **Ficheiros para importar na Mouser / DigiKey / Excel:** [`BOM_LASET_3Placas.csv`](BOM_LASET_3Placas.csv), [`BOM_Upload_DigiKey_Mouser.csv`](BOM_Upload_DigiKey_Mouser.csv) e [`Lista_Componentes_LASET_Modelo.csv`](Lista_Componentes_LASET_Modelo.csv).

## Alertas Críticos Antes de Encomendar
1. **NÃO usar o carrinho antigo da Mouser de 2 dez (`My Shopping Basket - Mouser Portugal.pdf`):** continha peças de protótipos antigos (`TPS54160`, `LPS5030`, condensadores `THT` `EEU-FR1H102`/`UVZ2A101`, `R_S1 = 50 mΩ` e `XFLC20`) que **não encaixam ou não correspondem** às 3 placas finais.
2. **`R_S1` (`7,20 A`):** comprar **`WSL2512R0350FEA`** (`35 mΩ 1% 2512`, alt. `CRA2512-FZ-R035ELF` / `CSRN2512FK35L0`) — **não** comprar o antigo `50 mΩ`.
3. **Conector `2×10` elevado (`13,59 mm` vão):** `J_CTRL1 = 61302021121` (`2,54 mm`) + `J_PWR1 = ESQ-110-12-G-D` (`11,05 mm`) dá **`3,1 mm` de folga** acima de `Cout1_1/2` (`10,5 mm`) usando espaçadores M3 de **`14 mm`**.
4. **4× LEDs `XHP70.3 HD 6 V`:** `XHP70D-00-0000-0D0BP450E` (`7×7 mm`, bin P4, 5000 K; comprar **5 unid.** = 4 + 1 folga para soldadura por **reflow** em placa quente/pasta de solda).
5. **4 peças críticas da Potência/Controlo:**
   - **`L2` (`10 µH`):** `IHLP5050FDER100M01` (footprint `IHLP-5050`, **não** `XAL1010`).
   - **`D_PULSE1`:** `BAT54WS-7-F` (**`SOD-323` de 2 pinos**, não `SOT-23`).
   - **`R_UV1` (`16,9 kΩ` `0805`):** **`ERJ-P06F1692V` (`0,5 W`)** — não usar `0,125 W`.
   - **`RISNS1` (`25 mΩ` `1206`):** **`CSR1206FK25L0` (`0,5 W`)** ou `WSLP1206R0250FEA` (`1 W`) — não usar `0,25 W`.
6. **Fabrico das 3 PCBs:**
   - **Potência (`85×45 mm`):** 4 camadas, **`2 oz`** cobre exterior (`1 oz` interior), broca mínima **`0,20 mm`**.
   - **Controlo (`85×45 mm`):** 2 camadas, **`1 oz`**, broca mínima **`0,20 mm`** (vias térmicas em `U_RS485`/`U_TRIG1`).
   - **LEDS (`Ø32 mm`):** 2 camadas, `FR-4`, **`2 oz`** cobre, broca mínima `0,30 mm`.

## ICs e Semicondutores (16 linhas / 21 unid.)

| # | Placa(s) | Qtd | Sug. Folga | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Notas |
|---:|---|---:|---:|---|---|---|---|---|---|---|
| 1 | Controlo | **1** | 3 | D_PULSE1 | BAT54WS (Schottky 30V) | SOD-323 (2 pinos) | Diodes Incorporated | `BAT54WS-7-F` | `BAT54WS-E3-08` | ATENCAO: comprar SOD-323 de 2 pinos (NAO SOT-23 de 3 pinos) |
| 2 | Potência | **1** | 3 | D_REV1 | Zener 12V 500mW | SOD-123 | onsemi | `MMSZ5242BT1G` | `BZT52C12-7-F` | Protecao Vgs do MOSFET Q_REV1 |
| 3 | Potência | **1** | 1 | IC1 | LM517701DCPR | HTSSOP-38 (EP) | Texas Instruments | `LM517701DCPR` | — | Controlador Buck-Boost 4-switch 78V |
| 4 | Potência | **5** | 6 | M1, M2, M3, M4, Q3_1 | NVMFS6H836NLT1G (80V N-MOS) | DFN-5x6 (SO-8FL) | onsemi | `NVMFS6H836NLT1G` | — | 4x ponte Buck-Boost + 1x regulador LED Q3_1 (usar pad termico isolante em Q3_1) |
| 5 | Potência | **1** | 1 | Q_REV1 | SQD40P10-40L (100V P-MOS) | TO-252-2 (DPAK) | Vishay Siliconix | `SQD40P10-40L_GE3` | `SQD50P08-25L_GE3` | Protecao polaridade inversa 60V |
| 6 | Potência | **1** | 1 | TVS1 | SMCJ60A (TVS 60V 1.5kW) | SMC (DO-214AB) | Littelfuse | `SMCJ60A` | — | TVS unidirecional de protecao 60V na entrada |
| 7 | Potência | **1** | 3 | U_3V3 | TLV70233 (LDO 3.3V 300mA) | SOT-23-5 | Texas Instruments | `TLV70233DBVR` | `TLV75533PDBVR` | Regulador LDO +5V -> +3.3V |
| 8 | Potência | **1** | 1 | U_5V1 | LM5017MR (Buck 100V 600mA) | HSOP-8-1EP | Texas Instruments | `LM5017MRX/NOPB` | `LM5017MR/NOPB` | Conversor auxiliar VOUT_SW -> +5V |
| 9 | Controlo | **1** | 3 | U_AND1 | 74LVC1G08 (Single AND) | SOT-23-5 | Texas Instruments | `SN74LVC1G08DBVR` | `SN74LVC1G08DBVT` | Porta AND do circuito de pulso |
| 10 | Controlo | **1** | 1 | U_CAN1 | TJA1051T/3 (CAN 5Mbps) | SOIC-8 | NXP | `TJA1051T/3/1J` | `TJA1051T/3/CM` | Transceiver CAN com VIO separado (3.3V) |
| 11 | Controlo | **1** | 1 | U_CH_AND1 | SN74LVC08ADR (Quad AND) | SOIC-14 | Texas Instruments | `SN74LVC08ADR` | — | Logica de disparo dos canais |
| 12 | Controlo | **1** | 1 | U_CH_SW1 | TMUX1134PWR (Quad SPDT) | TSSOP-20 | Texas Instruments | `TMUX1134PWR` | — | Interruptor analogico de selecao de canal |
| 13 | Controlo | **1** | 1 | U_MCU1 | STM32G491CCT6 | LQFP-48 (7x7 mm) | STMicroelectronics | `STM32G491CCT6` | — | MCU Cortex-M4 170 MHz, 256 KB Flash |
| 14 | Potência | **1** | 1 | U_OP1 | TLV9062 (Dual Op-Amp RRIO) | SOIC-8 | Texas Instruments | `TLV9062IDR` | — | Amplificador operacional de controlo de corrente LED |
| 15 | Controlo | **2** | 4 | U_RS485, U_TRIG1 | THVD1400V (RS-485 10Mbps) | 10-VSON (3x3 mm) | Texas Instruments | `THVD1400VDRCR` | — | Transceivers diferenciais RS-485 e Trigger (pin 3=DE, pin 4=/RE) |
| 16 | Controlo | **1** | 3 | U_SCHMITT1 | 74LVC1G17 (Schmitt Buffer) | SOT-23-5 | Diodes Incorporated | `74LVC1G17W5-7` | `SN74LVC1G17DBVR` | Buffer Schmitt trigger (pinagem identica a SN74LVC1G17DBVT, maior stock) |

## Potência e Sensores (8 linhas / 9 unid.)

| # | Placa(s) | Qtd | Sug. Folga | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Notas |
|---:|---|---:|---:|---|---|---|---|---|---|---|
| 17 | Potência | **1** | 2 | CB61F15A-TR1 | Fusivel 15A / 125V Fast | 2410 (NANO2 SMD) | Eaton - Electronics Division | `CB61F15A-TR1` | `0451015.MRL` | Fusivel principal entrada 60V |
| 18 | Potência | **1** | 1 | L2 | 10 uH (>=10A Irms, >=15A Isat) | IHLP-5050 (12.9x13.5 mm) | Vishay Dale | `IHLP5050FDER100M01` | `IHLP5050EZER100M01` | ATENCAO: footprint IHLP-5050 (NAO comprar XAL1010) |
| 19 | Potência | **1** | 1 | L_5V1 | 47 uH (Isat 2A) | 6x6 mm (SRN6045TA) | Bourns | `SRN6045TA-470M` | — | Indutor da fonte auxiliar +5V (LM5017) |
| 20 | Potência | **1** | 2 | RISNS1 | 25 mOhm 1% 0.5W (Shunt) | 1206 | Stackpole Electronics | `CSR1206FK25L0` | `WSLP1206R0250FEA` | Shunt corrente carga banco (>=0.5W obrigatorio; nao usar 0.25W) |
| 21 | Potência+LEDS | **2** | 2 | R_NTC1, TH_LED1 | NTC 10k 1% (B=3380K) | 0603 | Murata | `NCP18XH103F03RB` | — | Termistor NTC de temperatura da PCB (NAO e resistencia fixa) |
| 22 | Potência | **1** | 2 | R_S1 | 35 mOhm 1% >=1W (Shunt) | 2512 | Vishay Dale | `WSL2512R0350FEA` | `CRA2512-FZ-R035ELF / CSRN2512FK35L0 / WSLP2512R0350FEA` | ATUALIZADO p/ 7.20 A (0.252V / 35mOhm = 7.20A; 0.11W medios a 60fps; nao comprar antigo 50mOhm!) |
| 23 | Potência | **1** | 1 | Rcs1 | 4 mOhm 1% 2W (Shunt) | 2512 | Bourns | `CRE2512-FZ-R004E-2` | `WSL25124L000FEA` | Shunt de corrente do indutor Buck-Boost |
| 24 | Controlo | **1** | 1 | Y_MCU1 | Cristal 24 MHz 18pF 20ppm | 3225 (3.2x2.5mm, 4-SMD) | Abracon | `ABM8-24.000MHZ-B2-T` | `7M-24.000MAAJ-T` | Cristal HSE do STM32 (pinos 2 e 4 = GND) |

## Conectores e LEDs (10 linhas / 18 unid.)

| # | Placa(s) | Qtd | Sug. Folga | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Notas |
|---:|---|---:|---:|---|---|---|---|---|---|---|
| 25 | LEDS | **4** | 5 | D1_1, D1_2, D1_3, D1_4 | Cree XHP70.3 HD 6V (P4, 5000K, 70CRI) | SMD 7x7 mm (XHP70_6V) | Cree LED | `XHP70D-00-0000-0D0BP450E` | `XHP70D-00-0000-0D0BP250E (bin P2, -7% lm)` | 4x em serie na placa LEDs Ø32mm (~22 720 lm @ 7.2A 1ms; soldar por reflow!) |
| 26 | Potência+Controlo+LEDS | **3** | 5 | D_BANK1, LED_BANK1, LED_ERR1 | LED Vermelho | 0603 | Lite-On | `LTST-C190KRKT` | — | Indicadores banco carregado (BANK+) e erro |
| 27 | Potência+LEDS | **2** | 4 | D_CH1, LED_3V3 | LED Verde | 0603 | Lite-On | `LTST-C190GKT` | — | Indicador alimentacao +3.3V |
| 28 | Potência | **1** | 1 | J1 | Micro-Fit 3.0 1x8 Vertical | 1x8 P3.0mm THT | Molex | `43650-0815` | — | Entrada 60V + CAN + RS485 + Trigger (8 pinos) |
| 29 | Potência | **1** | 1 | J_CTRL1 | PinHeader 2x10 2.54mm Vertical | 2x10 P2.54mm THT | Wurth Elektronik | `61302021121` | `TSW-110-07-G-D` | Macho inter-placas (Potencia F.Cu, base 2.54mm); encaixa em J_PWR1 (13.59mm vao total!) |
| 30 | Potência+LEDS | **2** | 2 | J_LED_IN1, J_LED_OUT1 | Micro-Fit 3.0 1x6 Vertical | 1x6 P3.0mm THT | Molex | `43650-0615` | — | Saida para matriz 4 LEDs + NTC_LED (6 pinos) |
| 31 | Controlo | **1** | 1 | J_PWR1 | PinSocket 2x10 2.54mm Elevado (11.05mm) | 2x10 P2.54mm THT | Samtec | `ESQ-110-12-G-D` | `ESQ-110-14-G-D (11.05mm) / Wurth 61302021821 (8.4mm, vao 11mm)` | Femea inter-placas (Controlo B.Cu); corpo 11.05mm + 2.54mm = 13.59mm vao (~3.1mm folga sobre Cout1_1/2!) |
| 32 | Controlo | **1** | 1 | J_SWD1 | Header 1x4 2.54mm Vertical | 1x4 P2.54mm THT | Wurth Elektronik | `61300411121` | `PEC04SAAN` | Conector programacao/debug SWD do STM32 |
| 33 | Controlo | **2** | 4 | LED_ACT1, LED_FLASH1 | LED Amarelo | 0603 | Lite-On | `LTST-C190YKT` | — | Indicadores atividade e flash |
| 34 | Controlo | **1** | 3 | LED_HB1 | LED Azul | 0603 | Lite-On | `LTST-C190TBKT` | — | Indicador heartbeat do MCU |

## Condensadores (20 linhas / 65 unid.)

| # | Placa(s) | Qtd | Sug. Folga | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Notas |
|---:|---|---:|---:|---|---|---|---|---|---|---|
| 35 | Potência+Controlo | **27** | 40 | CAC_5V1, CBias1, C_ADC_BANK1, C_ADC_VIN1, C_AND1, C_CAN_3V3, C_CAN_5V1, C_CH_SW1, C_MCU1, C_MCU2, C_MCU3, C_MCU4, C_NRST1, C_NTC1, C_NTC_LED1, C_OP1, C_PULSE1, C_RS_3V3, C_RS_5V1, C_SCH1, C_TRIG_3V3, C_TRIG_5V1, C_UV1, C_VREF1, C_VSET2, Cboot1, Cboot2 | 100 nF / 50V X7R | 0603 | Samsung Electro-Mechanics | `CL10B104KB8NNNC` | `GRM188R71H104KA93D` | 50V obrigatorio (CBias1 ve VOUT_SW ~30V); encomendar 35+ unid. com folga |
| 36 | Potência | **5** | 5 | CB1, CB2, CB3, CB4, CB5 | 1000 uF / 50V Eletrolitico SMD | D16 x 17mm SMD (B.Cu) | Wurth Elektronik | `865080663020` | — | Banco energia flash (WCAP-ASLI) - face traseira B.Cu |
| 37 | Potência | **2** | 4 | CIN1_5V1, CIN2_5V1 | 2.2 uF / 50V X7R | 1206 | KEMET | `C1206C225K5RACTU` | — | Entrada da fonte auxiliar +5V (>=50V obrigatorio) |
| 38 | Potência+Controlo | **5** | 9 | CIN_3V3, COUT_3V3, C_ISNS1, C_MCU_BLK1, C_VCC5V1 | 1 uF / 25V X7R | 0603 | Murata | `GRT188R71E105KE13D` | `CL10B105KA8NNNC` | Unifica 1u e 1uF (25V X7R serve todos os 5 pontos) |
| 39 | Potência | **2** | 4 | COUT1_5V1, COUT2_5V1 | 22 uF / 16V X5R | 1206 | Samsung Electro-Mechanics | `CL31A226KOCLFNC` | — | Saida da fonte auxiliar +5V |
| 40 | Potência+Controlo | **3** | 7 | C_BST5V1, C_VSET1, Cimon1 | 10 nF / 50V X7R | 0603 | Samsung Electro-Mechanics | `CL10B103KB8NNNC` | `GRM188R71H103KA01D` | Unifica 10n (bootstrap LM5017) e 10nF |
| 41 | Potência+LEDS | **2** | 4 | C_LED1, C_OUT_CH1 | 10 uF / 50V X7R | 1210 | Yageo | `CC1210KKX7R9BB106` | — | Desacoplamento local do canal LED (BANK+) |
| 42 | Potência | **1** | 3 | C_RIP1 | 3.3 nF / 50V X7R | 0603 | Samsung Electro-Mechanics | `CL10B332KB8NNNC` | — | Injecao de ripple LM5017 |
| 43 | Potência | **1** | 4 | C_VD1 | 1 nF / 50V X7R 10% | 0603 | Samsung Electro-Mechanics | `CL10B102KB8NNNC` | `GRM188R71H102KA01D` | Filtro RC divisor ADC_VDRAIN (dreno Q3_1) |
| 44 | Potência | **1** | 3 | C_VCC1 | 47 uF / 16V X5R | 1206 | TDK | `C3216X5R1C476M160AB` | `KGM31HR51C476MU` | Desacoplamento VCC do LM51770 |
| 45 | Potência | **1** | 3 | C_VIN_HF1 | 100 nF / 100V X7R | 0805 | Murata | `GCM21BR72A104KA37L` | — | Desacoplamento HF entrada 60V (100V obrigatorio) |
| 46 | Controlo | **2** | 4 | C_XTAL1, C_XTAL2 | 18 pF / 50V C0G/NP0 5% | 0603 | Samsung Electro-Mechanics | `CL10C180JB8NNNC` | `GRM1885C1H180JA01D` | Condensadores de carga do cristal 24 MHz |
| 47 | Potência | **1** | 1 | Cbulk1 | 100 uF / 100V Eletrolitico SMD | D16 x 16.5mm SMD (B.Cu) | Chemi-Con | `EMVY101ARA101MLH0S` | `EEE-FK2A101AM` | Bulk entrada 60V - face traseira B.Cu |
| 48 | Potência | **1** | 3 | Ccomp1 | 1.5 uF / 35V X5R | 0603 | TDK | `C1608X5R1V155K080AC` | — | Compensacao de malha do LM51770 |
| 49 | Potência | **1** | 3 | Cdiff1 | 180 pF / 50V C0G/NP0 | 0603 | Murata | `GRM1885C1H181JA01D` | — | Filtro diferencial CSA/CSB do LM51770 |
| 50 | Potência | **1** | 4 | C_F1 | 470 pF / 50V C0G/NP0 5% | 0603 | Samsung Electro-Mechanics | `CL10C471JB8NNNC` | `GRM1885C1H471JA01D` | Compensacao malha corrente Q3 (U_OP1A) |
| 51 | Potência | **3** | 7 | Cin1, Cin2, Cin3 | 4.7 uF / 100V X7R | 1210 | Samsung Electro-Mechanics | `CL32B475KCVZW6E` | `CL32B475KBUYNNE` | Entrada 60V obrigatorio 100V |
| 52 | Potência | **2** | 2 | Cout1_1, Cout1_2 | 68 uF / 50V Hibrido SMD | D8 x 10.5mm SMD | Panasonic | `EEH-ZA1H680P` | — | Saida Buck-Boost polimero hibrido baixa ESR |
| 53 | Potência | **3** | 3 | Cout2_1, Cout2_2, Cout2_3 | 15 uF / 100V X7S | 2220 | Cal-Chip Electronics | `GMC55X7S156M100NT` | `C5750X7S2A156M250KB` | Ceramicos saida alta corrente Buck-Boost |
| 54 | Potência | **1** | 3 | Css1 | 3.3 uF / 25V X7R | 0805 | Samsung Electro-Mechanics | `CL21B335KAFNNNE` | `GRM21BR71E335KA73L` | Soft-start do LM51770 |

## Resistências 0805 (11 linhas / 14 unid.)

| # | Placa(s) | Qtd | Sug. Folga | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Notas |
|---:|---|---:|---:|---|---|---|---|---|---|---|
| 55 | Potência | **1** | 4 | RUV1_5V1 | 45.3 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0745K3L` | — | Divisor UVLO superior da fonte +5V |
| 56 | Potência+LEDS | **2** | 5 | R_BANK1, R_LED2 | 15 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0715KL` | — | Limitador LED_BANK1 em BANK+ (~29V) |
| 57 | Controlo | **3** | 6 | R_CAN1, R_RS485, R_TRIG1 | 120 Ohm 1% 0.125W | 0805 | Yageo | `RC0805FR-07120RL` | — | Terminacao diferencial CAN, RS-485 e Trigger |
| 58 | LEDS | **1** | 4 | R_CH1 | 10 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0710KL` | — | Limitador LED D_CH1 (aviso flash) na placa LEDs |
| 59 | Potência | **1** | 4 | R_FBT1 | 158 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-07158KL` | — | Feedback superior Buck-Boost (define 29.1V) |
| 60 | Potência | **1** | 4 | R_FBT_5V1 | 174 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-07174KL` | — | Feedback superior fonte auxiliar +5V |
| 61 | Potência | **1** | 4 | R_REV1 | 100 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-07100KL` | — | Polarizacao gate do MOSFET Q_REV1 (60V) |
| 62 | Potência | **1** | 4 | R_UV1 | 16.9 kOhm 1% 0.5W Anti-Surge | 0805 | Panasonic | `ERJ-P06F1692V` | `ERJ-P6WF1692V` | OBRIGATORIO >=0.25W (dissipa 0.16W a 60V; NAO usar 0.125W) |
| 63 | Potência | **1** | 4 | R_VBK_B1 | 5.1 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-075K1L` | — | Divisor ADC tensao banco (baixo) |
| 64 | Potência | **1** | 4 | R_VBK_T1 | 63.4 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0763K4L` | — | Divisor ADC tensao banco (topo) |
| 65 | Potência | **1** | 4 | R_VIN_T1 | 97.6 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0797K6L` | — | Divisor ADC tensao entrada 60V (topo) |

## Resistências 0603 (22 linhas / 44 unid.)

| # | Placa(s) | Qtd | Sug. Folga | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Notas |
|---:|---|---:|---:|---|---|---|---|---|---|---|
| 66 | Potência | **1** | 4 | RON_5V1 | 182 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07182KL` | — | Tempo ON da fonte +5V (LM5017, ~305 kHz) |
| 67 | Potência | **1** | 4 | RUV2_5V1 | 7.68 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-077K68L` | — | Divisor UVLO inferior fonte +5V |
| 68 | Potência | **4** | 10 | R_100_N1, R_100_P1, R_DTRK1, R_G_Q31 | 100 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-07100RL` | — | Filtro Kelvin ISNSP/ISNSN, serie DTRK e R_iso gate Q3_1 |
| 69 | Potência | **3** | 8 | R_10CSA1, R_10CSB1, R_G_Q32 | 10 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-0710RL` | — | Filtro Kelvin CSA/CSB e gate Q3_2 (R_G_Q31 passou para 100 Ohm) |
| 70 | Potência | **4** | 9 | R_3ohm1, R_3ohm2, R_3ohm3, R_3ohm4 | 3 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-073RL` | — | Resistencias de gate M1-M4 |
| 71 | Potência | **1** | 4 | R_FBB1 | 5.62 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-075K62L` | — | Feedback inferior Buck-Boost |
| 72 | Potência | **1** | 4 | R_FBB_5V1 | 57.6 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0757K6L` | — | Feedback inferior fonte +5V (LM5017) |
| 73 | Potência+Controlo | **4** | 9 | R_LED1, R_LED4, R_LED5, R_LED6 | 680 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-07680RL` | — | Limitadores de corrente LEDs de estado 3.3V |
| 74 | Potência+Controlo | **2** | 6 | R_F1, R_LED3 | 1 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-071KL` | — | Compensacao malha corrente Q3 (R_F1) e limitador LED_3V3 |
| 75 | Potência+Controlo | **8** | 15 | R_NTC_LED_PU1, R_NTC_PU1, R_PP1, R_TRIG_RO1, R_VD_B1, R_boot0, Rnflt1, Rsync1 | 10 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0710KL` | — | Pull-ups/pull-downs, NTCs e divisor inferior ADC_VDRAIN |
| 76 | Controlo | **1** | 4 | R_VSET_B1 | 11 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0711KL` | `ERJ-3EKF1102V` | Divisor inferior VSET (121k/11k -> 0.252V @ V_DAC=3.02V, 7.20A) |
| 77 | Potência+Controlo | **4** | 10 | R_DTRK_PD1, R_PD1, R_PD2, R_VD_T1 | 100 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07100KL` | — | Pull-downs seguros (incl. DTRK) e divisor superior ADC_VDRAIN |
| 78 | Controlo | **1** | 4 | R_PULSE1 | 15 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0715KL` | — | Temporizacao hardware limitador pulso 1 ms |
| 79 | Potência | **1** | 4 | R_RIP5V1 | 82.5 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0782K5L` | — | Resistencia injecao ripple LM5017 |
| 80 | Potência | **1** | 4 | R_Rt1 | 73.2 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0773K2L` | — | Frequencia de comutacao LM51770 |
| 81 | Potência | **1** | 4 | R_UV2 | 2.67 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-072K67L` | — | Divisor UVLO inferior LM51770 |
| 82 | Potência | **1** | 4 | R_VIN_B1 | 5.1 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-075K1L` | — | Divisor ADC tensao entrada (baixo) |
| 83 | Controlo | **1** | 4 | R_VSET_T1 | 121 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07121KL` | — | Divisor referencia corrente LED (topo) |
| 84 | Potência | **1** | 4 | Rcfg1 | 2.7 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-072K7L` | — | Configuracao modo LM51770 |
| 85 | Potência | **1** | 4 | Rcomp1 | 56.2 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0756K2L` | — | Compensacao malha LM51770 |
| 86 | Potência | **1** | 4 | Rimon1 | 43.2 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0743K2L` | — | Monitorizacao corrente IMON do LM51770 |
| 87 | Potência | **1** | 4 | Rslope1 | 124 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07124KL` | — | Compensacao de rampa (SLOPE) LM51770 |

## Cabos, Conectores Externos, Mecânica e Térmica

| Aplicação | Qtd | Sug. Folga | Descrição | Fabricante | MPN | Distribuidor | Notas |
|---|---:|---:|---|---|---|---|---|
| Cabo ROV (J1) | **1** | 2 | Carcaça Fêmea Micro-Fit 3.0 1×8 | Molex | `43645-0800` | Mouser / DigiKey | Encaixa em J1 na Potência (entrada 10–60V + CAN + RS485 + TRIG) |
| Cabo LEDs (J_LED_OUT1 ↔ J_LED_IN1) | **2** | 3 | Carcaça Fêmea Micro-Fit 3.0 1×6 | Molex | `43645-0600` | Mouser / DigiKey | ATENÇÃO: 2x (uma em cada ponta do cabo Potência ↔ LEDs; cravar pino 1->1 .. 6->6!) |
| Terminais Molex (J1 + LEDs) | **20** | 35 | Terminais fêmea cravar 20–24 AWG | Molex | `43030-0007` | Mouser / DigiKey | 8 pinos (J1) + 12 pinos (cabo LEDs 6+6) + sobresselentes de cravação |
| Sanduíche Potência ↔ Controlo | **4** | 4 | Espaçadores Fêmea-Fêmea M3 × 14 mm | Wurth Elektronik | `970140365 (Nylon) / 970140324 (Latão)` | Mouser / DigiKey / Lab | Combina com J_CTRL1 (2.54mm) + J_PWR1 ESQ-110-12-G-D (11.05mm) = 13.59mm (~3.1mm folga sobre Cout1!) |
| Sanduíche Potência ↔ Controlo | **8** | 10 | Parafusos M3 × 6 mm (inox/nylon) | Genérico | `M3x6mm` | Lab / Ferragem | Fixação das 2 placas 85×45 mm nos 4 cantos H1–H4 |
| Placa LEDs Ø32 mm | **2** | 4 | Parafusos M2 (inox/nylon) | Genérico | `M2x6mm / M2x8mm` | Lab / Ferragem | Fixação da placa LEDs nos furos H1/H2 (Ø2.2 mm) |
| Térmica LEDs + Q3_1 | **1** | 1 | Pad térmico silicone ISOLANTE (2–3 mm) | Bergquist / Fujipoly / 3M | `Silicone Pad ≥3 W/m·K (isolante)` | Mouser / DigiKey | Atrás dos 4× XHP70.3 (encostado ao alumínio) e se usar 60fps em Q3_1 (ilha LED1- NÃO é GND!) |
| Cablagens Potência | **1 m** | 2 m | Fio silicone 20 AWG (Vermelho/Preto) | Genérico | `Silicone 20 AWG` | Lab / Mouser | Usar em BANK+ (pinos 1–2), LED1- (pino 3), Vin e GND — ENTRANÇAR BANK+/LED1- (EMI!) |
| Cablagens Sinal | **1 m** | 2 m | Par entrançado 24–26 AWG | Genérico | `24–26 AWG Twisted` | Lab / Mouser | Usar nos pares diferenciais CAN H/L, RS-485 A/B, TRIG A/B e NTC_LED |
| Debug / PC (Opcional) | **1** | 1 | Adaptador USB → RS-485 (ou USB→CAN) + ST-Link V2 | Waveshare / ST | `STLINK-V3MINIE / USB-RS485` | Mouser / DigiKey / Lab | Programar STM32 em J_SWD1 e ver telemetria (Vin, Vbank, NTCs) em tempo real no PC |

## O Que NÃO Comprar (DNP e Footprints Só de Cobre / Furos)

### Opcionais marcados como `DNP` (4 peças — apenas se quiseres testar snubbers em bancada)
| Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN | Nota |
|---:|---|---|---|---|---|---|
| 2 | C_SNB1, C_SNB2 | 680 pF / 100V C0G | 0805 | KEMET | `C0805C681J1GACTU` | DNP — Snubber opcional SW1/SW2 |
| 2 | R_SNB1, R_SNB2 | 3 Ohm 1% 0.125W | 0805 | Yageo | `RC0805FR-073RL` | DNP — Snubber opcional SW1/SW2 |

### Apenas cobre ou furos mecânicos nas 3 PCBs (29 footprints — não existem peças eletrónicas)
- **Potência (20):** 4 furos M3 (`H1`–`H4`), 5 net-ties (`NT_CSA1`, `NT_CSB1`, `NT_GND1`, `NT_ISNSN1`, `NT_ISNSP1`), 11 test points (`TP_*`).
- **Controlo (7):** 4 furos M3 (`H1`–`H4`), 3 solder jumpers de terminação `120 Ω` (`JP_CAN1`, `JP_RS1`, `JP_TRG1`).
- **LEDS (2):** 2 furos M2 (`H1`, `H2`).
