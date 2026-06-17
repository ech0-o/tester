#include "MCIMX6Y2.h"
#include "fsl_iomuxc.h"

static int s_ClkInit(void);
static int s_LedInit(void);
static inline void s_Delay(u32_t DelayCnt);
static int s_LedOn(void);
static int s_LedOff(void);

int main(int argc, char ** argv)
{
	(void)s_ClkInit();
	(void)s_LedInit();

	while(1){
		(void)s_LedOn();
		(void)s_Delay(0xffffff);

		(void)s_LedOff();
		(void)s_Delay(0xffffff);
	}

	return 0;
}

static int s_ClkInit(void)
{
	CCM->CCGR0 = 0xFFFFFFFF;
	CCM->CCGR1 = 0xFFFFFFFF;
	CCM->CCGR2 = 0xFFFFFFFF;
	CCM->CCGR3 = 0xFFFFFFFF;
	CCM->CCGR4 = 0xFFFFFFFF;
	CCM->CCGR5 = 0xFFFFFFFF;
	CCM->CCGR6 = 0xFFFFFFFF;
}

static int s_LedInit(void)
{
	IOMUXC_SetPinMux(IOMUXC_GPIO1_IO03_GPIO1_IO03, 0);
	IOMUXC_SetPinConfig(IOMUXC_GPIO1_IO03_GPIO1_IO03, 0x10B0);
	GPIO1->GDIR |= (1u << 3);
	GPIO1->DR &= ~(1u << 3);
}

static inline void s_Delay(u32_t DelayCnt)
{
	while(DelayCnt > 0) { --DelayCnt; }
}

static int s_LedOn(void)
{
	GPIO1->DR &= ~(1u << 3);
}

static int s_LedOff(void)
{
	GPIO1->DR |= (1u << 3);
}

