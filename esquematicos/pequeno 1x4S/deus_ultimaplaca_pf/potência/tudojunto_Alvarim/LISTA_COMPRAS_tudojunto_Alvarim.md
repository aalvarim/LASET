# Lista de Compras (BOM) — LASET `pequeno 1x4S` (`tudojunto_Alvarim`)

> **Baseado na versão final validada:** `buck.kicad_sch` + `buck.kicad_pcb` (0 erros ERC/DRC, 0 ligações em falta).
> **Totais da PCB:** **151 componentes reais** distribuídos por **80 linhas de compra** (+ 4 opcionais DNP e 22 footprints apenas de cobre/furos = **177 footprints** no total).
> **Ficheiro para importar na Mouser / DigiKey / Excel:** `BOM_tudojunto_Alvarim.csv` (mesma pasta).

## Dicas rápidas de compra e montagem
1. **Onde encomendar:** **Mouser** ou **DigiKey** permitem comprar praticamente **100% da lista num só carrinho** (a **Mouser** tem inclusive os LEDs `Cree XFLC20` em stock).
2. **Sobresselentes:** Encomendar **+2 a +5 unidades extra** de componentes SMD pequenos (`0603`, `0805`, `SOT-23-5`, `10-VSON`) e **+10 extra** dos `100 nF 50V 0603` (27 usados → comprar 40+).
3. **Atenção a 4 peças críticas:**
   - **`L2` (10 µH):** comprar **`IHLP5050FDER100M01`** (footprint `IHLP-5050`) — **não** comprar o `XAL1010` dos PDFs antigos.
   - **`D_PULSE1`:** comprar **`BAT54WS-7-F`** (**SOD-323 de 2 pinos**), não `BAT54` em SOT-23.
   - **`R_UV1` (16,9 kΩ 0805):** usar **`ERJ-P06F1692V` (0,5 W)** — dissipa `0,16 W` a `60 V`, por isso uma 0805 normal de `0,125 W` sobreaquece.
   - **`RISNS1` (25 mΩ 1206):** usar **`CSR1206FK25L0` (0,5 W)** ou **`WSLP1206R0250FEA` (1 W)** — não usar versão de `0,25 W`.
4. **Montagem térmica:** o dreno de **`Q3_1`** (e a ilha de cobre traseira `LED1-`) **não está a GND** — usar **pad térmico eletricamente isolante** se acoplar ao chassis de alumínio.
5. **Fabrico PCB:** confirmar broca mínima **`0,20 mm`** no fabricante (vias térmicas nos footprints `U_5V1`, `U_TRIG1`, `U_RS485`).

## 1. ICs e Semicondutores (16 linhas / 21 unid.)

| # | Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Distribuidor | Notas |
|---:|---:|---|---|---|---|---|---|---|---|
| 1 | **1** | IC1 | LM517701DCPR | HTSSOP-38 (EP) | Texas Instruments | `LM517701DCPR` | — | DigiKey / Mouser | Controlador Buck-Boost 4-switch 78V |
| 2 | **1** | U_MCU1 | STM32G491CCT6 | LQFP-48 (7x7 mm) | STMicroelectronics | `STM32G491CCT6` | — | DigiKey / Farnell / Mouser | MCU Cortex-M4 170 MHz, 256 KB Flash |
| 3 | **5** | M1, M2, M3, M4, Q3_1 | NVMFS6H836NLT1G (80V N-MOS) | DFN-5x6 (SO-8FL) | onsemi | `NVMFS6H836NLT1G` | — | DigiKey / Mouser | 4x ponte Buck-Boost + 1x regulador LED Q3_1 (usar pad termico isolante em Q3_1) |
| 4 | **1** | Q_REV1 | SQD40P10-40L (100V P-MOS) | TO-252-2 (DPAK) | Vishay Siliconix | `SQD40P10-40L_GE3` | `SQD50P08-25L_GE3` | DigiKey / Mouser | Protecao polaridade inversa 60V |
| 5 | **1** | U_5V1 | LM5017MR (Buck 100V 600mA) | HSOP-8-1EP | Texas Instruments | `LM5017MRX/NOPB` | `LM5017MR/NOPB` | DigiKey / Mouser | Conversor auxiliar VOUT_SW -> +5V |
| 6 | **1** | U_3V3 | TLV70233 (LDO 3.3V 300mA) | SOT-23-5 | Texas Instruments | `TLV70233DBVR` | `TLV75533PDBVR` | DigiKey / Mouser / Farnell | Regulador LDO +5V -> +3.3V |
| 7 | **2** | U_RS485, U_TRIG1 | THVD1400V (RS-485 10Mbps) | 10-VSON (3x3 mm) | Texas Instruments | `THVD1400VDRCR` | — | DigiKey / Mouser | Transceivers diferenciais RS-485 e Trigger (pin 3=DE, pin 4=/RE) |
| 8 | **1** | U_CAN1 | TJA1051T/3 (CAN 5Mbps) | SOIC-8 | NXP | `TJA1051T/3/1J` | `TJA1051T/3/CM` | DigiKey / Mouser / Farnell | Transceiver CAN com VIO separado (3.3V) |
| 9 | **1** | U_CH_SW1 | TMUX1134PWR (Quad SPDT) | TSSOP-20 | Texas Instruments | `TMUX1134PWR` | — | Mouser / DigiKey | Interruptor analogico de selecao de canal |
| 10 | **1** | U_OP1 | TLV9062 (Dual Op-Amp RRIO) | SOIC-8 | Texas Instruments | `TLV9062IDR` | — | DigiKey / Mouser | Amplificador operacional de controlo de corrente LED |
| 11 | **1** | U_CH_AND1 | SN74LVC08ADR (Quad AND) | SOIC-14 | Texas Instruments | `SN74LVC08ADR` | — | DigiKey / Mouser / Farnell | Logica de disparo dos canais |
| 12 | **1** | U_AND1 | 74LVC1G08 (Single AND) | SOT-23-5 | Texas Instruments | `SN74LVC1G08DBVR` | `SN74LVC1G08DBVT` | DigiKey / Mouser / Farnell | Porta AND do circuito de pulso |
| 13 | **1** | U_SCHMITT1 | 74LVC1G17 (Schmitt Buffer) | SOT-23-5 | Diodes Incorporated | `74LVC1G17W5-7` | `SN74LVC1G17DBVR` | DigiKey / Mouser | Buffer Schmitt trigger (pinagem identica a SN74LVC1G17DBVT, maior stock) |
| 14 | **1** | TVS1 | SMCJ60A (TVS 60V 1.5kW) | SMC (DO-214AB) | Littelfuse | `SMCJ60A` | — | DigiKey / Mouser / Farnell | TVS unidirecional de protecao 60V na entrada |
| 15 | **1** | D_REV1 | Zener 12V 500mW | SOD-123 | onsemi | `MMSZ5242BT1G` | `BZT52C12-7-F` | DigiKey / Mouser / Farnell | Protecao Vgs do MOSFET Q_REV1 |
| 16 | **1** | D_PULSE1 | BAT54WS (Schottky 30V) | SOD-323 (2 pinos) | Diodes Incorporated | `BAT54WS-7-F` | `BAT54WS-E3-08` | DigiKey / Mouser / Farnell | ATENCAO: comprar SOD-323 de 2 pinos (NAO SOT-23 de 3 pinos) |

## 2. Potencia e Sensores (8 linhas / 8 unid.)

| # | Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Distribuidor | Notas |
|---:|---:|---|---|---|---|---|---|---|---|
| 17 | **1** | CB61F15A-TR1 | Fusivel 15A / 125V Fast | 2410 (NANO2 SMD) | Eaton - Electronics Division | `CB61F15A-TR1` | `0451015.MRL` | DigiKey / Mouser / Farnell | Fusivel principal entrada 60V |
| 18 | **1** | L2 | 10 uH (>=10A Irms, >=15A Isat) | IHLP-5050 (12.9x13.5 mm) | Vishay Dale | `IHLP5050FDER100M01` | `IHLP5050EZER100M01` | DigiKey / Mouser / Farnell | ATENCAO: footprint IHLP-5050 (NAO comprar XAL1010) |
| 19 | **1** | L_5V1 | 47 uH (Isat 2A) | 6x6 mm (SRN6045TA) | Bourns | `SRN6045TA-470M` | — | DigiKey / Mouser / Farnell | Indutor da fonte auxiliar +5V (LM5017) |
| 20 | **1** | Rcs1 | 4 mOhm 1% 2W (Shunt) | 2512 | Bourns | `CRE2512-FZ-R004E-2` | `WSL25124L000FEA` | DigiKey / Mouser | Shunt de corrente do indutor Buck-Boost |
| 21 | **1** | R_S1 | 50 mOhm 1% 3W (Shunt) | 2512 | Bourns | `CRA2512-FZ-R050ELF` | `WSLP2512R0500FEA` | DigiKey / Mouser | Shunt regulacao corrente LED 5.04A |
| 22 | **1** | RISNS1 | 25 mOhm 1% 0.5W (Shunt) | 1206 | Stackpole Electronics | `CSR1206FK25L0` | `WSLP1206R0250FEA` | DigiKey / Mouser | Shunt corrente carga banco (>=0.5W obrigatorio; nao usar 0.25W) |
| 23 | **1** | R_NTC1 | NTC 10k 1% (B=3380K) | 0603 | Murata | `NCP18XH103F03RB` | — | DigiKey / Mouser / Farnell | Termistor NTC de temperatura da PCB (NAO e resistencia fixa) |
| 24 | **1** | Y_MCU1 | Cristal 24 MHz 18pF 20ppm | 3225 (3.2x2.5mm, 4-SMD) | Abracon | `ABM8-24.000MHZ-B2-T` | `7M-24.000MAAJ-T` | DigiKey / Mouser | Cristal HSE do STM32 (pinos 2 e 4 = GND) |

## 3. Conectores e LEDs (7 linhas / 9 unid.)

| # | Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Distribuidor | Notas |
|---:|---:|---|---|---|---|---|---|---|---|
| 25 | **1** | J1 | Micro-Fit 3.0 1x8 Vertical | 1x8 P3.0mm THT | Molex | `43650-0815` | — | DigiKey / Mouser / Farnell | Entrada 60V + CAN + RS485 + Trigger (8 pinos) |
| 26 | **1** | J_LED_OUT1 | Micro-Fit 3.0 1x6 Vertical | 1x6 P3.0mm THT | Molex | `43650-0615` | — | DigiKey / Mouser / Farnell | Saida para matriz 4 LEDs + NTC_LED (6 pinos) |
| 27 | **1** | J_SWD1 | Header 1x4 2.54mm Vertical | 1x4 P2.54mm THT | Wurth Elektronik | `61300411121` | `PEC04SAAN` | DigiKey / Mouser / Farnell | Conector programacao/debug SWD do STM32 |
| 28 | **1** | LED_3V3 | LED Verde | 0603 | Lite-On | `LTST-C190GKT` | — | DigiKey / Mouser | Indicador alimentacao +3.3V |
| 29 | **2** | LED_ACT1, LED_FLASH1 | LED Amarelo | 0603 | Lite-On | `LTST-C190YKT` | — | DigiKey / Mouser | Indicadores atividade e flash |
| 30 | **2** | LED_BANK1, LED_ERR1 | LED Vermelho | 0603 | Lite-On | `LTST-C190KRKT` | — | DigiKey / Mouser | Indicadores banco carregado (BANK+) e erro |
| 31 | **1** | LED_HB1 | LED Azul | 0603 | Lite-On | `LTST-C190TBKT` | — | DigiKey / Mouser | Indicador heartbeat do MCU |

## 4. Condensadores (18 linhas / 62 unid.)

| # | Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Distribuidor | Notas |
|---:|---:|---|---|---|---|---|---|---|---|
| 32 | **5** | CB1, CB2, CB3, CB4, CB5 | 1000 uF / 50V Eletrolitico SMD | D16 x 17mm SMD (B.Cu) | Wurth Elektronik | `865080663020` | — | DigiKey / Mouser / Farnell | Banco energia flash (WCAP-ASLI) - face traseira B.Cu |
| 33 | **1** | Cbulk1 | 100 uF / 100V Eletrolitico SMD | D16 x 16.5mm SMD (B.Cu) | Chemi-Con | `EMVY101ARA101MLH0S` | `EEE-FK2A101AM` | DigiKey / Mouser | Bulk entrada 60V - face traseira B.Cu |
| 34 | **2** | Cout1_1, Cout1_2 | 68 uF / 50V Hibrido SMD | D8 x 10.5mm SMD | Panasonic | `EEH-ZA1H680P` | — | DigiKey / Mouser / Farnell | Saida Buck-Boost polimero hibrido baixa ESR |
| 35 | **3** | Cout2_1, Cout2_2, Cout2_3 | 15 uF / 100V X7S | 2220 | Cal-Chip Electronics | `GMC55X7S156M100NT` | `C5750X7S2A156M250KB` | DigiKey / Mouser | Ceramicos saida alta corrente Buck-Boost |
| 36 | **3** | Cin1, Cin2, Cin3 | 4.7 uF / 100V X7R | 1210 | Samsung Electro-Mechanics | `CL32B475KCVZW6E` | `CL32B475KBUYNNE` | DigiKey / Mouser | Entrada 60V obrigatorio 100V |
| 37 | **1** | C_OUT_CH1 | 10 uF / 50V X7R | 1210 | Yageo | `CC1210KKX7R9BB106` | — | DigiKey / Mouser / Farnell | Desacoplamento local do canal LED (BANK+) |
| 38 | **1** | C_VCC1 | 47 uF / 16V X5R | 1206 | TDK | `C3216X5R1C476M160AB` | `KGM31HR51C476MU` | DigiKey / Mouser / Farnell | Desacoplamento VCC do LM51770 |
| 39 | **2** | CIN1_5V1, CIN2_5V1 | 2.2 uF / 50V X7R | 1206 | KEMET | `C1206C225K5RACTU` | — | DigiKey / Mouser / Farnell | Entrada da fonte auxiliar +5V (>=50V obrigatorio) |
| 40 | **2** | COUT1_5V1, COUT2_5V1 | 22 uF / 16V X5R | 1206 | Samsung Electro-Mechanics | `CL31A226KOCLFNC` | — | DigiKey / Mouser / Farnell | Saida da fonte auxiliar +5V |
| 41 | **1** | C_VIN_HF1 | 100 nF / 100V X7R | 0805 | Murata | `GCM21BR72A104KA37L` | — | DigiKey / Mouser / Farnell | Desacoplamento HF entrada 60V (100V obrigatorio) |
| 42 | **1** | Css1 | 3.3 uF / 25V X7R | 0805 | Samsung Electro-Mechanics | `CL21B335KAFNNNE` | `GRM21BR71E335KA73L` | DigiKey / Mouser | Soft-start do LM51770 |
| 43 | **1** | Ccomp1 | 1.5 uF / 35V X5R | 0603 | TDK | `C1608X5R1V155K080AC` | — | DigiKey / Mouser / Farnell | Compensacao de malha do LM51770 |
| 44 | **5** | C_VCC5V1, CIN_3V3, COUT_3V3, C_ISNS1, C_MCU_BLK1 | 1 uF / 25V X7R | 0603 | Murata | `GRT188R71E105KE13D` | `CL10B105KA8NNNC` | DigiKey / Mouser / Farnell | Unifica 1u e 1uF (25V X7R serve todos os 5 pontos) |
| 45 | **27** | CAC_5V1, CBias1, Cboot1, Cboot2, C_ADC_BANK1, C_ADC_VIN1, C_AND1, C_CAN_3V3, C_CAN_5V1, C_CH_SW1, C_MCU1, C_MCU2, C_MCU3, C_MCU4, C_NRST1, C_NTC1, C_NTC_LED1, C_OP1, C_PULSE1, C_RS_3V3, C_RS_5V1, C_SCH1, C_TRIG_3V3, C_TRIG_5V1, C_UV1, C_VREF1, C_VSET2 | 100 nF / 50V X7R | 0603 | Samsung Electro-Mechanics | `CL10B104KB8NNNC` | `GRM188R71H104KA93D` | DigiKey / Mouser / Farnell | 50V obrigatorio (CBias1 ve VOUT_SW ~30V); encomendar 35+ unid. com folga |
| 46 | **3** | C_BST5V1, Cimon1, C_VSET1 | 10 nF / 50V X7R | 0603 | Samsung Electro-Mechanics | `CL10B103KB8NNNC` | `GRM188R71H103KA01D` | DigiKey / Mouser / Farnell | Unifica 10n (bootstrap LM5017) e 10nF |
| 47 | **1** | C_RIP1 | 3.3 nF / 50V X7R | 0603 | Samsung Electro-Mechanics | `CL10B332KB8NNNC` | — | DigiKey / Mouser / Farnell | Injecao de ripple LM5017 |
| 48 | **1** | Cdiff1 | 180 pF / 50V C0G/NP0 | 0603 | Murata | `GRM1885C1H181JA01D` | — | DigiKey / Mouser / Farnell | Filtro diferencial CSA/CSB do LM51770 |
| 49 | **2** | C_XTAL1, C_XTAL2 | 18 pF / 50V C0G/NP0 5% | 0603 | Samsung Electro-Mechanics | `CL10C180JB8NNNC` | `GRM1885C1H180JA01D` | DigiKey / Mouser / Farnell | Condensadores de carga do cristal 24 MHz |

