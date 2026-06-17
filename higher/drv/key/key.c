#include "MCIMX6Y2.h"
#include "fsl_iomuxc.h"
#include "fsl_clock.h"

static int s_ClkInit(void);

static int s_LedInit(void);
static int s_LedOn(void);
static int s_LedOff(void);

static int s_BeepInit(void);
static int s_BeepOn(void);
static int s_BeepOff(void);

static int s_KeyInit(void);
static int s_GetKeyState(void);

static void s_Delay(const u32_t cnt);

int main(int argc, char * argv[])
{
    int beepState = 0;

    (void)imx6ul_clkInit(NULLPTR);
    (void)s_ClkInit();

    (void)s_LedInit();
    (void)s_BeepInit();
    (void)s_KeyInit();

    (void)s_LedOff();
    (void)s_BeepOff();

    while(1){

        s_Delay(1);
        
        if(0 == s_GetKeyState()){

            s_Delay(20);

            if(0 == s_GetKeyState()){
                beepState = ! beepState;

                if(beepState == 1){
                    (void)s_BeepOn();
                }else if(beepState == 0){
                    (void)s_BeepOff();
                }
            }
        }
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

static int s_LedInit(void)
{
    IOMUXC_SetPinMux(IOMUXC_GPIO1_IO03_GPIO1_IO03, 0);
    IOMUXC_SetPinConfig(IOMUXC_GPIO1_IO03_GPIO1_IO03, 0x10B0);

    GPIO1->GDIR |= (1u << 3);

    (void)s_LedOff();

    return 0;
}

static int s_LedOn(void)
{
    GPIO1->DR &= ~(1u << 3);

    return 0;
}

static int s_LedOff(void)
{
    GPIO1->DR |= (1u << 3);

    return 0;
}

static int s_BeepInit(void)
{
    IOMUXC_SetPinMux(IOMUXC_SNVS_SNVS_TAMPER1_GPIO5_IO01, 0);
    IOMUXC_SetPinConfig(IOMUXC_SNVS_SNVS_TAMPER1_GPIO5_IO01, 0x10B0);

    GPIO5->GDIR |= (1u << 1);

    (void)s_BeepOff();

    return 0;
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

static int s_KeyInit(void)
{
    IOMUXC_SetPinMux(IOMUXC_UART1_CTS_B_GPIO1_IO18, 0);
    IOMUXC_SetPinConfig(IOMUXC_UART1_CTS_B_GPIO1_IO18, 0x11000);

    GPIO1->GDIR &= ~(1u << 18);

    return 0;
}

static int s_GetKeyState(void)
{
    if(GPIO1->DR & (1u << 18)){
        return 1;
    }

    return 0;	
}

static void s_Delay(const u32_t cnt)
{
    static int ledState = 0;
    static u32_t gs_ticks = 0;

    ++ gs_ticks;

    if(gs_ticks % (0xFFFFF) == 0){
        ledState = !ledState;

        if(1 == ledState){
            (void)s_LedOn();
        }else{
            (void)s_LedOff();
        }
    }
}

