#!/bin/bash

# ==================================================
# 脚本功能：将 bin/elf 文件烧录到 i.MX 系列开发板（如 SD 卡或 eMMC）
# 用法：./script.sh <输入文件> <目标设备>
# 示例：./script.sh u-boot.elf /dev/sdb
# ==================================================

# 显示用户传入的参数信息
echo "input bin/elf file is $1"      # 第一个参数：待烧录的文件名
echo "input programming dev is $2"   # 第二个参数：目标设备路径

# --------------------------------------------------
# 1. 检查交叉编译工具链是否安装
# --------------------------------------------------
# 使用 command -v 检测 arm-linux-gnueabihf-objcopy 是否存在
# 若不存在则输出错误信息并以退出码 1 终止脚本
command -v arm-linux-gnueabihf-objcopy >/dev/null 2>&1 || { echo "objcopy not found"; exit 1; }

# 将参数赋值给有意义的变量名，提高可读性
fileNm=$1   # 待处理的文件名（可能是 elf 或 bin）
devNm=$2    # 目标设备路径（如 /dev/sdb）

# 初始假设输出文件名与原文件名相同（若为 elf 后续会修改）
binNm=$fileNm

# --------------------------------------------------
# 2. 参数数量校验
# --------------------------------------------------
if [ $# -ne 2 ] ; then
    echo "error input para nums"     # 参数个数不为 2 时报错
    exit 1
fi

# --------------------------------------------------
# 3. 目标设备存在性检查
# --------------------------------------------------
if [ ! -e $devNm ] ; then
    echo "ERROR!!! dev $devNm is not exist!"   # 设备节点不存在
    exit 5
fi

# --------------------------------------------------
# 4. 如果输入是 elf 文件，则转换为 bin 格式
# --------------------------------------------------
if [[ $binNm == *elf ]] ; then
    # 将文件名后缀 .elf 替换为 .bin
    binNm="${binNm%.*}.bin"
    # 使用 objcopy 进行格式转换：
    # -O binary ：输出纯二进制格式
    # -S        ：移除调试符号和重定位信息
    # -g        ：移除调试段
    # 转换失败则输出错误并退出
    if ! arm-linux-gnueabihf-objcopy -O binary -S -g "$fileNm" "$binNm"; then
        echo "ERROR: objcopy failed"
        exit 6
    fi
fi

# --------------------------------------------------
# 5. 最终文件必须是 .bin 格式校验
# --------------------------------------------------
# ${binNm##*.} 提取文件名中最后一个点之后的部分（扩展名）
if [[ ${binNm##*.} != "bin" ]]; then
    echo "ERROR!!! format error in $binNm"      # 文件扩展名不是 .bin
    exit 2
fi

# --------------------------------------------------
# 6. 目标设备路径安全校验
# --------------------------------------------------
# 必须是以 /dev/ 开头的设备节点
if [[ $devNm != /dev* ]] ; then
    echo "ERROR!!! format error in $devNm"      # 设备路径格式错误
    exit 3
# 禁止烧录到 /dev/sda* 设备，防止误覆盖系统盘（通常 sda 是主机硬盘）
elif [[ $devNm == /dev/sda* ]] ; then
    echo "ERROR!!! $devNm is system dev!"       # 试图写入系统盘，危险操作
    exit 4
fi

# --------------------------------------------------
# 7. 显示最终操作信息并请求用户确认
# --------------------------------------------------
echo "bin file is $binNm"
echo "programming dev is $devNm"
echo "please enter y to continue:"
read inputStr   # 读取用户输入

# --------------------------------------------------
# 8. 根据用户输入执行烧录或退出
# --------------------------------------------------
if [[ $inputStr == y ]] ; then
    # 清理旧的中间文件 load.imx（imxdownload 可能会生成此文件）
    if [ -f ./load.imx ] ; then
        rm -f ./load.imx
    fi

    # 检查烧录工具 imxdownload 是否存在且具有可执行权限
    if [ ! -x ./imxdownload ]; then
        echo "ERROR: imxdownload not found or not executable"
        exit 7
    fi

    # 开始烧录，调用 imxdownload 工具
    echo "star programming $binNm to dev $devNm"
    # 如果 imxdownload 执行失败，输出错误并退出
    ./imxdownload "$binNm" "$devNm" || { echo "ERROR!!! Failed to programming"; exit 1; }
else
    echo "quit"      # 用户未输入 'y'，退出脚本
    exit 0
fi