CURR_DIR := $(shell pwd)

CROSS_COMPILE := arm-linux-gnueabihf-
TARGET := led.elf
SRC_DIRS := ${CURR_DIR}
BUILD_DIR := ${CURR_DIR}/output
INC_DIRS := ${CURR_DIR}/../comm
EXCLUDE_FILES :=
LIBS =
LDFLAGS = -nostdlib -Tled.lds
CFLAGS =

include ../comm.mk

