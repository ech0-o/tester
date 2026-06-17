root@ubuntu:/home/echo/mk# cat common.mk
# common.mk - A general Makefile template (supports multiple source directories)
# The following variables must be defined in the client Makefile:
#   TARGET        - Name of the final executable
#   SRC_DIRS      - List of source directories (space-separated)
#   BUILD_DIR     - Directory for build outputs (executable and intermediate files)
#   INC_DIRS      - List of header file directories (space-separated)
#   EXCLUDE_FILES - List of source file names to exclude (only filenames, without paths;
#                   all files with the same name across directories will be excluded)
# Optional variables:
#   CROSS_COMPILE - Prefix of the cross-compilation toolchain
#   CFLAGS, CPPFLAGS, ASFLAGS, LDFLAGS, LIBS
#
# Note: Due to the use of VPATH, source files in different directories **must have unique names**.
#       Otherwise, accidental overwrites may occur. If you need to support duplicate filenames,
#       consider using an alternative approach (e.g., explicit path handling).

ifndef TARGET
$(error TARGET is not defined)
endif

ifndef SRC_DIRS
$(error SRC_DIRS is not defined)
endif

ifndef BUILD_DIR
$(error BUILD_DIR is not defined)
endif

# definition of cross-compilation toolchain
CROSS_COMPILE ?=
CC = ${CROSS_COMPILE}gcc
AS = ${CROSS_COMPILE}as
LD = ${CROSS_COMPILE}ld
OBJDUMP = ${CROSS_COMPILE}objdump
OBJCOPY = ${CROSS_COMPILE}objcopy
RM = rm -f
MKDIR = mkdir -p
CP = cp
ECHO = @ echo

# VPATH definiton of source directories
VPATH = ${SRC_DIRS}

# header file directories
INC_FLAGS = $(addprefix -I,${INC_DIRS})
CPPFLAGS += ${INC_FLAGS}

# find all source files with full directory path
SRCS = $(foreach dir,${SRC_DIRS}, $(wildcard ${dir}/*.c ${dir}/*.s ${dir}/*.S))

# delete source files by EXCLUDE_FILES from SRCS
ifdef EXCLUDE_FILES
SRCS := $(foreach f, ${SRCS}, $(if $(filter $(notdir ${f}), ${EXCLUDE_FILES}),,${f}))
endif

# generate all object files
OBJS = $(addprefix ${BUILD_DIR}/, $(notdir $(SRCS:.c=.o)))
OBJS := $(OBJS:.s=.o)
OBJS := $(OBJS:.S=.o)


# dependence files
DEPS = $(OBJS:.o=.d)

# create directory if not exist
$(shell ${MKDIR} ${BUILD_DIR})

.PHONY: all debug clean test

all:${TARGET} ${TARGET}.dis
	${CP} ${TARGET} ${BUILD_DIR}
	${CP} ${TARGET}.dis ${BUILD_DIR}

${TARGET} : ${OBJS}
	${LD} ${LDFLAGS} $^ -o $@ ${LIBS}

${TARGET}.dis : ${TARGET}
	${OBJDUMP} -s -d $< > $@

-include ${DEPS}

$(BUILD_DIR)/%.o: %.c
	$(CC) -c $(CFLAGS) $(CPPFLAGS) $< -o $@
	@set -e; rm -f $(BUILD_DIR)/$*.d; \
	$(CC) -MM $(CPPFLAGS) $< > $(BUILD_DIR)/$*.d.$$$$; \
	sed 's,\($*\)\.o[ :]*,$(BUILD_DIR)/\1.o $(BUILD_DIR)/$*.d : ,g' < $(BUILD_DIR)/$*.d.$$$$ > $(BUILD_DIR)/$*.d; \
	rm -f $(BUILD_DIR)/$*.d.$$$$

$(BUILD_DIR)/%.o: %.s
	$(CC) -c $(ASFLAGS) $(CPPFLAGS) $< -o $@
	@set -e; rm -f $(BUILD_DIR)/$*.d; \
	$(CC) -MM $(CPPFLAGS) $< > $(BUILD_DIR)/$*.d.$$$$ 2>/dev/null || true; \
	if [ -s $(BUILD_DIR)/$*.d.$$$$ ]; then \
	        sed 's,\($*\)\.o[ :]*,$(BUILD_DIR)/\1.o $(BUILD_DIR)/$*.d : ,g' < $(BUILD_DIR)/$*.d.$$$$ > $(BUILD_DIR)/$*.d; \
	else \
	        touch $(BUILD_DIR)/$*.d; \
	fi; \
	rm -f $(BUILD_DIR)/$*.d.$$$$

$(BUILD_DIR)/%.o: %.S
	$(CC) -c $(CFLAGS) $(CPPFLAGS) $< -o $@
	@set -e; rm -f $(BUILD_DIR)/$*.d; \
	$(CC) -MM $(CPPFLAGS) $< > $(BUILD_DIR)/$*.d.$$$$; \
	sed 's,\($*\)\.o[ :]*,$(BUILD_DIR)/\1.o $(BUILD_DIR)/$*.d : ,g' < $(BUILD_DIR)/$*.d.$$$$ > $(BUILD_DIR)/$*.d; \
	rm -f $(BUILD_DIR)/$*.d.$$$$

debug:
	@echo "=== Debug Information ==="
	@echo "CROSS_COMPILE: $(CROSS_COMPILE)"
	@echo "CC: $(CC)"
	@echo "AS: $(AS)"
	@echo "LD: $(LD)"
	@echo "OBJDUMP: $(OBJDUMP)"
	@echo "CFLAGS: $(CFLAGS)"
	@echo "CPPFLAGS: $(CPPFLAGS)"
	@echo "ASFLAGS: $(ASFLAGS)"
	@echo "LDFLAGS: $(LDFLAGS)"
	@echo "LIBS: $(LIBS)"
	@echo "SRC_DIRS: $(SRC_DIRS)"
	@echo "BUILD_DIR: $(BUILD_DIR)"
	@echo "INC_DIRS: $(INC_DIRS)"
	@echo "EXCLUDE_FILES: $(EXCLUDE_FILES)"
	@echo "SRCS is ${SRCS}"
	@echo "Source files:"
	@for f in $(SRCS); do echo "  $$f"; done
	@echo "Object files:"
	@for f in $(OBJS); do echo "  $$f"; done
	@echo "Dependency files:"
	@for f in $(DEPS); do echo "  $$f"; done
	@echo "Target: $(TARGET)"
	@echo "========================="

clean:
	${RM} -r ${BUILD_DIR}/*
	${RM} ${TARGET}
	${RM} ${TARGET}.dis

test:
	@echo "SRC_DIRS='$(SRC_DIRS)'"
	@echo "Files found: $(wildcard $(SRC_DIRS)/*.S)"