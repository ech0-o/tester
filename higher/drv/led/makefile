CURR_DIR := $(shell pwd)

CROSS_COMPILE := arm-linux-gnueabihf-
TARGET := led.elf
SRC_DIRS := ${CURR_DIR}
BUILD_DIR := ${CURR_DIR}/output
INC_DIRS := ${CURR_DIR}/../comm
EXCLUDE_FILES := test.c
LIBS = 

LDFLAGS = -nostdlib -Ttext 0X87800000
CFLAGS = 

include ../comm.mk