## 5. Resistencias 0805 (10 linhas / 12 unid.)

| # | Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Distribuidor | Notas |
|---:|---:|---|---|---|---|---|---|---|---|
| 50 | **3** | R_CAN1, R_RS485, R_TRIG1 | 120 Ohm 1% 0.125W | 0805 | Yageo | `RC0805FR-07120RL` | — | DigiKey / Mouser / Farnell | Terminacao diferencial CAN, RS-485 e Trigger |
| 51 | **1** | R_VBK_B1 | 5.1 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-075K1L` | — | DigiKey / Mouser / Farnell | Divisor ADC tensao banco (baixo) |
| 52 | **1** | R_LED2 | 15 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0715KL` | — | DigiKey / Mouser / Farnell | Limitador LED_BANK1 em BANK+ (~29V) |
| 53 | **1** | R_UV1 | 16.9 kOhm 1% 0.5W Anti-Surge | 0805 | Panasonic | `ERJ-P06F1692V` | `ERJ-P6WF1692V` | DigiKey / Mouser / Farnell | OBRIGATORIO >=0.25W (dissipa 0.16W a 60V; NAO usar 0.125W) |
| 54 | **1** | RUV1_5V1 | 45.3 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0745K3L` | — | DigiKey / Mouser / Farnell | Divisor UVLO superior da fonte +5V |
| 55 | **1** | R_VBK_T1 | 63.4 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0763K4L` | — | DigiKey / Mouser / Farnell | Divisor ADC tensao banco (topo) |
| 56 | **1** | R_VIN_T1 | 97.6 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-0797K6L` | — | DigiKey / Mouser / Farnell | Divisor ADC tensao entrada 60V (topo) |
| 57 | **1** | R_REV1 | 100 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-07100KL` | — | DigiKey / Mouser / Farnell | Polarizacao gate do MOSFET Q_REV1 (60V) |
| 58 | **1** | R_FBT1 | 158 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-07158KL` | — | DigiKey / Mouser / Farnell | Feedback superior Buck-Boost (define 29.1V) |
| 59 | **1** | R_FBT_5V1 | 174 kOhm 1% 0.125W | 0805 | Yageo | `RC0805FR-07174KL` | — | DigiKey / Mouser / Farnell | Feedback superior fonte auxiliar +5V |

## 6. Resistencias 0603 (21 linhas / 39 unid.)

| # | Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (Principal) | Alternativa | Distribuidor | Notas |
|---:|---:|---|---|---|---|---|---|---|---|
| 60 | **4** | R_3ohm1, R_3ohm2, R_3ohm3, R_3ohm4 | 3 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-073RL` | — | DigiKey / Mouser / Farnell | Resistencias de gate M1-M4 |
| 61 | **4** | R_10CSA1, R_10CSB1, R_G_Q31, R_G_Q32 | 10 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-0710RL` | — | DigiKey / Mouser / Farnell | Filtro Kelvin CSA/CSB e gate Q3_1 |
| 62 | **2** | R_100_N1, R_100_P1 | 100 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-07100RL` | — | DigiKey / Mouser / Farnell | Filtro Kelvin ISNSP/ISNSN |
| 63 | **4** | R_LED1, R_LED4, R_LED5, R_LED6 | 680 Ohm 1% 0.1W | 0603 | Yageo | `RC0603FR-07680RL` | — | DigiKey / Mouser / Farnell | Limitadores de corrente LEDs de estado 3.3V |
| 64 | **1** | R_LED3 | 1 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-071KL` | — | DigiKey / Mouser / Farnell | Limitador LED_3V3 |
| 65 | **1** | R_UV2 | 2.67 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-072K67L` | — | DigiKey / Mouser / Farnell | Divisor UVLO inferior LM51770 |
| 66 | **1** | Rcfg1 | 2.7 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-072K7L` | — | DigiKey / Mouser / Farnell | Configuracao modo LM51770 |
| 67 | **1** | R_VIN_B1 | 5.1 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-075K1L` | — | DigiKey / Mouser / Farnell | Divisor ADC tensao entrada (baixo) |
| 68 | **1** | R_FBB1 | 5.62 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-075K62L` | — | DigiKey / Mouser / Farnell | Feedback inferior Buck-Boost |
| 69 | **1** | RUV2_5V1 | 7.68 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-077K68L` | — | DigiKey / Mouser / Farnell | Divisor UVLO inferior fonte +5V |
| 70 | **8** | Rnflt1, Rsync1, R_boot0, R_NTC_LED_PU1, R_NTC_PU1, R_PP1, R_TRIG_RO1, R_VSET_B1 | 10 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0710KL` | — | DigiKey / Mouser / Farnell | Pull-ups/pull-downs, NTCs e divisor VSET (unifica 10k e 10K) |
| 71 | **1** | R_PULSE1 | 15 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0715KL` | — | DigiKey / Mouser / Farnell | Temporizacao hardware limitador pulso 1 ms |
| 72 | **1** | Rimon1 | 43.2 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0743K2L` | — | DigiKey / Mouser / Farnell | Monitorizacao corrente IMON do LM51770 |
| 73 | **1** | Rcomp1 | 56.2 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0756K2L` | — | DigiKey / Mouser / Farnell | Compensacao malha LM51770 |
| 74 | **1** | R_FBB_5V1 | 57.6 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0757K6L` | — | DigiKey / Mouser / Farnell | Feedback inferior fonte +5V (LM5017) |
| 75 | **1** | R_Rt1 | 73.2 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0773K2L` | — | DigiKey / Mouser / Farnell | Frequencia de comutacao LM51770 |
| 76 | **1** | R_RIP5V1 | 82.5 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-0782K5L` | — | DigiKey / Mouser / Farnell | Resistencia injecao ripple LM5017 |
| 77 | **2** | R_PD1, R_PD2 | 100 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07100KL` | — | DigiKey / Mouser / Farnell | Pull-downs seguros |
| 78 | **1** | R_VSET_T1 | 121 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07121KL` | — | DigiKey / Mouser / Farnell | Divisor referencia corrente LED (topo) |
| 79 | **1** | Rslope1 | 124 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07124KL` | — | DigiKey / Mouser / Farnell | Compensacao de rampa (SLOPE) LM51770 |
| 80 | **1** | RON_5V1 | 182 kOhm 1% 0.1W | 0603 | Yageo | `RC0603FR-07182KL` | — | DigiKey / Mouser / Farnell | Tempo ON da fonte +5V (LM5017, ~305 kHz) |

