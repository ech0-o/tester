#include "MCIMX6Y2.h"
#include "fsl_iomuxc.h"

static int s_ClkInit(void);
static int s_BeepInit(void);

static inline void s_Delay(u32_t count);
static int s_BeepOn(void);
static int s_BeepOff(void);

int main(int argc, char * argv[])
{
	(void)s_ClkInit();
	(void)s_BeepInit();

	while(1){
			s_Delay(50000);
			(void)s_BeepOn();	

			s_Delay(50000);
			(void)s_BeepOff();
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

	return 0;	
}

static int s_BeepInit(void)
{
	IOMUXC_SetPinMux(IOMUXC_SNVS_SNVS_TAMPER1_GPIO5_IO01, 0);
	IOMUXC_SetPinConfig(IOMUXC_SNVS_SNVS_TAMPER1_GPIO5_IO01, 0x10B0);

	GPIO5->GDIR |= (1u << 1);
	GPIO5->DR |= (1u << 1);

	return 0;	
}

static inline void s_Delay(u32_t count)
{
	while(--count) {}
}

static int s_BeepOn(void)
{
	GPIO5->DR &= ~(1u << 1);

	return 0;
}

static int s_BeepOff(void)
{
	GPIO5->DR |= (1u << 1);

	return 0;
}

