#ifndef FSL_CLOCK_H
#define FSL_CLOCK_H
        
    /*-------------------------------------------------------------------
     * 日志宏（默认关闭，可按需替换为实际的日志输出）
     *-------------------------------------------------------------------*/
#define FSL_CLOCK_LOG_INFO(fmt, ...)
#define FSL_CLOCK_LOG_TRACE(fmt, ...)
#define FSL_CLOCK_LOG_DEBUG(fmt, ...)
#define FSL_CLOCK_LOG_ERR(fmt, ...)
#define FSL_CLOCK_LOG_EMER(fmt, ...)
#define FSL_CLOCK_LOG_CRIT(fmt, ...)
        
    /*-------------------------------------------------------------------
     * 时钟类型枚举（包含 PLL7）
     *-------------------------------------------------------------------*/
    typedef enum
    {
        e_IMX6UL_PLL1_CLK = 0,
            
        e_IMX6UL_PLL2_CLK,
        e_IMX6UL_PLL2PFD0_CLK,
        e_IMX6UL_PLL2PFD1_CLK,
        e_IMX6UL_PLL2PFD2_CLK,
        e_IMX6UL_PLL2PFD3_CLK,
        
        e_IMX6UL_PLL3_CLK,
        e_IMX6UL_PLL3PFD0_CLK,
        e_IMX6UL_PLL3PFD1_CLK,
        e_IMX6UL_PLL3PFD2_CLK,
        e_IMX6UL_PLL3PFD3_CLK,
    
        e_IMX6UL_PLL4_CLK,
        
        e_IMX6UL_PLL5_CLK,
    
        e_IMX6UL_PLL6_CLK,
        e_IMX6UL_PLL7_CLK,          /* USB2 PLL @ 480 MHz */
    
        e_IMX6UL_AHB_CLK_ROOT,
    
        e_IMX6UL_IPG_CLK_ROOT,
    
        e_IMX6UL_PERCLK_CLK_ROOT,
    
        e_IMX6UL_RSV_CLK,
    }e_IMX6UL_CLK_TYPE_t;
        
    /*-------------------------------------------------------------------
     * 数据结构
     *-------------------------------------------------------------------*/
    typedef struct _imx6ul_clkInfo_s{
        e_IMX6UL_CLK_TYPE_t eClkType;
        unsigned int clkFre;      /* 改为无符号整型，单位 kHz */
    }_imx6ul_clkInfo_t;
        
    typedef struct _imx6ul_clkInfoTbl_s{
        unsigned int tblLen;
        _imx6ul_clkInfo_t tbl[];
    }_imx6ul_clkInfoTbl_t;
        
    /* 函数指针类型，参数也改为 unsigned int */
    typedef int (* _imx6ul_clkInfoInit) (const e_IMX6UL_CLK_TYPE_t eClkType, const unsigned int clkFre);
        

    /*-------------------------------------------------------------------
     * 默认时钟频率宏定义（单位 kHz）
     *-------------------------------------------------------------------*/
#define DEFAULT_IMX6UL_PLL1_CLK_FREQ         (528000U)
#define DEFAULT_IMX6UL_PLL2_CLK_FREQ         (528000U)
#define DEFAULT_IMX6UL_PLL2PFD0_CLK_FREQ     (352000U)
#define DEFAULT_IMX6UL_PLL2PFD1_CLK_FREQ     (594000U)
#define DEFAULT_IMX6UL_PLL2PFD2_CLK_FREQ     (396000U)
#define DEFAULT_IMX6UL_PLL2PFD3_CLK_FREQ     (297000U)
#define DEFAULT_IMX6UL_PLL3_CLK_FREQ         (480000U)
#define DEFAULT_IMX6UL_PLL3PFD0_CLK_FREQ     (720000U)
#define DEFAULT_IMX6UL_PLL3PFD1_CLK_FREQ     (540000U)
#define DEFAULT_IMX6UL_PLL3PFD2_CLK_FREQ     (508240U)
#define DEFAULT_IMX6UL_PLL3PFD3_CLK_FREQ     (454740U)
#define DEFAULT_IMX6UL_PLL4_CLK_FREQ         (650000U)
#define DEFAULT_IMX6UL_PLL5_CLK_FREQ         (650000U)
#define DEFAULT_IMX6UL_PLL6_CLK_FREQ         (0U)
#define DEFAULT_IMX6UL_PLL7_CLK_FREQ         (480000U)
#define DEFAULT_IMX6UL_AHB_CLK_ROOT_FREQ     (132000U)
#define DEFAULT_IMX6UL_IPG_CLK_ROOT_FREQ     (66000U)
#define DEFAULT_IMX6UL_PERCLK_CLK_ROOT_FREQ  (66000U)

    /*-------------------------------------------------------------------
     * 默认时钟配置表（共 18 项，频率单位 kHz，原 MHz 值 × 1000）
     * 小数频率已四舍五入到整数
     *-------------------------------------------------------------------*/