## 7. Componentes Externos à PCB (Matriz LED, Cabos e Mecânica)

| Qtd | Função | Fabricante | MPN | Distribuidor | Notas |
|---:|---|---|---|---|---|
| **4** | LEDs de potência da cadeia `1×4S` (5700K) | Cree LED | `XFLC20-H0-0000-0B000A57E` | **Mouser** | 4 em série na placa externa de LEDs (`~19–26 V @ 5,04 A`) |
| **1** | Ficha fêmea cabo para `J1` (8 pinos) | Molex | `43645-0800` | DigiKey / Mouser / Farnell | Carcaça Micro-Fit 3.0 1×8 (entrada 60V + CAN + RS485 + Trigger) |
| **1** | Ficha fêmea cabo para `J_LED_OUT1` (6 pinos) | Molex | `43645-0600` | DigiKey / Mouser / Farnell | Carcaça Micro-Fit 3.0 1×6 (saída LED + NTC_LED) |
| **20+** | Terminais fêmea cravar (20–24 AWG) | Molex | `43030-0007` | DigiKey / Mouser / Farnell | 14 necessários (8+6) + sobresselentes para cravação |
| **1** | Termistor NTC 10k externo (matriz LED) | Murata / genérico | `NCP18XH103F03RB` *(ou fio 10k B=3380)* | DigiKey / Mouser | Liga aos pinos `5 (NTC_LED)` e `6 (GND)` de `J_LED_OUT1` |
| **1** | Pad térmico **isolante elétrico** para `Q3_1` | Bergquist / Fujipoly / 3M | Silicone pad `≥1 mm` isolante | DigiKey / Mouser / Farnell | Obrigatório se `Q3_1` / `B.Cu LED1-` tocar no chassis metálico |

