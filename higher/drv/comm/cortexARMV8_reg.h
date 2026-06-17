#ifndef CORTEX_ARMV8_REG_H
#define CORTEX_ARMV8_REG_H

#if C_ENABLE

typedef unsigned int u32_t;
typedef unsigned short int u16_t;
typedef unsigned char u8_t;

typedef int s32_t;
typedef short int s16_t;
typedef char s8_t;

#define ARMV8_CCM_CCGR0 *((volatile unsigned int *)0x020C4068)
#define ARMV8_CCM_CCGR1 *((volatile unsigned int *)0x020C406C)
#define ARMV8_CCM_CCGR2 *((volatile unsigned int *)0x020C4070)
#define ARMV8_CCM_CCGR3 *((volatile unsigned int *)0x020C4074)
#define ARMV8_CCM_CCGR4 *((volatile unsigned int *)0x020C4078)
#define ARMV8_CCM_CCGR5 *((volatile unsigned int *)0x020C407C)
#define ARMV8_CCM_CCGR6 *((volatile unsigned int *)0x020C4080)

#define ARMV8_GPIO1_IO03 *((volatile unsigned int *)0x020E0068)
#define ARMV8_SW_PAD_GPIO1_IO03_BASE *((volatile unsigned int *)0x020E02F4)
#define ARMV8_GPIO1_GDIR *((volatile unsigned int *)0x0209C004)
#define ARMV8_GPIO1_DR *((volatile unsigned int *)0x0209C000)

static int s_clkInit(void)
{
	u32_t initVal = 0xffffffff;

	ARMV8_CCM_CCGR0 = initVal;
	ARMV8_CCM_CCGR1 = initVal;
	ARMV8_CCM_CCGR2 = initVal;
	ARMV8_CCM_CCGR3 = initVal;
	ARMV8_CCM_CCGR4 = initVal;
	ARMV8_CCM_CCGR5 = initVal;
	ARMV8_CCM_CCGR6 = initVal;
}

#else // else of C_ENABLE

#define ARMV8_CCM_CCGR0 0x020C4068
#define ARMV8_CCM_CCGR1 0x020C406C
#define ARMV8_CCM_CCGR2 0x020C4070
#define ARMV8_CCM_CCGR3 0x020C4074
#define ARMV8_CCM_CCGR4 0x020C4078
#define ARMV8_CCM_CCGR5 0x020C407C
#define ARMV8_CCM_CCGR6 0x020C4080

#define ARMV8_GPIO1_IO03 0x020E0068
#define ARMV8_SW_PAD_GPIO1_IO03_BASE 0x020E02F4
#define ARMV8_GPIO1_GDIR 0x0209C004
#define ARMV8_GPIO1_DR 0x0209C000

#endif // end of C_ENABLE

#endif // end of CORTEX_ARMV8_REG_H

