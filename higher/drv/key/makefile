CURR_DIR := $(shell pwd)

CROSS_COMPILE := arm-linux-gnueabihf-
TARGET := key.elf
SRC_DIRS := ${CURR_DIR}
BUILD_DIR := ${CURR_DIR}/output
INC_DIRS := ${CURR_DIR}/../comm
EXCLUDE_FILES :=
LIBS =
LDFLAGS = -nostdlib -Tkey.lds
CFLAGS = -std=c11

include ../comm.mk