#define DEFAULT_IMX6UL_CLK_INFO {                                           \
        18,                                                                 \
        {                                                                   \
            {e_IMX6UL_PLL1_CLK,       DEFAULT_IMX6UL_PLL1_CLK_FREQ},        \
            {e_IMX6UL_PLL2_CLK,       DEFAULT_IMX6UL_PLL2_CLK_FREQ},        \
            {e_IMX6UL_PLL2PFD0_CLK,   DEFAULT_IMX6UL_PLL2PFD0_CLK_FREQ},    \
            {e_IMX6UL_PLL2PFD1_CLK,   DEFAULT_IMX6UL_PLL2PFD1_CLK_FREQ},    \
            {e_IMX6UL_PLL2PFD2_CLK,   DEFAULT_IMX6UL_PLL2PFD2_CLK_FREQ},    \
            {e_IMX6UL_PLL2PFD3_CLK,   DEFAULT_IMX6UL_PLL2PFD3_CLK_FREQ},    \
            {e_IMX6UL_PLL3_CLK,       DEFAULT_IMX6UL_PLL3_CLK_FREQ},        \
            {e_IMX6UL_PLL3PFD0_CLK,   DEFAULT_IMX6UL_PLL3PFD0_CLK_FREQ},    \
            {e_IMX6UL_PLL3PFD1_CLK,   DEFAULT_IMX6UL_PLL3PFD1_CLK_FREQ},    \
            {e_IMX6UL_PLL3PFD2_CLK,   DEFAULT_IMX6UL_PLL3PFD2_CLK_FREQ},    \
            {e_IMX6UL_PLL3PFD3_CLK,   DEFAULT_IMX6UL_PLL3PFD3_CLK_FREQ},    \
            {e_IMX6UL_PLL4_CLK,       DEFAULT_IMX6UL_PLL4_CLK_FREQ},        \
            {e_IMX6UL_PLL5_CLK,       DEFAULT_IMX6UL_PLL5_CLK_FREQ},        \
            {e_IMX6UL_PLL6_CLK,       DEFAULT_IMX6UL_PLL6_CLK_FREQ},        \
            {e_IMX6UL_PLL7_CLK,       DEFAULT_IMX6UL_PLL7_CLK_FREQ},        \
            {e_IMX6UL_AHB_CLK_ROOT,   DEFAULT_IMX6UL_AHB_CLK_ROOT_FREQ},    \
            {e_IMX6UL_IPG_CLK_ROOT,   DEFAULT_IMX6UL_IPG_CLK_ROOT_FREQ},    \
            {e_IMX6UL_PERCLK_CLK_ROOT,DEFAULT_IMX6UL_PERCLK_CLK_ROOT_FREQ}, \
        }                                               \
    }
    
    /*===================================================================
     * 内部辅助函数实现
     *===================================================================*/

    // 无符号整数除法，返回 a / b
    // 若 b == 0，则返回 0（可根据需要修改为死循环或触发异常）
    unsigned int __aeabi_uidiv(unsigned int a, unsigned int b)
    {
        if (b == 0) {
            // 除零处理：通常应触发异常，这里简单返回 0
            return 0;
        }

        unsigned int quotient = 0;
        unsigned int remainder = 0;

        // 从最高位开始逐位计算
        for (int i = 31; i >= 0; i--) {
            remainder <<= 1;
            remainder |= (a >> i) & 1;

            if (remainder >= b) {
                remainder -= b;
                quotient |= (1u << i);
            }
        }
        return quotient;
    }
    /**
     * @brief  从默认配置表中按索引取出一个时钟项
     */
    static _imx6ul_clkInfo_t* _getNextClkInfoFrmDefCfgTbl(int idx, _imx6ul_clkInfoTbl_t *pTbl)
    {
        if (pTbl != NULL && idx >= 0 && (unsigned int)idx < pTbl->tblLen) {
            return &pTbl->tbl[idx];
        }
        return NULL;
    }
        
    /**
     * @brief  用用户自定义配置覆盖默认时钟频率
     */
    static void _fixClkInfoByUsrData(_imx6ul_clkInfo_t *pDefInfo, _imx6ul_clkInfoTbl_t *pUsrTbl)
    {
        if (pDefInfo == NULL || pUsrTbl == NULL || pUsrTbl->tblLen == 0) {
            return;
        }
    
        for (unsigned int i = 0; i < pUsrTbl->tblLen; i++) {
            if (pUsrTbl->tbl[i].eClkType == pDefInfo->eClkType) {
                pDefInfo->clkFre = pUsrTbl->tbl[i].clkFre;
                break;
            }
        }
    }
        
    /**
     * @brief  判断是否应跳过当前时钟
     */
    static int _needSkipCurrClkInfo(const _imx6ul_clkInfo_t *pClkInfo)
    {
        static const e_IMX6UL_CLK_TYPE_t skipClkTypeTbl[] = {
            e_IMX6UL_PLL2_CLK,
            e_IMX6UL_PLL3_CLK,
            e_IMX6UL_PLL4_CLK,
            e_IMX6UL_PLL5_CLK,
            e_IMX6UL_PLL6_CLK,
            e_IMX6UL_PLL7_CLK,
        };
        static const int skipClkTypeTblSze = sizeof(skipClkTypeTbl)/sizeof(skipClkTypeTbl[0]);
    
        if (pClkInfo == NULL) return 1;
        /* 频率为 0 表示跳过（单位 kHz） */
        if (pClkInfo->clkFre == 0) return 1;
        if (pClkInfo->eClkType >= e_IMX6UL_RSV_CLK) return 1;
    
        for(int i = 0; i < skipClkTypeTblSze; i++){
            if(pClkInfo->eClkType == skipClkTypeTbl[i]){
                return 1;
            }
        }
    
        return 0;
    }
        
    /*-------------------------------------------------------------------
     * 各时钟底层初始化函数（示例空壳，参数 freq 的单位为 kHz）
     *-------------------------------------------------------------------*/
    static int _init_pll1(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
    
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL1 to %u kHz", freq); return 0;

#else
#define _MAX_DIV_SELECT_VAL (108)
#define _MIN_DIV_SELECT_VAL (54)

#define _MIN_ARM_PODF_VAL (0)
#define _MAX_ARM_PODF_VAL (7)

        if(type != e_IMX6UL_PLL1_CLK){
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL1_CLK, type);
            return -1;
        }

        //如果 CCSR 中的 PLL1_SW_CLK_SEL 为 0， 即当前为 PLL1_MAIN_CLK 时才修改
        if(0x0 == (CCM->CCSR & (1u << 2))){
            // 配置 CCSR 中的 STEP_SEL 为0，即选择 OSC_CLK
            CCM->CCSR &= ~(1u << 8);

            //配置 CCSR 中的 PLL1_SW_CLK_SEL 为 1， 即选择 STEP_CLK
            CCM->CCSR |= (1u << 2);
        }

        unsigned char _arm_podf = _MIN_ARM_PODF_VAL;
        unsigned int _freq = freq / 1000; //unit MHz
        unsigned int _div_select = 0;

        for(; _arm_podf <= _MAX_ARM_PODF_VAL; _arm_podf++){
            _div_select = (_freq * 2 * (_arm_podf + 1)) / 24;
            
            if((_div_select > _MAX_DIV_SELECT_VAL) || (_div_select < _MIN_DIV_SELECT_VAL)){
                _div_select = 0;
                continue;
            }

            break;
        }

        //设置 CACRR 的 ARM_PODF 为 _arm_podf，即 _arm_podf + 1 分频
        CCM->CACRR = _arm_podf;

        //使能 PLL1_MAIN_CLK 并设置 _div_select 
        CCM_ANALOG->PLL_ARM = (1 << 13) | (_div_select & 0x7F);

        //配置 CCSR 中的 PLL1_SW_CLK_SEL 为 0， 即选择 PLL1_MAIN_CLK
        CCM->CCSR &= ~(1 << 2);

        FSL_CLOCK_LOG_INFO("Init PLL1 to %u kHz", freq);

        return 0;
        
