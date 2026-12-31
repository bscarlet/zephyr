.. zephyr:board:: redboard_artemis

Overview
********

The SparkFun RedBoard Artemis (DEV-15444) is an Arduino Uno R3 footprint board
powered by the SparkFun Artemis module (Ambiq Micro Apollo3 Blue, ARM Cortex-M4F
running at 48 MHz with 96 MHz burst mode, 1 MB Flash, 384 KB SRAM, and BLE 5.0).

Hardware
========

- Ambiq Apollo3 Blue SoC (AMA3B1KK-KBR)
- On-board blue user LED on Arduino D13 (Apollo3 pad 5, active high)
- USB-C serial bridge (CH340C) on UART0 (TX: pad 48, RX: pad 49)
- Qwiic 3.3V I2C connector on IOM4 (SCL: pad 39, SDA: pad 40)
- Arduino SPI header on IOM0 (SCK: pad 5, MISO: pad 6, MOSI: pad 7)
- Digital PDM MEMS microphone (DATA: pad 36, CLK: pad 37)
- 32.768 kHz external crystal for RTC
- Unpopulated 10-pin Cortex Debug (SWD) header

Flash Layout
============

Applications are linked at ``0x10000`` to coexist with the Ambiq ROM Secure
Bootloader (``0x00000``–``0x0C000``) and SparkFun Variable Loader (SVL)
(``0x0C000``–``0x10000``).

Programming and Debugging
*************************

Building
========

.. zephyr-app-commands::
   :zephyr-app: samples/basic/blinky
   :board: redboard_artemis
   :goals: build

Flashing via USB-C (SparkFun SVL)
=================================

``west flash`` uses SparkFun's SVL uploader over USB-C by default (requires
``pyserial`` in your Python environment):

.. code-block:: console

   west flash

To specify a serial port or baud rate explicitly:

.. code-block:: console

   west flash -- --port /dev/cu.usbserial-1410 --baud 921600

Flashing via J-Link (SWD)
=========================

If a J-Link debugger is attached to the 10-pin SWD header:

.. code-block:: console

   west flash -r jlink
