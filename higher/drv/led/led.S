#include "cortexARMV8_reg.h"

.global _start

//entry
_start:
    ldr r0, =ARMV8_CCM_CCGR0
    ldr r1, =0xffffffff
    str r1, [r0]

    ldr r0, =ARMV8_CCM_CCGR1
    str r1, [r0]

    ldr r0, =ARMV8_CCM_CCGR2
    str r1, [r0]

    ldr r0, =ARMV8_CCM_CCGR3
    str r1, [r0]

    ldr r0, =ARMV8_CCM_CCGR4
    str r1, [r0]

    ldr r0, =ARMV8_CCM_CCGR5
    str r1, [r0]

    ldr r0, =ARMV8_CCM_CCGR6
    str r1, [r0]

    ldr r0, =ARMV8_GPIO1_IO03
    ldr r1, =0x5
    str r1, [r0]

    ldr r0, =ARMV8_SW_PAD_GPIO1_IO03_BASE
    ldr r1, =0x10B0
    str r1,[r0]

    ldr r0, =ARMV8_GPIO1_GDIR
    ldr r1, =0x00000008
    str r1, [r0]

    ldr r0, =ARMV8_GPIO1_DR
    ldr r1, =0
    str r1, [r0]

loop:
    b loop

