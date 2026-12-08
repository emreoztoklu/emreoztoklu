# Emre OZTOKLU

![Engineering Beyond Boundaries](assets/banner.svg)

**Embedded Systems Software & Hardware Developer** · Istanbul, Türkiye

*From Silicon to Intelligent Systems*

I work across aerospace and avionics, airborne communications, Ku-band SATCOM, RF and digital modems, and embedded audio. My engineering focus brings together firmware, electronics, digital signal processing, and hardware–software integration. I explore computer vision and edge AI through R&D and public experiments.

[LinkedIn](https://www.linkedin.com/in/emreoztoklu/) · [Email](mailto:emreoztoklu@hotmail.com) · [GitHub](https://github.com/emreoztoklu)

![C/C++, STM32, FreeRTOS, Python, DSP and LVGL](assets/technologies.svg)

## Selected Public Projects

| Public non-fork repository | What it contains |
| --- | --- |
| [FLASH_W25N01GV](https://github.com/emreoztoklu/FLASH_W25N01GV) | C driver code for a W25N01GV SPI NAND flash device, including page access and block erase. |
| [TEST-LVGL-STM32-ST7789](https://github.com/emreoztoklu/TEST-LVGL-STM32-ST7789) | LVGL experiments with an STM32/ST7789 target and an SDL2 desktop test setup. |
| [DSP_STM32F4](https://github.com/emreoztoklu/DSP_STM32F4) | STM32F4 DSP exercises covering signal statistics, convolution, and CMSIS-DSP. |
| [DSP_in_python](https://github.com/emreoztoklu/DSP_in_python) | Python signal-processing experiments with SciPy, including Butterworth filters and response plots. |
| [ReadWavFile](https://github.com/emreoztoklu/ReadWavFile) | C examples for reading RIFF/WAVE headers and audio sample data. |

<details>
<summary>Reference forks and their upstream projects</summary>

| Reference fork | Upstream and topic |
| --- | --- |
| [STM32-Bootloader](https://github.com/emreoztoklu/STM32-Bootloader) | [Embetronicx](https://github.com/Embetronicx/STM32-Bootloader) · STM32 bootloader tutorials |
| [OTA_update_STM32_using_ESP32](https://github.com/emreoztoklu/OTA_update_STM32_using_ESP32) | [ESP32-Musings](https://github.com/ESP32-Musings/OTA_update_STM32_using_ESP32) · STM32 firmware updates via ESP32 |
| [SoapyPlutoSDR](https://github.com/emreoztoklu/SoapyPlutoSDR) | [pothosware](https://github.com/pothosware/SoapyPlutoSDR) · PlutoSDR module for SoapySDR |
| [VL53L5CX-BNO08X-viewer](https://github.com/emreoztoklu/VL53L5CX-BNO08X-viewer) | [ferrolho](https://github.com/ferrolho/VL53L5CX-BNO08X-viewer) · Time-of-flight point-cloud viewer with IMU orientation |
| [STM32_SPI_SDCARD](https://github.com/emreoztoklu/STM32_SPI_SDCARD) | [eziya](https://github.com/eziya/STM32_SPI_SDCARD) · FatFS over SPI on STM32 |

</details>

[Browse all public repositories](https://github.com/emreoztoklu?tab=repositories)


### Engineering Case Studies

- **SPI NAND page reads · W25N01GV.** A host-side C test ran the driver's read path against simulated SPI. It verified the command order and all 2,048 returned bytes, rejected the first invalid page, and rejected a transfer that crossed the page boundary. An injected SPI receive failure exposed a driver issue: the read reported success. This test covers software behavior through a simulated SPI interface. [Driver source](https://github.com/emreoztoklu/FLASH_W25N01GV/blob/df75fd4addae80cea51d4ac764f7c5f318e3f8a4/W25N/Src/w25nxx.c#L377-L450) · [Reproducible host test](scripts/verify_flash_read.py)
- **FIR low-pass convolution · STM32F4.** The example uses CMSIS-DSP to convolve a 320-sample, two-tone input with a 29-tap FIR kernel. Evaluating the checked-in coefficients at 48 kHz gives approximately **+0.02 dB at 1 kHz** and **−68.3 dB at 15 kHz**. Those are calculated filter gains. The repository also includes a debugger capture showing the input and filtered output. [Example code](https://github.com/emreoztoklu/DSP_STM32F4/blob/88003cdc46101deab16e82450ad7359cbd28e987/codes/9_Convolution_CMSIS-DSP/user/main.c#L47-L66) · [FIR coefficients](https://github.com/emreoztoklu/DSP_STM32F4/blob/88003cdc46101deab16e82450ad7359cbd28e987/codes/9_Convolution_CMSIS-DSP/user/waveforms.c#L67-L73) · [Debugger capture](https://github.com/emreoztoklu/DSP_STM32F4/blob/88003cdc46101deab16e82450ad7359cbd28e987/codes/9_Convolution_CMSIS-DSP/data/2022-03-17_14-32-48.png)
- **I2S codec bring-up.** A logic analyzer capture used I2C and I2S/PCM protocol decoding on the same timebase. The trace shows an acknowledged I2C write alongside the I2S bit clock, frame clock, and decoded audio sample words. This check covered control-bus communication and digital audio framing.

## Engineering Focus

| Domain | Focus |
| --- | --- |
| Aerospace & avionics | UAV/UAS systems, airborne communications, safety-critical embedded systems, and system integration |
| SATCOM & RF | Ku-band satellite communications, digital and RF modems, and baseband DSP |
| Embedded software & hardware | Firmware, RTOS, device drivers, flash, hardware bring-up, and verification |
| DSP & embedded audio | Digital filtering, real-time audio streaming, codec integration, and hardware–software interfaces |

The categories below distinguish engineering focus from study topics. Standards and tool names indicate areas of study or application. No formal certification is claimed.

<details>
<summary>Avionics, design assurance & communication protocols</summary>

- **Standards and methods** — DO-178C, DO-254, safety-critical embedded software, Design Assurance Levels (DAL), requirements traceability, HLR/LLR, requirements-based testing, verification and validation, MC/DC, MISRA-C, static and dynamic analysis, and configuration management.
- **Avionics data buses** — MIL-STD-1553, ARINC 429, ARINC 664, and AFDX.
- **Embedded connectivity** — CAN/CAN FD, UART, SPI, I2C, I2S, USB, RS-232/422/485, Ethernet, TCP/IP, and UDP. Related topics include J1939, UDS, MQTT, Modbus, lwIP, and Wireshark.
- **Further study** — DO-160, DO-330, DO-331, DO-332, DO-333, ARP4754B, ARP4761A, MIL-STD-461, MIL-STD-810, MBSE, IBM DOORS, Jama, Polarion, VectorCAST, LDRA, Polyspace, and Coverity. Systems engineering documentation includes ICD, SRS, SDD, and verification plans.

</details>

<details>
<summary>Airborne SATCOM, RF & digital communication</summary>

- **Engineering topics** — Ku-band SATCOM, airborne satellite communication, RF and digital modems, digital communication, baseband processing, modulation and demodulation, and signal synchronization.
- **SDR and RF analysis tools** — GNU Radio and SigDigger.
- **Research** — SDR, BLOS, DVB-S2/S2X, ASK/FSK/PSK, BPSK/QPSK/QAM, OFDM, FEC, and channel coding.

</details>

<details>
<summary>Embedded audio, codecs & DSP</summary>

- **Audio interfaces and integration** — I2S, SAI, TDM, PCM/PDM, ADC/DAC, audio codec device drivers, I2C/SPI register configuration, digital and low-latency audio processing, DMA-based streaming, circular and double buffering, and full-duplex audio.
- **Timing and format** — MCLK/BCLK/LRCLK, PLL and audio clock configuration, sampling rates, bit depth, and gain control.
- **DSP topics and tools** — FFT/DFT, FIR/IIR, CMSIS-DSP, digital filters, spectral and time/frequency-domain analysis, signal sampling and correlation, fixed-point and floating-point processing, MATLAB, NumPy, and SciPy.

</details>

<details>
<summary>Firmware, RTOS, bootloaders & storage</summary>

- **Firmware and processors** — C, C++, Python, C#, Assembly, ARM Cortex-M, STM32, HAL/LL, CMSIS, BSP, bare metal, DMA, NVIC, interrupts, GPIO, timers/PWM, ADC/DAC, watchdogs, device drivers, hardware bring-up, and FreeRTOS.
- **RTOS topics** — tasks, scheduling, queues, mutexes, semaphores, event groups, task notifications, IPC, and memory management.
- **Boot and storage topics** — bootloader architecture, flash read/write/erase, EEPROM, NAND/NOR flash, SPI flash, QSPI/OSPI, SDIO, SD card, eMMC, FatFS, linker scripts, memory mapping, firmware updates, IAP, OTA, CRC, secure boot, firmware integrity, recovery, and embedded cryptography.
- **Additional platforms and research** — ARM Cortex-A, ESP32, NXP, PIC, AVR, Zephyr, Embedded Linux, device tree, Linux drivers, Yocto, Buildroot, FPGA/SoC, VHDL, Verilog, Xilinx, and Zynq.

</details>

<details>
<summary>Electronics, hardware integration & laboratory</summary>

- **Engineering topics** — analog and digital electronics, PCB design, Altium Designer, KiCad, signal and power integrity, EMI/EMC, hardware–software integration, and hardware verification.
- **RF measurements** — spectrum analyzer, RF power meter, and bit error rate (BER) measurement.
- **Hardware platforms and RF components** — TeamCast, PZ 451, Xilinx Zynq-7045, and AD9361 RF transceiver.
- **Bench and debug tools** — oscilloscope, Saleae Logic Analyzer, Digilent Analog Discovery 2, Kvaser, ST-LINK, Fluke multimeter, JTAG/SWD, and PuTTY for serial console access.
- **Laboratory research** — vector network analyzer, RF signal generator, J-Link, TRACE32, SystemView, HIL/SIL, and BIT/PBIT/CBIT/IBIT.

</details>

<details>
<summary>Embedded GUI, computer vision & edge AI</summary>

- **Public experiments and engineering topics** — LVGL, embedded GUI, HMI, TFT LCD, display and framebuffer integration, OpenCV, image and video processing, and computer vision.
- **Research** — AI, machine learning, deep learning, neural networks, Transformer architectures, NLP, PyTorch, TensorFlow, TensorFlow Lite Micro, ONNX, TinyML, Edge AI, model optimization, and quantization.

</details>

<details>
<summary>Development environments & engineering practices</summary>

- **IDEs and platforms** — STM32CubeIDE, STM32CubeMX, Keil MDK, IAR Embedded Workbench, MPLAB X, Visual Studio, Visual Studio Code, MATLAB, Arduino IDE, PlatformIO, Linux, Windows, Android, PyCharm, and Jupyter.
- **Build and delivery** — Git, GitHub Actions, CMake, Makefile, GCC, GDB, Bash, Docker, and CI/CD.
- **Engineering practices** — modular design, OOP, embedded design patterns, code review, unit and integration testing, and technical documentation. Other software topics include MS SQL Server and HTML5.

</details>

<details>
<summary>Conceptual embedded signal-processing chain</summary>

```mermaid
flowchart LR
    A["Sensor or audio input"] --> B["Sampling and buffering"]
    B --> C["Digital filtering"]
    C --> D["Application output"]
    B --> E["Verification"]
    C --> E
    D --> E
```

</details>

## GitHub Analytics

![GitHub overview with public repository, star, and contribution counts](profile/stats.svg)

![Top languages by GitHub-reported source bytes in public non-fork repositories](profile/top-langs.svg)

![Daily contributions and trailing average over 90 days](profile/activity-90d.svg)

<details>
<summary>30-day and 365-day contribution activity</summary>

![Daily contributions over 30 days](profile/activity-30d.svg)

![Daily contributions over 365 days](profile/activity-365d.svg)

</details>

Activity counts come from the public GitHub contribution calendar and include the event types GitHub credits as contributions. The language distribution measures repository bytes.

### Contribution Snake

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/emreoztoklu/emreoztoklu/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/emreoztoklu/emreoztoklu/output/github-snake.svg">
  <img alt="Animated contribution snake" src="https://raw.githubusercontent.com/emreoztoklu/emreoztoklu/output/github-snake.svg">
</picture>

## Education

| Institution | Field of study |
| --- | --- |
| International University of Sarajevo | Electrical & Electronics Engineering |
| Marmara University | Electronics & Communication Education |
| Anatolian Technical High School | Electronics |

[Buy Me a Coffee](https://www.buymeacoffee.com/emreoztoklu) · [Ko-fi](https://ko-fi.com/emreoztoklu)

![From Silicon to Intelligent Systems](assets/footer.svg)