## 8. NÃO Comprar — Footprints Opcionais (DNP) e Só de Cobre (26 no total)

### Opcionais marcados como `DNP` (não montar de origem; comprar apenas se quiser ter em bancada para *snubbers*)
| Qtd | Referência(s) | Valor | Encapsulamento | Fabricante | MPN (caso precise) | Nota |
|---:|---|---|---|---|---|---|
| 2 | C_SNB1, C_SNB2 | 680 pF / 100V C0G | 0805 | KEMET | `C0805C681J1GACTU` | DNP - Snubber opcional SW1/SW2 |
| 2 | R_SNB1, R_SNB2 | 3 Ohm 1% 0.125W | 0805 | Yageo | `RC0805FR-073RL` | DNP - Snubber opcional SW1/SW2 |

### Apenas cobre / furos mecânicos na PCB (não existem peças para comprar — 22 footprints)
- **Furos de fixação M3 (3×):** `H1`, `H2`, `H3`
- **Net-Ties de cobre (5×):** `NT_CSA1`, `NT_CSB1`, `NT_GND1`, `NT_ISNSN1`, `NT_ISNSP1`
- **Solder Jumpers de terminação (3×):** `JP_CAN1`, `JP_RS1`, `JP_TRG1` *(fechar com gota de solda se precisar de terminação 120 Ω no fim do barramento)*
- **Test Points SMD Ø1,5 mm (11×):** `TP_BANK1`, `TP_COMP1`, `TP_FB1`, `TP_GND1`, `TP_IMON1`, `TP_ISNSP1`, `TP_Q3_1`, `TP_SS1`, `TP_SW1`, `TP_SW2`, `TP_VIN1`