#endif
    }
    static int _init_pll2(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL2 to %u kHz", freq); return 0;
    }
    static int _init_pll2_pfd0(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL2 PFD0 to %u kHz", freq); return 0;
#else
#define _MIN_PFD0_FRAC (12)
#define _MAX_PFD0_FRAC (35)

#define _PFD0_CLKGATE_OFF (7)
#define _PFD0_STABLE_OFF (6)
#define _PFD0_FRAC_OFF (0)
#define _PFD0_FRAC_MASK (0x3F)

        if(type != e_IMX6UL_PLL2PFD0_CLK){
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL2PFD0_CLK, type);
            return -1;
        }

        //power off  PFD0 clock
        //CCM_ANALOG->PFD_528 |= 1u << _PFD0_CLKGATE_OFF;

        unsigned int _freq = freq / 1000; //unit MHz
        unsigned int _PFD0_FRAC = 528 * 18 / _freq;
        if ((_PFD0_FRAC >= _MIN_PFD0_FRAC) && (_PFD0_FRAC <= _MAX_PFD0_FRAC)){
            CCM_ANALOG->PFD_528 &= ~(_PFD0_FRAC_MASK << _PFD0_FRAC_OFF);
            CCM_ANALOG->PFD_528 |= (_PFD0_FRAC & _PFD0_FRAC_MASK);
        }

        //power on PFD0 clock
        //CCM_ANALOG->PFD_528 &= ~(1u << _PFD0_CLKGATE_OFF);

        FSL_CLOCK_LOG_INFO("Init PLL2 PFD0 to %u kHz", freq); 

        return 0;
