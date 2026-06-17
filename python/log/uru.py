import sys
from loguru import logger

# 移除默认的控制台输出（可选）
logger.remove()

# 添加一个自定义格式的控制台输出
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>"
)

# 添加文件输出，包含轮转、保留和压缩策略
logger.add(
    "logs/app_{time:YYYY-MM-DD}.log",  # 按天生成文件
    rotation="500 MB",                  # 单文件超过500MB时轮转
    retention="10 days",                # 只保留最近10天的日志
    compression="zip",                 # 轮转出的旧文件压缩为zip
    encoding="utf-8",                  # 指定编码
    enqueue=True                       # 异步、线程安全写入
)

logger.info("程序启动，日志配置完成")
