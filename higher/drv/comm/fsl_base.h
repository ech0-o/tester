#ifndef _FSL_BASE_H_
#define _FSL_BASE_H_

#define __I volatile
#define __IO volatile
#define __O volatile

#ifndef BSP_OFF
#define BSP_OFF 0
#endif

#ifndef BSP_ON
#define BSP_ON 1
#endif

#ifndef NULLPTR
#define NULLPTR ((void *)0)
#endif

#ifndef NULL
#define NULL NULLPTR
#endif

typedef char int8_t;
typedef short int16_t;
typedef int int32_t;
typedef long long int int64_t;

typedef unsigned char uint8_t;
typedef unsigned short uint16_t;
typedef unsigned int uint32_t;
typedef unsigned long long uint64_t;

typedef char i8_t;
typedef short i16_t;
typedef int i32_t;
typedef long long int i64_t;

typedef unsigned char u8_t;
typedef unsigned short u16_t;
typedef unsigned int u32_t;
typedef unsigned long long int u64_t;

#ifndef BSP_BIT_CLR
#define BSP_BIT_CLR(bits, off)
#endif

#ifndef BSP_BITS_CLR
#define BSP_BITS_CLR(bits, mask) bits &= ~(mask)
#endif


#ifndef BSP_BIT_SET
#define BSP_BIT_SET(bits, off)
#endif

#ifndef BSP_BITS_SET
#define BSP_BITS_SET(bits, val) bits |= (val)
#endif

static inline int bsp_panic(void)
{
	//dead loop, so it will never return
	while(1) ;
	return -1;
}

#endif /*_FSL_BASE_H_*/