#endif
    }
    
    static int _init_pll2_pfd1(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL2 PFD1 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)
    
#define _PFD1_CLKGATE_OFF (15)
#define _PFD1_STABLE_OFF  (14)
#define _PFD1_FRAC_OFF    (8)
    
        if (type != e_IMX6UL_PLL2PFD1_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL2PFD1_CLK, type);
            return -1;
        }
    
        // 门控 PFD1
        //CCM_ANALOG->PFD_528 |= (1u << _PFD1_CLKGATE_OFF);
    
        unsigned int _freq = freq / 1000; // MHz
        unsigned int _frac = (528 * 18) / _freq;
    
        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            // 清除原 FRAC 字段
            CCM_ANALOG->PFD_528 &= ~(_PFD_FRAC_MASK << _PFD1_FRAC_OFF);
            // 设置新 FRAC
            CCM_ANALOG->PFD_528 |= ((_frac & _PFD_FRAC_MASK) << _PFD1_FRAC_OFF);
        }
    
        // 解除门控
        //CCM_ANALOG->PFD_528 &= ~(1u << _PFD1_CLKGATE_OFF);
    
        FSL_CLOCK_LOG_INFO("Init PLL2 PFD1 to %u kHz", freq);
        return 0;
#endif
    }
    
    static int _init_pll2_pfd2(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL2 PFD2 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)
    
#define _PFD2_CLKGATE_OFF (23)
#define _PFD2_STABLE_OFF  (22)
#define _PFD2_FRAC_OFF    (16)
    
        if (type != e_IMX6UL_PLL2PFD2_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL2PFD2_CLK, type);
            return -1;
        }
    
        //CCM_ANALOG->PFD_528 |= (1u << _PFD2_CLKGATE_OFF);
    
        unsigned int _freq = freq / 1000;
        unsigned int _frac = (528 * 18) / _freq;
    
        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            CCM_ANALOG->PFD_528 &= ~(_PFD_FRAC_MASK << _PFD2_FRAC_OFF);
            CCM_ANALOG->PFD_528 |= ((_frac & _PFD_FRAC_MASK) << _PFD2_FRAC_OFF);
        }
    
        //CCM_ANALOG->PFD_528 &= ~(1u << _PFD2_CLKGATE_OFF);
    
        FSL_CLOCK_LOG_INFO("Init PLL2 PFD2 to %u kHz", freq);
        return 0;
