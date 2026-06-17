#define C_ENABLE (1)

#include "cortexARMV8_reg.h"

static int s_ledInit(void);
static inline void s_delay(u32_t delayCnt);
static int s_ledOn(void);
static int s_ledOff(void);

int main(int argc, char ** argv)
{
	(void)s_clkInit();
	(void)s_ledInit();

	while(1){
		(void)s_ledOn();
		s_delay(0xfffff);

		(void)s_ledOff();
		s_delay(0xfffff);
	}

	return 0;
}

static int s_ledInit(void)
{
		ARMV8_GPIO1_IO03 = 0x5;
		ARMV8_SW_PAD_GPIO1_IO03_BASE = 0x10B0;
		ARMV8_GPIO1_GDIR = 0x8;
}

static inline void s_delay(u32_t delayCnt)
{
	while(delayCnt > 0){
			-- delayCnt;
	}
}

static int s_ledOn(void)
{
	ARMV8_GPIO1_DR &= ~(1u << 3);
}

static int s_ledOff(void)
{
	ARMV8_GPIO1_DR |= (1u << 3);
}

