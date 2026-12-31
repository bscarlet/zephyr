# SPDX-License-Identifier: Apache-2.0

# Default runner: SparkFun Variable Loader (SVL) over USB-C serial
board_set_flasher_ifnset(misc-flasher)
board_runner_args(misc-flasher "${CMAKE_CURRENT_LIST_DIR}/support/flash_svl.py" "--python" "${PYTHON_EXECUTABLE}")
include(${ZEPHYR_BASE}/boards/common/misc.board.cmake)

# Optional SWD debugger via J-Link (west flash -r jlink)
board_runner_args(jlink "--device=AMA3B1KK-KBR" "--iface=swd" "--speed=1000")
include(${ZEPHYR_BASE}/boards/common/jlink.board.cmake)