#endif
    }
    
    static int _init_pll2_pfd3(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL2 PFD3 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)
    
#define _PFD3_CLKGATE_OFF (31)
#define _PFD3_STABLE_OFF  (30)
#define _PFD3_FRAC_OFF    (24)
    
        if (type != e_IMX6UL_PLL2PFD3_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL2PFD3_CLK, type);
            return -1;
        }
    
        //CCM_ANALOG->PFD_528 |= (1u << _PFD3_CLKGATE_OFF);
    
        unsigned int _freq = freq / 1000;
        unsigned int _frac = (528 * 18) / _freq;
    
        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            CCM_ANALOG->PFD_528 &= ~(_PFD_FRAC_MASK << _PFD3_FRAC_OFF);
            CCM_ANALOG->PFD_528 |= ((_frac & _PFD_FRAC_MASK) << _PFD3_FRAC_OFF);
        }
    
        //CCM_ANALOG->PFD_528 &= ~(1u << _PFD3_CLKGATE_OFF);
    
        FSL_CLOCK_LOG_INFO("Init PLL2 PFD3 to %u kHz", freq);
        return 0;
#endif
    }
    static int _init_pll3(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL3 to %u kHz", freq); return 0;
    }
    static int _init_pll3_pfd0(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL3 PFD0 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)

#define _PFD0_CLKGATE_OFF (7)
#define _PFD0_STABLE_OFF  (6)
#define _PFD0_FRAC_OFF    (0)

        if (type != e_IMX6UL_PLL3PFD0_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL3PFD0_CLK, type);
            return -1;
        }

        // 门控 PFD0
        //CCM_ANALOG->PFD_480 |= (1u << _PFD0_CLKGATE_OFF);

        unsigned int _freq = freq / 1000; // MHz
        unsigned int _frac = (480 * 18) / _freq;

        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            CCM_ANALOG->PFD_480 &= ~(_PFD_FRAC_MASK << _PFD0_FRAC_OFF);
            CCM_ANALOG->PFD_480 |= ((_frac & _PFD_FRAC_MASK) << _PFD0_FRAC_OFF);
        }

        // 解除门控
        //CCM_ANALOG->PFD_480 &= ~(1u << _PFD0_CLKGATE_OFF);

        FSL_CLOCK_LOG_INFO("Init PLL3 PFD0 to %u kHz", freq);
        return 0;
#endif
    }

    static int _init_pll3_pfd1(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL3 PFD1 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)

#define _PFD1_CLKGATE_OFF (15)
#define _PFD1_STABLE_OFF  (14)
#define _PFD1_FRAC_OFF    (8)

        if (type != e_IMX6UL_PLL3PFD1_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL3PFD1_CLK, type);
            return -1;
        }

        //CCM_ANALOG->PFD_480 |= (1u << _PFD1_CLKGATE_OFF);

        unsigned int _freq = freq / 1000;
        unsigned int _frac = (480 * 18) / _freq;

        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            CCM_ANALOG->PFD_480 &= ~(_PFD_FRAC_MASK << _PFD1_FRAC_OFF);
            CCM_ANALOG->PFD_480 |= ((_frac & _PFD_FRAC_MASK) << _PFD1_FRAC_OFF);
        }

        //CCM_ANALOG->PFD_480 &= ~(1u << _PFD1_CLKGATE_OFF);

        FSL_CLOCK_LOG_INFO("Init PLL3 PFD1 to %u kHz", freq);
        return 0;
#endif
    }

    static int _init_pll3_pfd2(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL3 PFD2 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)

