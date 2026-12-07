#!/usr/bin/env python3
"""Compile the W25N01GV read functions on a host with simulated SPI."""

import argparse
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

PREAMBLE = r"""
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define PRIVATE static
#define PUBLIC
#define PAGE_DATA_READ 0x13
#define READ_DATA 0x03
#define W25N_DUMMY_BYTE 0xA5
#define SR2_S3_BUF 0x08
#define SECTOR0_COL_ADDRESS 0
#define W25N_SELECT select_device()
#define W25N_DESELECT deselect_device()

typedef enum { W25_OK, W25_ERROR } W25_RESULT_t;
static const struct {
    unsigned PageCount, PageSize;
    struct { unsigned SR2; } flash_SR;
} _w25nxx = {65536, 2048, {SR2_S3_BUF}};

static uint8_t commands[2][4];
static unsigned writes, reads;
static int selected, fail_read;
static void select_device(void) { assert(!selected); selected = 1; }
static void deselect_device(void) { assert(selected); selected = 0; }
static void W25nxx_WaitForReady(void) {}
static void W25N_Delayus(unsigned delay) { (void)delay; }

static W25_RESULT_t W25N_WriteSpi(uint8_t *bytes, unsigned length) {
    assert(selected && writes < 2 && length == 4);
    memcpy(commands[writes++], bytes, length);
    return W25_OK;
}

static uint8_t pattern(unsigned index) { return (uint8_t)(31 * index + 7); }

static W25_RESULT_t W25N_ReadSpi(uint8_t *buffer, unsigned length) {
    assert(selected && writes == 2 && commands[1][0] == READ_DATA);
    assert(length == 2048);
    ++reads;
    if (fail_read) return W25_ERROR;
    for (unsigned i = 0; i < length; ++i) buffer[i] = pattern(i);
    return W25_OK;
}
"""

HARNESS = r"""
int main(void) {
    uint8_t page[2048] = {0};
    const uint8_t page_command[] = {0x13, 0xA5, 0x12, 0x34};
    const uint8_t read_command[] = {0x03, 0x00, 0x00, 0xA5};

    assert(W25nxx_ReadPage2048(0x1234, page) == W25_OK);
    assert(writes == 2 && reads == 1 && !selected);
    assert(memcmp(commands[0], page_command, 4) == 0);
    assert(memcmp(commands[1], read_command, 4) == 0);
    for (unsigned i = 0; i < sizeof page; ++i) assert(page[i] == pattern(i));
    puts("PASS: command order, page address and all 2048 returned bytes");

    writes = reads = 0;
    assert(W25nxx_ReadPage2048(_w25nxx.PageCount, page) == W25_ERROR);
    assert(writes == 0 && reads == 0 && !selected);
    puts("PASS: first invalid page rejected before SPI access");

    assert(W25nxx_ReadArray(2046, 0x1234, page, 3) == W25_ERROR);
    assert(writes == 1 && reads == 0 && !selected);
    puts("PASS: crossing the page boundary rejected before cache transfer");

    writes = reads = 0;
    fail_read = 1;
    W25_RESULT_t result = W25nxx_ReadPage2048(0x1234, page);
    assert(writes == 2 && reads == 1 && !selected);
    if (result == W25_OK) {
        puts("FINDING: injected SPI receive error returned W25_OK");
    } else {
        assert(result == W25_ERROR);
        puts("PASS: injected SPI receive error propagated");
    }
}
"""


def extract(source, name):
    # Each selected definition begins at column zero and ends with a
    # column-zero brace. Function bodies are copied verbatim.
    match = re.search(
        rf"^(?:PRIVATE|PUBLIC) W25_RESULT_t {name}\([^\n]*\)\s*\{{.*?^\}}",
        source,
        re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise ValueError(f"Driver definition not found: {name}")
    return match.group()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("driver_source", type=Path, help="Path to W25N/Src/w25nxx.c")
    args = parser.parse_args()
    driver = args.driver_source.read_text()
    functions = "\n".join(
        extract(driver, name)
        for name in (
            "W25nxx_PageDataRead",
            "W25nxx_ReadData",
            "W25nxx_ReadArray",
            "W25nxx_ReadPage2048",
        )
    )
    with TemporaryDirectory() as temporary:
        test = Path(temporary) / "read_test.c"
        binary = Path(temporary) / "read_test"
        test.write_text(PREAMBLE + functions + HARNESS)
        subprocess.run(
            ["cc", "-std=c99", "-Wall", "-Wextra", "-Werror", str(test), "-o", str(binary)],
            check=True,
        )
        subprocess.run([str(binary)], check=True)


if __name__ == "__main__":
    main()