#define _PFD2_CLKGATE_OFF (23)
#define _PFD2_STABLE_OFF  (22)
#define _PFD2_FRAC_OFF    (16)

        if (type != e_IMX6UL_PLL3PFD2_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL3PFD2_CLK, type);
            return -1;
        }

        //CCM_ANALOG->PFD_480 |= (1u << _PFD2_CLKGATE_OFF);

        unsigned int _freq = freq / 1000;
        unsigned int _frac = (480 * 18) / _freq;

        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            CCM_ANALOG->PFD_480 &= ~(_PFD_FRAC_MASK << _PFD2_FRAC_OFF);
            CCM_ANALOG->PFD_480 |= ((_frac & _PFD_FRAC_MASK) << _PFD2_FRAC_OFF);
        }

        //CCM_ANALOG->PFD_480 &= ~(1u << _PFD2_CLKGATE_OFF);

        FSL_CLOCK_LOG_INFO("Init PLL3 PFD2 to %u kHz", freq);
        return 0;
#endif
    }

    static int _init_pll3_pfd3(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL3 PFD3 to %u kHz", freq); return 0;
#else
#define _MIN_PFD_FRAC (12)
#define _MAX_PFD_FRAC (35)
#define _PFD_FRAC_MASK (0x3F)

#define _PFD3_CLKGATE_OFF (31)
#define _PFD3_STABLE_OFF  (30)
#define _PFD3_FRAC_OFF    (24)

        if (type != e_IMX6UL_PLL3PFD3_CLK) {
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_PLL3PFD3_CLK, type);
            return -1;
        }

        //CCM_ANALOG->PFD_480 |= (1u << _PFD3_CLKGATE_OFF);

        unsigned int _freq = freq / 1000;
        unsigned int _frac = (480 * 18) / _freq;

        if ((_frac >= _MIN_PFD_FRAC) && (_frac <= _MAX_PFD_FRAC)) {
            CCM_ANALOG->PFD_480 &= ~(_PFD_FRAC_MASK << _PFD3_FRAC_OFF);
            CCM_ANALOG->PFD_480 |= ((_frac & _PFD_FRAC_MASK) << _PFD3_FRAC_OFF);
        }

        //CCM_ANALOG->PFD_480 &= ~(1u << _PFD3_CLKGATE_OFF);

        FSL_CLOCK_LOG_INFO("Init PLL3 PFD3 to %u kHz", freq);
        return 0;
#endif
    }
    static int _init_pll4(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL4 (Audio) to %u kHz", freq); return 0;
    }
    static int _init_pll5(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL5 (Video) to %u kHz", freq); return 0;
    }
    static int _init_pll6(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL6 (ENET) to %u kHz", freq); return 0;
    }
    static int _init_pll7(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
        (void)type; FSL_CLOCK_LOG_INFO("Init PLL7 (USB2) to %u kHz", freq); return 0;
    }
    static int _init_ahb_root(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init AHB CLK ROOT to %u kHz", freq); return 0;
#else
        if(e_IMX6UL_AHB_CLK_ROOT != type){
            FSL_CLOCK_LOG_ERR("Unknown clk type! Expected %d but got %d", e_IMX6UL_AHB_CLK_ROOT, type);
            return -1;
        }

        unsigned int _freq = freq / 1000;

        CCM->CBCMR &= ~(3u << 18);
        CCM->CBCMR |= (1u << 18);
        CCM->CBCDR &= ~(1u << 25);
        while(CCM->CDHIPR & (1u << 5));

        CCM->CBCDR &= ~(7u << 10);
        CCM->CBCDR |= (2u << 10);
        while(CCM->CDHIPR & (1u << 1));

        return 0;
#endif
    }
    static int _init_ipg_root(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init IPG CLK ROOT to %u kHz", freq); return 0;
#else
        unsigned int _freq = freq / 1000;

        CCM->CBCDR &= ~(3u << 8);
        CCM->CBCDR |= (1u << 8); //set IPG_PODF
#endif
    }
    static int _init_perclk_root(const e_IMX6UL_CLK_TYPE_t type, const unsigned int freq) {
#if 0
        (void)type; FSL_CLOCK_LOG_INFO("Init PERCLK CLK ROOT to %u kHz", freq); return 0;
#else
        unsigned int _freq = freq / 1000;

        CCM->CSCMR1 &= ~(1u << 6);
        CCM->CSCMR1 &= ~(0x3F);
        CCM->CSCMR1 |= 0;
#endif
    }
        
    /* 初始化函数指针表，索引与枚举 e_IMX6UL_CLK_TYPE_t 严格对齐 */
    static _imx6ul_clkInfoInit _init_func_table[] = {
        [e_IMX6UL_PLL1_CLK]         = _init_pll1,
        [e_IMX6UL_PLL2_CLK]         = _init_pll2,
        [e_IMX6UL_PLL2PFD0_CLK]     = _init_pll2_pfd0,
        [e_IMX6UL_PLL2PFD1_CLK]     = _init_pll2_pfd1,
        [e_IMX6UL_PLL2PFD2_CLK]     = _init_pll2_pfd2,
        [e_IMX6UL_PLL2PFD3_CLK]     = _init_pll2_pfd3,
        [e_IMX6UL_PLL3_CLK]         = _init_pll3,
        [e_IMX6UL_PLL3PFD0_CLK]     = _init_pll3_pfd0,
        [e_IMX6UL_PLL3PFD1_CLK]     = _init_pll3_pfd1,
        [e_IMX6UL_PLL3PFD2_CLK]     = _init_pll3_pfd2,
        [e_IMX6UL_PLL3PFD3_CLK]     = _init_pll3_pfd3,
        [e_IMX6UL_PLL4_CLK]         = _init_pll4,
        [e_IMX6UL_PLL5_CLK]         = _init_pll5,
        [e_IMX6UL_PLL6_CLK]         = _init_pll6,
        [e_IMX6UL_PLL7_CLK]         = _init_pll7,
        [e_IMX6UL_AHB_CLK_ROOT]     = _init_ahb_root,
        [e_IMX6UL_IPG_CLK_ROOT]     = _init_ipg_root,
        [e_IMX6UL_PERCLK_CLK_ROOT]  = _init_perclk_root,
    };
        
    /**
     * @brief  根据时钟类型获取对应的初始化函数
     */
    static _imx6ul_clkInfoInit _getInitByClkInfo(const _imx6ul_clkInfo_t *pClkInfo)
    {
        if (pClkInfo == NULL) return NULL;
    
        unsigned int idx = (unsigned int)pClkInfo->eClkType;
        if (idx >= sizeof(_init_func_table)/sizeof(_init_func_table[0])) {
            return NULL;
        }
        return _init_func_table[idx];
    }
        
    /*===================================================================
     * 主初始化函数
     *===================================================================*/
    
    static int imx6ul_clkInit(void * pUsrData)
    {
        int nextClkInfoIdx = 0;
        _imx6ul_clkInfo_t * pClkInfo = NULL;
        _imx6ul_clkInfoTbl_t * pUsrClkInfoCfgTbl = NULL;
        /* 使用复合字面量避免柔性数组静态初始化的编译错误 */
        static _imx6ul_clkInfoTbl_t defClkInfoTbl = DEFAULT_IMX6UL_CLK_INFO;
        _imx6ul_clkInfoInit initFunc = NULL;
    
        if(pUsrData){
            pUsrClkInfoCfgTbl = (_imx6ul_clkInfoTbl_t *)pUsrData;
        }
    
        while(1){
            pClkInfo = _getNextClkInfoFrmDefCfgTbl(nextClkInfoIdx, & defClkInfoTbl);
            ++nextClkInfoIdx;
    
            if(NULL == pClkInfo){
                break;
            }
    
            _fixClkInfoByUsrData(pClkInfo, pUsrClkInfoCfgTbl);
    
            if(1 == _needSkipCurrClkInfo(pClkInfo)){
                continue;
            }
    
            initFunc = _getInitByClkInfo(pClkInfo);
            if(NULL == initFunc){
                FSL_CLOCK_LOG_ERR("No init function for clock type %d", pClkInfo->eClkType);
                continue;
            }
    
            if(0 != initFunc(pClkInfo->eClkType, pClkInfo->clkFre)){
                FSL_CLOCK_LOG_ERR("Failed to init clock type %d to %u kHz",
                                  pClkInfo->eClkType, pClkInfo->clkFre);
            }
        }
    
        return 0;
    }
        
#endif /* FSL_CLOCK_H */
